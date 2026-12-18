"""Sports late-game favorites test (2026-12-17). Owner's manual idea, kept SEPARATE from the crypto books.
python -m kalshi_analyzer.backtest.sports [fetch|score|all] [--budget 300]

PRE-REGISTERED before any of this data was fetched or looked at. Don't tune the rules or bars after.

Idea (owner): late in a tennis match or soccer game, when the favorite is clearly ahead and priced 90c+,
buy it and hold to the end. Losses came from buying favorites too early.

Data: Kalshi settled markets (last DAYS days) + 1-minute candles (bid/ask) for the last few hours before
each market closed. Kalshi keeps no score data, so "clearly ahead" is read from the price itself.

Rules (taker at the 1-minute quote, Kalshi taker fee, $10 a bet, held to settlement, one bet per game):
  in-play   The side's price was BELOW the band when the window opened (before the game), then during the game
            first enters the band with spread <= 4c: buy then. Window = 5h (tennis) / 3h (soccer) before close.
  early     The side was already in the band before the game (owner's "too early" case): buy at window open.
  late      Soccer: first quote in the band during the last 25 min before the market closed (about the 80th
            minute on). Tennis: last 45 min. CONTEXT ONLY: it uses the real end time, which a bettor only
            roughly knows, so it is a little optimistic.
  Sides: winner markets (tennis match, soccer game incl. the tie) buy YES only. Totals markets (goals over X)
  buy either side, so "no more goals" = NO on the over.
  Bands: 90-96c is the owner's rule (judged). 70-80c, 80-90c and 96-99.5c shown as context.
  Fill check: every rule is also scored 1c worse (in-play prices move fast).

PASS (in-play, 90-96c), judged separately for tennis winners, soccer winners and soccer totals:
  >= 200 bets, >= +1.5% per $ at the quote AND still > 0 at 1c worse, t (by day) >= 2.5, both halves positive.

ADDED 2026-12-17 (owner, before any results were seen):
  cushion   Soccer totals, about the 80th minute (20 min before the game's end = the latest close of the event's
            markets). Goals so far = lines already hit (closed early as YES, or YES bid >= 97c). Buy NO on the line
            (goals so far + cushion - 0.5), whatever its price. Cushion 1 = "no more goals", cushion 2 = "not 2 more"
            (owner's preferred). Also shown with only NO prices of 80c+.
            PASS (cushion 2): same bars as above (200 bets, +1.5%/$, > 0 at 1c worse, t >= 2.5, both halves).
  up-by-2   Soccer winner, about the 80th minute: Kalshi keeps no scores, so a team up by 2+ goals is read as a winner
            YES price of 95c+ at that time (rough stand-in). 93c+ and 97c+ shown too. Context only, not judged.

Parlays vs separate bets (owner question): bets from the judged rule (all sports) that trigger within 30 min of
each other in different games are grouped into 2- and 3-leg parlays. Compared on the SAME legs:
  separate  $10 on each leg
  parlay    $10 on the combo, and the same total money ($10 x legs) on the combo.
Kalshi doesn't publish past combo prices, so the combo price is MODELED as the product of the leg prices,
plus a market-maker markup of 0%, 3% or 6%. Combo fee = the normal taker formula on the combo price (checked
against the owner's real combo fills on 12-17: it matches).
Read-only paper research; nothing here trades.
"""
import argparse
import datetime as dt
import json
import math
import re
import time
import urllib.error
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from ..model import taker_fee
from . import data as D
from . import gaps as G

K = C.KALSHI_API
UTC = dt.timezone.utc
STAKE = 10.0
DAYS = 150
OUT_MD = C.ROOT / "reports" / "sports_test.md"
OUT_JSON = C.DASHBOARD_DATA / "sports_test.json"
WINDOW_H = {"tennis": 5, "soccer": 3, "basketball": 3.5, "football": 4, "hockey": 3.5, "baseball": 4}
LATE_MIN = {"tennis": 45, "soccer": 25, "basketball": 15, "football": 15, "hockey": 15, "baseball": 25}
MAIN_BAND = (0.90, 0.96)
BANDS = [(0.70, 0.80), (0.80, 0.90), MAIN_BAND, (0.96, 0.995)]
MAX_SPREAD = 0.04
EVENTS_CAP = 700          # per series, spread evenly over the period
TOTALS_PER_EVENT = 6
PARLAY_GAP = 30 * 60
MARKUPS = (0.0, 0.03, 0.06)

# Cleanup 2026-12-18 after the first run listed series (no results were tuned on): drop half-time and team totals,
# e-sports soccer, table tennis, basketball and cricket that the keyword match let in.
EXCLUDE_RE = re.compile(r"1Q|2Q|3Q|4Q|QUARTER|PERIOD|INNING|F5|ESOCCER|TABLETENNIS|ITTF|WTT|TTELITE|IPLGAME|SIXKINGS")
# Round 2 (2026-12-18, owner picked "other bet types"; same rules and pass bar, judged per sport + bet type):
# soccer both-teams-score and spreads; basketball, American football, hockey, baseball winners, totals, spreads.
US_RE = {"basketball": re.compile(r"basketball|\bNBA\b|WNBA|NCAAB|EUROLEAGUE|BBSERIEA", re.I),
         "football": re.compile(r"\bNFL\b|NCAAF|college football|american football", re.I),
         "hockey": re.compile(r"hockey|\bNHL\b|\bKHL\b|\bAHL\b", re.I),
         "baseball": re.compile(r"baseball|\bMLB\b|\bKBO\b|\bNPB\b", re.I)}
TENNIS_RE = re.compile(r"tennis|\bATP\b|\bWTA\b|\bITF\b|challenger", re.I)
SOCCER_RE = re.compile(r"soccer|football club|premier league|la liga|serie a|bundesliga|ligue 1|\bMLS\b|champions league|"
                       r"europa|liga mx|eredivisie|super league|dimayor|primeira|copa|fifa|uefa", re.I)


def band_name(b):
    return f"{round(b[0] * 100)}-{round(b[1] * 100, 1):g}c"


# ---------------------------------------------------------------- series discovery

def discover():
    cached = D._load("sports_series", None)
    if cached and cached.get("day") == dt.date.today().isoformat():
        return cached["series"]
    rows, cursor = [], None
    for _ in range(50):
        params = {"category": "Sports", "limit": 1000}
        if cursor:
            params["cursor"] = cursor
        try:
            data = get_json(f"{K}/series", params, retries=5)
        except Exception as e:
            D.log(f"series list: {e}")
            break
        rows += data.get("series") or []
        cursor = data.get("cursor")
        if not cursor:
            break
    out = []
    for s in rows:
        t = s.get("ticker") or ""
        text = " ".join([t, s.get("title") or "", " ".join(s.get("tags") or [])])
        if "MVE" in t or "PARLAY" in t.upper() or EXCLUDE_RE.search(t):
            continue
        sport = next((k for k, r in US_RE.items() if r.search(text)), None)
        if not sport:
            sport = "tennis" if TENNIS_RE.search(text) else "soccer" if SOCCER_RE.search(text) else None
        if not sport:
            continue
        if sport != "soccer" and re.search(r"1H|2H|HALF|TEAMTOTAL", t):
            continue
        if t.endswith("MATCH") or t.endswith("GAME"):
            kind = "winner"
        elif "TEAMTOTAL" in t:
            kind = "team totals"
        elif re.search(r"1H|2H", t) and t.endswith("TOTAL"):
            kind = "half totals"
        elif t.endswith("TOTAL") and sport != "tennis":
            kind = "totals"
        elif t.endswith("SPREAD") and sport != "tennis":
            kind = "spread"
        elif t.endswith("BTTS") and sport == "soccer":
            kind = "btts"
        else:
            continue
        out.append({"ticker": t, "title": s.get("title") or "", "sport": sport, "kind": kind})
    D.log(f"sports series: {len(rows)} listed, {len(out)} kept: " + ", ".join(x["ticker"] for x in out))
    if out:
        D._save("sports_series", {"day": dt.date.today().isoformat(), "series": out})
    return out


# ---------------------------------------------------------------- fetch

def minute_candles(series, m, hours):
    end = D._ts(m["close_time"])
    params = {"start_ts": end - hours * 3600, "end_ts": end, "period_interval": 1}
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


def fetch_one(s, deadline):
    name = f"sports_{s['ticker']}"
    cached = D._load(name, {"markets": {}, "candles": {}})
    if not cached.get("listed"):
        since = dt.date.today() - dt.timedelta(days=DAYS)
        try:
            rows = D.settled_markets(series=s["ticker"], since=since)
        except Exception as e:
            D.log(f"  {s['ticker']}: {e}")
            rows = []
        by_ev = defaultdict(list)
        for r in rows:
            if r.get("close_time"):
                by_ev[r["event_ticker"]].append(r)
        evs = sorted(by_ev, key=lambda e: max(m["close_time"] for m in by_ev[e]))
        cap = EVENTS_CAP if (s["sport"], s["kind"]) in (("tennis", "winner"), ("soccer", "winner"), ("soccer", "totals")) else 400
        if len(evs) > cap:
            step = len(evs) / cap
            evs = [evs[int(k * step)] for k in range(cap)]
        for ev in evs:
            ms = sorted(by_ev[ev], key=lambda m: m["ticker"])
            if s["kind"] != "winner" and len(ms) > TOTALS_PER_EVENT:
                ms = ms[:TOTALS_PER_EVENT]
            for m in ms:
                cached["markets"][m["ticker"]] = m
        cached["listed"] = dt.date.today().isoformat()
        D._save(name, cached)
    todo = [m for t, m in cached["markets"].items() if t not in cached["candles"]]
    D.log(f"{s['ticker']} ({s['sport']} {s['kind']}): {len(cached['markets'])} markets, {len(todo)} need candles")
    hours = WINDOW_H[s["sport"]]

    def job(m):
        try:
            return m["ticker"], minute_candles(s["ticker"], m, hours)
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


MAJOR_US = re.compile(r"^KX(NBA|WNBA|NFL|NHL|MLB|NCAAMB|NCAAB|NCAAF|NCAAWB)(GAME|TOTAL|SPREAD)$")


def priority(s):
    """Round 2 had 1,200+ series and ran out of time after 36 (2026-12-18). Download order: round-1 kinds, then
    major US leagues, then full-game soccer BTTS / spreads; half-game and minor-league extras last."""
    t, k = s["ticker"], s["kind"]
    if s["sport"] in ("tennis", "soccer") and k in ("winner", "totals"):
        return 0
    if MAJOR_US.match(t):
        return 1
    if s["sport"] == "soccer" and k in ("btts", "spread") and not re.search(r"1H|2H", t):
        return 2
    if s["sport"] == "soccer" and k in ("half totals", "team totals"):
        return 3
    return 4


def fetch(deadline):
    for s in sorted(discover(), key=priority):
        if time.time() > deadline:
            return
        fetch_one(s, deadline)


# ---------------------------------------------------------------- score

def side_price(c, side):
    """(price to buy this side, spread) from a candle [ts, yes_bid, yes_ask, vol]."""
    bid, ask = c[1], c[2]
    if bid is None or ask is None or bid <= 0 or ask >= 1 or ask < bid:
        return None, None
    return (ask if side == "yes" else round(1 - bid, 4)), ask - bid


def make_bet(side, price, won, worse=0.0):
    p = round(price + worse, 4)
    if not (0 < p < 1):
        return None
    n = max(1, math.floor(STAKE / p))
    fee = taker_fee(n, p, C.FEE_RATE)
    cost = n * p + fee
    return {"pnl": (n if won else 0) - cost, "cost": cost, "won": won, "price": p}


def triggers(m, cs, sport, kind):
    """Yields (rule, band, side, entry_ts, price) for one market."""
    if not cs or m.get("result") not in ("yes", "no"):
        return
    cs = sorted(c for c in cs if c[1] is not None and c[2] is not None)
    if not cs:
        return
    close = D._ts(m["close_time"])
    start = close - WINDOW_H[sport] * 3600
    first = [c for c in cs if c[0] <= start + 30 * 60]
    sides = ("yes",) if kind == "winner" else ("yes", "no")
    for side in sides:
        pre, _ = side_price(first[0], side) if first else (None, None)
        for b in BANDS:
            lo, hi = b
            pre_spread = (first[0][2] - first[0][1]) if first else 1
            if pre is not None and lo <= pre < hi and pre_spread <= MAX_SPREAD + 1e-9:
                yield "early", b, side, first[0][0], pre
            if pre is not None and pre < lo:
                for c in cs:
                    if c[0] <= start + 10 * 60:
                        continue
                    p, spr = side_price(c, side)
                    if p is not None and lo <= p < hi and spr <= MAX_SPREAD + 1e-9:
                        yield "in-play", b, side, c[0], p
                        break
            for c in cs:
                if c[0] < close - LATE_MIN[sport] * 60:
                    continue
                p, spr = side_price(c, side)
                if p is not None and lo <= p < hi and spr <= MAX_SPREAD + 1e-9:
                    yield "late", b, side, c[0], p
                    break


def collect():
    """Series come from the cache files, so scoring works offline."""
    groups = defaultdict(dict)   # (sport, kind, rule, band) -> {event: trade}
    series_info, coverage = [], []
    for s in (D._load("sports_series", None) or {}).get("series") or discover():
        if EXCLUDE_RE.search(s["ticker"]):
            continue
        data = D._load(f"sports_{s['ticker']}", None)
        if not data:
            continue
        got = sum(1 for v in data["candles"].values() if v)
        coverage.append({"series": s["ticker"], "title": s["title"], "sport": s["sport"], "kind": s["kind"],
                         "markets": len(data["markets"]), "with_minute_data": got})
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m:
                continue
            for rule, b, side, ts, price in triggers(m, cs, s["sport"], s["kind"]):
                won = m["result"] == side
                tr = make_bet(side, price, won)
                tr1 = make_bet(side, price, won, 0.01)
                if not tr:
                    continue
                key = (s["sport"], s["kind"], rule, band_name(b))
                ev = m["event_ticker"]
                keys = [key]
                if side == "yes" and "total" in s["kind"]:  # owner 12-18: "will score" bets = YES on the over only
                    keys.append((s["sport"], s["kind"] + " - overs only", rule, band_name(b)))
                for key in keys:
                  old = groups[key].get(ev)
                  if old is None or ts < old["ts"]:
                    groups[key][ev] = {**tr, "ts": ts, "date": G.iso(ts), "group": G.iso(ts), "event": ev,
                                       "pnl1": tr1["pnl"] if tr1 else tr["pnl"], "cost1": tr1["cost"] if tr1 else tr["cost"],
                                       "mins_left": round((D._ts(m["close_time"]) - ts) / 60)}
    return groups, coverage


CUSHION_MIN = 20


def _line(m):
    if m.get("floor") not in (None, ""):
        return float(m["floor"])
    tail = m["ticker"].rsplit("-", 1)[-1]
    return int(tail) - 0.5 if tail.isdigit() else None


def _quote_at(cs, ts, max_age=600):
    best = None
    for c in cs or []:
        if c[0] <= ts and c[0] >= ts - max_age and c[1] is not None and c[2] is not None:
            if best is None or c[0] > best[0]:
                best = c
    return best


def late_soccer():
    """Cushion (totals) and up-by-2 (winner) trades, keyed by rule name."""
    out = defaultdict(list)
    for s in (D._load("sports_series", None) or {}).get("series") or []:
        if s["sport"] != "soccer" or EXCLUDE_RE.search(s["ticker"]):
            continue
        data = D._load(f"sports_{s['ticker']}", None)
        if not data:
            continue
        by_ev = defaultdict(list)
        for t, m in data["markets"].items():
            if m.get("close_time") and m.get("result") in ("yes", "no"):
                by_ev[m["event_ticker"]].append(m)
        for ev, ms in by_ev.items():
            end = max(D._ts(m["close_time"]) for m in ms)
            entry = end - CUSHION_MIN * 60
            if s["kind"] == "totals":
                lines = [(m, _line(m)) for m in ms if _line(m) is not None]
                if len(lines) < 3:
                    continue
                goals = 0
                for m, ln in lines:
                    hit = m["result"] == "yes" and D._ts(m["close_time"]) < entry - 60
                    q = _quote_at(data["candles"].get(m["ticker"]), entry)
                    if hit or (q and q[1] >= 0.97):
                        goals = max(goals, math.ceil(ln))
                for cush in (1, 2, 3):
                    target = goals + cush - 0.5
                    m = next((m for m, ln in lines if abs(ln - target) < 1e-6), None)
                    if not m or D._ts(m["close_time"]) < entry:
                        continue
                    q = _quote_at(data["candles"].get(m["ticker"]), entry)
                    if not q or q[2] - q[1] > 0.06:
                        continue
                    price = round(1 - q[1], 4)
                    won = m["result"] == "no"
                    tr, tr1 = make_bet("no", price, won), make_bet("no", price, won, 0.01)
                    if not tr:
                        continue
                    row = {**tr, "ts": entry, "date": G.iso(entry), "group": G.iso(entry), "event": ev,
                           "pnl1": tr1["pnl"] if tr1 else tr["pnl"], "cost1": tr1["cost"] if tr1 else tr["cost"],
                           "mins_left": CUSHION_MIN}
                    out[f"cushion {cush}"].append(row)
                    if price >= 0.80:
                        out[f"cushion {cush}, 80c+"].append(row)
            else:
                best = None
                for m in ms:
                    q = _quote_at(data["candles"].get(m["ticker"]), entry)
                    if q and D._ts(m["close_time"]) >= entry and (best is None or q[2] > best[1][2]):
                        best = (m, q)
                if not best:
                    continue
                m, q = best
                if q[2] - q[1] > 0.04:
                    continue
                won = m["result"] == "yes"
                for lo, name in ((0.93, "93c+"), (0.95, "95c+"), (0.97, "97c+")):
                    if lo <= q[2] < 0.995:
                        tr, tr1 = make_bet("yes", q[2], won), make_bet("yes", q[2], won, 0.01)
                        if tr:
                            out[f"up-by-2 {name}"].append({**tr, "ts": entry, "date": G.iso(entry), "group": G.iso(entry),
                                                           "event": ev, "pnl1": tr1["pnl"] if tr1 else tr["pnl"],
                                                           "cost1": tr1["cost"] if tr1 else tr["cost"], "mins_left": CUSHION_MIN})
    return out


def pregame_over25():
    """{game code: pregame YES price of 'over 2.5 goals'}, read ~2h15m before the game's end (about kick-off).
    Game code = event ticker after the series, shared by a game's winner and totals events."""
    out = {}
    for s in (D._load("sports_series", None) or {}).get("series") or []:
        if s["sport"] != "soccer" or s["kind"] != "totals" or EXCLUDE_RE.search(s["ticker"]):
            continue
        data = D._load(f"sports_{s['ticker']}", None)
        if not data:
            continue
        by_ev = defaultdict(list)
        for m in data["markets"].values():
            if m.get("close_time"):
                by_ev[m["event_ticker"]].append(m)
        for ev, ms in by_ev.items():
            end = max(D._ts(m["close_time"]) for m in ms)
            m = next((m for m in ms if _line(m) is not None and abs(_line(m) - 2.5) < 1e-6), None)
            if not m:
                continue
            q = _quote_at(data["candles"].get(m["ticker"]), end - 135 * 60, max_age=20 * 60)
            if q and q[2] - q[1] <= 0.06:
                out[ev.split("-", 1)[-1]] = (q[1] + q[2]) / 2
    return out


def bucket(p):
    return "high-scoring (over 2.5 at 60c+)" if p >= 0.60 else "low-scoring (over 2.5 at 45c or less)" if p <= 0.45 else "middle"


def scoring_split(groups, late):
    """ADDED 2026-12-18 (owner, after round-1 results; stricter bar because it slices data already seen):
    soccer games split by the pregame 'over 2.5 goals' price. PASS per slice: >= 200 bets, >= +2%/$, > 0 at 1c worse,
    t >= 3, both halves positive."""
    pg = pregame_over25()
    lists = {"Winner, in-play 90-96c": list(groups.get(("soccer", "winner", "in-play", band_name(MAIN_BAND)), {}).values()),
             "Totals, in-play 90-96c": list(groups.get(("soccer", "totals", "in-play", band_name(MAIN_BAND)), {}).values()),
             "No more goals (cushion 1)": late.get("cushion 1", []),
             "Not 2 more goals (cushion 2)": late.get("cushion 2", []),
             "Up by 2 (95c+ late)": late.get("up-by-2 95c+", [])}
    rows, passed = [], []
    for name, trades in lists.items():
        split = defaultdict(list)
        for t in trades:
            p = pg.get(t["event"].split("-", 1)[-1])
            if p is not None:
                split[bucket(p)].append(t)
        for b in ("high-scoring (over 2.5 at 60c+)", "middle", "low-scoring (over 2.5 at 45c or less)"):
            sm = summary(f"{name}: {b}", "Split by pregame over-2.5 price", split.get(b, []))
            sm.pop("curve", None)
            sm["rule"], sm["band"], sm["judged"] = name, b.split(" (")[0], False
            ok = (sm["trades"] >= 200 and (sm["roi"] or -1) >= 0.02 and (sm["roi_1c"] or -1) > 0 and (sm["t"] or 0) >= 3
                  and sm["first_half"] > 0 and sm["second_half"] > 0)
            if ok:
                passed.append(sm["name"])
            rows.append(sm)
    text = ("PASS: " + "; ".join(passed)) if passed else f"FAIL: no slice passed the stricter bar ({len(pg)} games had a pregame price)."
    return {"key": "soccer_scoring", "name": "Soccer: high- vs low-scoring games", "verdict": {"text": text, "pass": bool(passed)},
            "rows": rows, "main_curve": []}


def summary(name, desc, trades):
    s = G.summarize(name, desc, trades)
    if trades and "cost1" in trades[0]:
        c1 = sum(t["cost1"] for t in trades)
        s["roi_1c"] = round(sum(t["pnl1"] for t in trades) / c1, 4) if c1 else None
        s["avg_mins_left"] = round(sum(t["mins_left"] for t in trades) / len(trades))
    else:
        s["roi_1c"], s["avg_mins_left"] = None, None
    return s


def parlays(trades):
    trades = sorted(trades, key=lambda t: t["ts"])
    out = {}
    for k in (2, 3):
        groups, cur = [], []
        for t in trades:
            if cur and (t["ts"] - cur[0]["ts"] > PARLAY_GAP or any(x["event"] == t["event"] for x in cur)):
                cur = []
            cur.append(t)
            if len(cur) == k:
                groups.append(cur)
                cur = []
        sep, combos = [], {mk: ([], []) for mk in MARKUPS}
        for g in groups:
            d = G.iso(g[0]["ts"])
            sep.append({"pnl": sum(x["pnl"] for x in g), "cost": sum(x["cost"] for x in g), "won": all(x["won"] for x in g),
                        "price": sum(x["price"] for x in g) / k, "date": d, "group": d})
            won = all(x["won"] for x in g)
            for mk in MARKUPS:
                P = min(0.99, math.prod(x["price"] for x in g) * (1 + mk))
                for stake, lst in ((STAKE, combos[mk][0]), (STAKE * k, combos[mk][1])):
                    n = max(1, math.floor(stake / P))
                    cost = n * P + taker_fee(n, P, C.FEE_RATE)
                    lst.append({"pnl": (n if won else 0) - cost, "cost": cost, "won": won, "price": P, "date": d, "group": d})
        rows = [summary(f"Separate bets, $10 each leg ({k} legs)", "Same legs, bet one by one", sep)]
        for mk in MARKUPS:
            rows.append(summary(f"{k}-leg parlay, $10, {round(mk * 100)}% markup", "One combo bet", combos[mk][0]))
            rows.append(summary(f"{k}-leg parlay, ${int(STAKE * k)} (same money), {round(mk * 100)}% markup",
                                "One combo bet with the same total money as the separate bets", combos[mk][1]))
        for r in rows:
            r.pop("curve", None)
        out[f"{k}-leg"] = {"groups": len(groups), "rows": rows}
    return out


def verdict(s):
    if s["trades"] < 200:
        return False, f"NOT ENOUGH DATA: {s['trades']} bets (need 200)."
    ok = ((s["roi"] or -1) >= 0.015 and (s["roi_1c"] or -1) > 0 and (s["t"] or 0) >= 2.5
          and s["first_half"] > 0 and s["second_half"] > 0)
    return ok, ("PASS" if ok else "FAIL") + (f": {s['trades']} bets, win rate {s['win_rate']:.1%}, "
                                              f"{s['roi']:+.1%} per $ ({s['roi_1c']:+.1%} at 1c worse), t {s['t']}, "
                                              f"halves ${s['first_half']:+.2f} / ${s['second_half']:+.2f}.")


def score():
    groups, coverage = collect()
    sections = []
    judged_all = []
    KIND = {"winner": "winner", "totals": "total points/goals", "spread": "spread (win by X)", "btts": "both teams score"}
    base = [("tennis", "winner", "Tennis: match winner"), ("soccer", "winner", "Soccer: game winner (incl. tie)"),
            ("soccer", "totals", "Soccer: total goals")]
    extra = sorted({(k[0], k[1]) for k in groups} - {(a, b) for a, b, _ in base})
    for sport, kind, label in base + [(a, b, f"{a.capitalize()}: {KIND.get(b, b)}") for a, b in extra]:
        rows = []
        main = None
        for rule in ("in-play", "early", "late"):
            for b in BANDS:
                tr = list(groups.get((sport, kind, rule, band_name(b)), {}).values())
                judged = rule == "in-play" and b == MAIN_BAND
                desc = {"in-play": "Moved into the band during the game, buy then",
                        "early": "Already in the band before the game started",
                        "late": f"In the band in the last {LATE_MIN[sport]} min (context, slightly optimistic)"}[rule]
                s = summary(f"{rule} {band_name(b)}" + (" (JUDGED)" if judged else ""), desc, tr)
                s["rule"], s["band"], s["judged"] = rule, band_name(b), judged
                if judged:
                    main = s
                    judged_all += tr
                else:
                    s.pop("curve", None)
                rows.append(s)
        ok, text = verdict(main)
        sections.append({"key": f"{sport}_{kind}", "name": label, "verdict": {"text": text, "pass": ok}, "rows": rows,
                         "main_curve": main.get("curve", [])})
    late = late_soccer()
    rows, main = [], None
    descs = {"cushion 1": "No more goals (NO on goals so far + 0.5), about the 80th minute",
             "cushion 2": "Not 2 more goals (NO on goals so far + 1.5), about the 80th minute",
             "cushion 3": "Not 3 more goals, about the 80th minute"}
    for key in ("cushion 1", "cushion 2", "cushion 3", "cushion 1, 80c+", "cushion 2, 80c+", "cushion 3, 80c+"):
        sm = summary(key + (" (JUDGED)" if key == "cushion 2" else ""), descs.get(key, "Same, only when the NO price is 80c+"), late.get(key, []))
        sm["rule"], sm["band"], sm["judged"] = key, "goal cushion", key == "cushion 2"
        if key == "cushion 2":
            main = sm
        else:
            sm.pop("curve", None)
        rows.append(sm)
    ok, text = verdict(main)
    sections.append({"key": "soccer_cushion", "name": "Soccer: goal cushion late (no more goals vs not 2 more)",
                     "verdict": {"text": text, "pass": ok}, "rows": rows, "main_curve": main.get("curve", [])})
    rows = []
    for key in ("up-by-2 93c+", "up-by-2 95c+", "up-by-2 97c+"):
        sm = summary(key, "Leading team priced this high about the 80th minute (stand-in for up by 2+ goals)", late.get(key, []))
        sm["rule"], sm["band"], sm["judged"] = key, "up by 2 (from price)", False
        sm.pop("curve", None)
        rows.append(sm)
    sections.append({"key": "soccer_up2", "name": "Soccer: winner when up by 2 late (read from price)",
                     "verdict": {"text": "Context only (Kalshi keeps no scores; 95c+ late stands in for a 2-goal lead).", "pass": False},
                     "rows": rows, "main_curve": []})
    sections.append(scoring_split(groups, late))
    out = {"generated_at": dt.datetime.now(UTC).isoformat(timespec="seconds"), "stake": STAKE, "days": DAYS,
           "sections": sections, "parlays": parlays(judged_all), "coverage": coverage}
    OUT_JSON.write_text(json.dumps(out, indent=1))
    write_md(out)
    D.log(f"wrote {OUT_JSON} and {OUT_MD}")


def pct(x):
    return "–" if x is None else f"{x:+.1%}"


def write_md(o):
    L = ["# Sports late-game favorites test", "",
         f"Run {o['generated_at']} UTC. Last {o['days']} days of Kalshi markets, 1-minute quotes, $10 bets, taker fee.",
         "Rules and pass bars are fixed in `kalshi_analyzer/backtest/sports.py`. Separate from the crypto books.", ""]
    for s in o["sections"]:
        L += [f"## {s['name']}", "", f"**{s['verdict']['text']}**", "",
              "| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |",
              "|---|---|---|---|---|---|---|---|---|---|"]
        for r in s["rows"]:
            wr = "–" if r["win_rate"] is None else f"{r['win_rate']:.1%}"
            ap = "–" if r["avg_price"] is None else f"{r['avg_price']:.2f}"
            L.append(f"| {r['name']} | {r['trades']} | {wr} | {ap} | {pct(r['roi'])} | {pct(r['roi_1c'])} | "
                     f"${r['pnl']:+.2f} | {r['t'] if r['t'] is not None else '–'} | ${r['max_drawdown']:.2f} | {r['avg_mins_left'] or '–'} |")
        L.append("")
    L += ["## Parlays vs separate bets (judged rule, games within 30 min)", ""]
    for k, p in o["parlays"].items():
        L += [f"### {k}: {p['groups']} groups", "", "| Way | Bets | Win rate | Per $ | Profit | Max drop |", "|---|---|---|---|---|---|"]
        for r in p["rows"]:
            wr = "–" if r["win_rate"] is None else f"{r['win_rate']:.1%}"
            L.append(f"| {r['name']} | {r['trades']} | {wr} | {pct(r['roi'])} | ${r['pnl']:+.2f} | ${r['max_drawdown']:.2f} |")
        L.append("")
    L += ["## Data used", "", "| Series | Sport | Kind | Markets | With minute data |", "|---|---|---|---|---|"]
    for c in o["coverage"]:
        L.append(f"| {c['series']} | {c['sport']} | {c['kind']} | {c['markets']} | {c['with_minute_data']} |")
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.write_text("\n".join(L) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="all", choices=["fetch", "score", "all"])
    ap.add_argument("--budget", type=float, default=300, help="minutes for downloading")
    a = ap.parse_args()
    if a.cmd in ("fetch", "all"):
        fetch(time.time() + a.budget * 60)
    if a.cmd in ("score", "all"):
        score()


if __name__ == "__main__":
    main()
