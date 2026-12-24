"""Crypto upside NO, entered later in the day (owner, 12-22, after a +6.5% BTC afternoon lost all three live bets).

python -m kalshi_analyzer.backtest.late_entry      (cache only)

PRE-REGISTERED (written before scoring). Same rule as the paper test (BTC/ETH "above" strikes, YES bid 3-12c, gap 3c or
less, buy NO at the taker price, $30 a bet, fee included), entered 3, 2 or 1 hours before the 5pm ET close instead of 4.
The strikes are picked fresh at each hour, so a later entry bets on strikes closer to the coin's price.
PASS, all of these: 100+ bets; +2% per $ or better; t >= 3.3 with same-day bets as one result (60+ ideas tried so far);
  both halves profitable; still profitable at 1c worse; and safer than the 4h entry: profit / worst drop 1.25x or better.
Reported, not judged: $30 per coin per day shared; no-trend win chance (past moves over the same hours, made symmetric);
  days the coin jumped 3%+ between 1pm and 5pm.
RERUN 12-22 on the complete history from full_ladder.py, same rules and bar. The first run used a cache that lacked the
strikes to bet on for most jump days (bets on 1 of 12), so it flattered every entry time.
The 4h history has been studied many times and the hours overlap, so a pass here only earns a new paper test.
"""
import bisect
import gzip
import json
import math
import statistics
from collections import defaultdict

from .. import config as C
from . import gaps as G
from .payer_scan import bet, day_t

OUT_MD = C.ROOT / "reports" / "late_entry.md"
FULL = C.ROOT / "reports" / "upside_full_ladder.json.gz"
HOURS = (4, 3, 2, 1)
STAKE = 30.0


def moves(spots):
    """{(coin, close, hour): (price then, usual move size, move in those units)} plus the no-trend pool per hour."""
    info, pools = {}, {}
    for h in HOURS:
        zs = []
        for coin in ("KXBTCD", "KXETHD"):
            days = sorted(c for s, c in spots if s == coin)
            past = []
            for close in days:
                a, b = spots[coin, close][HOURS.index(h)], spots[coin, close][4]
                if a and b and len(past) >= 20:
                    vol = math.sqrt(statistics.fmean(r * r for r in past[-30:]))
                    z = math.log(b / a) / vol
                    info[coin, close, h] = (a, vol)
                    zs.append(z)
                if a and b:
                    past.append(math.log(b / a))
        pools[h] = sorted(zs + [-z for z in zs])
    return info, pools


def load():
    """Complete strike history (full_ladder.py). The first version used the cache, which lacked strikes on jump days."""
    d = json.loads(gzip.decompress(FULL.read_bytes()))
    spots = {(k.split("|")[0], int(k.split("|")[1])): v for k, v in d["spots"].items()}
    info, pools = moves(spots)
    out, days = [], defaultdict(set)
    for coin, close, k, yes, qs in d["rows"]:
        at = spots[coin, close]
        jump = at[4] / at[0] - 1 if at[4] else None
        for h, q in zip(d["hours"], qs):
            if not q:
                continue
            days[h].add((coin, close))
            if not 0.03 <= q[0] < 0.12 or q[1] - q[0] > 0.03 + 1e-9:
                continue
            i, fair = info.get((coin, close, h)), None
            if i:
                z = math.log(k / i[0]) / i[1]
                fair = 1 - (len(pools[h]) - bisect.bisect_right(pools[h], z)) / len(pools[h])
            out.append({"h": h, "coin": coin, "date": G.iso(close), "price": 1 - q[0], "won": not yes, "fair": fair,
                        "jump": jump, "k": k, "dist": k / at[HOURS.index(h)] - 1})
    big = {c for c, v in spots.items() if v[4] and v[4] / v[0] - 1 >= 0.03}
    cover = {h: (len(big), len({(c["coin"], c["date"]) for c in out if c["h"] == h and (c["jump"] or 0) >= 0.03}), len(days[h])) for h in HOURS}
    print(f"{d['not_fetched']} strikes could not be fetched; {len(spots)} coin-days, {len(big)} with a 3%+ jump")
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
    L += ["", "## Not judged: extra checks", "", "| Hours | Shared $30 per coin: per $ | worst drop | worst day | No-trend per $ | Strike above price | Bets on 3%+ jump days | losses | profit | 3%+ jump coin-days with a bet |",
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
    best = {}
    for c in by[4]:
        key = (c["coin"], c["date"])
        if key not in best or c["k"] > best[key]["k"]:
            best[key] = c
    one = stats("", list(best.values()))[0]
    L += ["", f"Highest strike per coin per day at 4h: {one['trades']} bets, {one['losses']} losses, {G.pct(one['roi'])}/$, t {one['t']}, "
          f"worst drop {G.money(one['max_drawdown'])}, worst day {G.money(one['worst_day'])}."]
    yr = defaultdict(lambda: [0, 0, 0.0, 0.0])
    for c, t in zip(by[4], res[4][1]):
        y = yr[c["date"][:4] + (" H1" if c["date"][5:7] < "07" else " H2")]
        y[0] += 1; y[1] += not c["won"]; y[2] += t["pnl"]; y[3] += t["cost"]
    L += ["", "4h by half year: " + "; ".join(f"{k}: {v[0]} bets, {v[1]} losses, {G.pct(v[2] / v[3])}/$" for k, v in sorted(yr.items())) + "."]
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
