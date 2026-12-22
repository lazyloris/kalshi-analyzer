"""Before-the-game price of every leg on the three winning combo tickets the owner sent (12-21).
Runs in GitHub Actions: python -m kalshi_analyzer.backtest.ticket_legs
Price = the leg's last trade before 5 hours ahead of the winner market's final close, which is before tip-off or
kickoff for normal games. The time of that trade is printed.
We can't see when the ticket itself was bought. Price x price x price ignores that legs in one game help each other.
"""
import datetime as dt
import itertools
import time

from .. import config as C
from ..http import get_json
from . import data as D
from . import fav_extra as F

K = C.KALSHI_API
OUT = C.ROOT / "reports" / "ticket_legs.md"
AB = {"GSW": ["GSW", "GS"], "SAS": ["SAS", "SA"], "WAS": ["WAS", "WSH"], "LAC": ["LAC"], "NYK": ["NYK", "NY"]}
S = {"threes": "KXNBA3PT", "points": "KXNBAPTS", "rebounds": "KXNBAREB", "pass yds": "KXNFLPASSYDS", "pass TDs": "KXNFLPASSTDS",
     "rec yds": "KXNFLRECYDS", "catches": "KXNFLREC", "rush yds": "KXNFLRSHYDS", "touchdowns": "KXNFLTD"}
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
]


def markets(event):
    try:
        return get_json(f"{K}/markets", {"event_ticker": event, "limit": 500}, retries=2).get("markets") or []
    except Exception:
        return []


def find_games(lg, a, b, days=45):
    today, out = dt.date(2026, 12, 21), []
    for i in range(days):
        d = today - dt.timedelta(days=i)
        for x, y in itertools.product(AB.get(a, [a]), AB.get(b, [b])):
            for p, q in ((x, y), (y, x)):
                code = f"{d:%y}{d.strftime('%b').upper()}{d:%d}{p}{q}"
                ms = markets(f"KX{lg}GAME-{code}")
                if ms:
                    out.append((code, ms))
    return out


def find_leg(lg, code, games, who, stat, n):
    if stat == "wins":
        return next((m for m in games if m["ticker"].rsplit("-", 1)[1] in AB.get(who, [who])), None)
    ms = [m for m in markets(f"{S[stat]}-{code}") if who in m["ticker"].split("-")[2]]
    return next((m for m in ms if m["ticker"].endswith(f"-{n}")), None)


def price(tk, ts):
    d = get_json(f"{K}/markets/trades", {"ticker": tk, "min_ts": ts - 86400, "max_ts": ts, "limit": 1}, retries=3)
    r = F.trade_rows(d.get("trades") or [])
    return r[-1] if r else None


def run():
    L = ["# Each leg's price before the game", ""]
    for title, tick, groups in TICKETS:
        prod, miss = 1.0, 0
        L += [f"## {title}: ticket priced at {tick * 100:.2f}%", "", "| Game | Leg | Price before the game | Result |", "|---|---|---|---|"]
        for lg, a, b, legs in groups:
            best = None
            for code, gms in find_games(lg, a, b):
                found = [(l, find_leg(lg, code, gms, *l)) for l in legs]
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
