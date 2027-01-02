"""Quick sports idea batch (owner 2026-12-31: "I need various ideas and trends"). Paper research only.
python -m kalshi_analyzer.backtest.ideas

Uses the Kalshi winner prices already saved for fav_dip / late_underdog (NHL, NBA, college basketball). One bet per team
per game at the pre-game ask (15 min before the estimated start), $10, taker fee, held to the end.
  drift: price moved >= 4c in the hour before the game (as far back as the saved prices go); buy the team it moved toward
    ("follow") or away from ("fade").
  streak: team on a 3+ game win streak (buy it) or 3+ game losing streak (buy it).
  home dog: home team priced 35-48c.
  back-to-back: team that also played the day before (buy the rested opponent, and the tired team, separately).
A result "works" only with >= 100 bets, >= +2% per $, > 0 at 1c worse, both halves of the dates positive.
"""
import json
from collections import defaultdict

from .. import config as C
from . import data as D
from . import gaps as G
from . import late_underdog as LU
from .fav_dip import SERIES, PRE_MIN, MAX_SPREAD, quote

OUT_JSON = C.DASHBOARD_DATA / "sports_ideas.json"
OUT_MD = C.ROOT / "reports" / "sports_ideas.md"


def load_games(lg):
    series, game_min = SERIES[lg]
    d = D._load(f"late_{series}", None) or {"markets": {}, "candles": {}}
    by_ev = defaultdict(list)
    for m in d["markets"].values():
        by_ev[m["event_ticker"]].append(m)
    out = []
    for ev, ms in by_ev.items():
        if len(ms) != 2:
            continue
        close = max(D._ts(m["close_time"]) for m in ms)
        start = close - game_min * 60
        suffix = ev.split("-")[-1]
        teams = {}
        for m in ms:
            code = m["ticker"].rsplit("-", 1)[-1]
            cs = sorted(d["candles"].get(m["ticker"]) or [])
            q = quote(cs, start - PRE_MIN * 60, max_age=1800)
            if not q or q[2] - q[1] > MAX_SPREAD:
                break
            early = cs[0] if cs and cs[0][0] < start - 45 * 60 and cs[0][1] is not None and cs[0][2] is not None else None
            teams[code] = {"ask": q[2], "mid": (q[1] + q[2]) / 2, "early_mid": (early[1] + early[2]) / 2 if early else None,
                           "won": m["result"] == "yes", "home": suffix.endswith(code) and not suffix.startswith(code)}
        if len(teams) == 2:
            out.append({"ev": ev, "t": start, "day": G.iso(start), "teams": teams})
    return sorted(out, key=lambda g: g["t"])


def bet(g, code, tag):
    tm = g["teams"][code]
    b = LU.bet("yes", tm["ask"], tm["won"], g["t"], g["ev"], 0)
    return {**b, "tag": tag} if b else None


def run(lg):
    gs = load_games(lg)
    ideas = defaultdict(list)
    streak, last_day = defaultdict(int), {}
    for g in gs:
        codes = list(g["teams"])
        for code in codes:
            tm, other = g["teams"][code], g["teams"][[c for c in codes if c != code][0]]
            # drift
            if tm["early_mid"] is not None:
                mv = tm["mid"] - tm["early_mid"]
                if mv >= 0.04:
                    ideas["drift: follow (price rose 4c+)"].append(bet(g, code, ""))
                elif mv <= -0.04:
                    ideas["drift: fade (price fell 4c+, buy it back)"].append(bet(g, code, ""))
            # streaks (before this game)
            if streak[code] >= 3:
                ideas["streak: team on 3+ wins"].append(bet(g, code, ""))
            if streak[code] <= -3:
                ideas["streak: team on 3+ losses"].append(bet(g, code, ""))
            # home underdog
            if tm["home"] and 0.35 <= tm["ask"] <= 0.48:
                ideas["home underdog 35-48c"].append(bet(g, code, ""))
        # back-to-back
        day = g["day"]
        tired = {c for c in codes if last_day.get(c) and (D._ts(day + "T12:00:00Z") - D._ts(last_day[c] + "T12:00:00Z")) <= 86400 + 1}
        if len(tired) == 1:
            t_ = next(iter(tired))
            r_ = [c for c in codes if c != t_][0]
            ideas["back-to-back: buy the rested team"].append(bet(g, r_, ""))
            ideas["back-to-back: buy the tired team"].append(bet(g, t_, ""))
        for c in codes:
            w = g["teams"][c]["won"]
            streak[c] = (max(streak[c], 0) + 1) if w else (min(streak[c], 0) - 1)
            last_day[c] = day
    rows = []
    for name, trs in ideas.items():
        trs = [t for t in trs if t]
        s = G.summarize(name, "", trs)
        s1 = sum(t["pnl1"] for t in trs) / sum(t["cost1"] for t in trs) if trs else None
        ok = s["trades"] >= 100 and (s["roi"] or -1) >= 0.02 and (s1 or -1) > 0 and s["first_half"] > 0 and s["second_half"] > 0
        rows.append({"league": lg, "idea": name, "trades": s["trades"], "win_rate": s["win_rate"], "avg_price": s["avg_price"],
                     "roi": s["roi"], "roi_1c": s1, "t": s["t"], "first_half": s["first_half"], "second_half": s["second_half"], "works": ok})
    return rows, len(gs)


def pct(x):
    return "–" if x is None else f"{x * 100:+.1f}%"


def main():
    rows, n = [], {}
    for lg in SERIES:
        r, k = run(lg)
        rows += r
        n[lg] = k
    OUT_JSON.write_text(json.dumps({"games": n, "rows": rows}, indent=1))
    md = ["# Sports idea batch (pre-game)", "", f"Games: {n}", "", "| League | Idea | Bets | Won | Avg price | Per $ | 1c worse | t | Halves $ | Works? |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (r["league"], r["idea"])):
        md.append(f"| {r['league']} | {r['idea']} | {r['trades']} | {(r['win_rate'] or 0):.0%} | {(r['avg_price'] or 0) * 100:.0f}c | "
                  f"{pct(r['roi'])} | {pct(r['roi_1c'])} | {r['t']} | {r['first_half']:+.0f} / {r['second_half']:+.0f} | {'YES' if r['works'] else 'no'} |")
    OUT_MD.write_text("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
