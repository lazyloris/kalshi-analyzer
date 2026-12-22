"""Before-the-game price of every leg on the combo tickets the owner sent (12-21):
three winners, then three losers from the same trader.
Runs in GitHub Actions: python -m kalshi_analyzer.backtest.ticket_legs
Price = the leg's last trade before 5 hours ahead of the winner market's final close, which is before tip-off or
kickoff for normal games. The time of that trade is printed.
We can't see when the ticket itself was bought. Price x price x price ignores that legs in one game help each other.
"""
import itertools
import re
import time

from .. import config as C
from ..http import get_json
from . import data as D
from . import fav_extra as F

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


def price(tk, ts):
    d = get_json(f"{K}/markets/trades", {"ticker": tk, "min_ts": ts - 86400, "max_ts": ts, "limit": 1}, retries=3)
    r = F.trade_rows(d.get("trades") or [])
    return r[-1] if r else None


def run():
    games = {lg: list_games(lg) for lg in ("NBA", "NFL")}
    D.log(f"{ {k: len(v) for k, v in games.items()} } games, e.g. {list(games['NFL'])[:3]}")
    L = ["# Each leg's price before the game", ""]
    for title, tick, groups in TICKETS:
        prod, miss = 1.0, 0
        L += [f"## {title}: ticket priced at {tick * 100:.2f}%", "", "| Game | Leg | Price before the game | Result |", "|---|---|---|---|"]
        for lg, a, b, legs in groups:
            best = None
            for code, gms in find_games(games[lg], a, b):
                found = [(l, find_leg(code, gms, *l)) for l in legs]
                wins = sum(1 for _, m in found if m and m.get("result") == "yes")
                D.log(f"{code}: {wins}/{len(legs)} legs hit, found {sum(m is not None for _, m in found)}")
                if best is None or wins > best[0]:
                    best = (wins, code, gms, found)
            if not best:
                L.append(f"| {a} v {b} | game not found | | |")
                miss += len(legs)
                continue
            _, code, gms, found = best
            ts = max(D._ts(m["close_time"]) for m in gms) - 5 * 3600
            for (who, stat, n), m in found:
                p = price(m["ticker"], ts) if m else None
                if p:
                    prod *= p[1]
                else:
                    miss += 1
                when = time.strftime("%m-%d %H:%M UTC", time.gmtime(p[0])) if p else ""
                L.append(f"| {code} | {who.title()} {stat} {str(n) + '+' if n else ''} | {f'{p[1] * 100:.0f}% ({when})' if p else 'no price'} | {m.get('result') if m else '?'} |")
        L += ["", f"Legs multiplied: {prod * 100:.3f}% (1 in {1 / prod:,.0f}), {miss} legs without a price. Ticket price: {tick * 100:.2f}% (1 in {1 / tick:,.0f}).", ""]
    OUT.write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    run()
