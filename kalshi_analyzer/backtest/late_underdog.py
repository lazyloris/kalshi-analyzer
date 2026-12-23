"""Late-game "the losing team won't come back" test (2026-12-22). Owner's manual rules, kept SEPARATE from crypto.
python -m kalshi_analyzer.backtest.late_underdog [fetch|score|all]

Owner (12-22): "end of game soccer no win for losing team and spreads on basketball for losing team to win by x
points ... It was working till I put it on a game too early." So: buy NO on the trailing team late, and find out
how late is late enough.

PRE-REGISTERED before any of this data was fetched or looked at. Don't tune the rules or bars after.
  Soccer (real scores, same ESPN goal data and clock as sports_scores.py): at minute M, if a team trails, buy NO on
    that team's "wins the game" market at the Kalshi NO ask (= 1 - YES bid). Wins on a draw or a loss.
    Minutes 60/70/75/80/85, down by 1 or 2+, with and without "no goal in the 15 min before" (that filter
    guards against stale prices right after a goal, which faked profits on 12-18).
    JUDGED: down by 1+, minute 80, no goal in the last 15 min.
  REVISED 12-23 (before results were read for picking): goal times now come from the Kalshi price jump
    (soccer_clock.py), sampled 4 min after the minute estimate; the minute-only clock let samples see goals early.
  Basketball (NBA + men's college; Kalshi keeps no scores, so "trailing" = the team's game-winner YES <= 35c at
    entry). Buy NO on that team's spread market ("X wins by over N") at the line whose NO ask is closest to 90c,
    inside 85-95c (owner bets about 90%: "10% wins"). One bet per game per entry time.
    Clock with no look-ahead: entry = Kalshi's expected_expiration_time (set before the game) minus that league's
    median gap between expected and actual end, minus K minutes. K = 45/30/20/10 (later = closer to the end).
    JUDGED: K = 20. Bands 80-90c and 95-99c shown as context.
  Quotes from 1-minute candles, <= 5 min old, spread <= 5c. Taker fee, $10 a bet, held to the end.
  PASS (each judged rule): >= 200 bets, >= +1.5% per $, > 0 at 1c worse, t (by day) >= 2.5, both halves positive.
Read-only paper research; nothing here trades.
"""
import datetime as dt
import json
import os
import re
import statistics
import sys
import time
import urllib.error
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from . import data as D
from . import gaps as G
from . import sports as S
from . import sports_odds as O
from . import sports_scores as SC
from . import soccer_clock as SCK

K = C.KALSHI_API
DAYS = 75
EVENTS_CAP = 300
# Round 2 (12-23, after round 1 had only 96 NBA / 34 college judged bets; rules and bars unchanged): more games.
CAPS = {"KXNBAGAME": 1500, "KXNCAAMBGAME": 1500}
HOURS = 4
OUT_JSON = C.DASHBOARD_DATA / "late_underdog.json"
OUT_MD = C.ROOT / "reports" / "late_underdog.md"
LEAGUES = {"nba": ("KXNBAGAME", "KXNBASPREAD"), "college": ("KXNCAAMBGAME", "KXNCAAMBSPREAD")}
KS = (45, 30, 20, 10)
GAME_MIN = {"nba": 140, "college": 125}   # rough tip-off to final, for the pre-game price only
BANDS = {"80-90c": (0.80, 0.90), "85-95c (owner)": (0.85, 0.95), "95-99c": (0.95, 0.99)}
MINUTES = (60, 70, 75, 80, 85)


# ---------------------------------------------------------------- fetch (basketball)

def list_settled(series):
    out, since = {}, (dt.date.today() - dt.timedelta(days=DAYS)).isoformat()
    for base, source in ((f"{K}/markets", "live"), (f"{K}/historical/markets", "historical")):
        cursor = None
        for _ in range(60):
            params = {"series_ticker": series, "status": "settled", "limit": 1000}
            if source == "historical":
                params.pop("status")
            if cursor:
                params["cursor"] = cursor
            try:
                data = get_json(base, params, retries=5)
            except Exception as e:
                D.log(f"  {series} {source}: {e}")
                break
            for m in data.get("markets") or []:
                if m.get("result") in ("yes", "no") and (m.get("close_time") or "")[:10] >= since and m["ticker"] not in out:
                    out[m["ticker"]] = {"ticker": m["ticker"], "event_ticker": m["event_ticker"], "close_time": m["close_time"],
                                        "expected": m.get("expected_expiration_time"), "floor": m.get("floor_strike"),
                                        "result": m["result"], "source": source}
            cursor = data.get("cursor")
            if not cursor:
                break
    return out


def candles(series, m):
    end = D._ts(m["close_time"])
    params = {"start_ts": end - HOURS * 3600, "end_ts": end, "period_interval": 1}
    urls = [f"{K}/series/{series}/markets/{m['ticker']}/candlesticks", f"{K}/historical/markets/{m['ticker']}/candlesticks"]
    if m["source"] == "historical":
        urls.reverse()
    for u in urls:
        try:
            return D._parse_candles(get_json(u, params, retries=5))
        except urllib.error.HTTPError as e:
            if e.code not in (404, 400):
                raise
        except RuntimeError:
            time.sleep(2)
    return []


def fetch_series(series, deadline, keep_events=None):
    name = f"late_{series}"
    cached = D._load(name, {"markets": {}, "candles": {}})
    cap = CAPS.get(series, EVENTS_CAP)
    if not cached.get("listed") or (keep_events is None and cached.get("cap", EVENTS_CAP) != cap) or \
            (keep_events is not None and cached.get("keep") != len(keep_events)):
        rows = list_settled(series)
        by_ev = defaultdict(list)
        for r in rows.values():
            by_ev[r["event_ticker"]].append(r)
        evs = sorted(by_ev, key=lambda e: by_ev[e][0]["close_time"])
        if keep_events is None and len(evs) > cap:
            step = len(evs) / cap
            evs = [evs[int(k * step)] for k in range(cap)]
        for ev in evs:
            if keep_events is not None and ev.split("-", 1)[1] not in keep_events:
                continue
            for m in by_ev[ev]:
                cached["markets"][m["ticker"]] = m
        cached["listed"] = dt.date.today().isoformat()
        cached["cap"], cached["keep"] = cap, len(keep_events) if keep_events is not None else None
        D._save(name, cached)
    todo = [m for t, m in cached["markets"].items() if t not in cached["candles"]]
    D.log(f"{series}: {len(cached['markets'])} markets, {len(todo)} need candles")

    def job(m):
        try:
            return m["ticker"], candles(series, m)
        except Exception as e:
            D.log(f"  candles {m['ticker']}: {e}")
            return m["ticker"], None
    with ThreadPoolExecutor(6) as ex:
        for i in range(0, len(todo), 300):
            if time.time() > deadline:
                D.log("  time budget used up; the next run continues")
                break
            for t, cs in ex.map(job, todo[i:i + 300]):
                if cs is not None:
                    cached["candles"][t] = cs
            D._save(name, cached)
    return cached


def fetch(deadline):
    for lg, (game, spread) in LEAGUES.items():
        g = fetch_series(game, deadline)
        keep = {e.split("-", 1)[1] for e in {m["event_ticker"] for m in g["markets"].values()}}
        fetch_series(spread, deadline, keep_events=keep)
    # soccer winner markets + candles (same downloader and cache names as sports.py, so sports_scores can reuse them)
    for sr in S.discover():
        if sr["sport"] == "soccer" and sr["kind"] == "winner" and time.time() < deadline:
            S.fetch_one(sr, deadline)


# ---------------------------------------------------------------- score

def bet(side, price, won, ts, ev, mins_left):
    tr, tr1 = S.make_bet(side, price, won), S.make_bet(side, price, won, 0.01)
    if not tr:
        return None
    return {**tr, "ts": ts, "date": G.iso(ts), "group": G.iso(ts), "event": ev, "mins_left": mins_left,
            "pnl1": tr1["pnl"] if tr1 else tr["pnl"], "cost1": tr1["cost"] if tr1 else tr["cost"]}


def soccer():
    games = SC.espn_games()
    by_day = defaultdict(list)
    for g in games:
        by_day[g["day"]].append(g)
    series = [s for s in (D._load("sports_series", None) or {}).get("series") or []
              if s["sport"] == "soccer" and s["kind"] == "winner" and not S.EXCLUDE_RE.search(s["ticker"])]
    trades, matched = defaultdict(list), 0
    detail = []          # every bet with league, team strength and final score (owner 12-22: "where the losses came from")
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
            mk = {}
            for m in ms:
                sub = (titles.get(m["ticker"]) or ["", ""])[1]
                if re.search(r"tie|draw", sub, re.I):
                    continue
                kal_home = SCK.is_home(sub, home, away)
                side = "home" if kal_home != flip else "away"
                if side in mk:
                    mk["clash"] = True      # both teams matched the same side (look-alike names): skip the game
                mk[side] = m
            if len(mk) < 2 or "clash" in mk:
                continue
            matched += 1
            final = {"home": sum(1 for _, t in g["goals"] if t == "home"), "away": sum(1 for _, t in g["goals"] if t == "away")}
            aligned = SCK.align_goals(g, mk, data["candles"])
            for minute in MINUTES:
                ts = SC.clock_ts(g["kickoff"], minute) + 240
                st = SCK.state_at(aligned, ts)
                if st is None:
                    continue
                score, last = st
                diff = score["home"] - score["away"]
                if diff == 0:
                    continue
                quiet = last is None or ts - last >= 15 * 60
                trailer = "away" if diff > 0 else "home"
                m = mk[trailer]
                cs = data["candles"].get(m["ticker"])
                q = S._quote_at(cs, ts, max_age=180)
                if not q or q[2] - q[1] > 0.05 or D._ts(m["close_time"]) < ts:
                    continue
                tr = bet("no", round(1 - q[1], 4), m["result"] == "no", ts, ev, 90 - minute)
                if not tr:
                    continue
                pre = S._quote_at(cs, g["kickoff"] - 600, max_age=1800)
                pre_p = round((pre[1] + pre[2]) / 2, 3) if pre else None
                info = {"league": g["lg"], "tier": "top" if g["lg"] in TOP else "other", "pre": pre_p,
                        "strength": strength(pre_p), "minute": minute, "down": min(abs(diff), 2), "quiet": quiet}
                tr = {**tr, **info}
                for down in ("1+", min(abs(diff), 2)):
                    trades[(minute, down, False)].append(tr)
                    if quiet:
                        trades[(minute, down, True)].append(tr)
                if quiet:
                    detail.append({**info, "date": G.iso(ts), "game": f"{g['home']} vs {g['away']}", "trailing": g[trailer],
                                   "score_then": f"{score['home']}-{score['away']}", "final": f"{final['home']}-{final['away']}",
                                   "paid": tr["price"], "won": tr["won"], "pnl": round(tr["pnl"], 2)})
    rows = []
    for minute in MINUTES:
        for down in ("1+", 1, 2):
            for quiet in (True, False):
                judged = minute == 80 and down == "1+" and quiet
                label = f"Down by {down if down != 2 else '2+'} at minute {minute}" + (", no goal in last 15 min" if quiet else "")
                sm = S.summary(label + (" (JUDGED)" if judged else ""), "Buy NO on the trailing team", trades[(minute, down, quiet)])
                sm.pop("curve", None)
                sm.update(rule=f"minute {minute}", band=f"down {down}", judged=judged)
                rows.append(sm)
    breakdowns = []
    for minute in (70, 80, 85):
        base = trades[(minute, "1+", True)]
        for title, key, order in ((f"By league, minute {minute}", "league", None),
                                  (f"Top leagues vs the rest, minute {minute}", "tier", ("top", "other")),
                                  (f"By the losing team's pre-game strength, minute {minute}", "strength", STRENGTHS)):
            groups = defaultdict(list)
            for t in base:
                groups[t[key]].append(t)
            names = order or sorted(groups, key=lambda k: -len(groups[k]))
            out = []
            for k in names:
                sm = S.summary(LEAGUE_NAMES.get(k, k), "", groups.get(k, []))
                sm.pop("curve", None)
                sm["losses"] = sum(1 for t in groups.get(k, []) if not t["won"])
                out.append(sm)
            breakdowns.append({"title": title + " (down 1+, no goal in last 15 min)", "rows": out})
    losses = sorted((d for d in detail if not d["won"] and d["minute"] == 80), key=lambda d: d["date"], reverse=True)
    return {"key": "soccer", "name": "Soccer: NO on the losing team late", "rows": rows, "breakdowns": breakdowns,
            "losses": losses, "detail_count": len(detail),
            "note": f"Real goal times from ESPN; {matched} Kalshi games matched to scores. Strength = the losing team's "
                    f"Kalshi win price 10 min before kick-off. Top leagues = {', '.join(LEAGUE_NAMES[x] for x in sorted(TOP))}."}


def strength(p):
    if p is None:
        return "unknown"
    return "big underdog (<25c)" if p < 0.25 else "underdog (25-45c)" if p < 0.45 else "favorite (45c+)"


STRENGTHS = ("favorite (45c+)", "underdog (25-45c)", "big underdog (<25c)", "unknown")
TOP = {"eng.1", "esp.1", "ita.1", "ger.1", "fra.1", "uefa.champions"}
LEAGUE_NAMES = {"eng.1": "Premier League", "eng.2": "Championship", "eng.3": "League One", "eng.4": "League Two",
                "eng.5": "National League", "esp.1": "La Liga", "esp.2": "La Liga 2", "ita.1": "Serie A", "ita.2": "Serie B",
                "ger.1": "Bundesliga", "ger.2": "2. Bundesliga", "fra.1": "Ligue 1", "fra.2": "Ligue 2", "ned.1": "Eredivisie",
                "por.1": "Primeira Liga", "sco.1": "Scottish Prem", "bel.1": "Belgian Pro League", "tur.1": "Turkish Super Lig",
                "gre.1": "Greek Super League", "usa.1": "MLS", "mex.1": "Liga MX", "bra.1": "Brazil Serie A",
                "arg.1": "Argentina Primera", "swe.1": "Allsvenskan", "nor.1": "Eliteserien", "den.1": "Danish Superliga",
                "sui.1": "Swiss Super League", "aut.1": "Austrian Bundesliga", "pol.1": "Ekstraklasa", "jpn.1": "J1 League",
                "kor.1": "K League 1", "chn.1": "Chinese Super League", "uefa.champions": "Champions League",
                "uefa.europa": "Europa League", "uefa.europa.conf": "Conference League",
                "conmebol.libertadores": "Libertadores", "conmebol.sudamericana": "Sudamericana", "eng.fa": "FA Cup",
                "eng.league_cup": "League Cup", "esp.copa_del_rey": "Copa del Rey"}


def team_of(ticker):
    return ticker.rsplit("-", 1)[1]


def basketball(lg):
    game_s, spread_s = LEAGUES[lg]
    gd, sd = D._load(f"late_{game_s}", None), D._load(f"late_{spread_s}", None)
    if not gd or not sd:
        return {"key": lg, "name": f"Basketball ({lg}): losing team's spread NO", "rows": [], "note": "No data yet."}
    gaps = [D._ts(m["expected"]) - D._ts(m["close_time"]) for m in gd["markets"].values() if m.get("expected")]
    gap = statistics.median(gaps) if gaps else 0
    winners = defaultdict(dict)        # game key -> team -> market
    for m in gd["markets"].values():
        winners[m["event_ticker"].split("-", 1)[1]][team_of(m["ticker"])] = m
    spreads = defaultdict(lambda: defaultdict(list))   # game key -> team -> spread markets
    for m in sd["markets"].values():
        tm = re.match(r"([A-Z]+)\d+$", team_of(m["ticker"]))
        if tm:
            spreads[m["event_ticker"].split("-", 1)[1]][tm.group(1)].append(m)
    trades = defaultdict(list)
    for key, teams in winners.items():
        exp = next((m["expected"] for m in teams.values() if m.get("expected")), None)
        if not exp or key not in spreads:
            continue
        end_est = D._ts(exp) - gap
        for k in KS:
            ts = int(end_est - k * 60)
            for team, wm in teams.items():
                q = S._quote_at(gd["candles"].get(wm["ticker"]), ts, max_age=300)
                if not q or q[2] - q[1] > 0.05 or q[2] > 0.35 or D._ts(wm["close_time"]) < ts:
                    continue
                for band, (lo, hi) in BANDS.items():
                    best = None
                    for sm in spreads[key].get(team, []):
                        sq = S._quote_at(sd["candles"].get(sm["ticker"]), ts, max_age=300)
                        if not sq or sq[2] - sq[1] > 0.05 or D._ts(sm["close_time"]) < ts:
                            continue
                        no = round(1 - sq[1], 4)
                        if lo <= no < hi and (best is None or abs(no - 0.90) < abs(best[0] - 0.90)):
                            best = (no, sm)
                    if best:
                        tr = bet("no", best[0], best[1]["result"] == "no", ts, key, k)
                        if tr:
                            pre = S._quote_at(gd["candles"].get(wm["ticker"]), int(end_est - GAME_MIN[lg] * 60 - 600), max_age=1800)
                            pre_p = round((pre[1] + pre[2]) / 2, 3) if pre else None
                            tr.update(pre=pre_p, strength=strength(pre_p), team=team, line=best[1].get("floor"),
                                      win_then=q[2], game=key)
                            trades[(k, band)].append(tr)
    rows = []
    for k in KS:
        for band in BANDS:
            judged = k == 20 and band.startswith("85")
            sm = S.summary(f"{k} min before the end, NO at {band}" + (" (JUDGED)" if judged else ""),
                           "Buy NO on the trailing team's spread", trades[(k, band)])
            sm.pop("curve", None)
            sm.update(rule=f"{k} min left", band=band, judged=judged)
            rows.append(sm)
    breakdowns = []
    for k in (30, 20, 10):
        groups = defaultdict(list)
        for t in trades[(k, "85-95c (owner)")]:
            groups[t["strength"]].append(t)
        out = []
        for g in STRENGTHS:
            sm = S.summary(g, "", groups.get(g, []))
            sm.pop("curve", None)
            sm["losses"] = sum(1 for t in groups.get(g, []) if not t["won"])
            out.append(sm)
        breakdowns.append({"title": f"By the losing team's pre-game strength, {k} min left (NO at 85-95c)", "rows": out})
    losses = [{"date": t["date"], "league": lg, "game": t["game"], "trailing": t["team"], "pre": t["pre"],
               "score_then": f"win price {t['win_then']:.2f}", "final": f"covered {t['line']}", "paid": t["price"]}
              for t in sorted(trades[(20, "85-95c (owner)")], key=lambda t: t["date"], reverse=True) if not t["won"]]
    name = "NBA" if lg == "nba" else "Men's college basketball"
    return {"key": lg, "name": f"{name}: NO on the losing team covering a spread", "rows": rows,
            "breakdowns": breakdowns, "losses": losses,
            "note": f"{len(winners)} games. Clock: Kalshi's expected end minus a median {gap / 60:.0f} min gap to the real end."}


def verdict(rows):
    main = next((r for r in rows if r.get("judged")), None)
    if not main or main["trades"] < 200:
        return {"pass": False, "text": f"NOT ENOUGH DATA: {main['trades'] if main else 0} bets (need 200)."}
    ok = ((main["roi"] or -1) >= 0.015 and (main["roi_1c"] or -1) > 0 and (main["t"] or 0) >= 2.5
          and main["first_half"] > 0 and main["second_half"] > 0)
    return {"pass": ok, "text": ("PASS" if ok else "FAIL") + f": {main['trades']} bets, won {main['win_rate']:.1%} at an average "
            f"{main['avg_price'] * 100:.0f}c, {S.pct(main['roi'])} per $ ({S.pct(main['roi_1c'])} at 1c worse), t {main['t']}."}


def score():
    secs = [soccer(), basketball("nba"), basketball("college")]
    for s in secs:
        s["verdict"] = verdict(s["rows"])
    OUT_JSON.write_text(json.dumps({"generated_at": dt.datetime.utcnow().strftime("%Y-%m-%d %H:%M"), "sections": secs}, indent=1))
    L = ["# Late game: NO on the losing team", ""]
    for s in secs:
        L += [f"## {s['name']}", "", f"**{s['verdict']['text']}**", "", s["note"], "",
              "| Rule | Bets | Won | Avg price | Per $ | Per $ at 1c worse | t | Halves | Max drop |", "|---|---|---|---|---|---|---|---|---|"]
        for r in s["rows"]:
            if not r["trades"]:
                continue
            L.append(f"| {r['name']} | {r['trades']} | {r['win_rate']:.1%} | {r['avg_price']:.3f} | {S.pct(r['roi'])} | "
                     f"{S.pct(r['roi_1c'])} | {r['t']} | {r['first_half']:+.0f}/{r['second_half']:+.0f} | ${r['max_drawdown']:.0f} |")
        L.append("")
        for b in s.get("breakdowns", []):
            L += [f"### {b['title']}", "", "| Group | Bets | Losses | Won | Avg price | Per $ | Per $ at 1c worse | Profit |",
                  "|---|---|---|---|---|---|---|---|"]
            for r in b["rows"]:
                if r["trades"]:
                    L.append(f"| {r['name']} | {r['trades']} | {r['losses']} | {r['win_rate']:.1%} | {r['avg_price']:.3f} | "
                             f"{S.pct(r['roi'])} | {S.pct(r['roi_1c'])} | ${r['pnl']:+.2f} |")
            L.append("")
        if s.get("losses") is not None:
            L += ["### Every loss in the judged rule (the losing team came back)", "",
                  "| Date | League | Game | Losing team | Pre-game price | Then | Final | Paid |", "|---|---|---|---|---|---|---|---|"]
            for d in s["losses"]:
                L.append(f"| {d['date']} | {LEAGUE_NAMES.get(d['league'], d['league'])} | {d['game']} | {d['trailing']} | "
                         f"{d['pre'] if d['pre'] is not None else '-'} | {d['score_then']} | {d['final']} | {d['paid']} |")
            L.append("")
    OUT_MD.write_text("\n".join(L))
    for s in secs:
        D.log(f"{s['name']}: {s['verdict']['text']}")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("fetch", "all"):
        fetch(time.time() + float(os.environ.get("LATE_BUDGET_MIN", "270")) * 60)
    if what in ("score", "all"):
        score()


if __name__ == "__main__":
    main()
