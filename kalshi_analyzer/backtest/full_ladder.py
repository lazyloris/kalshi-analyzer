"""Fill the holes in the Crypto upside NO history. Runs in GitHub Actions: python -m kalshi_analyzer.backtest.full_ladder

Why (found 12-22): the cached price history only holds strikes within 4% of the coin's price 8 hours before the close.
On days the coin moved a lot, the strikes the rule would have bet on are often missing: of 12 coin-days with a 3%+
jump after 1pm ET, only 1 has a bet, against 45% of normal days. Those are the days upside NO loses, so the old
backtests look better than they should. This fetches every missing 5pm strike from the price up to 8% above it,
plus the days since 12-16, and saves the quotes 4, 3, 2 and 1 hours before each close.
"""
import datetime as dt
import gzip
import json
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from . import data as D
from . import engine as E
from . import gaps as G

OUT = C.ROOT / "reports" / "upside_full_ladder.json.gz"
HOURS = (4, 3, 2, 1)
COINS = {"KXBTCD": "BTC-USD", "KXETHD": "ETH-USD"}


def run(budget=100 * 60):
    stop = time.time() + budget
    rows, spots, missed = [], {}, 0
    today = dt.date.today()
    for s, prod in COINS.items():
        px = D.coinbase_hourly(prod, dt.date(2025, 2, 1), today) or {}
        px = {int(k): v for k, v in px.items()}
        hrs = sorted(px)
        d = D._load(f"kalshi_{s}", None)
        markets, candles = d["markets"], d["candles"]
        for i in range(8):
            ev = f"{s}-{(today - dt.timedelta(days=i)).strftime('%y%b%d').upper()}17"
            for m in D.settled_markets(event_ticker=ev):
                markets.setdefault(m["ticker"], m)
        todo, keep = [], []
        for t, m in markets.items():
            if m["strike_type"] != "greater" or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            if dt.datetime.fromtimestamp(close, G.ET).hour != 17:
                continue
            at = [E._price_at(px, hrs, close - h * 3600) for h in (*HOURS, 0)]
            if not all(at[:4]):
                continue
            spots[f"{s}|{close}"] = at
            if min(at[:4]) * 0.995 <= float(m["floor"]) <= max(at[:4]) * 1.08:
                keep.append(m)
                if t not in candles:
                    todo.append(m)
        # newest and biggest-jump days first, so a cut-off run still answers the question
        jump = lambda m: -(lambda a: (a[4] or a[3]) / a[0])(spots[f"{s}|{D._ts(m['close_time'])}"])
        todo.sort(key=jump)
        D.log(f"{s}: {len(keep)} strikes wanted, {len(todo)} to fetch, prices to {G.iso(hrs[-1])}")

        def job(m):
            if time.time() > stop:
                return m["ticker"], None
            try:
                return m["ticker"], D.candles(s, m, hours_before=10)
            except Exception as e:
                D.log(f"  {m['ticker']}: {e}")
                return m["ticker"], None

        with ThreadPoolExecutor(8) as ex:
            for i, (t, cs) in enumerate(ex.map(job, todo)):
                if cs is None:
                    missed += 1
                else:
                    candles[t] = cs
                if i % 500 == 0:
                    D.log(f"  {s}: {i}/{len(todo)}")
        for m in keep:
            cs = candles.get(m["ticker"])
            if cs is None:
                continue
            close = D._ts(m["close_time"])
            q = [E.quote(cs, close - h * 3600, max_age_h=1) for h in HOURS]
            if any(q):
                rows.append([s, close, float(m["floor"]), int(m["result"] == "yes"), [[round(x[0], 4), round(x[1], 4)] if x else None for x in q]])
    OUT.write_bytes(gzip.compress(json.dumps({"hours": HOURS, "not_fetched": missed, "spots": spots, "rows": rows}, separators=(",", ":")).encode()))
    D.log(f"saved {len(rows)} strikes, {missed} not fetched")


if __name__ == "__main__":
    run()
