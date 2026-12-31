"""Backtest: buy the pre-game favorite after it falls behind early (owner idea 2026-12-31, NHL example). Paper only.
python -m kalshi_analyzer.backtest.fav_dip [fetch|score|all] [--budget MIN]

Owner: "if ny rangers play hockey and should win the game but are down early, we expect the win based on our stats".
Question: when a pre-game favorite's Kalshi price drops early in the game, does it drop too far?

Price-only rule (no score feed needed; an early drop of this size almost always means the favorite went behind):
  Pre-game price = mid 15 min before the estimated start (close time minus a typical game length: NHL 150 min, NBA 140,
    college 125). Favorite = team at >= 60c. Early window = the first 80 min after the estimated start (about two
    periods in hockey, a half in basketball).
  Buy YES on the favorite at the ask the first time it falls at least D below its pre-game price (D = 10/15/20/25c),
    1-minute candles, spread <= 5c, 3-97c. $10, taker fee, held to the end. One bet per game per D.
  JUDGED (pre-registered): NHL, D = 15c. PASS: >= 150 bets, >= +2% per $, > 0 at 1c worse, t (by day) >= 2, both
    halves of the dates positive. NBA and college basketball are shown as context (same rule).
"""
import argparse
import json
import time
from collections import defaultdict

from .. import config as C
from . import data as D
from . import gaps as G
from . import late_underdog as LU

SERIES = {"nhl": ("KXNHLGAME", 150), "nba": ("KXNBAGAME", 140), "college": ("KXNCAAMBGAME", 125)}
DROPS = (0.10, 0.15, 0.20, 0.25)
FAV, EARLY_MIN, PRE_MIN, MAX_SPREAD = 0.60, 80, 15, 0.05
JUDGED = ("nhl", 0.15)
OUT_JSON = C.DASHBOARD_DATA / "fav_dip.json"
OUT_MD = C.ROOT / "reports" / "fav_dip.md"
LU.CAPS.setdefault("KXNHLGAME", 1500)


def quote(cs, t, max_age=300):
    best = None
    for c in cs:
        if c[0] <= t:
            best = c
        else:
            break
    if not best or t - best[0] > max_age or best[1] is None or best[2] is None:
        return None
    return best


def games(lg):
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
        for m in ms:
            cs = sorted(d["candles"].get(m["ticker"]) or [])
            q = quote(cs, start - PRE_MIN * 60, max_age=1800)
            if not q or q[2] - q[1] > MAX_SPREAD:
                continue
            pre = (q[1] + q[2]) / 2
            if pre >= FAV:
                out.append({"ev": ev, "m": m, "cs": cs, "pre": pre, "start": start, "won": m["result"] == "yes"})
    return out


def run(lg):
    rows = {dd: [] for dd in DROPS}
    gs = games(lg)
    for g in gs:
        for dd in DROPS:
            for c in g["cs"]:
                if c[0] < g["start"] or c[0] > g["start"] + EARLY_MIN * 60:
                    continue
                if c[1] is None or c[2] is None or c[2] - c[1] > MAX_SPREAD:
                    continue
                if c[2] <= g["pre"] - dd:
                    b = LU.bet("yes", c[2], g["won"], c[0], g["ev"], 0)
                    if b:
                        rows[dd].append({**b, "pre": g["pre"]})
                    break
    out = []
    for dd, trs in rows.items():
        s = G.summarize(f"{lg} drop {dd * 100:.0f}c", "", trs)
        s1 = sum(t["pnl1"] for t in trs) / sum(t["cost1"] for t in trs) if trs else None
        out.append({"league": lg, "drop": dd, "trades": s["trades"], "win_rate": s["win_rate"], "avg_price": s["avg_price"],
                    "roi": s["roi"], "roi_1c": s1, "pnl": s["pnl"], "t": s["t"], "first_half": s["first_half"],
                    "second_half": s["second_half"], "max_drawdown": s["max_drawdown"], "judged": (lg, dd) == JUDGED,
                    "strong_fav": G.summarize("", "", [t for t in trs if t["pre"] >= 0.70])["roi"],
                    "n_strong": sum(1 for t in trs if t["pre"] >= 0.70)})
    return out, len(gs)


ESPN_NHL = "https://site.api.espn.com/apis/site/v2/sports/hockey/nhl/scoreboard"


def nhl_periods(days=3 * 365):
    """[(home goals by period, away goals by period)] for completed NHL games (cached per day)."""
    import datetime as dt
    from ..http import get_json
    cache = D._load("espn_nhl_periods", {"days": {}})
    day, today = dt.date.today() - dt.timedelta(days=days), dt.date.today()
    while day < today:
        k = day.isoformat()
        if k not in cache["days"] and day.month not in (7, 8, 9):      # off-season
            try:
                data = get_json(ESPN_NHL, {"dates": day.strftime("%Y%m%d"), "limit": 100}, retries=3)
                gs = []
                for ev in data.get("events") or []:
                    comp = (ev.get("competitions") or [{}])[0]
                    if not (comp.get("status") or {}).get("type", {}).get("completed"):
                        continue
                    t = {c.get("homeAway"): [int(float(x.get("value", 0))) for x in c.get("linescores") or []] for c in comp.get("competitors") or []}
                    if len(t.get("home", [])) >= 3 and len(t.get("away", [])) >= 3:
                        gs.append([t["home"], t["away"]])
                cache["days"][k] = gs
            except Exception as e:
                D.log(f"ESPN NHL {k}: {e}")
        day += dt.timedelta(days=1)
    D._save("espn_nhl_periods", cache)
    return [g for v in cache["days"].values() for g in v]


def nhl_team_games(days=3 * 365):
    """[{day, home, away, h: goals by period, a: ..., fav: 'home'/'away'/None}] with team names and ESPN odds (cached)."""
    import datetime as dt
    from ..http import get_json
    cache = D._load("espn_nhl_teams", {"days": {}})
    day, today = dt.date.today() - dt.timedelta(days=days), dt.date.today()
    while day < today:
        k = day.isoformat()
        if k not in cache["days"] and day.month not in (7, 8, 9):
            try:
                data = get_json(ESPN_NHL, {"dates": day.strftime("%Y%m%d"), "limit": 100}, retries=3)
                gs = []
                for ev in data.get("events") or []:
                    comp = (ev.get("competitions") or [{}])[0]
                    if not (comp.get("status") or {}).get("type", {}).get("completed"):
                        continue
                    t = {c.get("homeAway"): ((c.get("team") or {}).get("abbreviation") or "",
                                             [int(float(x.get("value", 0))) for x in c.get("linescores") or []])
                         for c in comp.get("competitors") or []}
                    if "home" not in t or "away" not in t or len(t["home"][1]) < 3:
                        continue
                    fav = None
                    for o in comp.get("odds") or []:
                        hm, am = (o.get("homeTeamOdds") or {}), (o.get("awayTeamOdds") or {})
                        if hm.get("favorite") or am.get("favorite"):
                            fav = "home" if hm.get("favorite") else "away"
                        elif isinstance(hm.get("moneyLine"), (int, float)) and isinstance(am.get("moneyLine"), (int, float)):
                            fav = "home" if hm["moneyLine"] < am["moneyLine"] else "away"
                        if fav:
                            break
                    gs.append({"home": t["home"][0], "away": t["away"][0], "h": t["home"][1], "a": t["away"][1], "fav": fav})
                cache["days"][k] = gs
            except Exception as e:
                D.log(f"ESPN NHL teams {k}: {e}")
        day += dt.timedelta(days=1)
    D._save("espn_nhl_teams", cache)
    return [{**g, "day": d} for d, v in cache["days"].items() for g in v]


def season(day):
    y, m = int(day[:4]), int(day[5:7])
    return f"{y}-{(y + 1) % 100:02d}" if m >= 9 else f"{y - 1}-{y % 100:02d}"


def team_comebacks(gs):
    """Per team and season: games behind after the 1st period (all, and as the pre-game favorite) and how many it won.
    Then: do the best comeback teams of one season stay above average the next?"""
    import statistics
    rec = defaultdict(lambda: [0, 0, 0, 0])          # (team, season) -> [behind, won, behind as fav, won as fav]
    for g in gs:
        h1, a1 = g["h"][0], g["a"][0]
        if h1 == a1:
            continue
        side = "home" if h1 < a1 else "away"
        team = g[side]
        won = (sum(g["h"]) > sum(g["a"])) == (side == "home")
        r = rec[(team, season(g["day"]))]
        r[0] += 1
        r[1] += won
        if g["fav"] == side:
            r[2] += 1
            r[3] += won
    seasons = sorted({s for _, s in rec})
    pairs, out = [], {"seasons": seasons, "fav_known": sum(1 for g in gs if g["fav"]) / len(gs) if gs else 0}
    for i in range(len(seasons) - 1):
        for (t, s), r in rec.items():
            nxt = rec.get((t, seasons[i + 1]))
            if s == seasons[i] and nxt and r[0] >= 10 and nxt[0] >= 10:
                pairs.append((r[1] / r[0], nxt[1] / nxt[0], t, s))
    if len(pairs) > 5:
        out["corr"] = round(statistics.correlation([p[0] for p in pairs], [p[1] for p in pairs]), 2)
        pairs.sort()
        k = len(pairs) // 4
        out["top_quarter_before"] = statistics.mean(p[0] for p in pairs[-k:])
        out["top_quarter_after"] = statistics.mean(p[1] for p in pairs[-k:])
        out["bottom_quarter_after"] = statistics.mean(p[1] for p in pairs[:k])
        out["pairs"] = len(pairs)
    cur = seasons[-1] if seasons else None
    out["table"] = sorted([{"team": t, "season": s, "behind": r[0], "won": r[1], "behind_fav": r[2], "won_fav": r[3]}
                           for (t, s), r in rec.items()], key=lambda x: (x["season"], -(x["won"] / x["behind"] if x["behind"] else 0)))
    out["nyr"] = [x for x in out["table"] if x["team"] == "NYR"]
    tot = [sum(r[i] for r in rec.values()) for i in range(4)]
    out["league"] = {"behind": tot[0], "won": tot[1], "behind_fav": tot[2], "won_fav": tot[3]}
    return out


def comebacks(gs):
    """Share of games where the team behind by N after period P still won (OT/shootout count as wins)."""
    out = []
    for per in (1, 2):
        for down in (1, 2, 3):
            n = w = 0
            for h, a in gs:
                hs, as_ = sum(h[:per]), sum(a[:per])
                if abs(hs - as_) != down:
                    continue
                n += 1
                trail_home = hs < as_
                home_won = sum(h) > sum(a)
                w += trail_home == home_won
            out.append({"after_period": per, "down": down, "games": n, "came_back": w / n if n else None})
    return out


LATE_BANDS = {"90-97c": (0.90, 0.97), "93-97c": (0.93, 0.97)}


def late_sure(lg):
    series, _ = SERIES[lg]
    d = D._load(f"late_{series}", None) or {"markets": {}, "candles": {}}
    by_ev = defaultdict(list)
    for m in d["markets"].values():
        by_ev[m["event_ticker"]].append(m)
    out = []
    for name, (lo, hi) in LATE_BANDS.items():
        trs = []
        for ev, ms in by_ev.items():
            if len(ms) != 2:
                continue
            close = max(D._ts(m["close_time"]) for m in ms)
            hits = []
            for m in ms:
                for c in sorted(d["candles"].get(m["ticker"]) or []):
                    if close - 1800 <= c[0] < close - 60 and c[1] is not None and c[2] is not None and c[2] - c[1] <= MAX_SPREAD and lo <= c[2] <= hi:
                        hits.append((c[0], c[2], m["result"] == "yes"))
                        break
            if hits:
                t, p, won = min(hits)
                b = LU.bet("yes", p, won, t, ev, 0)
                if b:
                    trs.append(b)
        s = G.summarize(name, "", trs)
        s1 = sum(t["pnl1"] for t in trs) / sum(t["cost1"] for t in trs) if trs else None
        out.append({"league": lg, "band": name, "trades": s["trades"], "win_rate": s["win_rate"], "avg_price": s["avg_price"],
                    "roi": s["roi"], "roi_1c": s1, "t": s["t"], "first_half": s["first_half"], "second_half": s["second_half"]})
    return out


def pct(x):
    return "–" if x is None else f"{x * 100:+.1f}%"


def score():
    rows, favs = [], {}
    for lg in SERIES:
        r, n = run(lg)
        rows += r
        favs[lg] = n
    j = next(r for r in rows if r["judged"])
    ok = (j["trades"] >= 150 and (j["roi"] or -1) >= 0.02 and (j["roi_1c"] or -1) > 0 and (j["t"] or 0) >= 2
          and j["first_half"] > 0 and j["second_half"] > 0)
    verdict = ("NOT ENOUGH DATA" if j["trades"] < 150 else "PASS" if ok else "FAIL") + \
        f": NHL, drop 15c: {j['trades']} bets, won {(j['win_rate'] or 0):.0%} at {(j['avg_price'] or 0) * 100:.0f}c, " \
        f"{pct(j['roi'])} per $ ({pct(j['roi_1c'])} at 1c worse), t {j['t']}."
    late = [r for lg in SERIES for r in late_sure(lg)]
    gs = nhl_periods()
    cb = comebacks(gs)
    tc = team_comebacks(nhl_team_games())
    o = {"verdict": verdict, "pass": ok, "favorites": favs, "rows": rows, "nhl_games": len(gs), "comebacks": cb, "late_sure": late, "team_comebacks": {k: v for k, v in tc.items() if k != "table"}}
    OUT_JSON.write_text(json.dumps(o, indent=1))
    md = ["# Favorite falls behind early (buy the dip)", "", f"**{verdict}**", "",
          f"Pre-game favorites (>= 60c) per league: {favs}.", "",
          "| League | Drop | Bets | Won | Avg price | Per $ | 1c worse | t | 1st half $ | 2nd half $ | Per $ if fav >= 70c (n) |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        md.append(f"| {r['league']}{' ★' if r['judged'] else ''} | {r['drop'] * 100:.0f}c | {r['trades']} | "
                  f"{'–' if r['win_rate'] is None else f'{r[chr(119)+chr(105)+chr(110)+chr(95)+chr(114)+chr(97)+chr(116)+chr(101)]:.0%}'} | "
                  f"{'–' if r['avg_price'] is None else f'{r[chr(97)+chr(118)+chr(103)+chr(95)+chr(112)+chr(114)+chr(105)+chr(99)+chr(101)] * 100:.0f}c'} | "
                  f"{pct(r['roi'])} | {pct(r['roi_1c'])} | {r['t']} | {r['first_half']:+.0f} | {r['second_half']:+.0f} | "
                  f"{pct(r['strong_fav'])} ({r['n_strong']}) |")
    md += ["", "## Small sure wins: first 90-97c price in the last 30 min (context)", "",
           "| League | Band | Bets | Won | Avg price | Per $ | 1c worse | t |", "|---|---|---|---|---|---|---|---|"]
    md += [f"| {r['league']} | {r['band']} | {r['trades']} | {'–' if r['win_rate'] is None else round(r['win_rate'] * 100, 1)}% | "
           f"{'–' if r['avg_price'] is None else round(r['avg_price'] * 100)}c | {pct(r['roi'])} | {pct(r['roi_1c'])} | {r['t']} |" for r in late]
    md += ["", f"## NHL comebacks, real games ({len(gs)} ESPN games, last 3 seasons)", "",
           "| Behind after | By | Games | Still won |", "|---|---|---|---|"]
    md += [f"| period {c['after_period']} | {c['down']} | {c['games']} | {pct(c['came_back'])[1:] if c['came_back'] is not None else '–'} |" for c in cb]
    lg_ = tc.get("league", {})
    md += ["", "## Team by team: behind after the 1st period (owner 12-31, Rangers example)", "",
           f"All teams: behind after the 1st in {lg_.get('behind')} games, won {lg_.get('won')}; "
           f"as the pre-game favorite (ESPN odds, known for {tc.get('fav_known', 0):.0%} of games): behind {lg_.get('behind_fav')}, won {lg_.get('won_fav')}.", "",
           f"Does it carry over? Team comeback rate one season vs the next: correlation {tc.get('corr')} over {tc.get('pairs')} team-seasons. "
           f"Top quarter of comeback teams: {pct(tc.get('top_quarter_before'))[1:] if tc.get('top_quarter_before') else '–'} that season, "
           f"{pct(tc.get('top_quarter_after'))[1:] if tc.get('top_quarter_after') else '–'} the next (bottom quarter next season: "
           f"{pct(tc.get('bottom_quarter_after'))[1:] if tc.get('bottom_quarter_after') else '–'}).", "",
           "Rangers (NYR) by season: " + "; ".join(f"{x['season']}: behind {x['behind']}, won {x['won']} (as favorite {x['won_fav']} of {x['behind_fav']})" for x in tc.get("nyr", []))]
    OUT_MD.write_text("\n".join(md) + "\n")
    D.log(verdict)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="all")
    ap.add_argument("--budget", type=float, default=60)
    a = ap.parse_args()
    if a.cmd in ("fetch", "all"):
        deadline = time.time() + a.budget * 60
        for lg in SERIES:
            LU.fetch_series(SERIES[lg][0], deadline)
        nhl_periods()
        nhl_team_games()
    if a.cmd in ("score", "all"):
        score()


if __name__ == "__main__":
    main()
