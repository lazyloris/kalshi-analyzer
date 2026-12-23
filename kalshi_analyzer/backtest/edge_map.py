"""In-game edge map from REAL score timelines (2026-12-23). Owner: "as complete of an edge analysis as possible ...
capitalize on team losing if trailing by x points at x time, or no 2 goals after x time ... get creative."
python -m kalshi_analyzer.backtest.edge_map [fetch|score|all] [--budget MIN]

Kept SEPARATE from the crypto books. Read-only paper research; nothing here trades.

Idea: replay every game minute by minute with the real score, and for every (time left, score state, bet type, side)
cell compare what Kalshi charged with how often it actually won. Cells that make money in the FIRST 60% of game dates
(discovery) are then checked on the LAST 40% (holdout), which the selection never saw.

PRE-REGISTERED before any of this data was looked at. Don't tune the cells or bars after.
  Soccer (ESPN goal minutes, the clock from sports_scores.py). Our clock runs a few minutes early (12-18 check: the
    price jump after a goal lands 4-10 min after our estimate), so each sample at minute M is BOUGHT 10 min after our
    estimate of M, using only goals before M (never knows a goal the price doesn't). No goal in the 12 min before M.
    Samples at minutes 50-89. Cells: minute bucket x goal lead (0/1/2/3+) x bet:
      winner markets (leader / trailer / draw when someone leads; favorite / underdog / draw when level, by the pre-game
      price), YES and NO each; totals markets ("over L goals"): goals needed = L - goals so far (0.5 = one more goal,
      1.5 = two more...), YES and NO each.
  Basketball (NBA + men's college; ESPN play-by-play with real wall-clock times): samples every 60 s from the start of
    the 2nd half; score from plays at least 30 s old, no score change in the 45 s before. Cells: time left bucket x
    margin bucket x bet: winner (leader YES/NO), spread markets ("X wins by over N"): points X still needs = N - X's
    margin now, bucketed, split by X leading/trailing, YES and NO.
  Quotes: Kalshi 1-minute candles, <= 2 min old (soccer 5), spread <= 6c, price 3-97c. Taker fee, $10 a bet, held to the
    end. One bet per game per cell (the first sample in it).
  REVISED 12-23 after the first run, BEFORE any cell was picked to trade (two timing biases found, cells/bars unchanged):
    soccer goals are now timed from the Kalshi price jump (soccer_clock.py; the minute-based clock dropped samples with
    a goal in the gap and faked "no more goals" wins: 49% won vs a 32% real base rate); samples at the estimate + 4 min,
    no goal in the 12 min before. Basketball: a 1-min candle shows a basket only 60 s later (measured: +0.0c at the
    play, +3.4c one candle later), so now no score change in the last 180 s and quotes <= 60 s old.
  Selection (discovery): >= 60 bets and >= +3% per $. CONFIRMED if the holdout also has >= 40 bets, >= +2% per $ and
    stays > 0 at 1c worse. Many cells are tried, so a confirmed cell is a lead for a paper book, not proof.
"""
import argparse
import datetime as dt
import json
import re
import time
from collections import defaultdict

from .. import config as C
from ..http import get_json
from . import data as D
from . import gaps as G
from . import late_underdog as LU
from . import sports as S
from . import sports_odds as O
from . import sports_scores as SC
from . import soccer_clock as SCK

ESPN_BB = {"nba": "https://site.api.espn.com/apis/site/v2/sports/basketball/nba",
           "college": "https://site.api.espn.com/apis/site/v2/sports/basketball/mens-college-basketball"}
OUT_JSON = C.DASHBOARD_DATA / "edge_map.json"
OUT_MD = C.ROOT / "reports" / "edge_map.md"
SPLIT = 0.6
DISC_N, DISC_ROI, HOLD_N, HOLD_ROI = 60, 0.03, 40, 0.02
PMIN, PMAX, MAX_SPREAD = 0.03, 0.97, 0.06
SHIFT = 240          # soccer: sample 4 min after the minute-based estimate (the clock runs early)
CLOCK_NOTE = {}


# ---------------------------------------------------------------- fetch

def fetch_soccer_totals(deadline):
    for sr in S.discover():
        if time.time() > deadline:
            return
        if sr["sport"] == "soccer" and sr["kind"] in ("winner", "totals") and not S.EXCLUDE_RE.search(sr["ticker"]):
            S.fetch_one(sr, deadline)


def _secs(clock):
    m = re.match(r"(\d+):(\d+(?:\.\d+)?)", clock or "")
    if m:
        return int(m.group(1)) * 60 + float(m.group(2))
    try:
        return float(clock)
    except (TypeError, ValueError):
        return None


def espn_bb_games(lg, days):
    """Completed games from the ESPN scoreboard: id, date, team names (cached per day)."""
    name = f"espn_bb_{lg}"
    cached = D._load(name, {"days": {}})
    day = dt.date.today() - dt.timedelta(days=days)
    while day < dt.date.today():
        k = day.isoformat()
        if k not in cached["days"]:
            params = {"dates": day.strftime("%Y%m%d"), "limit": 500}
            if lg == "college":
                params["groups"] = 50
            try:
                data = get_json(f"{ESPN_BB[lg]}/scoreboard", params, retries=3)
                out = []
                for ev in data.get("events") or []:
                    comp = (ev.get("competitions") or [{}])[0]
                    if not comp.get("status", {}).get("type", {}).get("completed"):
                        continue
                    teams = {}
                    for c in comp.get("competitors") or []:
                        t = c.get("team") or {}
                        teams[c.get("homeAway")] = [t.get("abbreviation") or "", t.get("displayName") or "",
                                                    t.get("shortDisplayName") or "", t.get("location") or ""]
                    if "home" in teams and "away" in teams:
                        out.append({"id": ev["id"], "day": k, "home": teams["home"], "away": teams["away"]})
                cached["days"][k] = out
            except Exception as e:
                D.log(f"  ESPN {lg} {k}: {e}")
        day += dt.timedelta(days=1)
    D._save(name, cached)
    return [g for v in cached["days"].values() for g in v]


def espn_bb_plays(lg, ids, deadline):
    """Score timeline per game: [[wallclock ts, period, clock secs, home, away], ...] (cached)."""
    name = f"espn_bbplays_{lg}"
    cached = D._load(name, {})
    todo = [i for i in ids if i not in cached]
    D.log(f"ESPN {lg} play-by-play: {len(cached)} cached, {len(todo)} to get")
    for n, gid in enumerate(todo):
        if time.time() > deadline:
            break
        try:
            data = get_json(f"{ESPN_BB[lg]}/summary", {"event": gid}, retries=3)
        except Exception as e:
            D.log(f"  summary {gid}: {e}")
            cached[gid] = []
            continue
        tl = []
        for p in data.get("plays") or []:
            w = p.get("wallclock")
            per = (p.get("period") or {}).get("number")
            sec = _secs((p.get("clock") or {}).get("displayValue"))
            if not w or per is None or sec is None or p.get("homeScore") is None:
                continue
            tl.append([D._ts(w), per, sec, int(p["homeScore"]), int(p["awayScore"])])
        cached[gid] = sorted(tl)
        if n % 100 == 99:
            D._save(name, cached)
    D._save(name, cached)
    return cached


def fetch(deadline):
    for lg in ("nba", "college"):
        games = espn_bb_games(lg, LU.DAYS + 5)
        keys = kalshi_bb_games(lg)
        matched = match_bb(lg, keys, games)
        espn_bb_plays(lg, sorted({m["espn"]["id"] for m in matched.values()}), deadline)
    fetch_soccer_totals(deadline)


# ---------------------------------------------------------------- matching

def kalshi_bb_games(lg):
    """game key -> {team code: winner market} from the late_underdog downloads."""
    gd = D._load(f"late_{LU.LEAGUES[lg][0]}", None) or {"markets": {}}
    out = defaultdict(dict)
    for m in gd["markets"].values():
        out[m["event_ticker"].split("-", 1)[1]][LU.team_of(m["ticker"])] = m
    return out


def _kdate(key):
    m = re.match(r"(\d\d)([A-Z]{3})(\d\d)", key)
    if not m:
        return None
    mon = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"].index(m.group(2)) + 1
    return dt.date(2000 + int(m.group(1)), mon, int(m.group(3)))


def _team_score(code, sub, names):
    if code and code == names[0]:
        return 1.0
    return max(O.sim(sub, n) for n in names[1:] if n) if sub else 0.0


def match_bb(lg, keys, games):
    """game key -> {"espn": game, "side": {code: "home"/"away"}}."""
    titles = O.kalshi_titles(LU.LEAGUES[lg][0])
    by_day = defaultdict(list)
    for g in games:
        by_day[g["day"]].append(g)
    out = {}
    for key, teams in keys.items():
        d = _kdate(key)
        if not d or len(teams) != 2:
            continue
        codes = list(teams)
        subs = [(titles.get(teams[c]["ticker"]) or ["", ""])[1] for c in codes]
        best, bs = None, 0.0
        for dd in (d, d - dt.timedelta(days=1), d + dt.timedelta(days=1)):
            for g in by_day.get(dd.isoformat(), []):
                s1 = (_team_score(codes[0], subs[0], g["home"]) + _team_score(codes[1], subs[1], g["away"])) / 2
                s2 = (_team_score(codes[0], subs[0], g["away"]) + _team_score(codes[1], subs[1], g["home"])) / 2
                s, side = (s1, {codes[0]: "home", codes[1]: "away"}) if s1 >= s2 else (s2, {codes[0]: "away", codes[1]: "home"})
                if s > bs:
                    best, bs = {"espn": g, "side": side}, s
        if best and bs >= 0.75:
            out[key] = best
    D.log(f"{lg}: {len(out)}/{len(keys)} Kalshi games matched to ESPN")
    return out


# ---------------------------------------------------------------- cells

def bucket(x, edges, labels):
    for e, l in zip(edges, labels):
        if x < e:
            return l
    return labels[-1]


TL_EDGES = [60, 120, 240, 360, 540, 720, 1080, 1500]
TL_LAB = ["0-1m", "1-2m", "2-4m", "4-6m", "6-9m", "9-12m", "12-18m", "18-25m"]
MG_EDGES = [3, 5, 7, 10, 15, 20, 99]
MG_LAB = ["1-2", "3-4", "5-6", "7-9", "10-14", "15-19", "20+"]
ND_EDGES = [-10, -5, -2, 0, 2, 5, 10, 15, 99]
ND_LAB = ["<-10", "-10..-5", "-5..-2", "-2..0", "0..2", "2..5", "5..10", "10..15", "15+"]
MIN_EDGES = [60, 70, 75, 80, 85, 99]
MIN_LAB = ["50-59", "60-69", "70-74", "75-79", "80-84", "85-89"]


def side_quote(c, side):
    if not c or c[1] is None or c[2] is None or c[2] - c[1] > MAX_SPREAD or c[1] <= 0 or c[2] >= 1:
        return None
    p = c[2] if side == "yes" else round(1 - c[1], 4)
    return p if PMIN <= p <= PMAX else None


def add(cells, seen, cell, game, ts, price, won, extra):
    if (cell, game) in seen:
        return
    seen.add((cell, game))
    tr = LU.bet("yes", price, won, ts, game, 0)    # bet() only needs the price and the outcome
    if tr:
        cells[cell].append({**tr, **extra})


def basketball(lg, cells, seen):
    keys = kalshi_bb_games(lg)
    matched = match_bb(lg, keys, espn_bb_games(lg, LU.DAYS + 5))
    plays = D._load(f"espn_bbplays_{lg}", {})
    gd = D._load(f"late_{LU.LEAGUES[lg][0]}", None) or {"candles": {}}
    sd = D._load(f"late_{LU.LEAGUES[lg][1]}", None) or {"markets": {}, "candles": {}}
    spreads = defaultdict(lambda: defaultdict(list))
    for m in sd["markets"].values():
        tm = re.match(r"([A-Z]+)\d+$", LU.team_of(m["ticker"]))
        if tm and m.get("floor") is not None:
            spreads[m["event_ticker"].split("-", 1)[1]][tm.group(1)].append(m)
    per_len, half = (720, 4) if lg == "nba" else (1200, 2)
    used = 0
    for key, mt in matched.items():
        tl = plays.get(mt["espn"]["id"]) or []
        if len(tl) < 50:
            continue
        used += 1
        teams = keys[key]
        side = mt["side"]
        start = next((p[0] for p in tl if p[1] > half // 2), None)
        if start is None:
            continue
        last_change, prev = None, None
        idx = 0
        for t in range(start, tl[-1][0], 60):
            while idx + 1 < len(tl) and tl[idx + 1][0] <= t:
                idx += 1
                if (tl[idx][3], tl[idx][4]) != prev:
                    last_change, prev = tl[idx][0], (tl[idx][3], tl[idx][4])
            p = tl[idx]
            # 12-23 lag check: a 1-min candle shows a basket only once its time is >= 60 s after the play. So: no score
            # change in the last 180 s and quotes <= 60 s old -> the price has seen everything we know, and vice versa.
            if p[1] > half or (last_change and t - last_change < 180):
                continue
            left = (half - p[1]) * per_len + p[2]
            if left >= TL_EDGES[-1] or left <= 0:
                continue
            tlb = bucket(left, TL_EDGES, TL_LAB)
            margin = {"home": p[3] - p[4], "away": p[4] - p[3]}
            for code, wm in teams.items():
                mx = margin[side[code]]
                # winner: from the leader's market only (the trailer's market mirrors it)
                if mx > 0:
                    c = S._quote_at(gd["candles"].get(wm["ticker"]), t, max_age=60)
                    for sd_ in ("yes", "no"):
                        pr = side_quote(c, sd_)
                        if pr is not None:
                            add(cells, seen, (lg, "winner", f"leader {sd_.upper()}", tlb, bucket(mx, MG_EDGES, MG_LAB)), key, t, pr,
                                wm["result"] == sd_, {"lg": lg})
                for sm in spreads[key].get(code, []):
                    need = float(sm["floor"]) - mx
                    c = S._quote_at(sd["candles"].get(sm["ticker"]), t, max_age=60)
                    for sd_ in ("yes", "no"):
                        pr = side_quote(c, sd_)
                        if pr is not None:
                            role = "leading" if mx > 0 else "trailing" if mx < 0 else "tied"
                            add(cells, seen, (lg, "spread", f"{role} team covers {sd_.upper()}", tlb, bucket(need, ND_EDGES, ND_LAB)),
                                key, t, pr, sm["result"] == sd_, {"lg": lg})
    D.log(f"{lg}: {used} games with play-by-play used")
    return used


def soccer(cells, seen):
    games = SC.espn_games()
    by_day = defaultdict(list)
    for g in games:
        by_day[g["day"]].append(g)
    series = [s for s in (D._load("sports_series", None) or {}).get("series") or []
              if s["sport"] == "soccer" and s["kind"] in ("winner", "totals") and not S.EXCLUDE_RE.search(s["ticker"])]
    used = 0
    winner_ev, totals_ev, series_of = {}, defaultdict(list), {}     # (game day, home, away) -> markets
    for s in series:
        data = D._load(f"sports_{s['ticker']}", None)
        if not data or not data["markets"]:
            continue
        titles = O.kalshi_titles(s["ticker"])
        by_ev = defaultdict(list)
        for m in data["markets"].values():
            if m.get("close_time") and m.get("result") in ("yes", "no"):
                by_ev[m["event_ticker"]].append(m)
        for ev, ms in by_ev.items():
            title = next((titles[m["ticker"]][0] for m in ms if m["ticker"] in titles), "")
            home, away = O.split_title(title)
            if not home:
                continue
            end = max(D._ts(m["close_time"]) for m in ms)
            hit = O.match(by_day, G.iso(end - 2 * 3600), home, away)
            if not hit:
                continue
            g, flip = hit
            gk = (g["day"], g["home"], g["away"])
            if s["kind"] == "winner":
                mk = {}
                for m in ms:
                    sub = (titles.get(m["ticker"]) or ["", ""])[1]
                    if re.search(r"tie|draw", sub, re.I):
                        mk["draw"] = m
                    else:
                        kal_home = SCK.is_home(sub, home, away)
                        side = "home" if kal_home != flip else "away"
                        if side in mk:
                            mk["clash"] = True      # both teams matched the same side (look-alike names): skip the game
                        mk[side] = m
                if len(mk) == 3 and "clash" not in mk:
                    winner_ev[gk] = (g, mk, data["candles"])
                    series_of[gk] = s["ticker"]
            else:
                for m in ms:
                    if S._line(m) is not None:
                        totals_ev[gk].append((m, data["candles"]))
    offs, n_goals, n_aligned = [], 0, 0
    for gk in winner_ev:
        g, mk, cand = winner_ev[gk]
        used += 1
        lg = g["lg"]
        aligned = SCK.align_goals(g, mk, cand, totals_ev.get(gk, []))
        afrac = sum(1 for a in aligned if a[1] is not None) / len(aligned) if aligned else 1.0
        n_goals += len(aligned)
        n_aligned += sum(1 for a in aligned if a[1] is not None)
        offs += SCK.offsets(aligned, g)
        pre = {}
        for r in ("home", "away"):
            q = S._quote_at(cand.get(mk[r]["ticker"]), g["kickoff"] - 600, max_age=1800)
            pre[r] = (q[1] + q[2]) / 2 if q else None
        fav = None
        if pre.get("home") is not None and pre.get("away") is not None:
            fav = "home" if pre["home"] >= pre["away"] else "away"
        for minute in range(50, 90):
            ts = SC.clock_ts(g["kickoff"], minute) + SHIFT
            st = SCK.state_at(aligned, ts, quiet_s=12 * 60)
            if st is None:
                continue
            sc, _ = st
            mb = bucket(minute, MIN_EDGES, MIN_LAB)
            diff = sc["home"] - sc["away"]
            lead = min(abs(diff), 3)
            leadl = f"lead {lead}{'+' if lead == 3 else ''}" if lead else "level"
            total = sc["home"] + sc["away"]
            extra = {"lg": lg, "tier": "top" if lg in LU.TOP else "other", "afrac": afrac, "series": series_of.get(gk, ""),
                     "fav_leads": None if fav is None or not diff else (fav == ("home" if diff > 0 else "away"))}
            if diff:
                roles = {"leader": "home" if diff > 0 else "away", "trailer": "away" if diff > 0 else "home", "draw": "draw"}
            elif fav:
                roles = {"favorite": fav, "underdog": "away" if fav == "home" else "home", "draw": "draw"}
            else:
                roles = {}
            for role, r in roles.items():
                m = mk[r]
                if D._ts(m["close_time"]) < ts:
                    continue
                c = S._quote_at(cand.get(m["ticker"]), ts, max_age=180)
                for sd_ in ("yes", "no"):
                    pr = side_quote(c, sd_)
                    if pr is not None:
                        add(cells, seen, ("soccer", "winner", f"{role} {sd_.upper()}", mb, leadl), gk, ts, pr, m["result"] == sd_, extra)
            for m, tcand in totals_ev.get(gk, []):
                need = S._line(m) - total
                if need <= 0 or D._ts(m["close_time"]) < ts:
                    continue
                nl = f"{need:g} more" if need < 3 else "3+ more"
                c = S._quote_at(tcand.get(m["ticker"]), ts, max_age=180)
                for sd_ in ("yes", "no"):
                    pr = side_quote(c, sd_)
                    if pr is not None:
                        add(cells, seen, ("soccer", "totals", f"goals {nl} {sd_.upper()}", mb, "level" if not diff else "lead 1" if lead == 1 else "lead 2+"),
                            gk, ts, pr, m["result"] == sd_, extra)
    offs.sort()
    CLOCK_NOTE["soccer"] = (f"{n_aligned}/{n_goals} goals timed from the price jump; median {offs[len(offs) // 2] / 60:+.1f} min vs the "
                            f"minute-based estimate (middle half {offs[len(offs) // 4] / 60:+.1f} to {offs[3 * len(offs) // 4] / 60:+.1f})") if offs else "no goals aligned"
    D.log(f"soccer: {used} games used")
    return used


# ---------------------------------------------------------------- score

ORDER = {l: i for labs in (TL_LAB[::-1], MIN_LAB, MG_LAB, ND_LAB, ["level", "lead 1", "lead 2", "lead 2+", "lead 3+"]) for i, l in enumerate(labs)}


def stats(trs):
    if not trs:
        return {"n": 0, "roi": None, "roi1": None, "win": None, "price": None}
    cost = sum(t["cost"] for t in trs)
    c1 = sum(t["cost1"] for t in trs)
    return {"n": len(trs), "roi": round(sum(t["pnl"] for t in trs) / cost, 4), "roi1": round(sum(t["pnl1"] for t in trs) / c1, 4),
            "win": round(sum(t["won"] for t in trs) / len(trs), 3), "price": round(sum(t["price"] for t in trs) / len(trs), 3),
            "pnl": round(sum(t["pnl"] for t in trs), 2)}


def split_by(trs, key):
    g = defaultdict(list)
    for t in trs:
        g[str(t.get(key))].append(t)
    return {k: stats(v) for k, v in sorted(g.items(), key=lambda kv: -len(kv[1]))}


def score():
    cells, seen = defaultdict(list), set()
    used = {"soccer": soccer(cells, seen), "nba": basketball("nba", cells, seen), "college": basketball("college", cells, seen)}
    dates = sorted(t["date"] for v in cells.values() for t in v)
    cut = {}
    for sport in ("soccer", "nba", "college"):
        ds = sorted(t["date"] for k, v in cells.items() if k[0] == sport for t in v)
        cut[sport] = ds[int(len(ds) * SPLIT)] if ds else "9999"
    rows = []
    for cell, trs in cells.items():
        disc = [t for t in trs if t["date"] < cut[cell[0]]]
        hold = [t for t in trs if t["date"] >= cut[cell[0]]]
        a, b, al = stats(disc), stats(hold), stats(trs)
        sel = a["n"] >= DISC_N and (a["roi"] or -1) >= DISC_ROI
        conf = sel and b["n"] >= HOLD_N and (b["roi"] or -1) >= HOLD_ROI and (b["roi1"] or -1) > 0
        row = {"sport": cell[0], "market": cell[1], "bet": cell[2], "time": cell[3], "state": cell[4],
               "all": al, "disc": a, "hold": b, "selected": sel, "confirmed": conf}
        if sel:
            row["by_league"] = split_by(trs, "lg") if cell[0] == "soccer" else None
            row["by_tier"] = split_by(trs, "tier") if cell[0] == "soccer" else None
            row["by_fav_leads"] = split_by(trs, "fav_leads") if cell[0] == "soccer" else None
        rows.append(row)
    # calibration: how far Kalshi's price is from the real win rate, per market type and price band
    calib = defaultdict(lambda: [0, 0.0, 0])
    for cell, trs in cells.items():
        for t in trs:
            k = (cell[0], cell[1], min(9, int(t["price"] * 10)))
            calib[k][0] += 1
            calib[k][1] += t["price"]
            calib[k][2] += t["won"]
    cal = [{"sport": k[0], "market": k[1], "band": f"{k[2] * 10}-{k[2] * 10 + 10}c", "n": v[0],
            "price": round(v[1] / v[0], 3), "won": round(v[2] / v[0], 3)} for k, v in sorted(calib.items())]
    # families: one idea over ALL time buckets (first chance per game), the cleanest answer to "is there an edge"
    fam = defaultdict(dict)
    for cell, trs in cells.items():
        fk = (cell[0], cell[1], cell[2], cell[4])
        for t in trs:
            if t["event"] not in fam[fk] or t["ts"] < fam[fk][t["event"]]["ts"]:
                fam[fk][t["event"]] = t
    families = []
    for fk, by_game in fam.items():
        trs = list(by_game.values())
        if len(trs) < 80:
            continue
        a = stats([t for t in trs if t["date"] < cut[fk[0]]])
        b = stats([t for t in trs if t["date"] >= cut[fk[0]]])
        families.append({"sport": fk[0], "market": fk[1], "bet": fk[2], "state": fk[3], "all": stats(trs), "disc": a, "hold": b,
                         "by_tier": split_by(trs, "tier") if fk[0] == "soccer" else None,
                         "by_league": split_by(trs, "lg") if fk[0] == "soccer" else None})
    families.sort(key=lambda f: -(f["all"]["roi"] or -9))
    sel = sorted([r for r in rows if r["selected"]], key=lambda r: -(r["hold"]["roi"] or -9))
    conf = [r for r in sel if r["confirmed"]]
    out = {"generated_at": dt.datetime.utcnow().strftime("%Y-%m-%d %H:%M"), "games_used": used, "cells": len(rows),
           "bets": len(dates), "split_dates": cut, "clock": CLOCK_NOTE, "selected": sel, "confirmed": conf, "calibration": cal, "families": families,
           "verdict": (f"{len(conf)} of {len(sel)} discovery winners held up on unseen games" if sel else "No cell made +3% in discovery")}
    OUT_JSON.write_text(json.dumps(out, indent=1))
    write_md(out, rows)
    D.log(out["verdict"])


def pct(x):
    return "–" if x is None else f"{x * 100:+.1f}%"


def write_md(o, rows):
    L = ["# In-game edge map (real scores)", "", f"**{o['verdict']}.**", "",
         f"Clock checks: {o.get('clock')}.", "",
         f"Games used: {o['games_used']}. {o['cells']} cells, {o['bets']} bets. Holdout starts: {o['split_dates']}.", "",
         "## Discovery winners, checked on the holdout (★ = confirmed)", "",
         "| Sport | Market | Bet | Time | State | Disc bets | Disc per $ | Hold bets | Hold won | Hold avg price | Hold per $ | Hold 1c worse |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in o["selected"]:
        a, b = r["disc"], r["hold"]
        L.append(f"| {r['sport']} | {r['market']} | {r['bet']}{' ★' if r['confirmed'] else ''} | {r['time']} | {r['state']} | {a['n']} | "
                 f"{pct(a['roi'])} | {b['n']} | {b['win'] if b['win'] is not None else '–'} | {b['price'] if b['price'] is not None else '–'} | "
                 f"{pct(b['roi'])} | {pct(b['roi1'])} |")
    for r in o["confirmed"]:
        if r.get("by_league"):
            L += ["", f"### {r['sport']} {r['bet']} {r['time']} {r['state']}: by league / tier / favorite leading", "",
                  "| Group | Bets | Won | Per $ |", "|---|---|---|---|"]
            for name in ("by_tier", "by_fav_leads", "by_league"):
                for k, v in r[name].items():
                    L.append(f"| {name[3:]}: {LU.LEAGUE_NAMES.get(k, k)} | {v['n']} | {v['win']} | {pct(v['roi'])} |")
    L += ["", "## Whole ideas, all minutes pooled (first chance per game; both halves must agree)", "",
          "| Sport | Market | Bet | State | Bets | Won | Avg price | Per $ | 1c worse | First 60% | Last 40% |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for f in o["families"]:
        a = f["all"]
        L.append(f"| {f['sport']} | {f['market']} | {f['bet']} | {f['state']} | {a['n']} | {a['win']} | {a['price']} | {pct(a['roi'])} | "
                 f"{pct(a['roi1'])} | {pct(f['disc']['roi'])} | {pct(f['hold']['roi'])} |")
    L += ["", "## Owner's ideas, every cell (all games)", ""]
    for title, f in (("Soccer: NO on the trailing team", lambda r: r["sport"] == "soccer" and r["bet"] == "trailer NO"),
                     ("Soccer: no 2 more goals (NO, 1.5 more)", lambda r: r["sport"] == "soccer" and r["bet"] == "goals 1.5 more NO"),
                     ("Soccer: no more goals (NO, 0.5 more)", lambda r: r["sport"] == "soccer" and r["bet"] == "goals 0.5 more NO"),
                     ("NBA: trailing team does NOT cover", lambda r: r["sport"] == "nba" and r["bet"] == "trailing team covers NO"),
                     ("NBA: leader wins (YES)", lambda r: r["sport"] == "nba" and r["bet"] == "leader YES"),
                     ("College: trailing team does NOT cover", lambda r: r["sport"] == "college" and r["bet"] == "trailing team covers NO"),
                     ("College: leader wins (YES)", lambda r: r["sport"] == "college" and r["bet"] == "leader YES")):
        sub = sorted([r for r in rows if f(r) and r["all"]["n"] >= 20], key=lambda r: (ORDER.get(r["time"], 99), ORDER.get(r["state"], 99)))
        L += [f"### {title}", "", "| Time | State | Bets | Won | Avg price | Per $ | 1c worse | Disc / Hold per $ |", "|---|---|---|---|---|---|---|---|"]
        for r in sub:
            a = r["all"]
            L.append(f"| {r['time']} | {r['state']} | {a['n']} | {a['win']} | {a['price']} | {pct(a['roi'])} | {pct(a['roi1'])} | "
                     f"{pct(r['disc']['roi'])} / {pct(r['hold']['roi'])} |")
        L.append("")
    L += ["## Calibration: Kalshi price vs how often it won", "", "| Sport | Market | Price band | Bets | Avg price | Won |", "|---|---|---|---|---|---|"]
    for c in o["calibration"]:
        L.append(f"| {c['sport']} | {c['market']} | {c['band']} | {c['n']} | {c['price']} | {c['won']} |")
    OUT_MD.write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("what", nargs="?", default="all")
    ap.add_argument("--budget", type=float, default=120)
    a = ap.parse_args()
    if a.what in ("fetch", "all"):
        fetch(time.time() + a.budget * 60)
    if a.what in ("score", "all"):
        score()


if __name__ == "__main__":
    main()
