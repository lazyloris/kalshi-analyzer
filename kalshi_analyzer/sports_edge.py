"""Live paper test: Kalshi game prices vs sportsbooks (started 2026-12-22). Kept SEPARATE from the crypto books.
python -m kalshi_analyzer.sports_edge [scan|settle|report|all]

Owner asked (12-22): compare Kalshi single-game prices with several sportsbooks, flag games that are cheaper on
Kalshi after fees, and track 2-leg combos beside it. Paper only; nothing here places bets.

PRE-REGISTERED before any live data was collected. Don't tune the rules or the pass bar after.
  Sportsbook odds: The Odds API (free plan, 500 credits a month), moneyline (h2h), one call per sport naming
    10 bookmakers (counts as 1 credit). Key in the ODDS_API_KEY GitHub secret; without it the scan is skipped.
  Fair chance: each book's odds turned into chances and rescaled to add to 100% (removes its built-in fee).
    Pinnacle when it's there (the sharpest book), otherwise the median over the other books (at least 3).
  Kalshi: open winner markets (NBA, NFL, NHL, men's college basketball, college football, EPL, La Liga, Champions
    League). Only games starting 0.5-6h after the scan. Spread <= 6c.
  Bet: buy YES at the Kalshi ask when fair - ask - taker fee per contract >= 3c; buy NO the same way on the other
    side. First flag per market only. $10 a bet, held to the end.
  Combos (context): flagged bets in different games on the same day are paired in the order they were flagged into
    2-leg combos. Kalshi doesn't quote arbitrary combos, so the combo price is the product of the leg prices
    (best case, no house markup) plus the normal taker fee. Compared with $10 on each leg separately.
  PASS, judged after 150 settled bets or 2027-02-15, whichever comes first:
    >= +2% per $, still > 0 at 1c worse, t (by day) >= 2.
Background: the 12-18 soccer backtest (sports_odds.py) found Kalshi within ~0.8c of Pinnacle at kick-off and its
gaps lost money. This test differs by scanning hours BEFORE the game and adding US sports.
"""
import datetime as dt
import json
import math
import os
import statistics
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict

from . import config as C
from .backtest.sports_odds import sim
from .http import get_json
from .model import taker_fee

UTC = dt.timezone.utc
K = C.KALSHI_API
ODDS = "https://api.the-odds-api.com/v4"
DIR = C.DATA_DIR / "sports_edge"
BETS = DIR / "bets.jsonl"
SCANS = DIR / "scans.jsonl"
USAGE = DIR / "usage.json"
OUT_JSON = C.DASHBOARD_DATA / "sports_edge.json"
STAKE = 10.0
EDGE = 0.03
MAX_SPREAD = 0.06
WINDOW_H = (0.5, 6.0)
RUNS_PER_DAY = 8                  # clock.py starts this every 3 hours
MIN_CREDITS = 5
JUDGE_BETS, JUDGE_DATE = 150, "2027-02-15"
BOOKS = "pinnacle,draftkings,fanduel,betmgm,williamhill_us,betrivers,bovada,betonlineag,lowvig,betfair_ex_eu"
# Odds API sport key -> (Kalshi series, three-way market with a tie)
SPORTS = {
    "basketball_nba": ("KXNBAGAME", False),
    "americanfootball_nfl": ("KXNFLGAME", False),
    "icehockey_nhl": ("KXNHLGAME", False),
    "basketball_ncaab": ("KXNCAAMBGAME", False),
    "americanfootball_ncaaf": ("KXNCAAFGAME", False),
    "soccer_epl": ("KXEPLGAME", True),
    "soccer_spain_la_liga": ("KXLALIGAGAME", True),
    "soccer_uefa_champs_league": ("KXUCLGAME", True),
}


def log(msg):
    print(f"[sports_edge] {msg}", flush=True)


def now_utc():
    return dt.datetime.now(UTC)


def ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00")) if s else None


def read_jsonl(p):
    if not p.exists():
        return []
    return [json.loads(x) for x in p.read_text().splitlines() if x.strip()]


def append_jsonl(p, rows):
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a") as f:
        for r in rows:
            f.write(json.dumps(r, separators=(",", ":")) + "\n")


def fee_per(price):
    """Kalshi taker fee per contract for a $10 bet at this price."""
    n = max(1, int(STAKE // price))
    return taker_fee(n, price, C.FEE_RATE) / n


# ---------------------------------------------------------------- sportsbooks

def odds_get(path, params, key):
    q = urllib.parse.urlencode({**params, "apiKey": key})
    req = urllib.request.Request(f"{ODDS}{path}?{q}", headers={"User-Agent": C.USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as r:
        left = r.headers.get("x-requests-remaining")
        return json.loads(r.read().decode()), (float(left) if left not in (None, "") else None)


def run_budget(remaining, now):
    """Credits this run may spend: spread what's left evenly over the runs left this month."""
    nxt = (now.replace(day=28) + dt.timedelta(days=4)).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    runs_left = max(1, int((nxt - now).total_seconds() / 86400 * RUNS_PER_DAY))
    return max(0, int((remaining - MIN_CREDITS) / runs_left + 0.999)) if remaining is not None else 1


def fair_from_books(event, three_way):
    """{team name or 'Draw': fair chance} from the book odds, with each book's fee removed."""
    per_book = {}
    for b in event.get("bookmakers") or []:
        mk = next((m for m in b.get("markets") or [] if m.get("key") == "h2h"), None)
        if not mk:
            continue
        outs = {o["name"]: 1 / o["price"] for o in mk.get("outcomes") or [] if o.get("price", 0) > 1}
        if len(outs) != (3 if three_way else 2):
            continue
        tot = sum(outs.values())
        per_book[b["key"]] = {k: v / tot for k, v in outs.items()}
    if "pinnacle" in per_book:
        return per_book["pinnacle"], "pinnacle", len(per_book)
    others = list(per_book.values())
    if len(others) < 3:
        return None, None, len(per_book)
    names = others[0].keys()
    med = {n: statistics.median(b.get(n, 0) for b in others) for n in names}
    tot = sum(med.values())
    return {n: v / tot for n, v in med.items()}, "median", len(per_book)


# ---------------------------------------------------------------- Kalshi

def _f(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def kalshi_games(series):
    out = []
    try:
        data = get_json(f"{K}/events", {"series_ticker": series, "status": "open", "with_nested_markets": "true", "limit": 200}, retries=3)
    except Exception as e:
        log(f"{series}: {e}")
        return out
    for ev in data.get("events") or []:
        mkts = []
        for m in ev.get("markets") or []:
            bid, ask = _f(m.get("yes_bid_dollars")), _f(m.get("yes_ask_dollars"))
            if ask is None and m.get("yes_ask") is not None:
                bid, ask = (m.get("yes_bid") or 0) / 100, m["yes_ask"] / 100
            mkts.append({"ticker": m["ticker"], "name": m.get("yes_sub_title") or "", "bid": bid, "ask": ask})
        out.append({"event": ev.get("event_ticker"), "title": ev.get("title") or "", "markets": mkts})
    return out


def match_game(kg, odds_events, start_lo, start_hi):
    """Odds event whose teams match this Kalshi game's markets, starting inside the window."""
    best, best_s = None, 0.0
    for oe in odds_events:
        t = ts(oe.get("commence_time"))
        if not t or not (start_lo <= t <= start_hi):
            continue
        teams = [oe.get("home_team"), oe.get("away_team")]
        names = [m["name"] for m in kg["markets"] if m["name"].lower() not in ("tie", "draw")]
        if len(names) != 2:
            continue
        a = max(sim(names[0], teams[0]) + sim(names[1], teams[1]), sim(names[0], teams[1]) + sim(names[1], teams[0])) / 2
        if a > best_s:
            best, best_s = oe, a
    return (best, best_s) if best_s >= 0.72 else (None, best_s)


def team_for(kname, fair):
    if kname.lower() in ("tie", "draw"):
        return "Draw" if "Draw" in fair else None
    cand = [(sim(kname, n), n) for n in fair if n != "Draw"]
    s, n = max(cand) if cand else (0, None)
    return n if s >= 0.6 else None


# ---------------------------------------------------------------- scan

def scan():
    key = os.environ.get("ODDS_API_KEY", "").strip()
    if not key:
        log("no ODDS_API_KEY secret yet: skipping the scan (settling still runs)")
        return
    now = now_utc()
    lo, hi = now + dt.timedelta(hours=WINDOW_H[0]), now + dt.timedelta(hours=WINDOW_H[1])
    usage = json.loads(USAGE.read_text()) if USAGE.exists() else {}
    # /events is free: find which sports have games starting in the window
    upcoming = {}
    for sk in SPORTS:
        try:
            evs, _ = odds_get(f"/sports/{sk}/events", {"commenceTimeFrom": lo.strftime("%Y-%m-%dT%H:%M:%SZ"),
                                                         "commenceTimeTo": hi.strftime("%Y-%m-%dT%H:%M:%SZ")}, key)
        except urllib.error.HTTPError as e:
            log(f"{sk} events: HTTP {e.code}")
            continue
        if evs:
            upcoming[sk] = len(evs)
    budget = run_budget(usage.get("remaining"), now)
    log(f"games in window: {upcoming}; credits left {usage.get('remaining')}, this run may spend {budget}")
    seen = {b["ticker"] for b in read_jsonl(BETS)}
    new_bets, scans = [], []
    for sk in sorted(upcoming, key=lambda s: -upcoming[s])[:budget]:
        series, three = SPORTS[sk]
        try:
            odds, left = odds_get(f"/sports/{sk}/odds", {"bookmakers": BOOKS, "markets": "h2h", "oddsFormat": "decimal",
                                                          "commenceTimeFrom": lo.strftime("%Y-%m-%dT%H:%M:%SZ"),
                                                          "commenceTimeTo": hi.strftime("%Y-%m-%dT%H:%M:%SZ")}, key)
        except urllib.error.HTTPError as e:
            log(f"{sk} odds: HTTP {e.code}")
            continue
        if left is not None:
            usage = {"remaining": left, "at": now.isoformat(timespec="minutes")}
        games = kalshi_games(series)
        matched = 0
        for kg in games:
            oe, score = match_game(kg, odds, lo, hi)
            if not oe:
                continue
            fair, src, nbooks = fair_from_books(oe, three)
            if not fair:
                continue
            matched += 1
            start = oe["commence_time"]
            for m in kg["markets"]:
                team = team_for(m["name"], fair)
                if not team or m["ask"] is None or m["bid"] is None or not (0 < m["bid"] < m["ask"] < 1):
                    continue
                if m["ask"] - m["bid"] > MAX_SPREAD:
                    continue
                p = fair[team]
                yes_ask, no_ask = m["ask"], round(1 - m["bid"], 4)
                ey = p - yes_ask - fee_per(yes_ask)
                en = (1 - p) - no_ask - fee_per(no_ask)
                scans.append({"t": now.isoformat(timespec="minutes"), "sport": sk, "ticker": m["ticker"], "fair": round(p, 4),
                              "src": src, "books": nbooks, "bid": m["bid"], "ask": m["ask"], "start": start})
                side, price, edge = ("yes", yes_ask, ey) if ey >= en else ("no", no_ask, en)
                if edge >= EDGE and m["ticker"] not in seen:
                    seen.add(m["ticker"])
                    new_bets.append({"t": now.isoformat(timespec="minutes"), "sport": sk, "event": kg["event"], "ticker": m["ticker"],
                                     "game": kg["title"], "team": m["name"], "side": side, "price": price, "fair": round(p if side == "yes" else 1 - p, 4),
                                     "edge": round(edge, 4), "src": src, "books": nbooks, "start": start, "match": round(score, 2),
                                     "status": "open"})
        log(f"{sk}: {len(odds)} book games, {len(games)} Kalshi games, {matched} matched")
    append_jsonl(SCANS, scans)
    append_jsonl(BETS, new_bets)
    DIR.mkdir(parents=True, exist_ok=True)
    USAGE.write_text(json.dumps(usage))
    log(f"{len(scans)} prices compared, {len(new_bets)} new paper bets")


# ---------------------------------------------------------------- settle

def settle():
    bets = read_jsonl(BETS)
    changed = 0
    for b in bets:
        if b["status"] != "open" or ts(b["start"]) > now_utc() - dt.timedelta(hours=3):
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
        b.update(status="settled", result=res, won=won, contracts=n, cost=round(cost, 2), pnl=round((n if won else 0) - cost, 2))
        changed += 1
    if changed:
        BETS.write_text("".join(json.dumps(b, separators=(",", ":")) + "\n" for b in bets))
    log(f"settled {changed}")


# ---------------------------------------------------------------- report

def stats(rows, worse=0.0):
    """rows: settled bets with price/won. Return per $, profit, t by day, drawdown."""
    if not rows:
        return {"bets": 0}
    pnl, cost, by_day, run, peak, dd, wins = 0.0, 0.0, defaultdict(float), 0.0, 0.0, 0.0, 0
    for b in sorted(rows, key=lambda r: r["start"]):
        price = min(0.99, b["price"] + worse)
        n = max(1, int(STAKE // price))
        c = n * price + taker_fee(n, price, C.FEE_RATE)
        p = (n if b["won"] else 0) - c
        pnl, cost, wins = pnl + p, cost + c, wins + bool(b["won"])
        by_day[b["start"][:10]] += p
        run += p
        peak, dd = max(peak, run), max(dd, peak - run)
    d = list(by_day.values())
    t = statistics.mean(d) / (statistics.stdev(d) / math.sqrt(len(d))) if len(d) > 1 and statistics.stdev(d) > 0 else None
    return {"bets": len(rows), "win_rate": wins / len(rows), "avg_price": statistics.mean(r["price"] for r in rows),
            "roi": pnl / cost if cost else None, "pnl": round(pnl, 2), "t": round(t, 2) if t is not None else None,
            "max_drawdown": round(dd, 2)}


def combos(rows):
    """Pair flagged bets in different games on the same day, in the order flagged."""
    by_day = defaultdict(list)
    for b in sorted(rows, key=lambda r: r["t"]):
        by_day[b["start"][:10]].append(b)
    sep, combo = {"cost": 0.0, "pnl": 0.0, "n": 0}, {"cost": 0.0, "pnl": 0.0, "n": 0, "wins": 0}
    for day in by_day.values():
        pool = list(day)
        while len(pool) >= 2:
            a = pool.pop(0)
            j = next((i for i, x in enumerate(pool) if x["event"] != a["event"]), None)
            if j is None:
                break
            b = pool.pop(j)
            for leg in (a, b):
                sep["cost"] += leg["cost"]
                sep["pnl"] += leg["pnl"]
            price = a["price"] * b["price"]
            n = max(1, int(STAKE // price))
            c = n * price + taker_fee(n, price, C.FEE_RATE)
            won = a["won"] and b["won"]
            combo["cost"] += c
            combo["pnl"] += (n if won else 0) - c
            combo["n"] += 1
            combo["wins"] += won
    return {"pairs": combo["n"], "combo_wins": combo["wins"],
            "combo_roi": combo["pnl"] / combo["cost"] if combo["cost"] else None, "combo_pnl": round(combo["pnl"], 2),
            "separate_roi": sep["pnl"] / sep["cost"] if sep["cost"] else None, "separate_pnl": round(sep["pnl"], 2)}


def verdict(s, s1):
    n = s.get("bets", 0)
    done = n >= JUDGE_BETS or now_utc().date().isoformat() >= JUDGE_DATE
    ok = n and s["roi"] is not None and s["roi"] >= 0.02 and (s1.get("roi") or -1) > 0 and (s.get("t") or 0) >= 2
    if not done:
        return {"pass": None, "text": f"COLLECTING: {n} of {JUDGE_BETS} settled bets (judged at {JUDGE_BETS} or on {JUDGE_DATE})."}
    return {"pass": bool(ok), "text": ("PASS" if ok else "FAIL") + f": {n} bets, {pct(s.get('roi'))} per $, {pct(s1.get('roi'))} at 1c worse, t {s.get('t')}."}


def pct(x):
    return "–" if x is None else f"{x * 100:+.1f}%"


def report():
    bets = read_jsonl(BETS)
    scans = read_jsonl(SCANS)
    done = [b for b in bets if b["status"] == "settled"]
    s, s1 = stats(done), stats(done, 0.01)
    by_sport = [{"sport": k, **stats([b for b in done if b["sport"] == k])} for k in sorted({b["sport"] for b in done})]
    gaps = [abs((x["bid"] + x["ask"]) / 2 - x["fair"]) for x in scans]
    usage = json.loads(USAGE.read_text()) if USAGE.exists() else {}
    out = {"generated_at": now_utc().strftime("%Y-%m-%d %H:%M"), "verdict": verdict(s, s1), "all": s, "worse_1c": s1,
           "by_sport": by_sport, "combos": combos(done), "prices_compared": len(scans),
           "avg_gap": statistics.mean(gaps) if gaps else None, "credits_left": usage.get("remaining"),
           "key_set": bool(os.environ.get("ODDS_API_KEY", "").strip()) or bool(scans),
           "open": [b for b in bets if b["status"] == "open"][-30:],
           "recent": sorted(done, key=lambda b: b["start"], reverse=True)[:30]}
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(out, indent=1))
    log(out["verdict"]["text"])


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("scan", "all"):
        scan()
    if what in ("settle", "all"):
        settle()
    if what in ("report", "all", "scan", "settle"):
        report()


if __name__ == "__main__":
    main()
