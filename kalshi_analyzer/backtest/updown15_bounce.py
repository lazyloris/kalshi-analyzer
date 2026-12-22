"""15-minute up/down, follow-up 2 (owner, 2026-12-19): prices "bounce" a lot inside the window. Buy after a
sharp move and sell early once the contract has gained enough, instead of holding to the end.

PRE-REGISTERED before scoring (cache from updown15.py, Kalshi 1-minute bid/ask snapshots):

  Signal  At each minute m = 2..12 of the window, look at each side's mid-price change over the last 2 minutes.
          DIP:   a side fell by >= D cents  -> buy that side (bet on the bounce back)
          CHASE: a side rose by >= D cents  -> buy that side (bet the move keeps going)
          D in {10, 15, 20}. Entry ask must be 10-60c. One trade per market per rule (first signal).
  Exit    Sell at the bid the first minute the bid reaches T x the entry price (T in {1.5, 2.0}),
          otherwise hold to settlement. Taker fee 0.07 p(1-p) on the buy AND on the sale. $10 a trade.
  Split   First 80% of days = search, last 20% = held-out test.
  Pick    The single rule (signal x D x T) with the highest t (by day) on search days, >= 300 trades.
  Pass    On held-out days: >= 100 trades, >= +2%/$ after fees, t (by day) >= 2.5, both halves positive.

Caveat: 1-minute snapshots miss peaks inside a minute, and real exits may fill worse than the shown bid.
"""
import datetime as dt
import math
from collections import defaultdict

from .. import config as C
from . import data as D
from . import updown15 as U
from . import updown15_late as L

OUT = C.ROOT / "reports" / "updown15_bounce.md"
DS = (0.10, 0.15, 0.20)
TS = (1.5, 2.0)


def fee_c(cost, contracts):
    return math.ceil(U.FEE * contracts * cost * (1 - cost) * 100 - 1e-9) / 100


def run_market(cs, close, up):
    """Yield (rule, pnl, won) for every rule that fires in this market."""
    opn = close - 900
    snap = {}
    for c in cs:
        if c[1] is not None and c[2] is not None and 0 < c[1] <= c[2] < 1:
            snap[(c[0] - opn) // 60] = (c[1], c[2])
    out = []
    for kind in ("dip", "chase"):
        for d in DS:
            entry = None
            for m in range(2, 13):
                now, before = snap.get(m), snap.get(m - 2)
                if not now or not before:
                    continue
                mid_now, mid_before = sum(now) / 2, sum(before) / 2
                for yes in (True, False):
                    chg = (mid_now - mid_before) if yes else (mid_before - mid_now)
                    hit = chg <= -d if kind == "dip" else chg >= d
                    ask = now[1] if yes else 1 - now[0]
                    if hit and 0.10 <= ask <= 0.60:
                        entry = (m, yes, ask)
                        break
                if entry:
                    break
            if not entry:
                continue
            m0, yes, ask = entry
            n = U.STAKE / ask
            buy_fee = fee_c(ask, n)
            for t in TS:
                pnl, won = None, None
                for m in range(m0 + 1, 15):
                    s = snap.get(m)
                    if not s:
                        continue
                    bid = s[0] if yes else 1 - s[1]
                    if bid >= t * ask:
                        pnl = n * bid - U.STAKE - buy_fee - fee_c(bid, n)
                        won = True
                        break
                if pnl is None:
                    won = up == yes
                    pnl = n * (1.0 if won else 0.0) - U.STAKE - buy_fee
                out.append(((kind, d, t), pnl, won))
    return out


def label(r):
    kind, d, t = r
    what = "fell" if kind == "dip" else "rose"
    return f"{kind.upper()}: side {what} {d * 100:.0f}c+ in 2 min, sell at {t}x"


def main():
    rows = []
    for series in U.SERIES:
        kd = D._load(f"ud15_{series}", None)
        if not kd:
            continue
        for t, m in kd["markets"].items():
            cs = kd["candles"].get(t)
            if not cs or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            day = dt.datetime.fromtimestamp(close, dt.timezone.utc).date().isoformat()
            for rule, pnl, won in run_market(cs, close, m["result"] == "yes"):
                rows.append({"rule": rule, "day": day, "pnl": pnl, "won": won, "series": series})
    days = sorted({r["day"] for r in rows})
    if len(days) < 30:
        OUT.write_text("Not enough cached data. Run updown15 first.\n")
        return
    cut = days[int(len(days) * 0.8)]
    search, test = defaultdict(list), defaultdict(list)
    for r in rows:
        (search if r["day"] < cut else test)[r["rule"]].append(r)
    ss = {k: L.stats(v) for k, v in search.items()}
    ok = [k for k, s in ss.items() if s["n"] >= 300] or list(ss)
    best = max(ok, key=lambda k: ss[k]["t"])
    x = L.stats(test.get(best, []))
    passed = x["n"] >= 100 and x["ret"] >= 0.02 and x["t"] >= 2.5 and x["h1"] > 0 and x["h2"] > 0
    out = [f"# 15-minute up/down: buy the bounce, sell early ({dt.date.today()})\n",
           "Rules: top of kalshi_analyzer/backtest/updown15_bounce.py.\n",
           f"Search days {days[0]} .. before {cut}; held-out test {cut} .. {days[-1]}.\n",
           f"## Judged rule\n\nPicked on search days: **{label(best)}** (search: {ss[best]['n']} trades, {U.pct(ss[best]['ret'])}, t {ss[best]['t']:.1f})\n",
           f"- Held-out: {x['n']} trades, win {x['win'] * 100:.1f}%, **{U.pct(x['ret'])}** per $, t {x['t']:.2f}, halves ${x['h1']:+.0f} / ${x['h2']:+.0f}",
           f"- **Verdict: {'PASS' if passed else 'FAIL'}** (bar: 100+ trades, +2%/$, t >= 2.5, both halves up)\n",
           "## All rules (context)\n",
           "| Rule | Search trades | Search ret | Search t | Test trades | Test win | Test ret | Test t |",
           "|---|---|---|---|---|---|---|---|"]
    for k in sorted(set(search) | set(test)):
        s, t = ss.get(k, L.stats([])), L.stats(test.get(k, []))
        out.append(f"| {label(k)} | {s['n']} | {U.pct(s['ret'])} | {s['t']:.1f} | {t['n']} | {t['win'] * 100:.0f}% | {U.pct(t['ret'])} | {t['t']:.1f} |")
    OUT.write_text("\n".join(out) + "\n")
    D.log(f"bounce: best {label(best)} -> {x}")


if __name__ == "__main__":
    main()
