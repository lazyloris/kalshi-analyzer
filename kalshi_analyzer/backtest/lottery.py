"""Weekly round, 12-30: do fans overpay for "pick the exact thing" sports markets? Cache only.

python -m kalshi_analyzer.backtest.lottery

PRE-REGISTERED (written before any result was looked at; only the number of quotes was counted).
  Who overpays: fans who like a small ticket with a big payout. First touchdown scorer, exact score, winning margin.
  Why: it's fun, and sportsbooks have taught them to accept a 20-40% cut on these, so a bad price doesn't look bad.
  Why it isn't fixed: a game splits into 10-30 small markets, each with little money in it, and selling them means
  tying up 80-97c to win a few cents.
  Bet: buy NO at the taker price (1 - YES bid) on every outcome with a YES bid of 3-20c and a gap of 4c or less, 6 hours
  before the event's latest close (before nearly every start). $30 each, fee rounded up to the cent. At most one
  outcome per game can win, so the bets in a game partly protect each other.
  One judged idea: all three groups pooled. Groups are shown for information and can't pass alone.
  Scoring is payer_scan.judge: same-day bets are one result; the newest 30% of days open only if the older 70% makes money
  with t >= 2 and still does at 1c worse; PASS also needs the newest 30% profitable at 1c worse and t >= 3.3 overall.
"""
from .. import config as C
from . import gaps as G
from .payer_scan import bet, judge, quotes, score

OUT_MD = C.ROOT / "reports" / "lottery.md"
GROUPS = {
    "First scorer": ("KXNFLFIRSTTD", "KXNFLTEAMFIRSTTD", "KXNHLFIRSTGOAL"),
    "Exact score": ("KXEPLSCORE", "KXLALIGASCORE", "KXLIGAMXSCORE", "KXUCLSCORE", "KXUECLSCORE", "KXUELSCORE", "KXUEFANLSCORE", "KXAFCONSCORE", "KXATPEXACTMATCH"),
    "Margin or method": ("KXNFLWINMARGIN", "KXNBAWINMARGIN", "KXUFCMOV"),
}


def run():
    by = {g: [q for s in ss for q in quotes(s, 6) if 0.03 <= q["bid"] <= 0.20 + 1e-9] for g, ss in GROUPS.items()}
    every = [q for qs in by.values() for q in qs]
    r = judge(every)
    L = ['# "Pick the exact thing" sports markets: buy NO', "", "Rules fixed in `lottery.py` before scoring. $30 taker bets, fee included, same-day bets count as one result.", "",
         r["verdict"], "", "| Older 70% of days | Bets | Days | YES hit | Priced to hit | Per $ | t | 1c worse |", "|---|---|---|---|---|---|---|---|"]
    for name, qs in [("All (judged)", every), *by.items()]:
        qs = [q for q in qs if q["date"] < r["cut"]] if r.get("cut") else qs
        a, w = score(qs), score(qs, 0.01)
        L.append(f"| {name} | {a['n']} | {a['days']} | {(a['n'] - a['won']) / a['n'] * 100:.1f}% | {sum(q['bid'] for q in qs) / a['n'] * 100:.1f}% | "
                 f"{G.pct(a['roi'])} | {a['t']} | {G.pct(w['roi'])} |")
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    shown = every if "full" in r else [q for q in every if q["date"] < r["cut"]]
    ts = [{**bet(1 - q["bid"], not q["yes"]), "date": q["date"]} for q in shown]
    label = "Exact score, first scorer, margin: buy NO"
    G.write({"lottery": G.book(label, [G.summarize(label, "$30 bets" + ("" if "full" in r else ", older 70% of days only"), ts)], r["verdict"], ts, r["ok"])})


if __name__ == "__main__":
    run()
