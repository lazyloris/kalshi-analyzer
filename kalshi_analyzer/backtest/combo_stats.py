"""Which stats in the same game rise and fall together? (owner, 12-21: "how do we meld combos like this")
Descriptive, cache only: python -m kalshi_analyzer.backtest.combo_stats

For every pair of player/team bets in the same NFL or NBA game (YES mid 30-85c, 6h before the event's latest
close), compare how often BOTH hit with what you'd expect if they had nothing to do with each other.
  boost = share where both hit / (hit rate of leg A type x hit rate of leg B type), each leg weighted by its price
Because every leg is measured against its own price, a boost of 1.10 means the pair hits 10% more often than
multiplying the two prices says. Games are resampled for the range. This is NOT a bet by itself: Kalshi's combo price
comes from professionals who already know these links.
"""
import random
import re
import statistics
from collections import defaultdict

from .. import config as C
from .payer_scan import quotes

OUT_MD = C.ROOT / "reports" / "combo_stats.md"
STATS = {"KXNFLPASSYDS": "pass yds", "KXNFLPASSTDS": "pass TDs", "KXNFLRECYDS": "rec yds", "KXNFLREC": "catches", "KXNFLRSHYDS": "rush yds",
         "KXNFLTD": "touchdown", "KXNFLGAME": "team wins", "KXNFLTOTAL": "game over",
         "KXNBAPTS": "points", "KXNBAREB": "rebounds", "KXNBAAST": "assists", "KXNBA3PT": "threes", "KXNBAGAME": "team wins", "KXNBATOTAL": "game over"}


def legs():
    games = defaultdict(list)
    for s, stat in STATS.items():
        lg = "NFL" if "NFL" in s else "NBA"
        best = {}
        for q in quotes(s, 6):
            if not 0.30 <= q["mid"] <= 0.85:
                continue
            game = q["event"].split("-", 1)[1]
            tail = q["ticker"].split("-")[2]
            teams = game[7:]
            if stat == "game over":
                team, who = None, "game"
            else:
                team = next((t for t in (teams[:3], teams[:2], teams[-3:], teams[-2:]) if tail.startswith(t) and (teams.startswith(t) or teams.endswith(t))), None)
                who = tail
                if not team:
                    continue
            leg = {"lg": lg, "stat": stat, "team": team, "who": who, "p": q["mid"], "hit": q["yes"]}
            k = (game, who)  # one strike per player and stat: the one nearest 55c
            if k not in best or abs(leg["p"] - 0.55) < abs(best[k]["p"] - 0.55):
                best[k] = leg
        for (game, _), leg in best.items():
            games[(lg, game)].append(leg)
    return games


def kind(a, b):
    a, b = sorted((a, b), key=lambda x: x["stat"])
    if a["team"] is None or b["team"] is None:
        rel = "game"
    elif a["who"] == b["who"]:
        rel = "same player"
    else:
        rel = "teammates" if a["team"] == b["team"] else "opponents"
    return a["lg"], rel, a["stat"], b["stat"]


def run():
    games = legs()
    rows = defaultdict(lambda: defaultdict(lambda: [0, 0.0, 0]))
    cal = defaultdict(lambda: [0, 0.0])
    for ls in games.values():
        for x in ls:
            cal[(x["lg"], x["stat"])][0] += x["hit"]
            cal[(x["lg"], x["stat"])][1] += x["p"]
    fix = {k: v[0] / v[1] for k, v in cal.items()}
    for g, ls in games.items():
        for i, a in enumerate(ls):
            for b in ls[i + 1:]:
                if a["stat"] == b["stat"] == "team wins" or (a["who"] == b["who"] and a["stat"] == b["stat"]):
                    continue
                c = rows[kind(a, b)][g]
                c[0] += a["hit"] and b["hit"]
                c[1] += a["p"] * fix[(a["lg"], a["stat"])] * b["p"] * fix[(b["lg"], b["stat"])]
                c[2] += 1
    rng = random.Random(7)
    out = []
    for k, gs in rows.items():
        v = list(gs.values())
        n = sum(x[2] for x in v)
        if n < 100 or len(v) < 25:
            continue
        lift = sum(x[0] for x in v) / sum(x[1] for x in v)
        bs = []
        for _ in range(500):
            w = rng.choices(v, k=len(v))
            bs.append(sum(x[0] for x in w) / sum(x[1] for x in w))
        bs.sort()
        out.append((lift, bs[25], bs[474], k, n, len(v)))
    out.sort(key=lambda r: -r[0])
    L = ["# Same-game combos: which stats move together", "",
         "Boost 1.10 = the pair hits 10% more often than multiplying the two prices. Range is 90%, resampling whole games.", "",
         "| League | Link | Stat A | Stat B | Boost | Range | Pairs | Games |", "|---|---|---|---|---|---|---|---|"]
    for lift, lo, hi, (lg, rel, a, b), n, g in out:
        L.append(f"| {lg} | {rel} | {a} | {b} | {lift:.2f} | {lo:.2f}-{hi:.2f} | {n} | {g} |")
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    print({k: round(v, 3) for k, v in fix.items()})


if __name__ == "__main__":
    run()
