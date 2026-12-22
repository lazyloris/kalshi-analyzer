"""Crypto upside NO with fewer bets per day (asked 12-22 after two Bitcoin losses on the same day).
Runs from the backtest cache only. python -m kalshi_analyzer.backtest.one_per_coin

PRE-REGISTERED (written before scoring, 2026-12-22). Same entry rule as the paper test (BTC+ETH
above-strikes, YES bid 3-12c, spread <= 3c, 4h before the 5pm ET close, buy NO at the taker price,
flat $10). Plans compared over the same days:
  current       - every strike that qualifies
  one_far       - PRIMARY: at most one per coin per day, keep the HIGHEST strike (cheapest YES, safest)
  one_near      - at most one per coin per day, keep the LOWEST strike (dearest YES, most premium)
  max3_near     - live bot's cap: at most 3 a day, nearest strikes first (as the live bot picks)
PASS for one_far vs current: profit / worst drop is higher, the worst single day is smaller, and
profit per $ is no more than 0.5 points lower.
"""
import json
import math
from collections import defaultdict

from .. import config as C
from ..model import taker_fee
from . import data as D
from . import gaps as G
from . import round5 as R5

OUT_MD = C.ROOT / "reports" / "one_per_coin.md"
STAKE = 10.0


def trades():
    strikes = {}
    for s in ("KXBTCD", "KXETHD"):
        for t, m in D._load(f"kalshi_{s}", {"markets": {}})["markets"].items():
            strikes[t] = float(m.get("floor") or 0)
    out = []
    for c in R5.upside_candidates():
        price = 1 - c["bid"]
        n = max(1, math.floor(STAKE / price))
        cost = n * price + taker_fee(n, price, C.FEE_RATE)
        won = not c["won_yes"]
        out.append({"date": c["day"], "coin": c["series"], "strike": strikes.get(c["ticker"], 0.0), "price": price,
                    "cost": round(cost, 4), "pnl": round((n if won else 0) - cost, 4), "won": won})
    return out


def plan(ts, rule):
    by = defaultdict(list)
    for t in ts:
        by[t["date"]].append(t)
    out = []
    for d, xs in sorted(by.items()):
        if rule == "current":
            out += xs
        elif rule in ("one_far", "one_near"):
            for coin in ("KXBTCD", "KXETHD"):
                c = [t for t in xs if t["coin"] == coin]
                if c:
                    out.append(max(c, key=lambda t: t["strike"]) if rule == "one_far" else min(c, key=lambda t: t["strike"]))
        elif rule == "max3_near":
            out += sorted(xs, key=lambda t: -(1 - t["price"]))[:3]  # nearest = highest YES bid
    return out


def stats(ts):
    s = G.summarize("", "", ts)
    day = defaultdict(float)
    for t in ts:
        day[t["date"]] += t["pnl"]
    s["worst_day"] = round(min(day.values()), 2)
    s["losses"] = sum(not t["won"] for t in ts)
    s["loss_days_multi"] = sum(1 for d in day if sum(1 for t in ts if t["date"] == d and not t["won"]) > 1)
    s["ratio"] = round(s["pnl"] / s["max_drawdown"], 2) if s["max_drawdown"] else None
    return s


NAMES = {"current": "Every qualifying strike (paper test)", "one_far": "One per coin per day, highest strike",
         "one_near": "One per coin per day, lowest strike", "max3_near": "Max 3 a day, nearest first (live cap)"}


def run():
    ts = trades()
    res = {r: stats(plan(ts, r)) for r in NAMES}
    for r, s in res.items():
        s["name"] = NAMES[r]
    a, b = res["one_far"], res["current"]
    checks = {"profit / worst drop higher": (a["ratio"] or 0) > (b["ratio"] or 0),
              "worst single day smaller": a["worst_day"] > b["worst_day"],
              "profit per $ within 0.5 points": a["roi"] >= b["roi"] - 0.005}
    verdict = "PASS" if all(checks.values()) else "FAIL"
    L = ["# Crypto upside NO: one bet per coin per day", "",
         f"{b['curve'][0][0]} to {b['curve'][-1][0]}, $10 taker bets. Rules fixed in `one_per_coin.py` before scoring.", "",
         f"**Verdict (one per coin, highest strike vs every strike): {verdict}**", ""]
    L += [f"- {k}: {'yes' if v else 'no'}" for k, v in checks.items()]
    L += ["", "| Plan | Trades | Losses | Days with 2+ losses | Profit | Per $ | Worst drop | Worst day | Profit / worst drop | 1st half | 2nd half |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for s in res.values():
        L.append(f"| {s['name']} | {s['trades']} | {s['losses']} | {s['loss_days_multi']} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | "
                 f"{G.money(s['max_drawdown'])} | {G.money(s['worst_day'])} | {s['ratio']} | {G.money(s['first_half'])} | {G.money(s['second_half'])} |")
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    strategies = [res["one_far"], res["current"], res["one_near"], res["max3_near"]]
    for s in strategies[2:]:
        s["curve"] = []
    text = (f"{verdict}: one per coin {G.pct(a['roi'])}/$ vs {G.pct(b['roi'])}, worst drop {G.money(a['max_drawdown'])} vs "
            f"{G.money(b['max_drawdown'])}, worst day {G.money(a['worst_day'])} vs {G.money(b['worst_day'])}.")
    G.write({"one_per_coin": G.book("Crypto upside NO, one bet per coin per day", strategies, text,
                                    plan(ts, "one_far"), verdict == "PASS")})
    return res


if __name__ == "__main__":
    run()
