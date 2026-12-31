"""Backtest: crypto funding carry on Coinbase's US perpetual-style futures (read-only).

Trade: hold spot BTC (or ETH) and short the same amount of the US perp. Price moves cancel;
when the hourly funding rate is positive, longs pay shorts, so we collect it.

Rules fixed before fetching (2026-12-30):
- A. Always on: carry held the whole time, entered once.
- B. Switched: hold the carry on a day only if the previous day's average funding was > 0;
  otherwise sit in cash. Each switch in or out pays SWITCH_COST of notional
  (Coinbase spot taker both ways about 1.2% round trip, plus the futures fee).
- Pass bar: net yearly return >= 5% on the cash used (spot + 25% futures margin),
  and both halves of the history positive.

Data: Coinbase Derivatives (US) public funding endpoint, one trading day per call.
Usage: python -m kalshi_analyzer.funding_carry  -> reports/funding_carry.md, data/funding/*.json
"""
import datetime as dt
import json
import os
import time

from .http import get_json

BASE = "https://api.exchange.fairx.net/rest/funding-rate"
SYMBOLS = {"BTC": ["BIPZ30"], "ETH": ["ETPZ30", "EIPZ30"]}
START = dt.date(2025, 7, 21)
ENTRY_COST = 0.006      # half of a round trip
SWITCH_COST = 0.006     # paid on each switch in or out
MARGIN = 0.25           # futures margin as a share of notional


def day_rates(symbol, day):
    try:
        rows = get_json(BASE, {"symbol": symbol, "trading_session_date": day.isoformat()}, retries=2)
    except Exception:
        return None
    if isinstance(rows, dict):
        rows = rows.get("data") or rows.get("funding_rates") or []
    out = []
    for r in rows or []:
        try:
            out.append((r["event_time"], float(r["funding_rate"])))
        except (KeyError, TypeError, ValueError):
            continue
    return out


DERIBIT = "https://www.deribit.com/api/v2/public/get_funding_rate_history"


def probe():
    """Print raw answers so a wrong symbol or host shows in the log."""
    import urllib.request
    day = (dt.date.today() - dt.timedelta(days=2)).isoformat()
    for sym in ["BIPZ30", "BIP", "BTC-PERP", "BIP-20DEC30-CDE", "ETPZ30"]:
        url = f"{BASE}?symbol={sym}&trading_session_date={day}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20) as r:
                print("probe", sym, r.status, r.read()[:300])
        except Exception as e:
            print("probe", sym, "ERR", repr(e)[:300])


def fetch_deribit(coin):
    """Proxy history: Deribit (Coinbase-owned, not open to US users) hourly funding. Labeled as a proxy."""
    inst = f"{coin}-PERPETUAL"
    days, end = {}, dt.datetime.now(dt.timezone.utc)
    t = dt.datetime(2023, 1, 1, tzinfo=dt.timezone.utc)
    while t < end:
        t2 = min(t + dt.timedelta(days=20), end)
        try:
            res = get_json(DERIBIT, {"instrument_name": inst, "start_timestamp": int(t.timestamp() * 1000),
                                     "end_timestamp": int(t2.timestamp() * 1000)}, retries=3).get("result") or []
        except Exception as e:
            print("deribit", inst, e)
            res = []
        for r in res:
            d = dt.datetime.fromtimestamp(r["timestamp"] / 1000, dt.timezone.utc).date().isoformat()
            days.setdefault(d, []).append((r["timestamp"], float(r["interest_1h"])))
        t = t2
        time.sleep(0.1)
    return f"{inst} (Deribit proxy)", days


def fetch(coin):
    today = dt.date.today()
    for symbol in SYMBOLS[coin]:
        if not day_rates(symbol, today - dt.timedelta(days=1)) and not day_rates(symbol, today - dt.timedelta(days=3)):
            continue
        days, d = {}, START
        while d < today:
            r = day_rates(symbol, d)
            if r:
                days[d.isoformat()] = r
            d += dt.timedelta(days=1)
            time.sleep(0.05)
        return symbol, days
    return None, {}


def backtest(days):
    keys = sorted(days)
    daily = [sum(x for _, x in days[k]) for k in keys]   # funding collected by a short per day
    always = sum(daily) - 2 * ENTRY_COST
    held, switched, switches, on = 0, 0.0, 0, False
    for i in range(1, len(daily)):
        prev_avg = daily[i - 1] / max(len(days[keys[i - 1]]), 1)
        want = prev_avg > 0
        if want != on:
            switched -= SWITCH_COST
            switches += 1
            on = want
        if on:
            switched += daily[i]
            held += 1
    years = max(len(keys) / 365, 1e-9)
    cash = 1 + MARGIN
    half = len(daily) // 2
    return {"days": len(keys), "first": keys[0] if keys else None, "last": keys[-1] if keys else None,
            "gross_funding_pct": round(100 * sum(daily), 2),
            "always_net_yearly_pct": round(100 * always / cash / years, 2),
            "switched_net_yearly_pct": round(100 * switched / cash / years, 2),
            "switched_days_held": held, "switches": switches,
            "first_half_pct": round(100 * sum(daily[:half]), 2), "second_half_pct": round(100 * sum(daily[half:]), 2),
            "negative_days": sum(1 for x in daily if x < 0)}


def main():
    os.makedirs("data/funding", exist_ok=True)
    lines = ["# Funding carry on Coinbase US perps (backtest)", "",
             "Hold spot, short the same amount of the perp, collect funding. Costs and pass bar are in "
             "`kalshi_analyzer/funding_carry.py` (fixed before fetching). Returns are per year on cash used "
             f"(spot plus {int(MARGIN*100)}% margin).", "",
             "| Coin | Contract | Days | Gross funding | Always on, net/yr | Switched, net/yr | Switches | 1st half | 2nd half | Negative days | Pass? |",
             "|---|---|---|---|---|---|---|---|---|---|---|"]
    probe()
    for coin in SYMBOLS:
        symbol, days = fetch(coin)
        if not days:
            symbol, days = fetch_deribit(coin)
        with open(f"data/funding/{coin}.json", "w") as f:
            json.dump({"symbol": symbol, "days": days}, f)
        if not days:
            lines.append(f"| {coin} | none found | 0 | | | | | | | | no data |")
            continue
        r = backtest(days)
        best = max(r["always_net_yearly_pct"], r["switched_net_yearly_pct"])
        ok = best >= 5 and r["first_half_pct"] > 0 and r["second_half_pct"] > 0
        lines.append(f"| {coin} | {symbol} | {r['days']} ({r['first']} to {r['last']}) | {r['gross_funding_pct']}% | "
                     f"{r['always_net_yearly_pct']}% | {r['switched_net_yearly_pct']}% | {r['switches']} | "
                     f"{r['first_half_pct']}% | {r['second_half_pct']}% | {r['negative_days']} | {'PASS' if ok else 'FAIL'} |")
    os.makedirs("reports", exist_ok=True)
    with open("reports/funding_carry.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
