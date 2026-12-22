"""Hedging and money-management ideas for Crypto upside NO (owner, 12-21 night). Cache only.

python -m kalshi_analyzer.backtest.hedge

PRE-REGISTERED (written before scoring). Base = every upside NO bet at $30 (paper rule, 4h before 5pm ET).
  split      $30 per coin per day, SHARED across that coin's strikes (instead of $30 on each)
  insurance  for every 4 NO contracts, buy 1 YES on a nearer strike (dearest YES ask 12-30c), so a big jump pays us back
  two_times  half the bet 4h before close, half 2h before, if NO still costs 98c or less then
  take_99    sell the NO 2h before close if someone bids 99c or more (give up a cent, dodge late spikes)
  no_fed     no bets on Fed decision days (2pm ET falls inside our 1pm-5pm window)
  calm_only  skip a coin on days when it already moved more than 1.5x its usual daily move in the last 24h
PASS (judged one by one): profit / worst drop at least 1.25x the base, per $ no more than 0.5 points lower,
  both halves profitable, and still at least 50 bets a year kept. Passing is about smoother money, not a new edge,
  and nothing changes in the locked paper test. Six tries on one history: one pass by luck wouldn't be a surprise.
"""
import datetime as dt
import math
import statistics
from collections import defaultdict

from .. import config as C
from . import data as D
from . import engine as E
from . import gaps as G
from .payer_scan import day_t, fee

OUT_MD = C.ROOT / "reports" / "hedge.md"
STAKE = 30.0
FED = {"2025-05-07", "2025-06-18", "2025-07-30", "2025-09-17", "2025-10-29", "2025-12-10", "2026-01-28", "2026-03-18",
       "2026-04-29", "2026-06-17", "2026-07-29", "2026-09-16", "2026-10-28", "2026-12-09"}


def load():
    out = []
    for s, prod in (("KXBTCD", "BTC-USD"), ("KXETHD", "ETH-USD")):
        px = {int(k): v for k, v in D._load(f"coinbase_close_{prod}", {}).items()}
        hrs = sorted(px)
        at = lambda ts: E._price_at(px, hrs, ts)
        data = D._load(f"kalshi_{s}", None)
        ladder = defaultdict(list)
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["strike_type"] != "greater" or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            if dt.datetime.fromtimestamp(close, G.ET).hour != 17:
                continue
            q4, q2 = E.quote(cs, close - 4 * 3600, max_age_h=1), E.quote(cs, close - 2 * 3600, max_age_h=1)
            if q4:
                ladder[close].append({"k": float(m["floor"]), "bid": q4[0], "ask": q4[1], "q2": q2, "yes": m["result"] == "yes"})
        for close, ms in ladder.items():
            daily = [at(close - 4 * 3600 - i * 86400) for i in range(31)]
            rets = [abs(math.log(a / b)) for a, b in zip(daily[1:], daily[2:]) if a and b]
            jump = abs(math.log(daily[0] / daily[1])) / statistics.fmean(rets) if daily[0] and daily[1] and len(rets) > 15 else 0
            near = [m for m in ms if 0.12 <= m["ask"] <= 0.30 and m["ask"] - m["bid"] <= 0.03 + 1e-9]
            hedge = max(near, key=lambda m: m["ask"]) if near else None
            for m in ms:
                if 0.03 <= m["bid"] < 0.12 and m["ask"] - m["bid"] <= 0.03 + 1e-9:
                    out.append({**m, "coin": s, "date": G.iso(close), "jump": jump, "hedge": hedge})
    return out


def buy(price, won, stake):
    n = math.floor(stake / price)
    if n < 1:
        return None
    cost = n * price + fee(n, price)
    return n, cost, (n if won else 0) - cost


def plan(cs, rule):
    out = []
    share = defaultdict(int)
    for c in cs:
        share[(c["coin"], c["date"])] += 1
    for c in cs:
        p, won = 1 - c["bid"], not c["yes"]
        row = lambda cost, pnl: out.append({"date": c["date"], "cost": cost, "pnl": pnl, "won": pnl > 0, "price": p})
        if rule == "no_fed" and c["date"] in FED:
            continue
        if rule == "calm_only" and c["jump"] > 1.5:
            continue
        if rule == "split":
            b = buy(p, won, STAKE / share[(c["coin"], c["date"])])
            row(b[1], b[2])
        elif rule == "insurance":
            n, cost, pnl = buy(p, won, STAKE)
            h = c["hedge"]
            if h and n // 4:
                k = n // 4
                hc = k * h["ask"] + fee(k, h["ask"])
                cost += hc
                pnl += (k if h["yes"] else 0) - hc
            row(cost, pnl)
        elif rule == "two_times":
            a = buy(p, won, STAKE / 2)
            cost, pnl = a[1], a[2]
            if c["q2"] and 0 < 1 - c["q2"][0] <= 0.98:
                b = buy(1 - c["q2"][0], won, STAKE / 2)
                cost, pnl = cost + b[1], pnl + b[2]
            row(cost, pnl)
        elif rule == "take_99":
            n, cost, pnl = buy(p, won, STAKE)
            if c["q2"] and 1 - c["q2"][1] >= 0.99 - 1e-9:
                x = 1 - c["q2"][1]
                pnl = n * x - fee(n, x) - cost
            row(cost, pnl)
        else:
            _, cost, pnl = buy(p, won, STAKE)
            row(cost, pnl)
    return out


NAMES = {"base": "Every bet at $30 (now)", "split": "$30 per coin per day, shared", "insurance": "Buy a little YES as insurance",
         "two_times": "Half at 4h, half at 2h", "take_99": "Cash out at 99c with 2h left", "no_fed": "Skip Fed decision days",
         "calm_only": "Skip a coin after a big day"}


def run():
    cs = load()
    res = {}
    for r in NAMES:
        ts = plan(cs, r)
        s = G.summarize(NAMES[r], "$30 bets", ts)
        day = defaultdict(float)
        for t in ts:
            day[t["date"]] += t["pnl"]
        s.update(worst_day=min(day.values()), ratio=s["pnl"] / s["max_drawdown"], t=day_t(ts))
        res[r] = s
    b = res["base"]
    L = ["# Hedging ideas for Crypto upside NO", "", "Rules and pass bar fixed in `hedge.py` before scoring. $30 taker bets, fees included.", "",
         "| Plan | Bets | Profit | Per $ | Worst drop | Worst day | Profit / worst drop | 1st half | 2nd half | Result |", "|---|---|---|---|---|---|---|---|---|---|"]
    passed = []
    for r, s in res.items():
        ok = r != "base" and s["ratio"] >= 1.25 * b["ratio"] and s["roi"] >= b["roi"] - 0.005 and min(s["first_half"], s["second_half"]) > 0 and s["trades"] >= 85
        passed += [r] if ok else []
        L.append(f"| {s['name']} | {s['trades']} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | {G.money(s['max_drawdown'])} | {G.money(s['worst_day'])} | "
                 f"{s['ratio']:.1f} | {G.money(s['first_half'])} | {G.money(s['second_half'])} | {'now' if r == 'base' else "can't test" if r == 'take_99' else 'PASS' if ok else 'FAIL'} |")
    fed = [c for c in cs if c["date"] in FED]
    L += ["", f"Fed days: {len(fed)} bets, {sum(c['yes'] for c in fed)} losses. "
          f"Big-day skips: {sum(c['jump'] > 1.5 for c in cs)} bets, {sum(c['yes'] for c in cs if c['jump'] > 1.5)} losses."]
    L += ["", "The 99c cash-out never triggered: the price history has no usable quote once YES has no bidders, so it can't be tested here."]
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    for r, s in res.items():
        if r not in passed + ["base"]:
            s["curve"] = []
    order = [res[r] for r in passed] + [b] + [s for r, s in res.items() if r not in passed + ["base"]]
    names = ", ".join(NAMES[r] for r in passed)
    G.write({"hedge": G.book("Hedging ideas for Crypto upside NO", order,
                             f"PASS as smoother money, not a new edge: {names}." if passed else "FAIL: no hedge beat plain bets.", plan(cs, "base"), bool(passed))})


if __name__ == "__main__":
    run()
