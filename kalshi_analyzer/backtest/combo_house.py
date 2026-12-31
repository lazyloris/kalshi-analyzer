"""Paper test: be the house on Kalshi combos (parlays) by answering RFQs (read-only, owner 12-30 "test em all").

Any Kalshi member may answer combo RFQs through the API (Sportico 2025, Kalshi docs). We can't see the
pro firms' quotes, but every real combo trade is public. So: for each sampled combo buy, price it the way
our bot would, from the legs' own last prices before the buy (the combo_odds method), times (1 + markup).
If the buyer actually paid at least our quote, we assume we'd have won that RFQ by quoting lower.
The seller collects our quote and pays $1 if the combo wins.

RULES (fixed 2026-12-30, before this larger sample was fetched):
- Markups tested: 0%, 2%, 5%, 10%. Fees left out (combo maker fee is small; noted in the report).
- Seller return per $ at risk (risk = 1 - quote per contract), and t over trade-days.
- PASS: some markup earns >= +3% per $ at risk with t >= 3 and both halves (by time) positive.
- Sample: combo_odds sampler, 300 random one-minute windows 4-40 days old, 4.5h pricing budget.
"""
import json
import math
import statistics
from collections import defaultdict

from .. import config as C
from . import combo_odds as O

OUT_MD = C.ROOT / "reports" / "combo_house.md"
MARKUPS = (0.0, 0.02, 0.05, 0.10)


def score(good):
    good = sorted(good, key=lambda c: c["ts"])
    lines = ["| Markup | Trades we'd win | Premium | Paid out | Seller per $ at risk | t (by day) | 1st half | 2nd half | Pass? |",
             "|---|---|---|---|---|---|---|---|---|"]
    for m in MARKUPS:
        x = [c for c in good if c["p"] >= c["fair"] * (1 + m) and c["fair"] * (1 + m) < 1]
        if not x:
            continue
        def ret(xs):
            prem = sum(c["fair"] * (1 + m) * c["n"] for c in xs)
            pay = sum(c["n"] for c in xs if c["won"])
            risk = sum((1 - c["fair"] * (1 + m)) * c["n"] for c in xs)
            return prem, pay, (prem - pay) / risk if risk else 0
        prem, pay, r = ret(x)
        day = defaultdict(float)
        for c in x:
            q = c["fair"] * (1 + m)
            day[c["ts"] // 86400] += (q - (1 if c["won"] else 0)) * c["n"] / max((1 - q) * c["n"], 1e-9) / 100
        v = list(day.values())
        t = statistics.fmean(v) / (statistics.stdev(v) / math.sqrt(len(v))) if len(v) > 2 and statistics.stdev(v) else 0
        h = len(x) // 2
        r1, r2 = ret(x[:h])[2], ret(x[h:])[2]
        ok = r >= 0.03 and t >= 3 and r1 > 0 and r2 > 0
        lines.append(f"| {int(m*100)}% | {len(x)} | ${prem:,.0f} | ${pay:,.0f} | {r*100:+.1f}% | {t:.1f} | {r1*100:+.1f}% | {r2*100:+.1f}% | {'PASS' if ok else 'FAIL'} |")
    return lines


def run():
    O.WINDOWS, O.BUDGET_S = 300, int(4.5 * 3600)
    O.OUT_MD = C.ROOT / "reports" / "combo_house_odds.md"
    O.OUT_JSON = C.ROOT / "reports" / "combo_house.json"
    O.run()
    good = json.loads(O.OUT_JSON.read_text())
    L = ["# Be the house on combos (paper)", "", f"{len(good)} combos with every leg priced; {sum(c['won'] for c in good)} won. "
         "Rules and pass bar are in `kalshi_analyzer/backtest/combo_house.py`. Fees left out.", ""]
    for title, g in (("All combos", good), ("Legs in different games", [c for c in good if c["games"] == c["k"]]),
                     ("One game", [c for c in good if c["games"] == 1])):
        L += [f"## {title}", ""] + score(g) + [""]
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    run()
