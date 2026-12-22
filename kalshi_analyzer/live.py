"""Live engine, DRY RUN (owner plan 2026-12-15; see project note kalshi/go-live-plan.md).

It follows the paper book's picks and decides what the real-money plan WOULD buy: bet size by phase
(flat while learning, then % of bankroll reset monthly), max bets a day, max open bets, hard $ caps,
pause/stop rules and the edge check. Every order gets a fixed id (ticker + date), so a second run can
never buy the same thing twice. Results mirror the paper trade's settlement.

It cannot send orders: there is no key and no order code here. "live_enabled" in live/settings.json
is shown on the dashboard only; real orders come later, from a separate private repo.

Run after each paper run:  python -m kalshi_analyzer.live
Writes data/live_dry/orders.csv and status.json, and copies settings + status to dashboard/data/live/.
"""
import csv
import datetime as dt
import json
import math

from . import config as C
from .model import taker_fee

SETTINGS = C.ROOT / "live" / "settings.json"
OUT = C.DATA_DIR / "live_dry"
DASH = C.DASHBOARD_DATA / "live"
ABSOLUTE_MAX_BET = 500.0   # code-level ceiling no settings edit can lift
FIELDS = ["order_id", "trade_id", "ticker", "target_date", "opened_at", "side", "price", "stake_target",
          "contracts", "fee", "cost", "phase", "status", "won", "pnl", "closed_at"]
REQUIRED = {"book": str, "start_date": str, "bankroll_start": (int, float), "learn_trades": int,
            "flat_bet": (int, float), "percent_of_bankroll": (int, float), "max_bets_per_day": int,
            "max_open_bets": int, "max_extra_price": (int, float), "hard_cap_per_bet": (int, float),
            "hard_cap_per_day": (int, float), "hard_cap_per_week": (int, float),
            "pause_drawdown_pct": (int, float), "stop_drawdown_pct": (int, float),
            "pause_losses_in_7_days": int, "pause_days_after_losses": int, "ignore_pause_until": str,
            "edge_yellow": list, "edge_red": list, "alert_if_no_run_hours": (int, float)}


def load_settings(path=SETTINGS):
    """(settings, problems). Bad settings never trade: the status goes red."""
    try:
        s = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return {}, [f"settings file unreadable: {e}"]
    bad = [f"{k} missing or wrong type" for k, t in REQUIRED.items() if not isinstance(s.get(k), t) or isinstance(s.get(k), bool)]
    if not bad:
        if not 0 < s["percent_of_bankroll"] <= 0.10:
            bad.append("percent_of_bankroll must be between 0 and 0.10")
        if s["hard_cap_per_bet"] > ABSOLUTE_MAX_BET:
            bad.append(f"hard_cap_per_bet above the code limit of ${ABSOLUTE_MAX_BET:.0f}")
        if s["book"] not in C.BOOKS:
            bad.append(f"unknown book {s['book']}")
    return s, bad


def read_orders(path):
    if not path.exists():
        return []
    return list(csv.DictReader(path.open(encoding="utf-8")))


def write_orders(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def _d(iso):
    return dt.date.fromisoformat(iso[:10])


def settle(orders, paper, now):
    """Mirror the paper trade's result onto each open dry-run order."""
    by_id = {t["trade_id"]: t for t in paper}
    for o in orders:
        t = by_id.get(o["trade_id"])
        if o["status"] != "open" or not t or t["status"] != "settled":
            continue
        won = t["won"] == "1"
        o.update(status="settled", won=str(int(won)),
                 pnl=round((float(o["contracts"]) if won else 0.0) - float(o["cost"]), 2),
                 closed_at=t.get("closed_at") or now.isoformat(timespec="minutes"))


def bankroll(s, orders, upto=None):
    """Start + settled P&L (optionally only orders closed before date `upto`)."""
    return s["bankroll_start"] + sum(float(o["pnl"]) for o in orders if o["status"] == "settled"
                                     and (upto is None or _d(o["closed_at"] or o["target_date"]) < upto))


def edge_level(s, paper):
    """green/yellow/red from losses in the most recent paper trades (bigger sample than live)."""
    done = sorted((t for t in paper if t["status"] == "settled"), key=lambda t: t.get("closed_at") or t["target_date"])
    def hit(rules):
        for k, n in rules:
            last = done[-n:]
            if len(last) >= min(n, k) and sum(1 for t in last if float(t["pnl"]) < 0) >= k:
                return f"{k}+ losses in the last {n} paper trades"
        return None
    red, yellow = hit(s["edge_red"]), hit(s["edge_yellow"])
    return ("red", red) if red else ("yellow", yellow) if yellow else ("green", None)


def status(s, problems, orders, paper, now):
    today = now.date()
    st = {"checked_at": now.isoformat(timespec="minutes"), "live_enabled": bool(s.get("live_enabled")),
          "mode": "dry run", "state": "green", "reasons": [], "can_trade": True}
    if problems:
        st.update(state="red", reasons=problems, can_trade=False)
        return st
    bk = bankroll(s, orders)
    peak = s["bankroll_start"]
    run = s["bankroll_start"]
    for o in sorted((o for o in orders if o["status"] == "settled"), key=lambda o: o["closed_at"]):
        run += float(o["pnl"]); peak = max(peak, run)
    placed = len(orders)
    st.update(bankroll=round(bk, 2), peak=round(peak, 2), change_pct=round(bk / s["bankroll_start"] - 1, 4),
              trades=placed, settled=sum(o["status"] == "settled" for o in orders),
              losses=sum(o["status"] == "settled" and o["won"] == "0" for o in orders),
              open=sum(o["status"] == "open" for o in orders),
              learn_progress=f"{min(placed, s['learn_trades'])}/{s['learn_trades']}",
              phase="learn (flat)" if placed < s["learn_trades"] else "percent of bankroll")
    override = s["ignore_pause_until"] and today <= dt.date.fromisoformat(s["ignore_pause_until"])
    down = 1 - bk / s["bankroll_start"]
    if down >= s["stop_drawdown_pct"]:
        st["reasons"].append(f"STOP: bankroll down {down:.0%} (stop at {s['stop_drawdown_pct']:.0%}); review before restarting")
        st.update(state="stopped", can_trade=bool(override))
    elif down >= s["pause_drawdown_pct"]:
        st["reasons"].append(f"PAUSE: bankroll down {down:.0%} (pause at {s['pause_drawdown_pct']:.0%})")
        st.update(state="paused", can_trade=bool(override))
    losses = sorted(_d(o["closed_at"]) for o in orders if o["status"] == "settled" and o["won"] == "0")
    k = s["pause_losses_in_7_days"]
    # every loss that completed a k-losses-in-7-days cluster; the pause runs its full length from the latest one,
    # even after the earlier losses are more than 7 days old
    hits = [losses[i] for i in range(k - 1, len(losses)) if k > 0 and (losses[i] - losses[i - k + 1]).days < 7]
    if hits:
        until = hits[-1] + dt.timedelta(days=s["pause_days_after_losses"])
        if today < until:
            st["reasons"].append(f"PAUSE: {k} losses in 7 days; paused until {until.isoformat()}")
            if st["state"] == "green":
                st["state"] = "paused"
            st["can_trade"] = st["can_trade"] and bool(override)
    lvl, why = edge_level(s, paper)
    st["edge_check"] = lvl
    if lvl == "red":
        st["reasons"].append(f"EDGE RED: {why}; stop and review")
        st.update(state="stopped" if st["state"] == "green" else st["state"], can_trade=st["can_trade"] and bool(override))
    elif lvl == "yellow":
        st["reasons"].append(f"EDGE YELLOW: {why}; watch closely")
        if st["state"] == "green":
            st["state"] = "yellow"
    if override:
        st["reasons"].append(f"pauses ignored until {s['ignore_pause_until']} (settings override)")
    return st


def stake_for(s, orders, today):
    if len(orders) < s["learn_trades"]:
        return float(s["flat_bet"]), "learn"
    month_start = today.replace(day=1)
    return round(s["percent_of_bankroll"] * bankroll(s, orders, upto=month_start), 2), "percent"


def plan(s, orders, paper, now, st):
    """New dry-run orders from paper trades opened in the last 2 hours. Returns the new rows."""
    if not st["can_trade"]:
        return []
    today = now.date()
    start = dt.date.fromisoformat(s["start_date"])
    have = {o["order_id"] for o in orders}
    fresh = [t for t in paper if t["status"] == "open" and _d(t["target_date"]) >= start
             and (now - dt.datetime.fromisoformat(t["opened_at"])).total_seconds() <= 2 * 3600]
    fresh.sort(key=lambda t: float(t["price"]))           # closest strikes first (cheapest NO)
    week_ago = today - dt.timedelta(days=6)
    spent_day = sum(float(o["cost"]) for o in orders if _d(o["opened_at"]) == today)
    spent_week = sum(float(o["cost"]) for o in orders if _d(o["opened_at"]) >= week_ago)
    n_day = sum(1 for o in orders if _d(o["opened_at"]) == today)
    n_open = sum(1 for o in orders if o["status"] == "open")
    new = []
    for t in fresh:
        oid = f"{t['ticker']}-{t['side']}-{t['target_date']}"
        if oid in have or n_day >= s["max_bets_per_day"] or n_open >= s["max_open_bets"]:
            continue
        price = round(float(t["price"]) + s["max_extra_price"], 4)
        stake, phase = stake_for(s, orders + new, today)
        stake = min(stake, s["hard_cap_per_bet"], s["hard_cap_per_day"] - spent_day, s["hard_cap_per_week"] - spent_week)
        contracts = math.floor(stake / price) if price < 1 else 0
        while contracts >= 1:   # the stake includes the fee, so trim until price + fee fits
            fee = taker_fee(contracts, price, C.FEE_RATE)
            cost = round(contracts * price + fee, 2)
            if cost <= stake + 1e-9:
                break
            contracts -= 1
        if contracts < 1:
            continue
        row = {"order_id": oid, "trade_id": t["trade_id"], "ticker": t["ticker"], "target_date": t["target_date"],
               "opened_at": now.isoformat(timespec="minutes"), "side": t["side"], "price": price,
               "stake_target": stake, "contracts": contracts, "fee": fee, "cost": cost, "phase": phase,
               "status": "open", "won": "", "pnl": "", "closed_at": ""}
        new.append(row); have.add(oid)
        spent_day += cost; spent_week += cost; n_day += 1; n_open += 1
    return new


def run(now=None, settings_path=SETTINGS):
    now = now or dt.datetime.now(dt.timezone.utc)
    s, problems = load_settings(settings_path)
    paper = read_orders(C.paths(s["book"])["trades"]) if not problems else []
    orders = read_orders(OUT / "orders.csv")
    settle(orders, paper, now)
    st = status(s, problems, orders, paper, now)
    new = plan(s, orders, paper, now, st)
    orders += new
    if new or orders:
        write_orders(OUT / "orders.csv", orders)
    st["new_orders"] = len(new)
    if new:  # refresh counts after placing
        st.update({k: v for k, v in status(s, problems, orders, paper, now).items() if k in ("trades", "open", "learn_progress", "phase")})
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "status.json").write_text(json.dumps(st, indent=1), encoding="utf-8")
    DASH.mkdir(parents=True, exist_ok=True)
    (DASH / "status.json").write_text(json.dumps(st, indent=1), encoding="utf-8")
    (DASH / "settings.json").write_text(json.dumps(s, indent=1), encoding="utf-8")
    (DASH / "orders.json").write_text(json.dumps(orders[-60:], indent=1), encoding="utf-8")
    print(f"[live dry run] state={st['state']} new={len(new)} reasons={st['reasons']}")
    return st


if __name__ == "__main__":
    run()
