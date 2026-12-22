"""How do real Kalshi combo buyers do? Samples real combo trades, then looks up how each combo settled.
Runs in GitHub Actions (Kalshi's API isn't reachable elsewhere): python -m kalshi_analyzer.backtest.combo_trades

PRE-REGISTERED (written before any combo data was seen, 2026-12-21 night):
  Sample = every combo trade (tickers starting KXMVE) in random 3-minute windows, 4 to 40 days ago, picked with a
  fixed seed. Windows come from the trade feed, so losers and winners are equally likely to be picked.
  Buyer = the side that paid YES. Seller = the other side (NO).
  Score = what $1 spent on YES at the trade price got back, by number of legs, by price and by bet size.
  Buyer figures leave out the Kalshi fee. Cash-outs show as NO-side takers and are left out of the buyer score.
  Question for us: is there something for a SELLER of combos? Seller's return = -(buyer loss) x price/(1-price).
  It earns a forward test only if sellers make 3%+ per $ of their own money with a day-clustered t >= 3.3 in the
  1-20c price range (where buyers dream biggest). Even then quoting needs a fast always-on bot, so it's a lead only.
"""
import json
import random
import time
from collections import defaultdict

from .. import config as C
from ..http import get_json
from . import data as D
from . import fav_extra as F
from . import gaps as G

K = C.KALSHI_API
OUT_MD = C.ROOT / "reports" / "combo_trades.md"
OUT_JSON = C.ROOT / "reports" / "combo_trades.json"
WINDOWS, LENGTH, MAX_PAGES = 90, 180, 60


def sample(deadline):
    rng = random.Random(1221)
    now = int(time.time()) // 86400 * 86400
    trades, used, cut = [], 0, 0
    for w in range(WINDOWS):
        if time.time() > deadline:
            break
        start = now - rng.randint(4 * 86400, 40 * 86400)
        cursor, pages = None, 0
        while pages < MAX_PAGES:
            p = {"min_ts": start, "max_ts": start + LENGTH, "limit": 1000}
            if cursor:
                p["cursor"] = cursor
            d = get_json(f"{K}/markets/trades", p, retries=5, timeout=40)
            for t in d.get("trades") or []:
                if t["ticker"].startswith("KXMVE"):
                    r = F.trade_rows([t])
                    if r:
                        trades.append([t["ticker"]] + r[0])
            pages += 1
            cursor = d.get("cursor")
            if not cursor or not d.get("trades"):
                break
        else:
            cut += 1
        used += 1
        if w % 10 == 0:
            D.log(f"window {w}: {len(trades)} combo trades so far, {pages} pages")
    return trades, used, cut


def results(tickers, deadline):
    out = {}
    ts = sorted(tickers)
    for i in range(0, len(ts), 40):
        if time.time() > deadline:
            break
        try:
            d = get_json(f"{K}/markets", {"tickers": ",".join(ts[i:i + 40]), "limit": 100}, retries=4, timeout=40)
        except Exception as e:
            D.log(f"lookup failed: {e}")
            continue
        for m in d.get("markets") or []:
            legs = m.get("mve_selected_legs") or []
            games = {l.get("event_ticker", "").split("-", 1)[-1] for l in legs}
            out[m["ticker"]] = [m.get("result") or "", len(legs), len(games), m.get("settlement_value_dollars")]
        if i % 4000 == 0:
            D.log(f"results {i}/{len(ts)}")
    return out


def table(rows, key, order):
    g = defaultdict(list)
    for r in rows:
        g[key(r)].append(r)
    L = ["| Group | Trades | Spent | Got back | Buyer per $ | Priced to win | Won | Seller per $ | Seller t (by day) |", "|---|---|---|---|---|---|---|---|---|"]
    for k in order:
        x = g.get(k)
        if not x:
            continue
        spent, back = sum(r["n"] * r["p"] for r in x), sum(r["n"] * r["v"] for r in x)
        risk = sum(r["n"] * (1 - r["p"]) for r in x)
        days = defaultdict(lambda: [0.0, 0.0])
        for r in x:
            days[r["day"]][0] += r["n"] * (r["p"] - r["v"])
            days[r["day"]][1] += r["n"] * (1 - r["p"])
        roi = (spent - back) / risk if risk else 0
        c = [a - roi * b for a, b in days.values()]
        se = (sum(v * v for v in c) * len(c) / max(1, len(c) - 1)) ** 0.5 / risk if risk else 0
        L.append(f"| {k} | {len(x)} | ${spent:,.0f} | ${back:,.0f} | {G.pct(back / spent - 1)} | {sum(r['p'] for r in x) / len(x) * 100:.1f}% | "
                 f"{sum(r['v'] for r in x) / len(x) * 100:.1f}% | {G.pct(roi)} | {roi / se if se else 0:.1f} |")
    return L


def bucket(v, edges, fmt):
    for lo, hi in zip(edges, edges[1:]):
        if lo <= v < hi:
            return fmt(lo, hi)
    return fmt(edges[-1], None)


def run(budget_min=100):
    t0 = time.time()
    trades, used, cut = sample(t0 + budget_min * 30)
    res = results({t[0] for t in trades}, t0 + budget_min * 60)
    rows, open_, sold, lost = [], 0, 0, 0
    for tk, ts, p, n, side in trades:
        r = res.get(tk)
        if r is None:
            lost += 1
            continue
        if r[0] in ("yes", "no"):
            v = 1.0 if r[0] == "yes" else 0.0
        elif r[3] not in (None, "") and r[0]:
            v = float(r[3])
        else:
            open_ += 1
            continue
        if side == "no":
            sold += 1
            continue
        if not 0 < p < 1:
            continue
        rows.append({"p": p, "n": n, "v": v, "legs": r[1], "games": r[2], "day": G.iso(ts)})
    pe, se = [0, .02, .05, .10, .20, .35, .50, .80, 1.01], [0, 1, 5, 20, 100, 1000]
    pf = lambda a, b: f"{a * 100:.0f}-{b * 100:.0f}c" if b and b <= 1 else f"{a * 100:.0f}c+"
    sf = lambda a, b: f"${a}-{b}" if b else f"${a}+"
    le = lambda r: "?" if not r["legs"] else str(r["legs"]) if r["legs"] <= 6 else "7-9" if r["legs"] < 10 else "10+"
    L = ["# How real Kalshi combo buyers do", "", f"{used} random 3-minute windows ({cut} cut short), {len(trades)} combo trades, {len(rows)} scored buys. "
         f"Left out: {sold} NO-side takers, {open_} not settled yet, {lost} not found. Fees not included.", "", "## By number of legs", ""]
    L += table(rows, le, ["1", "2", "3", "4", "5", "6", "7-9", "10+", "?"])
    L += ["", "## By price", ""] + table(rows, lambda r: bucket(r["p"], pe, pf), [pf(a, b) for a, b in zip(pe, pe[1:])])
    L += ["", "## By amount spent", ""] + table(rows, lambda r: bucket(r["n"] * r["p"], se, sf), [sf(a, b) for a, b in zip(se, se[1:])] + [sf(1000, None)])
    L += ["", "## One game or several (3+ legs)", ""] + table([r for r in rows if r["legs"] >= 3], lambda r: "one game" if r["games"] == 1 else "several games", ["one game", "several games"])
    L += ["", "## The pre-set question: selling at 1-20c", ""] + table([r for r in rows if 0.01 <= r["p"] < 0.20], lambda r: "1-20c", ["1-20c"])
    L += ["", "## Everything", ""] + table(rows, lambda r: "all", ["all"])
    OUT_MD.write_text("\n".join(L) + "\n")
    OUT_JSON.write_text(json.dumps({"windows": used, "trades": len(trades), "scored": len(rows)}))
    print("\n".join(L))


if __name__ == "__main__":
    run()
