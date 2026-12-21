"""Settle open paper trades and record actual values from settled Kalshi markets."""
import datetime as dt

from . import config as C, kalshi
from .explain import explain
from .http import get_json


def actual_from_event(markets):
    """Best estimate of the final value from an event's settled markets: (value, approx)."""
    for m in markets:
        try:
            return float(m["expiration_value"]), False
        except (TypeError, ValueError):
            pass
    ladder = []
    for m in markets:
        lo = float(m["floor"]) if m["floor"] not in (None, "") else None
        hi = float(m["cap"]) if m["cap"] not in (None, "") else None
        if m["result"] == "yes" and m["strike_type"] == "between":
            return (lo + hi) / 2, True
        if m["strike_type"] in ("greater", "greater_or_equal") and lo is not None:
            ladder.append((lo, m["result"]))
    # "Above X" ladders: the value sits between the highest YES strike and the lowest NO strike.
    yes = [k for k, r in ladder if r == "yes"]
    no = [k for k, r in ladder if r == "no"]
    if yes and no:
        return (max(yes) + min(no)) / 2, True
    for m in markets:
        if m["result"] == "yes" and m["strike_type"] == "greater":
            return float(m["floor"]) + 1, True
        if m["result"] == "yes" and m["strike_type"] == "less":
            return float(m["cap"]) - 1, True
    return None, True


def event_markets(event_ticker, series):
    data = get_json(f"{C.KALSHI_API}/markets", {"event_ticker": event_ticker, "limit": 200})
    return [n for n in (kalshi.normalize(m, series) for m in data.get("markets", [])) if n]


def mark(t, m, now):
    """Keep timing up to date and value the open position at today's bid ("if sold now")."""
    from .strategy import results_by
    if m.get("close_time"):
        t["closes_at"] = m["close_time"]
        t["results_by"] = results_by(t["book"], m["close_time"])
    if not t.get("expected_pnl"):
        t["expected_pnl"] = round(float(t["contracts"]) * float(t["model_p"]) - float(t["cost"]), 2)
    bid = m.get("yes_bid") if t["side"] == "yes" else m.get("no_bid")
    if bid is not None:
        t["mark_price"] = round(bid, 4)
        t["mark_pnl"] = round(float(t["contracts"]) * bid - float(t["cost"]), 2)
        t["marked_at"] = now.isoformat(timespec="minutes")


def settle_trades(trades, actuals, now, log):
    known = {(a["series"], a["target_date"]): a for a in actuals}
    cache = {}
    for t in trades:
        if t["status"] != "open":
            continue
        try:
            if t["event_ticker"] not in cache:
                cache[t["event_ticker"]] = event_markets(t["event_ticker"], t["series"])
            ms = cache[t["event_ticker"]]
        except Exception as e:  # keep going; try again next hour
            log(f"settle {t['ticker']}: {e}")
            continue
        mine = next((m for m in ms if m["ticker"] == t["ticker"]), None)
        if not mine:
            continue
        mark(t, mine, now)
        if mine["result"] not in ("yes", "no"):
            continue
        value, approx = (None, True) if t.get("book") == "trending" else actual_from_event(ms)
        if value is not None and (t["series"], t["target_date"]) not in known:
            row = {"series": t["series"], "target_date": t["target_date"], "actual": value,
                   "approx": int(approx), "source": "kalshi settlement"}
            actuals.append(row)
            known[(t["series"], t["target_date"])] = row
        won = mine["result"] == t["side"]
        payout = float(t["contracts"]) if won else 0.0
        t.update(status="settled", result=mine["result"], won=str(int(won)), payout=payout,
                 pnl=round(payout - float(t["cost"]), 2), closed_at=now.isoformat(timespec="minutes"))
        if value is not None and t.get("forecast") not in (None, ""):
            t["actual"] = value
            t["forecast_error"] = round(value - float(t["forecast"]), 2)
        t["cause"], t["why"] = explain(t)
        log(f"settled {t['ticker']} {t['side']} -> {t['result']} pnl {t['pnl']}")


def record_actuals(actuals, forecasts, today_by_series, log):
    """Weather: fill actual temps for past days we forecast, even untraded (to measure NWS error)."""
    have = {(a["series"], a["target_date"]) for a in actuals}
    wanted = {(f["series"], f["target_date"]) for f in forecasts}
    for series, day in sorted(wanted - have):
        if day >= today_by_series.get(series, "9999"):
            continue
        d = dt.date.fromisoformat(day)
        event = f"{series}-{d:%y}{d.strftime('%b').upper()}{d:%d}"
        try:
            ms = event_markets(event, series)
        except Exception as e:
            log(f"actual {event}: {e}")
            continue
        if not ms or not all(m["result"] in ("yes", "no") for m in ms):
            continue
        value, approx = actual_from_event(ms)
        if value is not None:
            actuals.append({"series": series, "target_date": day, "actual": value,
                            "approx": int(approx), "source": "kalshi settlement"})


def implied_spot(rows, event_ticker, at):
    """Where Kalshi's own 'above $X' ladder put the price at time `at`: the strike where YES
    crosses 50c, interpolated. Uses the latest snapshot at or before `at`. None if unclear."""
    rows = [r for r in rows if r["ticker"].startswith(event_ticker + "-") and r["strike_type"] == "greater"
            and r["time"] <= at and r["floor"] not in ("", None)]
    if not rows:
        return None
    last = max(r["time"] for r in rows)
    ladder = []
    for r in rows:
        if r["time"] != last:
            continue
        try:
            ladder.append((float(r["floor"]), (float(r["yes_bid"]) + float(r["yes_ask"])) / 2))
        except (TypeError, ValueError):
            pass
    ladder.sort()
    for (k1, p1), (k2, p2) in zip(ladder, ladder[1:]):
        if p1 >= 0.5 >= p2 and p1 > p2:
            return k1 + (k2 - k1) * (p1 - 0.5) / (p1 - p2)
    return None


def fill_longshot_context(trades, actuals, snap_dir, log):
    """For settled above/below-strike long shots with no forecast (crypto upside NO and similar),
    add the settle price ('actual') and the strike-minus-spot-at-entry ('distance') so the
    reason can say what actually happened, then rewrite the reason. Each trade is done once."""
    from . import ledger
    known = {(a["series"], a["target_date"]): a["actual"] for a in actuals}
    files = {}
    changed = 0
    for t in trades:
        if (t["status"] != "settled" or t.get("book") == "trending" or t.get("unit") != "$"
                or t.get("forecast") not in (None, "") or t.get("actual") not in (None, "")
                or t.get("strike_type") not in ("greater", "less")):
            continue
        actual = known.get((t["series"], t["target_date"]))
        if actual in (None, ""):
            continue
        t["actual"] = actual
        day = t["opened_at"][:10]
        if day not in files:
            files[day] = ledger.read(snap_dir / f"{day}.csv")
        spot = implied_spot(files[day], t["event_ticker"], t["opened_at"])
        if spot is not None:
            strike = float(t["floor"] if t["strike_type"] == "greater" else t["cap"])
            strike = round(strike) if abs(strike - round(strike)) < 0.02 else strike
            t["distance"] = round(strike - spot, 2)
        t["cause"], t["why"] = explain(t)
        changed += 1
    if changed:
        log(f"added settle price and entry price to {changed} trade reasons")
