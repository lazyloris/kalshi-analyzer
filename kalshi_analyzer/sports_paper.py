"""Live paper test of the two leads from the 12-23 late-game edge map (started 2026-12-24). Paper only; SEPARATE
from the crypto books. python -m kalshi_analyzer.sports_paper [watch MINUTES|settle|report|all]

Owner asked (12-24): "add paper track and include combos of our winning ideas if they run near each other".

PRE-REGISTERED before any live data. The rules copy the backtest families (backtest/edge_map.py); don't tune them.
  NBA small lead (backtest +8-9%/$ on ~200 bets each; college basketball disagreed):
    Kalshi NBA winner market (KXNBAGAME). 2nd half of regulation (3rd or 4th quarter, no overtime). The score must not
    have changed for 3 minutes (as in the backtest, where it kept prices and scores in step). Buy YES on the leading
    team at the ask when it leads by 1-2 points (idea "lead 1-2") or 3-4 points ("lead 3-4"): the first chance per
    game for each, so one game can give one bet of each.
  Soccer "not 2 more goals" (owner's hunch; backtest only +0.1 to +1.7%/$):
    ESPN live score, minute 50-89, no goal in the last 12 minutes. Buy NO on Kalshi's total-goals line at the current
    total + 1.5 (wins unless 2+ more goals). First chance per game.
  NBA late favorite (added 2026-12-31; backtest fav_dip.py: first 90-97c price in the last 30 min, +3.4%/$ on 359
    games, 96.7% won; that backtest knew the real end time, so this live version uses the game clock instead):
    4th quarter with 6:00 or less on the clock, or overtime. Buy YES on whichever team first shows a Kalshi ask of
    90-97c (spread <= 5c). One bet per game. Owner (12-31): small ~95% wins are fine if they beat fees.
  Pre-game hints (added 2026-12-31; backtest ideas.py, all weak, t < 1, likely luck; tracked because they're free):
    15 min (10-20) before the ESPN start time, buy YES at the ask (spread <= 5c):
    - "nba_streak": NBA team that won its last 3+ games (from settled Kalshi games of the last 3 weeks).
    - "nhl_rested": NHL team whose opponent also played yesterday and it didn't.
    - "cbb_drift": college basketball team whose Kalshi mid rose 4c+ since we first saw it 45+ min before the start.
  Soccer late "no more goals" (added 2027-01-02, owner asked about the "up 2+ at minute 85" rule; the 12-23 edge map
    found buying the leader there only break-even, +0.6%/$, but NO on "another goal" with a 2+ lead at minute 85-89
    made +3.9%/$ on 431 bets and held on unseen games): ESPN minute 80-89, a team up by 2+, score unchanged for 3 min.
    Buy NO on Kalshi's total-goals line at the current total + 0.5 (wins if nobody scores again). One bet per game.
  Soccer leader up 2+ at minute 85 (added 2027-01-02, the owner's exact rule): ESPN minute 85-89, a team up 2+, no
    goal in the last 15 min. Buy YES on the leading team (winner market), price up to 99c. One bet per game.
  Accuracy checks (added 2027-01-02): each bet logs the contracts for sale at our price (and 1c/3c worse) and the
    price ~1 min later ("price_1m"). The report scores the same bets at the 1-min-later price ("at_1m") beside the
    real entry ("same_bets_now"): if the edge survives only at the first price, it was a stale quote.
  Soccer "3 or fewer" / "4 or fewer" goals (added 2027-01-02, owner's ask): NO on Kalshi's over 3.5 / over 4.5 line,
    only when a team is up 2+ and the line is 1 goal away (minute 50-89) or 2 goals away (minute 50-69), the spots the
    12-23 edge map confirmed. Score steady 3 min. "soccer_upset": NO on a team up exactly 2 at minute 60-69 (edge map,
    confirmed +30.9%/$ on unseen games; cheap ~9c bets, rare big wins).
  All: price 3-97c (soccer_lead2 up to 99c), bid/ask spread <= 6c, $10 a bet, Kalshi taker fee, held to the end.
  Combos (owner's ask): picks from different games entered within COMBO_WINDOW (30 min) of each other are paired in
    entry order into 2-leg combos. Kalshi doesn't quote these combos here, so the price is the two leg prices
    multiplied (best case, no markup) plus one taker fee. Compared with $10 on each leg separately.
  PASS, per idea (NBA = both lead sizes pooled; soccer), judged at 150 settled bets or on 2027-02-15:
    >= +2% per $, still > 0 at 1c worse, t (by day) >= 2. Combos are context, not judged.
"""
import datetime as dt
import json
import re
import sys
import time
from collections import defaultdict

from . import config as C
from . import depth as DEPTH
from .backtest.sports_odds import sim, split_title
from .backtest.sports_scores import LEAGUES as SOCCER_LEAGUES, minute_of
from .http import get_json
from .model import taker_fee
from .sports_edge import _f, stats, pct

UTC = dt.timezone.utc
K = C.KALSHI_API
DIR = C.DATA_DIR / "sports_paper"
BETS = DIR / "bets.jsonl"
OUT_JSON = C.DASHBOARD_DATA / "sports_paper.json"
STAKE = 10.0
PMIN, PMAX, MAX_SPREAD = 0.03, 0.97, 0.06
NBA_QUIET = 180
SOCCER_QUIET_MIN = 12
LEAD2_MIN, LEAD2_QUIET, LEAD2_PMAX = 85, 15, 0.99   # soccer_lead2: owner's exact rule (leader YES, up 2+, min 85, quiet 15)
LATE_SOCCER_MIN, LATE_SOCCER_QUIET = 80, 3   # soccer_late: minute 80-89, lead 2+, score steady for 3 min
COMBO_WINDOW = 30 * 60
JUDGE_BETS, JUDGE_DATE = 150, "2027-02-15"
SINCE = dt.datetime(2027, 1, 1, tzinfo=dt.timezone.utc).timestamp()   # "since Jan 1" view (owner: restart paper trades for January); judging unchanged
POLL = 60
RECHECK_SEC = 60   # owner 01-02 "more accurate results": re-price every bet ~1 min later and score on that price too
ESPN_NBA = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"
ESPN_SOCCER = "https://site.api.espn.com/apis/site/v2/sports/soccer/{lg}/scoreboard"
PREGAME = {"nba_streak": ("KXNBAGAME", "basketball/nba", {}),
           "nhl_rested": ("KXNHLGAME", "hockey/nhl", {}),
           "cbb_drift": ("KXNCAAMBGAME", "basketball/mens-college-basketball", {"groups": 50, "limit": 300})}
IDEAS = {"nba_streak": "NBA pre-game: team on a 3+ win streak", "nhl_rested": "NHL pre-game: rested team vs back-to-back",
         "cbb_drift": "College pre-game: price rose 4c+ in the last hour", "nba": "NBA: YES on a team up 1-4 in the 2nd half", "nba_late": "NBA: late favorite at 90-97c (last 6 min)", "soccer": "Soccer: not 2 more goals (minute 50-89)",
         "soccer_late": "Soccer: no more goals, team up 2+ (minute 80-89)",
         "soccer_lead2": "Soccer: leading team up 2+ at minute 85, no goal in 15 min",
         "soccer_max3": "Soccer: 3 goals or fewer in the game (team up 2+, minute 50+)",
         "soccer_max4": "Soccer: 4 goals or fewer in the game (team up 2+, minute 50+)",
         "soccer_upset": "Soccer: team up exactly 2 at minute 60-69 does NOT win"}
# Kalshi soccer total-goals series (from the 12-23 backtest's series list)
SOCCER_TOTALS = """KXEPLTOTAL KXLALIGATOTAL KXSERIEATOTAL KXBUNDESLIGATOTAL KXLIGUE1TOTAL KXUCLTOTAL KXUELTOTAL KXUECLTOTAL
KXEFLCHAMPIONSHIPTOTAL KXEFLL1TOTAL KXEFLL2TOTAL KXENGNLTOTAL KXLALIGA2TOTAL KXSERIEBTOTAL KXBUNDESLIGA2TOTAL KXLIGUE2TOTAL
KXEREDIVISIETOTAL KXLIGAPORTUGALTOTAL KXSCOTTISHPREMTOTAL KXBELGIANPLTOTAL KXSUPERLIGTOTAL KXSLGREECETOTAL KXMLSTOTAL
KXLIGAMXTOTAL KXBRASILEIROTOTAL KXARGPREMDIVTOTAL KXALLSVENSKANTOTAL KXELITESERIENTOTAL KXDENSUPERLIGATOTAL
KXSWISSLEAGUETOTAL KXAUTBUNDESTOTAL KXEKSTRAKLASATOTAL KXJLEAGUETOTAL KXKLEAGUETOTAL KXCHNSLTOTAL KXCONMEBOLLIBTOTAL
KXCONMEBOLSUDTOTAL KXFACUPTOTAL KXEFLCUPTOTAL KXCOPADELREYTOTAL KXCOPPAITALIATOTAL KXDFBPOKALTOTAL KXCOUPEDEFRANCETOTAL
KXSOCCERTOTAL KXGER3LTOTAL KXSAUDIPLTOTAL""".split()
SOCCER_GAMES = [x.replace("TOTAL", "GAME") for x in SOCCER_TOTALS]   # winner series (same naming)


def log(msg):
    print(f"[sports_paper] {msg}", flush=True)


def now():
    return time.time()


def iso(t):
    return dt.datetime.fromtimestamp(t, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def read_bets():
    if not BETS.exists():
        return []
    return [json.loads(x) for x in BETS.read_text().splitlines() if x.strip()]


def write_bets(bets):
    DIR.mkdir(parents=True, exist_ok=True)
    BETS.write_text("".join(json.dumps(b, separators=(",", ":")) + "\n" for b in bets))


def quote_ok(bid, ask, side, pmax=None):
    """Price we'd pay on this side, or None if the quote breaks the rules."""
    if bid is None or ask is None or ask - bid > MAX_SPREAD or bid <= 0 or ask >= 1:
        return None
    p = ask if side == "yes" else round(1 - bid, 4)
    return p if PMIN <= p <= (pmax or PMAX) else None


def _mkt(m):
    bid, ask = _f(m.get("yes_bid_dollars")), _f(m.get("yes_ask_dollars"))
    if ask is None and m.get("yes_ask") is not None:
        bid, ask = (m.get("yes_bid") or 0) / 100, m["yes_ask"] / 100
    floor = _f(m.get("floor_strike"))
    if floor is None:
        tail = m["ticker"].rsplit("-", 1)[-1]
        floor = int(tail) - 0.5 if tail.isdigit() else None
    return {"ticker": m["ticker"], "name": m.get("yes_sub_title") or "", "bid": bid, "ask": ask, "floor": floor,
            "status": m.get("status")}


def kalshi_events(series):
    out = []
    try:
        data = get_json(f"{K}/events", {"series_ticker": series, "status": "open", "with_nested_markets": "true", "limit": 200}, retries=2)
    except Exception as e:
        log(f"{series}: {e}")
        return out
    for ev in data.get("events") or []:
        out.append({"event": ev.get("event_ticker"), "title": ev.get("title") or "", "markets": [_mkt(m) for m in ev.get("markets") or []]})
    return out


def kalshi_event(ticker):
    try:
        data = get_json(f"{K}/events/{ticker}", {"with_nested_markets": "true"}, retries=2)
    except Exception as e:
        log(f"event {ticker}: {e}")
        return None
    ms = data.get("markets") or (data.get("event") or {}).get("markets") or []
    return [_mkt(m) for m in ms]


# ---------------------------------------------------------------- ESPN live

def _secs(clock):
    m = re.match(r"(\d+):(\d+(?:\.\d+)?)", clock or "")
    if m:
        return int(m.group(1)) * 60 + float(m.group(2))
    try:
        return float(clock)
    except (TypeError, ValueError):
        return None


def nba_live():
    """In-progress NBA games: id, period, clock secs, team names and scores."""
    try:
        data = get_json(ESPN_NBA, retries=2)
    except Exception as e:
        log(f"ESPN NBA: {e}")
        return []
    out = []
    for ev in data.get("events") or []:
        comp = (ev.get("competitions") or [{}])[0]
        st = comp.get("status") or {}
        if (st.get("type") or {}).get("state") != "in":
            continue
        t = {}
        for c in comp.get("competitors") or []:
            tm = c.get("team") or {}
            t[c.get("homeAway")] = {"names": [tm.get("abbreviation") or "", tm.get("displayName") or "", tm.get("shortDisplayName") or "",
                                             tm.get("location") or ""], "score": int(c.get("score") or 0)}
        if "home" in t and "away" in t:
            out.append({"id": ev["id"], "name": ev.get("shortName") or ev.get("name") or "", "period": int(st.get("period") or 0),
                        "clock": _secs(st.get("displayClock")), "home": t["home"], "away": t["away"]})
    return out


def espn_upcoming(path, params):
    """Scheduled games: id, start ts, team names."""
    try:
        data = get_json(f"https://site.api.espn.com/apis/site/v2/sports/{path}/scoreboard", params or None, retries=2)
    except Exception as e:
        log(f"ESPN {path}: {e}")
        return []
    out = []
    for ev in data.get("events") or []:
        comp = (ev.get("competitions") or [{}])[0]
        if ((comp.get("status") or {}).get("type") or {}).get("state") != "pre":
            continue
        t = {}
        for c in comp.get("competitors") or []:
            tm = c.get("team") or {}
            t[c.get("homeAway")] = {"names": [tm.get("abbreviation") or "", tm.get("displayName") or "", tm.get("shortDisplayName") or "",
                                             tm.get("location") or ""], "score": 0}
        start = dt.datetime.fromisoformat(ev["date"].replace("Z", "+00:00")).timestamp() if ev.get("date") else None
        if "home" in t and "away" in t and start:
            out.append({"id": ev["id"], "name": ev.get("shortName") or "", "start": start, "home": t["home"], "away": t["away"]})
    return out


def kalshi_recent_results(series, days=21):
    """{team code: [(game date tag, won)] in date order} from settled Kalshi games."""
    out = defaultdict(list)
    cursor, since = None, time.time() - days * 86400
    for _ in range(10):
        params = {"series_ticker": series, "status": "settled", "with_nested_markets": "true", "limit": 200}
        if cursor:
            params["cursor"] = cursor
        try:
            data = get_json(f"{K}/events", params, retries=2)
        except Exception as e:
            log(f"{series} settled: {e}")
            break
        evs = data.get("events") or []
        for ev in evs:
            for m in ev.get("markets") or []:
                ct = m.get("close_time") or ""
                if m.get("result") in ("yes", "no") and ct and dt.datetime.fromisoformat(ct.replace("Z", "+00:00")).timestamp() >= since:
                    out[m["ticker"].rsplit("-", 1)[-1]].append((ct, m["result"] == "yes"))
        cursor = data.get("cursor")
        if not cursor or not evs:
            break
    return {k: sorted(v) for k, v in out.items()}


def win_streak(results):
    n = 0
    for _, w in reversed(results):
        if not w:
            break
        n += 1
    return n


def played_yesterday(results, start):
    """True if the team's last settled game closed 12-36 h before this start."""
    if not results:
        return False
    last = dt.datetime.fromisoformat(results[-1][0].replace("Z", "+00:00")).timestamp()
    return 12 * 3600 <= start - last <= 36 * 3600


def soccer_live(lg):
    try:
        data = get_json(ESPN_SOCCER.format(lg=lg), retries=2)
    except Exception as e:
        log(f"ESPN {lg}: {e}")
        return []
    out = []
    for ev in data.get("events") or []:
        comp = (ev.get("competitions") or [{}])[0]
        st = comp.get("status") or {}
        state = (st.get("type") or {}).get("state")
        if state not in ("in", "pre"):
            continue
        teams = {c.get("id"): (c.get("homeAway"), (c.get("team") or {}).get("displayName") or "", int(c.get("score") or 0))
                 for c in comp.get("competitors") or []}
        side = {v[0]: v for v in teams.values()}
        if "home" not in side or "away" not in side:
            continue
        goals = []
        for d in comp.get("details") or []:
            typ = ((d.get("type") or {}).get("text") or "").lower()
            if (d.get("scoringPlay") or "goal" in typ) and "disallowed" not in typ:
                mn = minute_of((d.get("clock") or {}).get("displayValue"))
                if mn is not None:
                    goals.append(mn)
        out.append({"id": ev["id"], "lg": lg, "state": state, "minute": minute_of(st.get("displayClock")) if state == "in" else None,
                    "period": int(st.get("period") or 0), "home": side["home"][1], "away": side["away"][1],
                    "score": (side["home"][2], side["away"][2]), "goals": goals, "kickoff": ev.get("date")})
    return out


# ---------------------------------------------------------------- matching

def _team_score(code, sub, names):
    if code and code == names[0]:
        return 1.0
    return max([sim(sub, n) for n in names[1:] if n] or [0.0]) if sub else 0.0


def match_nba(game, events):
    """Kalshi event for an ESPN game -> {"home": market, "away": market} or None."""
    best, bs = None, 0.0
    for ev in events:
        ms = [m for m in ev["markets"] if m["name"]]
        if len(ms) != 2:
            continue
        codes = [m["ticker"].rsplit("-", 1)[-1] for m in ms]
        s1 = (_team_score(codes[0], ms[0]["name"], game["home"]["names"]) + _team_score(codes[1], ms[1]["name"], game["away"]["names"])) / 2
        s2 = (_team_score(codes[0], ms[0]["name"], game["away"]["names"]) + _team_score(codes[1], ms[1]["name"], game["home"]["names"])) / 2
        s, mk = (s1, {"home": ms[0], "away": ms[1], "event": ev["event"]}) if s1 >= s2 else (s2, {"home": ms[1], "away": ms[0], "event": ev["event"]})
        if s > bs:
            best, bs = mk, s
    return best if bs >= 0.75 else None


def match_soccer(game, events):
    best, bs = None, 0.0
    for ev in events:
        home, away = split_title(ev["title"])
        if not home:
            continue
        s = max((sim(home, game["home"]) + sim(away, game["away"])) / 2, (sim(home, game["away"]) + sim(away, game["home"])) / 2)
        if s > bs:
            best, bs = ev, s
    return best if bs >= 0.72 else None


# ---------------------------------------------------------------- rules (pure, tested)

def nba_signal(g, quiet_for):
    """(idea state, leader side) when the NBA rule fires, else None."""
    if g["period"] not in (3, 4) or g["clock"] is None or quiet_for < NBA_QUIET:
        return None
    left = (4 - g["period"]) * 720 + g["clock"]
    if not 0 < left < 1500:
        return None
    diff = g["home"]["score"] - g["away"]["score"]
    lead = abs(diff)
    if lead in (1, 2):
        state = "lead 1-2"
    elif lead in (3, 4):
        state = "lead 3-4"
    else:
        return None
    return state, "home" if diff > 0 else "away"


LATE_LO, LATE_HI, LATE_SPREAD, LATE_CLOCK = 0.90, 0.97, 0.05, 360


def late_window(g):
    """4th quarter with <= 6:00 left, or overtime."""
    return g["clock"] is not None and (g["period"] > 4 or (g["period"] == 4 and g["clock"] <= LATE_CLOCK))


def soccer_signal(g):
    """(state, line) when the soccer rule fires, else None."""
    mn = g.get("minute")
    if g.get("state") != "in" or mn is None or not 50 <= mn < 90:
        return None
    if any(mn - x < SOCCER_QUIET_MIN for x in g["goals"] if x <= mn + 0.5) or (g["goals"] and max(g["goals"]) > mn + 0.5):
        return None
    if len(g["goals"]) != sum(g["score"]):
        return None          # goal list doesn't match the score: can't check the quiet rule
    total = sum(g["score"])
    lead = abs(g["score"][0] - g["score"][1])
    return ("level" if not lead else "lead 1" if lead == 1 else "lead 2+"), total + 1.5


def soccer_lead2_signal(g):
    """Owner's rule from the 12-18 real-score test: minute 85-89, a team up 2+, no goal in the last 15 min -> YES on the
    leader. Returns leader index (0 home, 1 away) or None. Backtest: 93 bets, all won, +2.4%/$ (the 188-bet '+7%' row
    without the quiet filter was inflated by a goal clock that ran early); 12-23 edge map: +0.6%/$ on 295 = break-even."""
    mn = g.get("minute")
    if g.get("state") != "in" or mn is None or not LEAD2_MIN <= mn < 90:
        return None
    a, b = g["score"]
    if abs(a - b) < 2 or len(g["goals"]) != a + b:
        return None
    if any(mn - x < LEAD2_QUIET for x in g["goals"]) :
        return None
    return 0 if a > b else 1


def soccer_max_signal(g, cap):
    """Owner 01-02: "no more than 3 goals / 4 goals" = NO on Kalshi's over (cap + 0.5) line. Only in the spots the 12-23
    edge map confirmed on unseen games: a team up 2+, and the line is 1 more goal away (minute 50-89; held +2.7% to
    +29.7%/$) or 2 more goals away (minute 50-69 only; held +2.8% / +5.6%). Returns (state, line) or None."""
    mn = g.get("minute")
    if g.get("state") != "in" or mn is None or not 50 <= mn < 90:
        return None
    a, b = g["score"]
    if abs(a - b) < 2:
        return None
    left = cap - (a + b)                    # goals still allowed
    if left == 0 or (left == 1 and mn < 70):
        return f"{left + 1} more ends it", cap + 0.5
    return None


def soccer_upset_signal(g):
    """12-23 edge map, confirmed: NO on the leader when up exactly 2 at minute 60-69 (held +30.9%/$, +8.7% at 1c worse,
    143 bets, price ~9c: rare big wins). Returns leader index or None."""
    mn = g.get("minute")
    if g.get("state") != "in" or mn is None or not 60 <= mn < 70:
        return None
    a, b = g["score"]
    return (0 if a > b else 1) if abs(a - b) == 2 else None


def soccer_late_signal(g):
    """(state, line) for soccer_late: minute 80-89 with a 2+ goal lead -> NO on total + 0.5 (no more goals).
    12-23 edge map: 431 bets, +3.9%/$ (+2.5% at 1c worse), held on unseen games (+3.4%)."""
    mn = g.get("minute")
    if g.get("state") != "in" or mn is None or not LATE_SOCCER_MIN <= mn < 90:
        return None
    if abs(g["score"][0] - g["score"][1]) < 2:
        return None
    return "lead 2+", sum(g["score"]) + 0.5


# ---------------------------------------------------------------- watcher

class Watcher:
    def __init__(self):
        self.bets = read_bets()
        self.taken = {(b["game"], b["idea_state"]) for b in self.bets if b["idea"] == "nba"} | \
                     {(b["game"], "late") for b in self.bets if b["idea"] == "nba_late"} | \
                     {(b["game"], b["idea"]) for b in self.bets if b["idea"] in ("soccer", "soccer_late", "soccer_lead2", "soccer_max3", "soccer_max4", "soccer_upset")}
        self.nba_seen = {}           # game id -> (score tuple, time of last change, first seen)
        self.soccer_seen = {}        # game id -> (score, time of last change)
        self.nba_events, self.nba_events_t = [], 0
        self.totals, self.totals_t = [], 0
        self.games, self.games_t = [], 0
        self.rechecks = []           # (due time, bet) -> fill price_1m
        self.live_lgs, self.lgs_t = set(), 0
        self.pre_t, self.first_mid, self.results, self.results_t, self.events = 0, {}, {}, {}, {}
        for b in self.bets:
            if b["idea"] in PREGAME:
                self.taken.add((b["game"], b["idea"]))

    def add(self, row):
        try:                                   # how many contracts were really for sale at our price (and 1c/3c worse)
            a = DEPTH.asks(get_json(f"{K}/markets/{row['ticker']}/orderbook", retries=1), row["side"])
            row["depth"] = {f"{c}c": DEPTH.available(a, row["price"] + c / 100)[0] for c in (0, 1, 3)}
        except Exception as e:
            log(f"depth {row['ticker']}: {e}")
        self.rechecks.append((row["t"] + RECHECK_SEC, row))
        self.bets.append(row)
        write_bets(self.bets)
        log(f"PAPER BET {row['idea']} {row['idea_state']}: {row['game']} {row['bet']} at {row['price']}")

    def nba_pass(self, t):
        for g in nba_live():
            sc = (g["home"]["score"], g["away"]["score"])
            if late_window(g) and (g["id"], "late") not in self.taken:
                self.late_check(g, t, sc)
            prev = self.nba_seen.get(g["id"])
            if prev is None:
                self.nba_seen[g["id"]] = (sc, t, t)
                continue
            if sc != prev[0]:
                self.nba_seen[g["id"]] = (sc, t, prev[2])
                continue
            quiet = t - prev[1] if prev[1] != prev[2] else t - prev[2]    # since the last change we saw (or since first seen)
            sig = nba_signal(g, quiet)
            if not sig or (g["id"], sig[0]) in self.taken:
                continue
            if t - self.nba_events_t > 900 or not self.nba_events:
                self.nba_events, self.nba_events_t = kalshi_events("KXNBAGAME"), t
            mk = match_nba(g, self.nba_events)
            if not mk:
                continue
            fresh = {m["ticker"]: m for m in (kalshi_event(mk["event"]) or [])}
            m = fresh.get(mk[sig[1]]["ticker"])
            price = quote_ok(m["bid"], m["ask"], "yes") if m else None
            if price is None:
                continue
            self.taken.add((g["id"], sig[0]))
            leader = g[sig[1]]["names"][1]
            self.add({"idea": "nba", "idea_state": sig[0], "game": g["id"], "game_name": g["name"], "ticker": m["ticker"], "side": "yes",
                      "bet": f"{leader} to win", "price": price, "t": t, "start": iso(t), "status": "open",
                      "detail": f"Q{g['period']} {int(g['clock'] // 60)}:{int(g['clock'] % 60):02d}, {sc[0]}-{sc[1]}"})

    def nba_market(self, g, t):
        if t - self.nba_events_t > 900 or not self.nba_events:
            self.nba_events, self.nba_events_t = kalshi_events("KXNBAGAME"), t
        mk = match_nba(g, self.nba_events)
        if not mk:
            return None, None
        return mk, {m["ticker"]: m for m in (kalshi_event(mk["event"]) or [])}

    def late_check(self, g, t, sc):
        mk, fresh = self.nba_market(g, t)
        if not mk:
            return
        for side in ("home", "away"):
            m = fresh.get(mk[side]["ticker"])
            if not m or m["bid"] is None or m["ask"] is None or m["ask"] - m["bid"] > LATE_SPREAD or not LATE_LO <= m["ask"] <= LATE_HI:
                continue
            self.taken.add((g["id"], "late"))
            self.add({"idea": "nba_late", "idea_state": "90-97c", "game": g["id"], "game_name": g["name"], "ticker": m["ticker"],
                      "side": "yes", "bet": f"{g[side]['names'][1]} to win", "price": m["ask"], "t": t, "start": iso(t), "status": "open",
                      "detail": f"{'OT' if g['period'] > 4 else 'Q4'} {int(g['clock'] // 60)}:{int(g['clock'] % 60):02d}, {sc[0]}-{sc[1]}"})
            return

    def pregame_pass(self, t):
        if t - self.pre_t < 300:
            return
        self.pre_t = t
        for idea, (series, path, params) in PREGAME.items():
            games = [g for g in espn_upcoming(path, params) if 0 < g["start"] - t <= 90 * 60]
            if not games:
                continue
            if t - self.results_t.get(series, 0) > 3 * 3600:
                self.results[series], self.results_t[series] = kalshi_recent_results(series), t
            if t - self.events.get(series, (0, []))[0] > 900:
                self.events[series] = (t, kalshi_events(series))
            for g in games:
                if (g["id"], idea) in self.taken:
                    continue
                mk = match_nba(g, self.events[series][1])
                if not mk:
                    continue
                left = g["start"] - t
                codes = {side: mk[side]["ticker"].rsplit("-", 1)[-1] for side in ("home", "away")}
                if idea == "cbb_drift":
                    for side in ("home", "away"):
                        m = mk[side]
                        if m["bid"] is not None and m["ask"] is not None and left >= 45 * 60:
                            self.first_mid.setdefault(m["ticker"], ((m["bid"] + m["ask"]) / 2, t))
                if not 10 * 60 <= left <= 20 * 60:
                    continue
                fresh = {m["ticker"]: m for m in (kalshi_event(mk["event"]) or [])}
                res = self.results.get(series, {})
                pick = None
                for side in ("home", "away"):
                    other = "away" if side == "home" else "home"
                    m = fresh.get(mk[side]["ticker"])
                    if not m or m["bid"] is None or m["ask"] is None or m["ask"] - m["bid"] > LATE_SPREAD or not PMIN <= m["ask"] <= PMAX:
                        continue
                    if idea == "nba_streak" and win_streak(res.get(codes[side], [])) >= 3:
                        pick = (side, m, f"won last {win_streak(res.get(codes[side], []))}")
                    elif idea == "nhl_rested" and played_yesterday(res.get(codes[other], []), g["start"]) and \
                            not played_yesterday(res.get(codes[side], []), g["start"]):
                        pick = (side, m, "opponent played yesterday")
                    elif idea == "cbb_drift" and m["ticker"] in self.first_mid:
                        mid0 = self.first_mid[m["ticker"]][0]
                        if (m["bid"] + m["ask"]) / 2 - mid0 >= 0.04:
                            pick = (side, m, f"mid {mid0 * 100:.0f}c -> {(m['bid'] + m['ask']) * 50:.0f}c")
                    if pick:
                        break
                if not pick:
                    continue
                side, m, why = pick
                self.taken.add((g["id"], idea))
                self.add({"idea": idea, "idea_state": "pre-game", "game": g["id"], "game_name": g["name"], "ticker": m["ticker"],
                          "side": "yes", "bet": f"{g[side]['names'][1]} to win", "price": m["ask"], "t": t, "start": iso(t),
                          "status": "open", "detail": why})

    def soccer_pass(self, t):
        if t - self.lgs_t > 600:
            self.lgs_t, self.live_lgs = t, set()
            for lg in SOCCER_LEAGUES:
                gs = soccer_live(lg)
                if any(g["state"] == "in" for g in gs):
                    self.live_lgs.add(lg)
        for lg in sorted(self.live_lgs):
            for g in soccer_live(lg):
                if g["state"] != "in":
                    continue
                prev = self.soccer_seen.get(g["id"])
                if prev is None or prev[0] != g["score"]:
                    self.soccer_seen[g["id"]] = (g["score"], t if prev else 0)
                    if prev:
                        continue
                since = t - self.soccer_seen[g["id"]][1] if self.soccer_seen[g["id"]][1] else 1e9
                cands = []
                if since >= SOCCER_QUIET_MIN * 60 and (g["id"], "soccer") not in self.taken:
                    sig = soccer_signal(g)
                    if sig:
                        cands.append(("soccer", sig))
                if since >= 180 and (g["id"], "soccer_lead2") not in self.taken:
                    lead = soccer_lead2_signal(g)
                    if lead is not None:
                        self.lead2_bet(g, lg, t, lead)
                if since >= 180 and (g["id"], "soccer_upset") not in self.taken:
                    lead = soccer_upset_signal(g)
                    if lead is not None:
                        self.lead2_bet(g, lg, t, lead, idea="soccer_upset", side="no")
                for cap in (3, 4):
                    if since >= LATE_SOCCER_QUIET * 60 and (g["id"], f"soccer_max{cap}") not in self.taken:
                        sig = soccer_max_signal(g, cap)
                        if sig:
                            cands.append((f"soccer_max{cap}", sig))
                if since >= LATE_SOCCER_QUIET * 60 and (g["id"], "soccer_late") not in self.taken:
                    sig = soccer_late_signal(g)
                    if sig:
                        cands.append(("soccer_late", sig))
                if not cands:
                    continue
                if t - self.totals_t > 1800 or not self.totals:
                    self.totals = [ev for s in SOCCER_TOTALS for ev in kalshi_events(s)]
                    self.totals_t = t
                ev = match_soccer(g, self.totals)
                if not ev:
                    continue
                fresh = kalshi_event(ev["event"]) or []
                for idea, sig in cands:
                    self.soccer_bet(g, lg, t, fresh, idea, sig)

    def lead2_bet(self, g, lg, t, lead, idea="soccer_lead2", side="yes"):
        if t - self.games_t > 1800 or not self.games:
            self.games = [ev for s in SOCCER_GAMES for ev in kalshi_events(s)]
            self.games_t = t
        ev = match_soccer(g, self.games)
        if not ev:
            return
        team = (g["home"], g["away"])[lead]
        fresh = [m for m in (kalshi_event(ev["event"]) or []) if not re.search(r"tie|draw", m["name"], re.I)
                 and m["status"] in (None, "active", "open")]
        m = max(fresh, key=lambda x: sim(x["name"], team), default=None)
        if not m or sim(m["name"], team) < 0.6:
            return
        price = quote_ok(m["bid"], m["ask"], side, pmax=LEAD2_PMAX)
        if price is None:
            return
        self.taken.add((g["id"], idea))
        self.add({"idea": idea, "idea_state": "lead 2+" if side == "yes" else "lead 2", "game": g["id"], "game_name": f"{g['home']} vs {g['away']}", "lg": lg,
                  "ticker": m["ticker"], "side": side, "bet": f"{team} {'to win' if side == 'yes' else 'does NOT win'}", "price": price, "t": t,
                  "start": iso(t), "status": "open", "detail": f"{int(g['minute'])}', {g['score'][0]}-{g['score'][1]}"})

    def soccer_bet(self, g, lg, t, fresh, idea, sig):
        m = next((x for x in fresh if x["floor"] is not None and abs(x["floor"] - sig[1]) < 1e-6 and x["status"] in (None, "active", "open")), None)
        price = quote_ok(m["bid"], m["ask"], "no") if m else None
        if price is None:
            return
        self.taken.add((g["id"], idea))
        self.add({"idea": idea, "idea_state": sig[0], "game": g["id"], "game_name": f"{g['home']} vs {g['away']}", "lg": lg,
                  "ticker": m["ticker"], "side": "no", "bet": f"not {int(sig[1] + 0.5)}+ total goals", "price": price, "t": t,
                  "start": iso(t), "status": "open", "detail": f"{int(g['minute'])}', {g['score'][0]}-{g['score'][1]}"})

    def recheck_pass(self, t):
        due, self.rechecks = [r for r in self.rechecks if r[0] <= t], [r for r in self.rechecks if r[0] > t]
        for _, b in due:
            try:
                m = _mkt(get_json(f"{K}/markets/{b['ticker']}", retries=1).get("market") or {"ticker": b["ticker"]})
            except Exception as e:
                log(f"recheck {b['ticker']}: {e}")
                continue
            p = m["ask"] if b["side"] == "yes" else (round(1 - m["bid"], 4) if m["bid"] is not None else None)
            if p is not None and 0 < p < 1:
                b["price_1m"] = p
        if due:
            write_bets(self.bets)

    def run(self, minutes):
        stop = now() + minutes * 60
        while now() < stop:
            t0 = now()
            for fn in (self.recheck_pass, self.nba_pass, self.soccer_pass, self.pregame_pass):
                try:
                    fn(t0)
                except Exception as e:          # one bad pass must not end the watch
                    log(f"{fn.__name__}: {e}")
            time.sleep(max(5, POLL - (now() - t0)))


# ---------------------------------------------------------------- settle + report

def settle():
    bets = read_bets()
    changed = 0
    for b in bets:
        if b["status"] != "open" or b["t"] > now() - 2 * 3600:
            continue
        try:
            m = get_json(f"{K}/markets/{b['ticker']}", retries=3).get("market") or {}
        except Exception as e:
            log(f"settle {b['ticker']}: {e}")
            continue
        res = m.get("result")
        if res not in ("yes", "no"):
            if m.get("status") in ("finalized", "settled") or res in ("void", "scalar"):
                b.update(status="void", pnl=0.0)
                changed += 1
            continue
        n = max(1, int(STAKE // b["price"]))
        cost = n * b["price"] + taker_fee(n, b["price"], C.FEE_RATE)
        won = res == b["side"]
        b.update(status="settled", result=res, won=won, cost=round(cost, 2), pnl=round((n if won else 0) - cost, 2))
        changed += 1
    if changed:
        write_bets(bets)
    log(f"settled {changed}")


def combos(rows, window=COMBO_WINDOW):
    """Pair settled picks from different games entered within `window` seconds, in entry order."""
    pool = sorted(rows, key=lambda r: r["t"])
    used, pairs = set(), []
    for i, a in enumerate(pool):
        if i in used:
            continue
        for j in range(i + 1, len(pool)):
            b = pool[j]
            if b["t"] - a["t"] > window:
                break
            if j not in used and b["game"] != a["game"]:
                used |= {i, j}
                pairs.append((a, b))
                break
    combo, sep, wins, rows_out = {"cost": 0.0, "pnl": 0.0}, {"cost": 0.0, "pnl": 0.0}, 0, []
    for a, b in pairs:
        price = a["price"] * b["price"]
        n = max(1, int(STAKE // price))
        c = n * price + taker_fee(n, price, C.FEE_RATE)
        won = a["won"] and b["won"]
        p = (n if won else 0) - c
        combo["cost"] += c
        combo["pnl"] += p
        wins += won
        for leg in (a, b):
            sep["cost"] += leg["cost"]
            sep["pnl"] += leg["pnl"]
        rows_out.append({"start": a["start"], "legs": [f"{a['game_name']}: {a['bet']}", f"{b['game_name']}: {b['bet']}"],
                         "price": round(price, 3), "won": won, "pnl": round(p, 2)})
    return {"pairs": len(pairs), "wins": wins, "window_min": window // 60,
            "combo_roi": combo["pnl"] / combo["cost"] if combo["cost"] else None, "combo_pnl": round(combo["pnl"], 2),
            "separate_roi": sep["pnl"] / sep["cost"] if sep["cost"] else None, "separate_pnl": round(sep["pnl"], 2),
            "recent": rows_out[-20:][::-1]}


def verdict(s, s1):
    n = s.get("bets", 0)
    done = n >= JUDGE_BETS or dt.date.today().isoformat() >= JUDGE_DATE
    if not done:
        return {"pass": None, "text": f"COLLECTING: {n} of {JUDGE_BETS} settled bets (judged at {JUDGE_BETS} or on {JUDGE_DATE})."}
    ok = n and s["roi"] is not None and s["roi"] >= 0.02 and (s1.get("roi") or -1) > 0 and (s.get("t") or 0) >= 2
    return {"pass": bool(ok), "text": ("PASS" if ok else "FAIL") + f": {n} bets, {pct(s.get('roi'))} per $, {pct(s1.get('roi'))} at 1c worse, t {s.get('t')}."}


def report():
    bets = read_bets()
    done = [b for b in bets if b["status"] == "settled"]
    ideas = []
    for k, title in IDEAS.items():
        rows = [b for b in done if b["idea"] == k]
        s, s1 = stats(rows), stats(rows, 0.01)
        states = sorted({b["idea_state"] for b in rows})
        ideas.append({"idea": k, "title": title, "verdict": verdict(s, s1), "all": s, "worse_1c": s1,
                      "since_jan1": stats([b for b in rows if b["t"] >= SINCE]),
                      "at_1m": stats([{**b, "price": b["price_1m"]} for b in rows if b.get("price_1m")]),
                      "same_bets_now": stats([b for b in rows if b.get("price_1m")]),
                      "by_state": [{"state": st, **stats([b for b in rows if b["idea_state"] == st])} for st in states],
                      "open": sum(1 for b in bets if b["idea"] == k and b["status"] == "open")})
    out = {"generated_at": dt.datetime.now(UTC).strftime("%Y-%m-%d %H:%M"), "ideas": ideas, "combos": combos(done),
           "open": [b for b in bets if b["status"] == "open"][-30:],
           "recent": sorted(done, key=lambda b: b["t"], reverse=True)[:30]}
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1))
    for i in ideas:
        log(f"{i['title']}: {i['verdict']['text']}")


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("watch", "all"):
        Watcher().run(float(sys.argv[2]) if len(sys.argv) > 2 else 170)
    if what in ("settle", "all", "watch"):
        settle()
    report()


if __name__ == "__main__":
    main()
