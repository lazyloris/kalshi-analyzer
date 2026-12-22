"""Crypto upside NO, entered later in the day (owner, 12-22, after a +6.5% BTC afternoon lost all three live bets).

python -m kalshi_analyzer.backtest.late_entry      (cache only)

PRE-REGISTERED (written before scoring). Same rule as the paper test (BTC/ETH "above" strikes, YES bid 3-12c, gap 3c or
less, buy NO at the taker price, $30 a bet, fee included), entered 3, 2 or 1 hours before the 5pm ET close instead of 4.
The strikes are picked fresh at each hour, so a later entry bets on strikes closer to the coin's price.
PASS, all of these: 100+ bets; +2% per $ or better; t >= 3.3 with same-day bets as one result (60+ ideas tried so far);
  both halves profitable; still profitable at 1c worse; and safer than the 4h entry: profit / worst drop 1.25x or better.
Reported, not judged: $30 per coin per day shared; no-trend win chance (past moves over the same hours, made symmetric);
  days the coin jumped 3%+ between 1pm and 5pm; days when no strike in the cache reaches 3c or less, because the cache only
  holds strikes within about 4% of the price 8 hours before the close, so jump days can be missing strikes.
The 4h history has been studied many times and the hours overlap, so a pass here only earns a new paper test.
"""
import bisect
import datetime as dt
import math
import statistics
from collections import defaultdict

from .. import config as C
from . import data as D
from . import engine as E
from . import gaps as G
from .payer_scan import bet, day_t

OUT_MD = C.ROOT / "reports" / "late_entry.md"
HOURS = (4, 3, 2, 1)
STAKE = 30.0


def load():
    out, cover = [], defaultdict(lambda: [0, 0])
    for s, prod in (("KXBTCD", "BTC-USD"), ("KXETHD", "ETH-USD")):
        px = {int(k): v for k, v in D._load(f"coinbase_close_{prod}", {}).items()}
        hrs = sorted(px)
        at = lambda ts: E._price_at(px, hrs, ts)
        data = D._load(f"kalshi_{s}", None)
        ladder = defaultdict(list)
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if m and m["strike_type"] == "greater" and m["result"] in ("yes", "no") and m.get("close_time"):
                close = D._ts(m["close_time"])
                if dt.datetime.fromtimestamp(close, G.ET).hour == 17:
                    ladder[close].append((float(m["floor"]), cs, m["result"] == "yes"))
        info = {}
        for close in ladder:
            for h in HOURS:
                a, b = at(close - h * 3600), at(close)
                past = [(at(close - k * 86400 - h * 3600), at(close - k * 86400)) for k in range(1, 31)]
                past = [math.log(y / x) for x, y in past if x and y]
                if a and b and len(past) >= 20:
                    vol = math.sqrt(statistics.fmean(r * r for r in past))
                    info[close, h] = (a, vol, math.log(b / a) / vol, b / a - 1)
        for h in HOURS:
            zs = [v[2] for (c, k), v in info.items() if k == h]
            pool = sorted(zs + [-z for z in zs])
            for close, ms in ladder.items():
                spot, vol, _, _ = info.get((close, h), (None,) * 4)
                jump = (info.get((close, 4)) or (0, 0, 0, None))[3]
                raw = []
                for k, cs, yes in ms:
                    last = [c for c in cs if close - (h + 1) * 3600 <= c[0] <= close - h * 3600]
                    raw.append((k, last[-1][1] if last else None))
                    q = E.quote(cs, close - h * 3600, max_age_h=1)
                    if not q or not 0.03 <= q[0] < 0.12 or q[1] - q[0] > 0.03 + 1e-9:
                        continue
                    fair = None
                    if spot:
                        z = math.log(k / spot) / vol
                        fair = 1 - (len(pool) - bisect.bisect_right(pool, z)) / len(pool)
                    out.append({"h": h, "coin": s, "date": G.iso(close), "price": 1 - q[0], "won": not yes, "fair": fair,
                                "jump": jump, "dist": k / spot - 1 if spot else None})
                top = max(raw)
                cover[h][0] += 1
                cover[h][1] += top[1] is not None and top[1] > 0.03
    return out, cover


def trades(cs, worse=0.0, shared=False):
    n = defaultdict(int)
    for c in cs:
        n[c["coin"], c["date"]] += 1
    return [{**bet(c["price"], c["won"], STAKE / n[c["coin"], c["date"]] if shared else STAKE, worse), "date": c["date"]} for c in cs]


def stats(name, cs, **kw):
    ts = trades(cs, **kw)
    s = G.summarize(name, "$30 bets", ts)
    day = defaultdict(float)
    for t in ts:
        day[t["date"]] += t["pnl"]
    s.update(t=day_t(ts), losses=sum(not t["won"] for t in ts), worst_day=min(day.values()), ratio=s["pnl"] / (s["max_drawdown"] or 1))
    return s, ts


def run():
    cs, cover = load()
    by = {h: [c for c in cs if c["h"] == h] for h in HOURS}
    res = {h: stats(f"Enter {h}h before the close" + (" (now)" if h == 4 else ""), by[h]) for h in HOURS}
    base = res[4][0]
    L = ["# Crypto upside NO: enter later?", "", "Rules and pass bar fixed in `late_entry.py` before scoring. $30 taker bets, fees included.", "",
         "| Hours before close | Bets | Losses | Per 100 | Break-even per 100 | Per $ | t | 1c worse | Profit | Worst drop | Worst day | 1st half | 2nd half | Result |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    ok = {}
    for h, (s, ts) in res.items():
        w = stats("", by[h], worse=0.01)[0]
        ok[h] = (h != 4 and s["trades"] >= 100 and s["roi"] >= 0.02 and (s["t"] or 0) >= 3.3 and min(s["first_half"], s["second_half"]) > 0
                 and w["roi"] > 0 and s["ratio"] >= 1.25 * base["ratio"])
        even = 100 * (1 - sum(t["cost"] for t in ts) / sum(max(1, math.floor(STAKE / t["price"])) for t in ts))
        L.append(f"| {h} | {s['trades']} | {s['losses']} | {100 * s['losses'] / s['trades']:.1f} | {even:.1f} | {G.pct(s['roi'])} | {s['t']} | {G.pct(w['roi'])} | "
                 f"{G.money(s['pnl'])} | {G.money(s['max_drawdown'])} | {G.money(s['worst_day'])} | {G.money(s['first_half'])} | {G.money(s['second_half'])} | "
                 f"{'now' if h == 4 else 'PASS' if ok[h] else 'FAIL'} |")
    L += ["", "## Not judged: extra checks", "", "| Hours | Shared $30 per coin: per $ | worst drop | worst day | No-trend per $ | Strike above price | Bets on 3%+ jump days | losses | profit | Days cache may miss strikes |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    for h in HOURS:
        sh = stats("", by[h], shared=True)[0]
        f = [c for c in by[h] if c["fair"] is not None]
        cost = pay = 0.0
        for c in f:
            b = bet(c["price"], True, STAKE)
            cost, pay = cost + b["cost"], pay + (b["pnl"] + b["cost"]) * c["fair"]
        j = [c for c in by[h] if (c["jump"] or 0) >= 0.03]
        L.append(f"| {h} | {G.pct(sh['roi'])} | {G.money(sh['max_drawdown'])} | {G.money(sh['worst_day'])} | {G.pct(pay / cost - 1)} | "
                 f"{statistics.median(c['dist'] for c in f) * 100:.1f}% | {len(j)} | {sum(not c['won'] for c in j)} | {G.money(sum(t['pnl'] for t in trades(j)))} | "
                 f"{cover[h][1]} of {cover[h][0]} |")
    lost = {h: {(c["coin"], c["date"]) for c in by[h] if not c["won"]} for h in HOURS}
    L += ["", "Coin-days the 4h entry lost: " + str(len(lost[4])) + ". Of those, also lost at " +
          ", ".join(f"{h}h: {len(lost[4] & lost[h])}" for h in (3, 2, 1)) + ". New losing coin-days at " +
          ", ".join(f"{h}h: {len(lost[h] - lost[4])}" for h in (3, 2, 1)) + "."]
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    passed = [h for h in HOURS if ok[h]]
    G.write({"late_entry": G.book("Crypto upside NO: enter later in the day", [res[h][0] for h in sorted(HOURS, key=lambda h: (not ok[h], h != 4, -h))],
                                  f"PASS on past data, needs its own paper test: {', '.join(f'{h}h' for h in passed)}." if passed
                                  else "FAIL: no later entry met the bar.", res[4][1], bool(passed))})


if __name__ == "__main__":
    run()
