"""Owner's idea (12-20): ride whichever strategy is winning until it loses, then switch to another
while the loser sits out a cooldown. Compared with sticking to Crypto upside NO alone and with
running every strategy side by side. Uses only the backtest cache (no Kalshi calls), so it runs
anywhere the release tar is extracted.

python -m kalshi_analyzer.backtest.switching

PRE-REGISTERED (written before any scoring, 2026-12-20):
  Books (each a flat $10 taker bet per trade, held to the 5pm ET settle):
    upside   - Crypto upside NO: BTC+ETH above-strikes, YES bid 3-12c, spread <= 3c, 4h before close
    btc_fav  - Bitcoin favorites: YES ask 75-88c or 93-96c, spread <= 5c, 4h before close
    btc_model, eth_model - lognormal model with volatility x0.5, 8c edge, 4h before close
  SWITCH rule: each day, the active book is the one with the best trailing-30-day profit per $
    (only trades settled before that day; a book needs 5+ trades in the window to rank, ties go to
    upside). We keep the active book until it has a losing trade; then it sits out COOLDOWN days
    and we move to the best-ranked book not cooling down. If every book is cooling, we sit out.
  UPSIDE_FIRST rule: trade upside; while upside is cooling down after a loss, trade the best other book.
  PARALLEL: trade every book every day.
  Primary test = SWITCH with a 7-day cooldown (3 and 14 days shown as context only).
  PASS if, against upside alone over the same days: higher profit per $, a worst drawdown no
  bigger, and at least as much profit in BOTH halves of the period.
"""
import datetime as dt
import json
import math
from collections import defaultdict

from .. import config as C
from ..model import taker_fee
from . import data as D
from . import engine as E
from . import fav_extra as F
from . import gaps as G
from . import round5 as R5

OUT_MD = C.ROOT / "reports" / "switching.md"
OUT_JSON = C.DASHBOARD_DATA / "switching.json"
STAKE = 10.0
WINDOW = 30
MIN_RANK_TRADES = 5
PRIMARY_COOLDOWN = 7
COOLDOWNS = (3, 7, 14)
ORDER = ("upside", "btc_fav", "btc_model", "eth_model")


def _day(ts):
    return dt.datetime.fromtimestamp(ts, G.ET).date().isoformat()


def _bet(price, won):
    n = max(1, math.floor(STAKE / price))
    cost = n * price + taker_fee(n, price, C.FEE_RATE)
    return round(cost, 4), round((n if won else 0) - cost, 4)


def book_trades():
    books = defaultdict(list)
    for c in R5.upside_candidates():
        cost, pnl = _bet(1 - c["bid"], not c["won_yes"])
        books["upside"].append({"day": _day(c["close"]), "cost": cost, "pnl": pnl, "price": 1 - c["bid"]})
    btc = D._load("kalshi_KXBTCD", None)
    for c in F.candidates(btc, hours=(4,)):
        if dt.datetime.fromtimestamp(c["close"], G.ET).hour != 17:
            continue
        cost, pnl = _bet(c["ask"], c["won"])
        books["btc_fav"].append({"day": _day(c["close"]), "cost": cost, "pnl": pnl, "price": c["ask"]})
    picker = E.edge_picker(lambda e, m: E.p_crypto(e, m, 0.5))
    for name, series, product in (("btc_model", "KXBTCD", "BTC-USD"), ("eth_model", "KXETHD", "ETH-USD")):
        data = D._load(f"kalshi_{series}", None)
        prices = {int(k): v for k, v in D._load(f"coinbase_close_{product}", {}).items()}
        evs = E.crypto_events(series, data, prices, entries=((4, "4h before"),))
        for t in E.simulate(evs, picker):
            books[name].append({"day": _day(t["ts"] + 4 * 3600), "cost": t["cost"], "pnl": t["pnl"], "price": t["price"]})
    return books


def by_day(books, start, end):
    out = {b: defaultdict(list) for b in ORDER}
    for b, ts in books.items():
        for t in ts:
            if start <= t["day"] <= end:
                out[b][t["day"]].append(t)
    return out


def days_between(start, end):
    d, e = dt.date.fromisoformat(start), dt.date.fromisoformat(end)
    while d <= e:
        yield d.isoformat()
        d += dt.timedelta(days=1)


def _rank(daily, day, cooling):
    lo = (dt.date.fromisoformat(day) - dt.timedelta(days=WINDOW)).isoformat()
    scores = []
    for i, b in enumerate(ORDER):
        if b in cooling:
            continue
        ts = [t for d, xs in daily[b].items() if lo <= d < day for t in xs]
        if len(ts) < MIN_RANK_TRADES:
            score = -1e9
        else:
            score = sum(t["pnl"] for t in ts) / sum(t["cost"] for t in ts)
        scores.append((-score, i, b))
    scores.sort()
    return scores[0][2] if scores else None


def simulate(daily, days, rule, cooldown=PRIMARY_COOLDOWN):
    """Returns the list of trades taken, each tagged with its day and book."""
    taken, cool_until, active = [], {}, None
    for day in days:
        cooling = {b for b, u in cool_until.items() if day < u}
        if rule == "upside":
            picks = ["upside"]
        elif rule == "parallel":
            picks = list(ORDER)
        elif rule == "upside_first":
            picks = ["upside"] if "upside" not in cooling else [_rank(daily, day, cooling | {"upside"})]
        else:  # switch
            if active is None or active in cooling:
                active = _rank(daily, day, cooling)
            picks = [active]
        for b in picks:
            if b is None:
                continue
            ts = daily[b].get(day, [])
            taken.extend({**t, "book": b} for t in ts)
            if rule in ("switch", "upside_first") and any(t["pnl"] < 0 for t in ts):
                cool_until[b] = (dt.date.fromisoformat(day) + dt.timedelta(days=cooldown + 1)).isoformat()
                if rule == "switch":
                    active = None
    return taken


def stats(taken, days):
    staked = sum(t["cost"] for t in taken)
    pnl = sum(t["pnl"] for t in taken)
    eq = peak = dd = 0.0
    per = defaultdict(float)
    for t in taken:
        per[t["day"]] += t["pnl"]
    for d in days:
        eq += per.get(d, 0.0)
        peak = max(peak, eq)
        dd = max(dd, peak - eq)
    mid = days[len(days) // 2]
    h1 = sum(t["pnl"] for t in taken if t["day"] < mid)
    books = defaultdict(int)
    for t in taken:
        books[t["book"]] += 1
    return {"trades": len(taken), "losses": sum(t["pnl"] < 0 for t in taken), "staked": round(staked, 2),
            "pnl": round(pnl, 2), "roi": round(pnl / staked, 4) if staked else None, "max_dd": round(dd, 2),
            "half1": round(h1, 2), "half2": round(pnl - h1, 2), "books": dict(books)}


def run():
    books = book_trades()
    start = max(min(t["day"] for t in books[b]) for b in ORDER)
    end = min(max(t["day"] for t in books[b]) for b in ORDER)
    days = list(days_between(start, end))
    daily = by_day(books, start, end)
    plans = [("Stick with Crypto upside NO", "upside", None)]
    plans += [(f"Switch to the winner, {c}-day cooldown", "switch", c) for c in COOLDOWNS]
    plans += [(f"Upside first, others during its {c}-day cooldown", "upside_first", c) for c in COOLDOWNS]
    plans += [("All strategies side by side", "parallel", None)]
    rows, page = [], []
    for name, rule, c in plans:
        taken = simulate(daily, days, rule, c or PRIMARY_COOLDOWN)
        rows.append((name, rule, c, stats(taken, days)))
        page.append(G.summarize(name, ", ".join(f"{b} {n}" for b, n in stats(taken, days)["books"].items()),
                                [{**t, "date": t["day"], "won": t["pnl"] > 0} for t in taken]))
    solo = {b: stats([{**t, "book": b} for d in days for t in daily[b].get(d, [])], days) for b in ORDER}
    base = rows[0][3]
    prim = next(r[3] for r in rows if r[1] == "switch" and r[2] == PRIMARY_COOLDOWN)
    checks = {"more profit per $": prim["roi"] is not None and prim["roi"] > base["roi"],
              "worst drop no bigger": prim["max_dd"] <= base["max_dd"],
              "first half at least as good": prim["half1"] >= base["half1"],
              "second half at least as good": prim["half2"] >= base["half2"]}
    verdict = "PASS" if all(checks.values()) else "FAIL"
    res = {"start": start, "end": end, "days": len(days), "verdict": verdict, "checks": checks,
           "rows": [{"name": n, "rule": r, "cooldown": c, **s} for n, r, c, s in rows], "solo": solo}
    OUT_JSON.write_text(json.dumps(res, indent=1))
    first = sorted(page, key=lambda x: 0 if x["name"].startswith(f"Switch to the winner, {PRIMARY_COOLDOWN}") else 1)
    for s in first[2:]:
        s["curve"] = []  # keep the page data small: charts for the main test and the baseline only
    text = (f"{verdict}: switching made more per $ ({G.pct(prim['roi'])} vs {G.pct(base['roi'])}) but had a bigger worst drop "
            f"(${prim['max_dd']:.0f} vs ${base['max_dd']:.0f}) and less profit in the second half." if verdict == "FAIL"
            else f"PASS: {G.pct(prim['roi'])} vs {G.pct(base['roi'])}, worst drop ${prim['max_dd']:.0f} vs ${base['max_dd']:.0f}.")
    G.write({"switching": G.book("Switching between strategies", first, text,
                                 [{"date": d} for d in days], verdict == "PASS")})
    OUT_MD.write_text(markdown(res))
    print(markdown(res))
    return res


def markdown(r):
    L = [f"# Switching between strategies ({r['start']} to {r['end']}, {r['days']} days)", "",
         "Owner idea 12-20: ride the winning strategy until it loses, then switch while it cools down. "
         "Flat $10 per trade, taker prices and fees. Rules and pass bar fixed in code before scoring.", "",
         f"**Verdict (switch, {PRIMARY_COOLDOWN}-day cooldown vs Crypto upside NO alone): {r['verdict']}**", ""]
    L += [f"- {k}: {'yes' if v else 'no'}" for k, v in r["checks"].items()]
    L += ["", "| Plan | Trades | Losses | Profit | Per $ | Worst drop | 1st half | 2nd half | Trades by strategy |",
          "|---|---|---|---|---|---|---|---|---|"]
    for x in r["rows"]:
        bk = ", ".join(f"{b} {n}" for b, n in sorted(x["books"].items(), key=lambda kv: -kv[1]))
        L.append(f"| {x['name']} | {x['trades']} | {x['losses']} | ${x['pnl']:.2f} | {G.pct(x['roi'])} | ${x['max_dd']:.2f} | "
                 f"${x['half1']:.2f} | ${x['half2']:.2f} | {bk} |")
    L += ["", "Each strategy alone over the same days:", "", "| Strategy | Trades | Losses | Profit | Per $ | Worst drop |", "|---|---|---|---|---|---|"]
    for b, x in r["solo"].items():
        L.append(f"| {b} | {x['trades']} | {x['losses']} | ${x['pnl']:.2f} | {G.pct(x['roi'])} | ${x['max_dd']:.2f} |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    run()
