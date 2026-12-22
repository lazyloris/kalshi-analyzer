"""Before-the-game price of every leg on the combo tickets the owner sent (12-21):
three winners, then three losers from the same trader.
Runs in GitHub Actions: python -m kalshi_analyzer.backtest.ticket_legs
Price = middle of the buy and sell quotes about 5 hours before the game's market closed, which is before the start.
We can't see when a ticket was bought, so we also follow the quotes through the game and note when they could fit its price.
"""
import itertools
import math
import re
import time
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from . import data as D

K = C.KALSHI_API
OUT = C.ROOT / "reports" / "ticket_legs.md"
AB = {"GSW": ["GSW", "GS"], "SAS": ["SAS", "SA"], "WAS": ["WAS", "WSH"], "LAC": ["LAC"], "NYK": ["NYK", "NY"]}
S = {"threes": "KXNBA3PT", "points": "KXNBAPTS", "rebounds": "KXNBAREB", "pass yds": "KXNFLPASSYDS", "pass TDs": "KXNFLPASSTDS",
     "rec yds": "KXNFLRECYDS", "catches": "KXNFLREC", "rush yds": "KXNFLRSHYDS", "touchdowns": "KXNFLTD",
     "total points": "KXNFLTOTAL"}
TICKETS = [
    ("$1,436 to win $186,916 (the 15 legs visible in the picture)", 1435.64 / 186915.88, [
        ("NBA", "DAL", "PHI", [("MAXEY", "threes", 3), ("ALDAMA", "points", 20), ("EMBIID", "points", 30), ("FLAGG", "rebounds", 10), ("ALDAMA", "rebounds", 6), ("EDGECOMBE", "rebounds", 4)]),
        ("NBA", "POR", "IND", [("AVDIJA", "rebounds", 10)]),
        ("NFL", "SF", "LAC", [("SF", "wins", 0), ("HERBERT", "pass yds", 175), ("PURDY", "pass yds", 250), ("NJOKU", "rec yds", 40), ("MCCAFFREY", "rec yds", 80),
                              ("SAMUEL", "rec yds", 20), ("EVANS", "rec yds", 60), ("KITTLE", "touchdowns", 1)])]),
    ("$1,942 to win $18,267", 1941.75 / 18266.66, [
        ("NBA", "WAS", "BOS", [("BOS", "wins", 0), ("TATUM", "points", 20), ("DAVIS", "rebounds", 6)]),
        ("NBA", "CLE", "ORL", [("MITCHELL", "points", 15), ("HARDEN", "points", 10), ("BANE", "points", 15)]),
        ("NBA", "GSW", "IND", [("IND", "wins", 0)]),
        ("NBA", "SAS", "TOR", [("SAS", "wins", 0), ("WEMBANYAMA", "points", 25), ("WEMBANYAMA", "rebounds", 10)])]),
    ("$2,498 to win $47,801", 2498.18 / 47801.14, [
        ("NFL", "BUF", "GB", [("ALLEN", "pass TDs", 2), ("ALLEN", "pass yds", 150), ("KINCAID", "catches", 3), ("SHAKIR", "catches", 3), ("WATSON", "catches", 3), ("KRAFT", "catches", 2),
                              ("KINCAID", "rec yds", 10), ("WATSON", "rec yds", 30), ("ALLEN", "rush yds", 10), ("COOK", "rush yds", 60), ("JACOBS", "rush yds", 30), ("JACOBS", "touchdowns", 1)])]),
    ("LOST: $978 to win $132,472", 977.60 / 132471.62, [
        ("NFL", "SEA", "PHI", [("SEA", "wins", 0), ("DARNOLD", "pass TDs", 2), ("SMITH-NJIGBA", "catches", 6), ("KUPP", "rec yds", 15), ("SMITH-NJIGBA", "rec yds", 70),
                               ("CHARBONNET", "touchdowns", 1), ("OVER", "total points", 35)]),
        ("NBA", "CHI", "DAL", [("FLAGG", "points", 25)]),
        ("NFL", "CHI", "BUF", [("BUF", "wins", 0), ("JOSH ALLEN", "pass TDs", 2), ("SHAKIR", "rec yds", 40), ("BURDEN", "rec yds", 40), ("COOK", "rush yds", 70),
                               ("ODUNZE", "touchdowns", 1), ("OVER", "total points", 50)])]),
    ("LOST: $6,315 to win $195,783", 6314.65 / 195783.13, [
        ("NFL", "SF", "LAC", [("SF", "wins", 0), ("PURDY", "pass TDs", 2), ("PURDY", "pass yds", 200), ("MCCONKEY", "catches", 3), ("MCCAFFREY", "catches", 2), ("KITTLE", "catches", 3),
                              ("KEENAN ALLEN", "catches", 2), ("MCCONKEY", "rec yds", 50), ("MCCAFFREY", "rec yds", 20), ("SAMUEL", "rec yds", 25), ("KITTLE", "rec yds", 30),
                              ("HAMPTON", "rush yds", 40), ("PURDY", "rush yds", 10), ("MCCAFFREY", "rush yds", 50), ("BLACK", "rush yds", 15)]),
        ("NFL", "SEA", "PHI", [("SEA", "wins", 0)]), ("NFL", "MIA", "GB", [("GB", "wins", 0)])]),
    ("LOST: $1,472 to win $73,529 (9 of 10 hit)", 1472.28 / 73529.41, [
        ("NFL", "SF", "LAC", [("SF", "wins", 0), ("HERBERT", "pass yds", 200), ("NJOKU", "catches", 3), ("MCCAFFREY", "catches", 4), ("EVANS", "catches", 3), ("NJOKU", "rec yds", 40),
                              ("MCCONKEY", "rec yds", 50), ("JOHNSTON", "rec yds", 40), ("MCCAFFREY", "rec yds", 30), ("SAMUEL", "rec yds", 40)])]),
]


def markets(event):
    try:
        return get_json(f"{K}/markets", {"event_ticker": event, "limit": 500}, retries=2).get("markets") or []
    except Exception:
        return []


def list_games(lg):
    """{game code: winner markets} for every game that closed in the last 45 days."""
    out, cursor, now = {}, None, int(time.time())
    while True:
        p = {"series_ticker": f"KX{lg}GAME", "min_close_ts": now - 45 * 86400, "max_close_ts": now, "limit": 1000}
        d = get_json(f"{K}/markets", {**p, **({"cursor": cursor} if cursor else {})}, retries=5, timeout=40)
        for m in d.get("markets") or []:
            out.setdefault(m["event_ticker"].split("-", 1)[1], []).append(m)
        cursor = d.get("cursor")
        if not cursor or not d.get("markets"):
            return out


def find_games(games, a, b):
    pairs = {p + q for x, y in itertools.product(AB.get(a, [a]), AB.get(b, [b])) for p, q in ((x, y), (y, x))}
    return [(code, ms) for code, ms in games.items() if re.sub(r"^\d\d[A-Z]{3}\d\d(\d{4})?", "", code) in pairs]


def letters(text):
    return re.sub(r"[^A-Z]", "", text.upper())


def find_leg(code, games, who, stat, n):
    if stat == "wins":
        return next((m for m in games if m["ticker"].rsplit("-", 1)[1] in AB.get(who, [who])), None)
    for m in markets(f"{S[stat]}-{code}"):
        text = letters(" ".join(m.get(k) or "" for k in ("title", "yes_sub_title", "ticker")))
        fs = m.get("floor_strike")
        hit = float(fs) in (n - 0.5, float(n)) if fs is not None else m["ticker"].endswith(f"-{n}")
        if hit and (who == "OVER" or letters(who) in text):
            return m
    return None


def minutes(m, start, end):
    """[ts, bid, ask, vol] every minute the quotes moved, from start to end."""
    s = m["ticker"].split("-")[0]
    p = {"start_ts": start, "end_ts": end, "period_interval": 1}
    for u in (f"{K}/series/{s}/markets/{m['ticker']}/candlesticks", f"{K}/historical/markets/{m['ticker']}/candlesticks"):
        try:
            got = D._parse_candles(get_json(u, p, retries=4, timeout=40))
            if got:
                return got
        except Exception as e:
            D.log(f"{m['ticker']}: {e}")
    return []


def quote(leg, ts):
    """(middle of buy and sell price, gap between them) at ts; 1 or 0 once the leg is decided."""
    if ts >= D._ts(leg["m"]["close_time"]):
        return (0.999 if leg["m"].get("result") == "yes" else 0.001), 0
    rows = [r for r in leg["c"] if r[0] <= ts and r[1] is not None and r[2] is not None]
    if not rows:
        return None
    _, bid, ask, _ = rows[-1]
    return (bid + ask) / 2, ask - bid


def at(legs, ts):
    """(legs multiplied, the most the combo could be worth however the legs in one game are linked, legs without a quote)."""
    prod, tight, miss = 1.0, {}, 0
    for g in legs:
        q = quote(g, ts)
        if not q:
            miss += 1
            continue
        prod *= q[0]
        tight[g["code"]] = min(tight.get(g["code"], 1.0), q[0])
    return prod, math.prod(tight.values()), miss


def clock(ts):
    return time.strftime("%b %d %-I:%M %p AZ", time.gmtime(ts - 7 * 3600))


def run():
    games = {lg: list_games(lg) for lg in ("NBA", "NFL")}
    D.log(f"{ {k: len(v) for k, v in games.items()} } games, e.g. {list(games['NFL'])[:3]}")
    L = ["# Each leg's price before the game", "", "Price = middle of the buy and sell quotes about 5 hours before the game's market closed (before the start).",
         "Ceiling = the most the combo could be worth, however strongly legs in the same game move together. If the ticket cost more than that,",
         "it was bought later, or the quotes were off.", ""]
    for title, tick, groups in TICKETS:
        legs, lost = [], 0
        for lg, a, b, want in groups:
            best = None
            for code, gms in find_games(games[lg], a, b):
                found = [(l, find_leg(code, gms, *l)) for l in want]
                wins = sum(1 for _, m in found if m and m.get("result") == "yes")
                if best is None or wins > best[0]:
                    best = (wins, code, gms, found)
            if not best:
                lost += len(want)
                continue
            pre = max(D._ts(m["close_time"]) for m in best[2]) - 5 * 3600
            lost += sum(m is None for _, m in best[3])
            legs += [{"code": best[1], "pre": pre, "name": f"{w.title()} {st} {str(n) + '+' if n else ''}", "m": m} for (w, st, n), m in best[3] if m]
        start, end = min(g["pre"] for g in legs) - 3 * 3600, max(D._ts(g["m"]["close_time"]) for g in legs)
        end = min(end, start + 72 * 3600)
        with ThreadPoolExecutor(4) as ex:
            for g, c in zip(legs, ex.map(lambda g: minutes(g["m"], start, end), legs)):
                g["c"] = c
        L += [f"## {title}: ticket priced at {tick * 100:.2f}%", "", "| Game | Leg | Before the game | Buy-sell gap | Result |", "|---|---|---|---|---|"]
        prod, tight = 1.0, {}
        for g in legs:
            q = quote(g, g["pre"])
            if q:
                prod *= q[0]
                tight[g["code"]] = min(tight.get(g["code"], 1.0), q[0])
            L.append(f"| {g['code']} | {g['name']} | {f'{q[0] * 100:.0f}% | {q[1] * 100:.0f}c' if q else 'no quote | '} | {g['m'].get('result')} |")
        L += ["", f"Before every game: legs multiplied {prod * 100:.4f}% (1 in {1 / prod:,.0f}), ceiling {math.prod(tight.values()) * 100:.2f}%, legs not found {lost}. "
              f"Ticket {tick * 100:.2f}% (1 in {1 / tick:,.0f}).", ""]
        t0 = min(g["pre"] for g in legs)
        grid = [(t, *at(legs, t)) for t in range(t0, end, 300)]
        for label, i in (("ceiling", 2), ("legs multiplied", 1)):
            hit = next((r for r in grid if r[i] >= tick), None)
            L.append(f"First time the {label} reached the ticket price: {clock(hit[0]) if hit else 'never'}.  ")
        L += ["", "| Time | Legs multiplied | Ceiling | Legs without a quote |", "|---|---|---|---|"]
        L += [f"| {clock(t)} | {x * 100:.4f}% | {c * 100:.2f}% | {n} |" for t, x, c, n in grid[::6][:20]] + [""]
    OUT.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    run()
