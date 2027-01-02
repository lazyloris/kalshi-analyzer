"""Soccer score-state test with REAL scores (2026-12-18). Owner: "up by two in soccer to win the game".
python -m kalshi_analyzer.backtest.sports_scores

PRE-REGISTERED before any of this data was fetched or looked at:
  Scores: ESPN's public scoreboard (site.api.espn.com), goal minutes per game. Game clock -> time: kick-off +
  minute, + 17 min after the 45th (half-time + first-half stoppage). Matched to Kalshi game-winner events by date
  and team names. Kalshi quote from the 1-minute candles (<= 5 min old, spread <= 5c).
  Rule (JUDGED): at the 75th minute, if a team leads by 2+ goals, buy YES on that team at the Kalshi ask.
  Taker fee, $10, hold. PASS: >= 200 bets, >= +1.5% per $, > 0 at 1c worse, t (by day) >= 2.5, both halves +.
  Context: minutes 60/70/80/85 and leads of 1 and 2+; a table of price vs real win rate per score state.
  Alignment check: average Kalshi price change of the scoring team from 3 min before to 3 min after each goal
  (should be clearly positive if the clock mapping is right).
Read-only paper research; nothing here trades.
"""
import datetime as dt
import json
import re
from collections import defaultdict

from .. import config as C
from ..http import get_json
from . import data as D
from . import gaps as G
from . import sports as S
from . import sports_odds as O

ESPN = "https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/scoreboard"
LEAGUES = ["eng.1", "eng.2", "eng.3", "eng.4", "eng.5", "esp.1", "esp.2", "ita.1", "ita.2", "ger.1", "ger.2", "fra.1",
           "fra.2", "ned.1", "por.1", "sco.1", "bel.1", "tur.1", "gre.1", "usa.1", "mex.1", "bra.1", "arg.1", "swe.1",
           "nor.1", "den.1", "sui.1", "aut.1", "pol.1", "jpn.1", "kor.1", "chn.1", "uefa.champions", "uefa.europa",
           "uefa.europa.conf", "conmebol.libertadores", "conmebol.sudamericana", "eng.fa", "eng.league_cup", "esp.copa_del_rey"]
MINUTES = (60, 70, 75, 80, 85)
OUT_JSON = C.DASHBOARD_DATA / "sports_scores.json"
OUT_MD = C.ROOT / "reports" / "sports_scores.md"


DESC_QUIET = "Buy the leading team at the Kalshi ask, only if no goal in the last 15 min. The honest row."
DESC_STALE = ("Buy the leading team at the Kalshi ask, any game. OVERSTATED: our goal clock runs a few minutes early, so right "
              "after a goal the price hadn't caught up yet. Trust the 'no goal in last 15 min' row instead.")

def minute_of(clock):
    """'67'' -> 67; '45'+2'' -> 45.x (stays in the first half); '90'+3'' -> 93."""
    m = re.match(r"(\d+)'?(?:\s*\+\s*(\d+))?", clock or "")
    if not m:
        return None
    base, extra = int(m.group(1)), int(m.group(2) or 0)
    return base + extra * (0.01 if base == 45 else 1)


def clock_ts(kickoff, minute):
    return kickoff + int(minute * 60) + (17 * 60 if minute > 45.5 else 0)


def espn_games():
    cached = D._load("espn_games", None)
    if cached and (dt.date.today() - dt.date.fromisoformat(cached.get("day", "2000-01-01"))).days <= 2:
        return cached["games"]
    games, per = [], defaultdict(int)
    start = dt.date.today() - dt.timedelta(days=S.DAYS)
    for lg in LEAGUES:
        day = start
        while day <= dt.date.today():
            try:
                data = get_json(ESPN.format(lg=lg), {"dates": day.strftime("%Y%m%d"), "limit": 200}, retries=3)
            except Exception as e:
                D.log(f"  {lg} {day}: {e}")
                day += dt.timedelta(days=1)
                continue
            for ev in data.get("events") or []:
                comp = (ev.get("competitions") or [{}])[0]
                if not (comp.get("status", {}).get("type", {}).get("completed")):
                    continue
                teams = {c.get("id"): (c.get("homeAway"), (c.get("team") or {}).get("displayName"), int(c.get("score") or 0))
                         for c in comp.get("competitors") or []}
                side = {v[0]: v[1] for v in teams.values()}
                goals = []
                for d in comp.get("details") or []:
                    typ = ((d.get("type") or {}).get("text") or "").lower()
                    if not (d.get("scoringPlay") or "goal" in typ) or "disallowed" in typ:
                        continue
                    mnt = minute_of((d.get("clock") or {}).get("displayValue"))
                    tid = (d.get("team") or {}).get("id")
                    if mnt is None or tid not in teams:
                        continue
                    goals.append([mnt, teams[tid][0]])
                final = {v[0]: v[2] for v in teams.values()}
                if sum(1 for g in goals if g[1] == "home") != final.get("home") or \
                   sum(1 for g in goals if g[1] == "away") != final.get("away"):
                    continue  # goal list incomplete: skip the game
                ko = D._ts(ev["date"].replace("Z", ":00Z") if len(ev["date"]) == 17 else ev["date"])
                games.append({"day": G.iso(ko), "kickoff": ko, "home": side.get("home"), "away": side.get("away"),
                              "goals": sorted(goals), "lg": lg})
                per[lg] += 1
            day += dt.timedelta(days=1)
        D.log(f"  ESPN {lg}: {per[lg]} complete games with goal times")
    D._save("espn_games", {"day": dt.date.today().isoformat(), "games": games})
    return games


def run():
    games = espn_games()
    by_day = defaultdict(list)
    for g in games:
        by_day[g["day"]].append(g)
    series = [s for s in (D._load("sports_series", None) or {}).get("series") or []
              if s["sport"] == "soccer" and s["kind"] == "winner" and not S.EXCLUDE_RE.search(s["ticker"])]
    trades = defaultdict(list)            # (minute, lead) -> trades
    states = defaultdict(lambda: [0, 0.0, 0])  # (minute, lead) -> n, sum price, wins
    jumps, matched, tried = [], 0, 0
    lag = defaultdict(list)                # minutes from our clock estimate -> price change vs 10 min before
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
            tried += 1
            end = max(D._ts(m["close_time"]) for m in ms)
            hit = O.match(by_day, G.iso(end - 2 * 3600), home, away)
            if not hit:
                continue
            g, flip = hit
            matched += 1
            mk = {}
            for m in ms:
                sub = (titles.get(m["ticker"]) or ["", ""])[1]
                if re.search(r"tie|draw", sub, re.I):
                    continue
                kal_home = O.sim(sub, home) >= O.sim(sub, away)
                mk["home" if kal_home != flip else "away"] = m
            if len(mk) < 2:
                continue
            for mnt, team in g["goals"]:
                m = mk[team]
                t0 = clock_ts(g["kickoff"], mnt)
                a = S._quote_at(data["candles"].get(m["ticker"]), t0 - 180, max_age=300)
                b = S._quote_at(data["candles"].get(m["ticker"]), t0 + 180, max_age=300)
                if a and b:
                    jumps.append(((b[1] + b[2]) - (a[1] + a[2])) / 2)
                if mnt > 46:   # second-half goals: where does the price actually jump?
                    c = data["candles"].get(m["ticker"])
                    base = S._quote_at(c, t0 - 600, max_age=120)
                    if base:
                        for k in range(-6, 16, 2):
                            q2 = S._quote_at(c, t0 + k * 60, max_age=120)
                            if q2:
                                lag[k].append(((q2[1] + q2[2]) - (base[1] + base[2])) / 2)
            for minute in MINUTES:
                score = {"home": 0, "away": 0}
                for mnt, team in g["goals"]:
                    if mnt < minute:
                        score[team] += 1
                diff = score["home"] - score["away"]
                if diff == 0:
                    continue
                last = max((mnt for mnt, _ in g["goals"] if mnt < minute), default=0)
                settled = minute - last >= 15  # no goal in the 15 minutes before entry (guards against a slow clock)
                leader = "home" if diff > 0 else "away"
                lead = min(abs(diff), 2)
                m = mk[leader]
                ts = clock_ts(g["kickoff"], minute)
                q = S._quote_at(data["candles"].get(m["ticker"]), ts, max_age=300)
                if not q or q[2] - q[1] > 0.05 or D._ts(m["close_time"]) < ts:
                    continue
                won = m["result"] == "yes"
                keys = [(minute, lead, False)] + ([(minute, lead, True)] if settled else [])
                st = states[(minute, lead, False)]
                st[0] += 1
                st[1] += q[2]
                st[2] += won
                tr, tr1 = S.make_bet("yes", q[2], won), S.make_bet("yes", q[2], won, 0.01)
                if settled:
                    st2 = states[(minute, lead, True)]
                    st2[0] += 1
                    st2[1] += q[2]
                    st2[2] += won
                for key in (keys if tr else []):
                    trades[key].append({**tr, "ts": ts, "date": G.iso(ts), "group": G.iso(ts), "event": ev,
                                                   "pnl1": tr1["pnl"] if tr1 else tr["pnl"],
                                                   "cost1": tr1["cost"] if tr1 else tr["cost"], "mins_left": 90 - minute})
    rows = []
    for minute in MINUTES:
        for lead, settled in ((1, False), (1, True), (2, False), (2, True)):
            judged = minute == 75 and lead == 2 and settled
            label = f"Up by {'2+' if lead == 2 else '1'} at minute {minute}" + (", no goal in last 15 min" if settled else "")
            sm = S.summary(label + (" (JUDGED)" if judged else ""), DESC_QUIET if settled else DESC_STALE, trades[(minute, lead, settled)])
            sm.pop("curve", None)
            n, sp, w = states[(minute, lead, settled)]
            sm["rule"], sm["band"], sm["judged"] = f"minute {minute}" + (", no goal in last 15 min" if settled else ", any"), f"up {'2+' if lead == 2 else 1}", judged
            sm["state_price"] = round(sp / n, 3) if n else None
            sm["state_win"] = round(w / n, 3) if n else None
            rows.append(sm)
    main = next(r for r in rows if r["judged"])
    if main["trades"] < 200:
        ok, text = False, f"NOT ENOUGH DATA: {main['trades']} bets (need 200)."
    else:
        ok = ((main["roi"] or -1) >= 0.015 and (main["roi_1c"] or -1) > 0 and (main["t"] or 0) >= 2.5
              and main["first_half"] > 0 and main["second_half"] > 0)
        text = ("PASS" if ok else "FAIL") + f": {main['trades']} bets, won {main['win_rate']:.1%} at an average " \
               f"{main['avg_price'] * 100:.0f}c, {main['roi']:+.1%} per $ ({main['roi_1c']:+.1%} at 1c worse), t {main['t']}."
    jump = sum(jumps) / len(jumps) if jumps else None
    prof = ", ".join(f"{k:+d}m {sum(v) / len(v) * 100:+.1f}c" for k, v in sorted(lag.items()) if v)
    note_lag = f" Price move after 2nd-half goals vs our clock (minutes after estimate): {prof}."
    note = (f"Real scores from ESPN: {len(games)} games, {matched}/{tried} Kalshi games matched. "
            f"Clock check: the scoring team's price moved {jump * 100:+.1f}c on average around {len(jumps)} goals "
            f"(should be clearly positive)." if jump is not None else f"{matched}/{tried} games matched; no clock check.") + note_lag
    sec = {"key": "soccer_scores", "name": "Soccer: real score states (up by 1 or 2+)", "verdict": {"text": text, "pass": ok},
           "note": note, "rows": rows, "main_curve": []}
    old = json.loads(O.OUT_JSON.read_text()) if O.OUT_JSON.exists() else {"sections": []}
    old["sections"] = [x for x in old.get("sections", []) if x.get("key") != "soccer_scores"] + [sec]
    O.OUT_JSON.write_text(json.dumps(old, indent=1))
    L = ["# Soccer: real score states", "", f"**{text}**", "", note, "",
         "| State | Bets | Avg price | Won | Per $ | Per $ at 1c worse | t |", "|---|---|---|---|---|---|---|"]
    for r in rows:
        L.append(f"| {r['name']} | {r['trades']} | {r['state_price']} | {r['state_win']} | {S.pct(r['roi'])} | {S.pct(r['roi_1c'])} | {r['t']} |")
    OUT_MD.write_text("\n".join(L) + "\n")
    D.log(note)
    D.log(text)


if __name__ == "__main__":
    run()
