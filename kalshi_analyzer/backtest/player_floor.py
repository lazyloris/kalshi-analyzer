"""NBA player props (points, rebounds, assists): bet a little under a player's recent low (owner idea, 2027-01-02).

python -m kalshi_analyzer.backtest.player_floor

Owner: "Wemby has 25 points for many games in a row, can we bet 23+? ... see each player's minimum and bet a
little lower or their minimum." Runs in GitHub Actions (the container can't reach ESPN or Kalshi).

PRE-REGISTERED (written 2027-01-02, before any data was downloaded):

  Data   ESPN box scores, 2023-24 season to today (points and minutes for every player, every game).
         Kalshi KXNBAPTS ("<player>: X+ points") settled markets, all of them, with hourly quotes.
  Floor  A player's lowest points in his last 5 or last 10 games played (minutes > 0), games before this one only.
         "Main player" = averaged 18+ points over those same games.

  Part A (no prices, ESPN only). How often does a main player score at least floor, floor-2, floor-4 in the
         next game? Also the Wemby case: after scoring X+ in 5+ straight games, how often X-2+ next time?
         This gives the price we could afford to pay; it proves nothing alone, because books know it too.

  Part B (real Kalshi prices). Each player-game: take the highest Kalshi strike X with X <= floor - k.
         Buy YES at the ask 1h before tip-off (quote at most 3h old, spread <= 4c), $10 a bet, Kalshi fee.
         Rules: window 5 or 10 games x k = 0 or 3  -> 4 rules.
         Kalshi's settlement decides wins (so early exits and sit-outs count as they really settle).
         Baseline: every main-player YES quoted 70-97c, to see whether "likely yes" props are fair at all.
  Split  Older 60% of game days vs newest 40%.
  PASS   100+ bets, +2%/$ overall, still > 0 with every price 1c worse, t >= 2 (day-clustered),
         AND both the older and the newer part profitable. Anything else is a FAIL.
"""
import datetime as dt
import json
import math
import re
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from . import data as D
from . import engine as E

ESPN = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"
K = C.KALSHI_API
OUT_MD = C.ROOT / "reports" / "player_floor.md"
OUT_JSON = C.ROOT / "dashboard" / "data" / "player_floor.json"
START = dt.date(2023, 10, 20)
STAKE = 10.0
# stat -> Kalshi series, "main player" average, rules (window, k), Part A offsets, streak levels, tuple index
STATS = {
    "points": {"series": "KXNBAPTS", "main": 18.0, "rules": [(5, 0), (5, 3), (10, 0), (10, 3)], "ks": (0, 2, 4),
               "streak": (20, 25, 30), "gap": 2, "i": 5, "budget": 120},
    # added 2027-01-02 (owner: "next run do alt stats like rebounds and assists, players leading in those stats"),
    # same rules scaled down; written before any rebounds/assists data was seen
    "rebounds": {"series": "KXNBAREB", "main": 8.0, "rules": [(5, 0), (5, 2), (10, 0), (10, 2)], "ks": (0, 1, 2),
                 "streak": (8, 10, 12), "gap": 1, "i": 6, "budget": 80},
    "assists": {"series": "KXNBAAST", "main": 6.0, "rules": [(5, 0), (5, 2), (10, 0), (10, 2)], "ks": (0, 1, 2),
                "streak": (6, 8, 10), "gap": 1, "i": 7, "budget": 80},
}
RUN_END = time.time() + 290 * 60
DEADLINE = RUN_END


def letters(s):
    return re.sub(r"[^A-Z]", "", (s or "").upper())


def fee(n, p):
    return math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100


# ---------------------------------------------------------------- ESPN

def espn_days():
    cached = D._load("pf_espn_days", {})
    day, today = START, dt.date.today()
    todo, extra = [], []
    while day < today:
        if day.month not in (7, 8, 9) and day.isoformat() not in cached:
            todo.append(day)
        day += dt.timedelta(days=1)

    def job(d):
        try:
            data = get_json(f"{ESPN}/scoreboard", {"dates": d.strftime("%Y%m%d"), "limit": 100}, retries=4)
        except Exception as e:
            D.log(f"  scoreboard {d}: {e}")
            return d, None
        out = []
        for ev in data.get("events") or []:
            comp = (ev.get("competitions") or [{}])[0]
            if not comp.get("status", {}).get("type", {}).get("completed"):
                continue
            if (ev.get("season") or {}).get("type") not in (2, 3, 5):
                continue
            teams = [(c.get("team") or {}).get("abbreviation") or "" for c in comp.get("competitors") or []]
            out.append({"id": ev["id"], "day": d.isoformat(), "tip": ev.get("date"), "teams": teams})
        return d, out

    with ThreadPoolExecutor(8) as ex:
        for d, out in ex.map(job, todo):
            if out is not None and d < today - dt.timedelta(days=1):
                cached[d.isoformat()] = out  # yesterday stays un-cached: late games may not be final yet
            elif out is not None:
                extra.extend(out)
    D._save("pf_espn_days", cached)
    return [g for v in cached.values() for g in v] + extra


def espn_boxes(games):
    cached = D._load("pf_espn_box2", {})
    todo = [g for g in games if g["id"] not in cached]
    D.log(f"ESPN box scores: {len(cached)} cached, {len(todo)} to get")

    def job(g):
        try:
            data = get_json(f"{ESPN}/summary", {"event": g["id"]}, retries=4)
        except Exception as e:
            return g, None, str(e)
        rows = []
        for team in (data.get("boxscore") or {}).get("players") or []:
            ab = (team.get("team") or {}).get("abbreviation") or ""
            for st in team.get("statistics") or []:
                keys = [k.lower() for k in (st.get("keys") or st.get("names") or st.get("labels") or [])]
                im = next((i for i, k in enumerate(keys) if k in ("minutes", "min")), None)
                ip = next((i for i, k in enumerate(keys) if k in ("points", "pts")), None)
                ir = next((i for i, k in enumerate(keys) if k in ("rebounds", "totalrebounds", "reb")), None)
                ia = next((i for i, k in enumerate(keys) if k in ("assists", "ast")), None)
                for a in st.get("athletes") or []:
                    ath = a.get("athlete") or {}
                    s = a.get("stats") or []
                    mins = pts = reb = ast = 0
                    if s and ip is not None and ip < len(s):
                        try:
                            pts = int(float(s[ip]))
                            reb = int(float(s[ir])) if ir is not None and ir < len(s) else 0
                            ast = int(float(s[ia])) if ia is not None and ia < len(s) else 0
                            mins = int(float(str(s[im]).split(":")[0])) if im is not None and im < len(s) else 1
                        except (TypeError, ValueError):
                            mins = pts = reb = ast = 0
                    rows.append([ath.get("id"), ath.get("displayName") or "", ab, mins, pts, reb, ast])
        return g, rows, None

    done = 0
    with ThreadPoolExecutor(8) as ex:
        for g, rows, err in ex.map(job, todo):
            if err:
                D.log(f"  summary {g['id']}: {err}")
                continue
            cached[g["id"]] = rows
            done += 1
            if done % 500 == 0:
                D.log(f"  {done}/{len(todo)} box scores")
                D._save("pf_espn_box2", cached)
    D._save("pf_espn_box2", cached)
    return cached


def player_logs(games, boxes):
    """athlete id -> [(day, tip_ts, game id, team, minutes, points)] sorted, games played only (minutes > 0)."""
    logs, names = defaultdict(list), {}
    for g in games:
        for aid, name, team, mins, pts, reb, ast in boxes.get(g["id"]) or []:
            if aid and mins > 0:
                logs[aid].append((g["day"], D._ts(g["tip"]) if g.get("tip") else 0, g["id"], team, mins, pts, reb, ast))
                names[aid] = name
    for v in logs.values():
        v.sort()
    return logs, names


# ---------------------------------------------------------------- Part A

def part_a(logs, cfg):
    j, MAIN = cfg["i"], cfg["main"]
    rows = defaultdict(lambda: [0, 0])  # (window, k) -> [bets, hits]
    streak = defaultdict(lambda: [0, 0])  # (length bucket) -> [n, hits of X-2]
    for v in logs.values():
        for i in range(10, len(v)):
            for w in (5, 10):
                prev = [x[j] for x in v[i - w:i]]
                if sum(prev) / w < MAIN:
                    continue
                lo = min(prev)
                for k in cfg["ks"]:
                    rows[(w, k)][0] += 1
                    rows[(w, k)][1] += v[i][j] >= lo - k
            # Wemby case: X = round-down-to-5 of the streak's low, streak of X+ games length L >= 5
            pts = [x[j] for x in v[:i]]
            for X in cfg["streak"]:
                L = 0
                while L < len(pts) and pts[-1 - L] >= X:
                    L += 1
                if L >= 5:
                    b = "5-7" if L < 8 else ("8-11" if L < 12 else "12+")
                    streak[(X, b)][0] += 1
                    streak[(X, b)][1] += v[i][j] >= X - cfg["gap"]
    return rows, streak


# ---------------------------------------------------------------- Kalshi

def kalshi_markets(SERIES):
    cached = D._load(f"pf_kalshi_markets_{SERIES}", {})
    for base in (f"{K}/markets", f"{K}/historical/markets"):
        cursor, pages = None, 0
        while time.time() < DEADLINE:
            p = {"limit": 1000, "series_ticker": SERIES}
            if base.endswith("/markets") and "historical" not in base:
                p["status"] = "settled"
            if cursor:
                p["cursor"] = cursor
            try:
                d = get_json(base, p, retries=5, timeout=40)
            except Exception as e:
                D.log(f"  {base}: {e}")
                break
            ms = d.get("markets") or []
            for m in ms:
                if m.get("result") in ("yes", "no"):
                    cached[m["ticker"]] = {k: m.get(k) for k in ("ticker", "event_ticker", "title", "yes_sub_title",
                                                                "subtitle", "floor_strike", "strike_type", "close_time",
                                                                "result", "expiration_value")}
                    cached[m["ticker"]]["source"] = "historical" if "historical" in base else "live"
            pages += 1
            cursor = d.get("cursor")
            if not cursor or not ms:
                break
        D.log(f"  {base}: {pages} pages")
    D._save(f"pf_kalshi_markets_{SERIES}", cached)
    sample = list(cached.values())[:3]
    D.log(f"Kalshi {SERIES}: {len(cached)} settled markets. Sample: {json.dumps(sample)[:900]}")
    return cached


MON = {m: i + 1 for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split())}


def parse(m):
    """-> (day iso, threshold X) or None."""
    mt = re.match(r"^[A-Z0-9]+-(\d\d)([A-Z]{3})(\d\d)", m["event_ticker"])
    if not mt or mt.group(2) not in MON:
        return None
    day = dt.date(2000 + int(mt.group(1)), MON[mt.group(2)], int(mt.group(3))).isoformat()
    fs = m.get("floor_strike")
    if fs is not None:
        x = float(fs)
        X = int(x) if x == int(x) and m.get("strike_type") in ("greater_or_equal",) else int(math.floor(x)) + 1
    else:
        tail = m["ticker"].rsplit("-", 1)[-1]
        if not tail.isdigit():
            return None
        X = int(tail)
    return day, X


def match(markets, games, boxes, logs):
    """Kalshi market -> (athlete id, game id). Uses the name in the title and the ESPN box score of that day."""
    by_day = defaultdict(list)
    for g in games:
        by_day[g["day"]].append(g)
    out, miss = {}, 0
    for t, m in markets.items():
        pr = parse(m)
        if not pr:
            continue
        day, X = pr
        text = letters(" ".join(m.get(k) or "" for k in ("title", "yes_sub_title", "subtitle")))
        best = None
        for g in by_day.get(day, []):
            for aid, name, team, mins, *_ in boxes.get(g["id"]) or []:
                parts = name.split()
                if len(parts) < 2:
                    continue
                last, first = letters(" ".join(parts[1:])), letters(parts[0])
                if last and last in text and (first in text or text.startswith(first[:1])):
                    best = (aid, g["id"], day, X, mins)
                    break
            if best:
                break
        if best:
            out[t] = best
        else:
            miss += 1
    D.log(f"matched {len(out)} Kalshi markets to ESPN players, {miss} not matched")
    return out


def floor_before(log, day, w, j):
    prev = [x for x in log if x[0] < day][-w:]
    if len(prev) < w:
        return None
    p = [x[j] for x in prev]
    return min(p), sum(p) / w


def part_b(markets, matched, logs, games, cfg):
    SERIES, MAIN, RULES, j = cfg["series"], cfg["main"], cfg["rules"], cfg["i"]
    tip = {g["id"]: D._ts(g["tip"]) for g in games if g.get("tip")}
    pg = defaultdict(list)  # (athlete, game) -> [(X, ticker)]
    for t, (aid, gid, day, X, mins) in matched.items():
        pg[(aid, gid, day)].append((X, t))
    picks = {r: [] for r in RULES}
    base = []
    need = set()
    for (aid, gid, day), xs in pg.items():
        log = logs.get(aid) or []
        for w, k in RULES:
            f = floor_before(log, day, w, j)
            if not f or f[1] < MAIN:
                continue
            ok = [x for x in xs if x[0] <= f[0] - k]
            if ok:
                X, t = max(ok)
                picks[(w, k)].append({"ticker": t, "gid": gid, "day": day, "X": X, "floor": f[0], "avg": round(f[1], 1)})
                need.add(t)
        f10 = floor_before(log, day, 10, j)
        if f10 and f10[1] >= MAIN:
            for X, t in xs:
                if X <= f10[1]:
                    base.append({"ticker": t, "gid": gid, "day": day, "X": X})
                    need.add(t)
    # candles: rule picks first, then the baseline
    cached = D._load(f"pf_kalshi_candles_{SERIES}", {})
    order = [p["ticker"] for r in RULES for p in picks[r]] + [b["ticker"] for b in base]
    todo = list(dict.fromkeys(t for t in order if t not in cached))
    D.log(f"candles: {len(cached)} cached, {len(todo)} to get")

    def job(t):
        m = markets[t]
        try:
            return t, D.candles(SERIES, {"ticker": t, "close_time": m["close_time"], "source": m["source"]}, hours_before=72)
        except Exception:
            return t, None

    n = 0
    with ThreadPoolExecutor(4) as ex:
        for i in range(0, len(todo), 200):
            if time.time() > DEADLINE:
                D.log("candles: out of time")
                break
            for t, cs in ex.map(job, todo[i:i + 200]):
                if cs is not None:
                    cached[t] = cs
                    n += 1
            if i % 2000 == 0:
                D.log(f"  candles {i}/{len(todo)}")
                D._save(f"pf_kalshi_candles_{SERIES}", cached)
    D._save(f"pf_kalshi_candles_{SERIES}", cached)

    def priced(rows):
        out = []
        for r in rows:
            cs, ts = cached.get(r["ticker"]), tip.get(r["gid"])
            if not cs or not ts:
                continue
            q = E.quote(cs, ts - 3600, max_age_h=3)
            if not q or q[1] - q[0] > 0.04 + 1e-9:
                continue
            out.append({**r, "ask": q[1], "won": markets[r["ticker"]]["result"] == "yes",
                        "player": markets[r["ticker"]].get("title") or r["ticker"]})
        return out

    return {r: priced(picks[r]) for r in RULES}, priced(base)


def bet(ask, won, worse=0.0):
    p = min(0.99, ask + worse)
    n = max(1, math.floor(STAKE / p))
    cost = n * p + fee(n, p)
    return (n if won else 0) - cost, cost


def stats(rows, worse=0.0):
    if not rows:
        return None
    g = defaultdict(lambda: [0.0, 0.0])
    for r in rows:
        pnl, cost = bet(r["ask"], r["won"], worse)
        g[r["day"]][0] += pnl
        g[r["day"]][1] += cost
    P, Cst = sum(a for a, _ in g.values()), sum(b for _, b in g.values())
    roi = P / Cst
    t = None
    if len(g) > 5:
        c = [a - roi * b for a, b in g.values()]
        se = math.sqrt(sum(x * x for x in c) * len(c) / (len(c) - 1)) / Cst
        t = round(roi / se, 2) if se else None
    return {"n": len(rows), "won": sum(r["won"] for r in rows), "avg_ask": sum(r["ask"] for r in rows) / len(rows),
            "pnl": P, "roi": roi, "t": t}


def verdict(rows):
    if len(rows) < 100:
        return f"NOT ENOUGH DATA ({len(rows)} bets, need 100)"
    days = sorted({r["day"] for r in rows})
    cut = days[int(len(days) * 0.6)]
    s, w = stats(rows), stats(rows, 0.01)
    old, new = stats([r for r in rows if r["day"] < cut]), stats([r for r in rows if r["day"] >= cut])
    ok = s["roi"] >= 0.02 and w["roi"] > 0 and (s["t"] or 0) >= 2 and old and new and old["roi"] > 0 and new["roi"] > 0
    return ("PASS" if ok else "FAIL") + f" (older {old['roi']*100:+.1f}%, newer {new['roi']*100:+.1f}%)" if old and new else "FAIL"


def pct(x):
    return f"{x*100:+.1f}%"


def section(stat, cfg, games, boxes, logs):
    global DEADLINE
    DEADLINE = min(RUN_END, time.time() + cfg["budget"] * 60)
    RULES, unit = cfg["rules"], stat
    A, streak = part_a(logs, cfg)

    def us(p):
        return f"{-round(100*p/(1-p))}" if p >= 0.5 else f"+{round(100*(1-p)/p)}"
    L = ["", f"# {stat.upper()} ({cfg['series']})", "",
         f"## Part A: how often does a main player ({cfg['main']:.0f}+ {unit} a game) clear his recent low? (no prices)", "",
         "| Low over last | Bet line | Games | Hit rate | Fair price | Fair US odds |", "|---|---|---|---|---|---|"]
    for (w, k), (n, h) in sorted(A.items()):
        p = h / n if n else 0
        L.append(f"| {w} games | low{'' if not k else f' - {k}'} | {n} | {p*100:.1f}% | {p*100:.0f}c | {us(p) if 0 < p < 1 else '-'} |")
    L += ["", f"### Streaks: after X+ {unit} in 5+ straight games, how often X-{cfg['gap']} or more next game?", "",
          f"| X | Streak length | Times | Next game X-{cfg['gap']}+ | Fair US odds |", "|---|---|---|---|---|"]
    for (X, b), (n, h) in sorted(streak.items()):
        p = h / n if n else 0
        L.append(f"| {X} | {b} | {n} | {p*100:.1f}% | {us(p) if 0 < p < 1 else '-'} |")
    out = {"part_a": {f"{w}_{k}": v for (w, k), v in A.items()}, "streak": {f"{X}_{b}": v for (X, b), v in streak.items()}}
    try:
        markets = kalshi_markets(cfg["series"])
        matched = match(markets, games, boxes, logs)
        res, base = part_b(markets, matched, logs, games, cfg)
        L += ["", "## Part B: real Kalshi prices (buy YES at the ask 1h before tip, $10, fee included)", "",
              "| Rule | Bets | Won | Avg price | Profit | Per $ | At 1c worse | t | Verdict |", "|---|---|---|---|---|---|---|---|---|"]
        for (w, k) in RULES:
            rows = res[(w, k)]
            s, s1 = stats(rows), stats(rows, 0.01)
            name = f"low of last {w}{'' if not k else f' minus {k}'}"
            if not s:
                L.append(f"| {name} | 0 | | | | | | | no bets |")
                continue
            L.append(f"| {name} | {s['n']} | {s['won']} | {s['avg_ask']*100:.0f}c | ${s['pnl']:.0f} | {pct(s['roi'])} | {pct(s1['roi'])} | {s['t']} | {verdict(rows)} |")
        L += ["", "### Baseline: every main-player YES by price (is 'likely yes' fairly priced?)", "",
              "| Price band | Bets | Win rate | Per $ |", "|---|---|---|---|"]
        for lo, hi in ((0.70, 0.80), (0.80, 0.88), (0.88, 0.93), (0.93, 0.97)):
            rows = [r for r in base if lo <= r["ask"] < hi]
            s = stats(rows)
            if s:
                L.append(f"| {lo*100:.0f}-{hi*100:.0f}c | {s['n']} | {s['won']/s['n']*100:.1f}% | {pct(s['roi'])} |")
        r0 = res[(10, 0)]
        if r0:
            days = sorted({r["day"] for r in r0})
            L += ["", f"Kalshi data covers {days[0]} to {days[-1]}.", "",
                  "### Losses, rule 'low of last 10' (latest 25)", "", "| Day | Market | Price | Low | Avg |", "|---|---|---|---|---|"]
            for r in [r for r in r0 if not r["won"]][-25:]:
                L.append(f"| {r['day']} | {r['player']} | {r['ask']*100:.0f}c | {r['floor']} | {r['avg']} |")
        out["part_b"] = {f"{w}_{k}": stats(res[(w, k)]) for (w, k) in RULES}
    except Exception as e:
        import traceback
        traceback.print_exc()
        L += ["", f"Part B failed: {e}"]
    return L, out


def run():
    games = espn_days()
    D.log(f"ESPN: {len(games)} completed games")
    boxes = espn_boxes(games)
    logs, names = player_logs(games, boxes)
    D.log(f"players with games: {len(logs)}")
    L = ["# NBA player props: bet a little under a player's recent low", "",
         f"Owner idea, 2027-01-02. Rules fixed in `player_floor.py` before any data was downloaded. Run {dt.datetime.utcnow():%Y-%m-%d %H:%M} UTC.",
         f"ESPN box scores {START} to today: {len(games)} games, {len(logs)} players."]
    out = {}
    for stat, cfg in STATS.items():
        sec, o = section(stat, cfg, games, boxes, logs)
        L += sec
        out[stat] = o
        OUT_MD.write_text("\n".join(L) + "\n")
        OUT_JSON.write_text(json.dumps(out, indent=1, default=str))
    print("\n".join(L))


if __name__ == "__main__":
    run()
