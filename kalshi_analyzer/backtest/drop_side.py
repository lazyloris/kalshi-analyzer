"""The price-drop bet: the mirror of Crypto upside NO (owner, 12-21 night). Cache only.
python -m kalshi_analyzer.backtest.drop_side

People also overpay for cheap "crypto crashes today" tickets. We take the other side: buy YES on "above $X" when it
costs 88-97c (the crash ticket is 3-12c), spread <= 3c, BTC+ETH, 4h before the 5pm ET close. $30 per coin per day,
shared across that coin's strikes; also shown at $30 on every bet.

HONESTY NOTE: this history has been looked at before (11-17 review; payer scan 12-21: +2.3%/$, t 2.7, newer half weak),
so there's no unseen data left and a backtest can't prove it. Bars written down first anyway:
  PAPER TEST if: whole-period t >= 3.3, both halves profitable at 1c worse, and the no-trend version profitable at 1c worse.
  WATCHING book (paper, no promises) if: whole period AND newer half at least break even at normal prices.
  Otherwise: no.
Also asked: does adding it to Crypto upside NO smooth the ride (profit / worst drop higher than upside alone)?
"""
import math
from collections import defaultdict

from .. import config as C
from . import gaps as G
from .payer_scan import crypto_reason, day_t, fee

OUT_MD = C.ROOT / "reports" / "drop_side.md"


def bets(cs, worse=0.0, shared=True):
    k = defaultdict(int)
    for c in cs:
        k[(c["side"], c["coin"], c["date"])] += 1
    out = []
    for c in cs:
        p = min(0.99, c["price"] + worse)
        n = math.floor((30 / k[(c["side"], c["coin"], c["date"])] if shared else 30) / p)
        if n < 1:
            continue
        cost = n * p + fee(n, p)
        out.append({"date": c["date"], "price": p, "won": c["won"], "cost": cost, "pnl": (n if c["won"] else 0) - cost, "fair": n * c["fair"] - cost})
    return out


def line(name, ts, cut):
    s = G.summarize(name, "$30 per coin per day, shared", ts)
    cost = sum(t["cost"] for t in ts)
    day = defaultdict(float)
    for t in ts:
        day[t["date"]] += t["pnl"]
    half = [sum(t["pnl"] for t in ts if (t["date"] < cut) == f) / sum(t["cost"] for t in ts if (t["date"] < cut) == f) for f in (True, False)]
    s.update(t=day_t(ts), h=half, fair=sum(t["fair"] for t in ts) / cost, losses=sum(not t["won"] for t in ts), worst=min(day.values()),
             ratio=s["pnl"] / s["max_drawdown"])
    s["first_half"], s["second_half"] = (round(sum(t["pnl"] for t in ts if (t["date"] < cut) == f), 2) for f in (True, False))
    row = (f"| {name} | {s['trades']} | {s['losses']} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | {s['t']} | {G.pct(s['fair'])} | {G.pct(half[0])} | {G.pct(half[1])} | "
           f"{G.money(s['max_drawdown'])} | {G.money(s['worst'])} | {s['ratio']:.1f} |")
    return s, row


def run():
    cs, _ = crypto_reason()
    up, dn = [c for c in cs if c["side"] == "up"], [c for c in cs if c["side"] == "down"]
    days = sorted({c["date"] for c in cs})
    cut = days[len(days) // 2]
    d, r1 = line("Price-drop bet", bets(dn), cut)
    d1, r2 = line("Price-drop bet, 1c worse", bets(dn, 0.01), cut)
    da, r3 = line("Price-drop bet, $30 on every bet", bets(dn, shared=False), cut)
    u, r4 = line("Crypto upside NO", bets(up), cut)
    b, r5 = line("Both together", bets(cs), cut)
    rec = [line(n, bets([c for c in g if c["date"] >= "2026-09-15"]), "2026-11-01")[1] for n, g in (("Since Sep 15: price-drop", dn), ("Since Sep 15: upside NO", up))]
    paper = d["t"] >= 3.3 and min(d1["h"]) > 0 and d1["fair"] > 0
    watch = d["roi"] >= 0 and d["h"][1] >= 0
    v = "PASS for a paper test" if paper else "FAIL for a full paper test, but it qualifies as a WATCHING book" if watch else "FAIL"
    text = f"{v}: {G.pct(d['roi'])}/$, t {d['t']} (need 3.3), newer half {G.pct(d['h'][1])}, at 1c worse {G.pct(d1['h'][1])}."
    L = ["# The price-drop bet (mirror of Crypto upside NO)", "", f"{days[0]} to {days[-1]}, halves split at {cut}. Bars fixed in `drop_side.py` first; this history had already been seen.", "",
         f"**{text}**", "", "| Plan | Bets | Losses | Profit | Per $ | t | No-trend per $ | Older half | Newer half | Worst drop | Worst day | Profit / worst drop |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|", r1, r2, r3, r4, r5] + rec
    ld = sorted({c["date"] for c in dn if not c["won"]})
    L += ["", f"Loss days ({len(ld)}): " + ", ".join(ld), "", f"Shared loss days with upside NO: {len(set(ld) & {c['date'] for c in up if not c['won']})}."]
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    d1["curve"] = da["curve"] = []
    G.write({"drop_side": G.book("Price-drop bet (mirror of upside NO)", [d, d1, u, b], text, bets(dn), paper)})


if __name__ == "__main__":
    run()
