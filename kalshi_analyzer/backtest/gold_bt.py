"""Gold 5pm ladder (KXGOLDD) backtest for the gold paper book, plus a loosen/tighten grid.

Same model as the live gold book: lognormal around the Coinbase PAXG-USD price (a token backed 1:1 by gold),
30-day realized vol scaled down. PAXG can sit a little off spot gold, so a "basis" variant scales the price
by the median (settlement / PAXG at close) of the 15 previous events (earlier events only).

  python -m kalshi_analyzer.backtest.gold_bt fetch [days]   download (GitHub Actions; Kalshi is blocked elsewhere)
  python -m kalshi_analyzer.backtest.gold_bt score          replay + grid -> reports/gold_bt.md, dashboard/data/gold_bt.json
Judged on the first vs second half of the history (cut 2026-08-05).
"""
import bisect
import datetime as dt
import itertools
import json
import statistics
import sys

from .. import config as C
from . import data as D
from . import engine as E

SERIES, PRODUCT = "KXGOLDD", "PAXG-USD"
CUT = "2026-08-05"  # gold dailies only start 2026-03-24, so split the history in half
ENTRIES = ((36, "36h before"), (24, "24h before"), (8, "8h before"), (4, "4h before"))


def fetch(days=640):
    end = dt.date.today()
    start = end - dt.timedelta(days=days)
    D.log("Coinbase PAXG-USD hourly")
    prices = D.coinbase_hourly(PRODUCT, start - dt.timedelta(days=35), end)
    hours = sorted(prices)

    def near(m):
        k = E._f(m["floor"]) or E._f(m["cap"])
        spot = E._price_at(prices, hours, D._ts(m["close_time"]) - 36 * 3600)
        return k is not None and spot is not None and abs(k / spot - 1) <= 0.04

    D.kalshi_events(SERIES, D.btc_event_tickers(start, end - dt.timedelta(days=1), "17", SERIES), keep=near)


def _m(tr):
    if not tr:
        return {"n": 0}
    x = E.metrics(tr)
    return {"n": x["trades"], "wr": x["win_rate"], "pnl": x["pnl"], "roi": x["roi"], "t": x["t_event"],
            "dd": x["max_drawdown"]}


def _split(tr):
    return _m([t for t in tr if t["date"] < CUT]), _m([t for t in tr if t["date"] >= CUT]), _m(tr)


def add_basis(evs, prices):
    hours = sorted(prices)
    closes = {}
    for e in evs:
        close = max(D._ts(m["close_time"]) for m in e["markets"])
        p = E._price_at(prices, hours, close)
        if e["actual"] and p:
            closes[e["event"]] = (close, e["actual"] / p)
    hist = sorted(closes.values())
    ts = [c for c, _ in hist]
    for e in evs:
        i = bisect.bisect_left(ts, e["ts"] - 3600)  # only events that closed before entry
        prev = [b for _, b in hist[max(0, i - 15):i]]
        e["basis"] = statistics.median(prev) if len(prev) >= 5 else None


def p_gold(e, m, k, basis):
    if basis and not e.get("basis"):
        return None
    spot = e["spot"] * (e["basis"] if basis else 1.0)
    return E.lognormal_probability(m["strike_type"], E._f(m["floor"]), E._f(m["cap"]), spot, e["vol"] * k, e["hours"])


def score():
    data = D._load(f"kalshi_{SERIES}", None)
    prices = {int(k): v for k, v in D._load(f"coinbase_close_{PRODUCT}", {}).items()}
    if not data or not prices:
        raise SystemExit("no gold data in the cache; run fetch first")
    evs = E.crypto_events(SERIES, data, prices, ENTRIES)
    add_basis(evs, prices)
    days = sorted({e["date"] for e in evs})
    bs = [e["basis"] for e in evs if e.get("basis")]
    D.log(f"{len(evs)} gold decision points, {days[0] if days else '-'} to {days[-1] if days else '-'}")
    rows = []
    for k, basis, me, sides, (lo, hi), ent in itertools.product(
            (0.4, 0.5, 0.6, 0.75, 1.0), (False, True), (0.03, 0.05, 0.08, 0.12, 0.16),
            (("yes", "no"), ("no",), ("yes",)), ((0.05, 0.90), (0.05, 0.75), (0.50, 0.90)),
            ("all",) + tuple(n for _, n in ENTRIES)):
        pk = E.edge_picker(lambda e, m, k=k, b=basis: p_gold(e, m, k, b), min_edge=me, sides=sides,
                           min_price=lo, max_price=hi)
        tr = E.simulate(evs, pk, None if ent == "all" else ent)
        o, n, a = _split(tr)
        rows.append({"vol": k, "basis": basis, "edge": me, "sides": "+".join(sides), "band": f"{lo}-{hi}",
                     "entry": ent, "old": o, "new": n, "all": a})
    fav = []
    for lo, hi in ((0.6, 0.75), (0.75, 0.88), (0.8, 0.9), (0.88, 0.93), (0.93, 0.96), (0.96, 0.99)):
        for side in ("yes", "no"):
            for _, ent in ENTRIES:
                def pick(e, lo=lo, hi=hi, side=side):
                    c = []
                    for m in e["markets"]:
                        ask = m["ask"] if side == "yes" else 1 - m["bid"]
                        if lo <= ask <= hi and m["ask"] - m["bid"] <= 0.05:
                            c.append((ask, m))
                    c.sort(key=lambda x: -x[0])
                    return [E._trade(e, m, side, None) for _, m in c[:2]]
                o, n, a = _split(E.simulate(evs, pick, ent))
                fav.append({"band": f"{lo}-{hi}", "side": side, "entry": ent, "old": o, "new": n, "all": a})
    import collections
    cur = E.simulate(evs, E.edge_picker(lambda e, m: p_gold(e, m, 0.5, False)))
    detail = collections.defaultdict(lambda: [0, 0.0, 0.0])
    for t in cur:
        mk = next(m for e in evs if e["ts"] == t["ts"] for m in e["markets"] if m["ticker"] == t["ticker"])
        for key in (f"month {t['date'][:7]}", f"{t['side']} on {mk['strike_type']}"):
            detail[key][0] += 1; detail[key][1] += t["pnl"]; detail[key][2] += t["cost"]
    out_detail = {k: [n, round(p, 2), round(p / c, 4)] for k, (n, p, c) in sorted(detail.items())}
    out = {"detail": out_detail, "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="minutes"), "days": [days[0], days[-1]] if days else None,
           "events": len(evs), "basis_median": statistics.median(bs) if bs else None, "grid": rows, "price_bands": fav}
    (C.ROOT / "dashboard" / "data" / "gold_bt.json").write_text(json.dumps(out))
    write_report(out)


def _f(r):
    o, n = r["old"], r["new"]
    s = lambda x: f'{x.get("n", 0)} tr, {100 * (x.get("roi") or 0):+.1f}%, t {x.get("t") or 0:+.1f}'
    return f"older {s(o)} | newer {s(n)} | all ${r['all'].get('pnl', 0):+.0f}, dd {r['all'].get('dd', 0):.0f}"


def write_report(out):
    g = out["grid"]
    L = ["# Gold 5pm ladder backtest (KXGOLDD)", "", f"Generated {out['generated_at']}. Days {out['days']}, "
         f"{out['events']} decision points. PAXG basis median {out['basis_median']}. Flat $10 at the ask + fee.",
         f"Older = first half (before {CUT}), newer = second half.", ""]
    cur = [r for r in g if r["vol"] == 0.5 and not r["basis"] and r["edge"] == 0.08 and r["sides"] == "yes+no"
           and r["band"] == "0.05-0.9" and r["entry"] == "all"]
    L += ["## Current paper settings (vol x0.5, 8c edge, both sides, any lead)", ""] + [f"- {_f(r)}" for r in cur]
    ok = [r for r in g if r["old"].get("n", 0) >= 60 and r["new"].get("n", 0) >= 60]
    both = [r for r in ok if r["old"]["roi"] > 0 and r["new"]["roi"] > 0]
    lab = lambda r: f"vol x{r['vol']}{' +basis' if r['basis'] else ''}, {int(r['edge']*100)}c, {r['sides']}, {r['band']}, {r['entry']}"
    L += ["", f"## Grid: {len(g)} settings, {len(ok)} with 60+ trades in each half, {len(both)} positive in both", "",
          "### Best 10 picked on OLDER days (then newer = the honest check)", ""]
    L += [f"- {lab(r)}: {_f(r)}" for r in sorted(ok, key=lambda r: -r["old"]["roi"])[:10]]
    L += ["", "### Best 10 on the worse half (positive in both)", ""]
    L += [f"- {lab(r)}: {_f(r)}" for r in sorted(both, key=lambda r: -min(r["old"]["roi"], r["new"]["roi"]))[:10]]
    L += ["", "### Side split at current settings by lead", ""]
    for r in g:
        if r["vol"] == 0.5 and not r["basis"] and r["edge"] == 0.08 and r["band"] == "0.05-0.9" and r["sides"] in ("no", "yes"):
            L.append(f"- {r['sides']}, {r['entry']}: {_f(r)}")
    L += ["", "## No-model price bands (buy the side priced in the band, spread <= 5c)", ""]
    fv = [r for r in out["price_bands"] if r["all"].get("n", 0) >= 40]
    L += [f"- {r['side']} {r['band']} {r['entry']}: {_f(r)}" for r in sorted(fv, key=lambda r: -(r["all"].get("roi") or 0))[:12]]
    L += ["", "## Current settings by month and by side/strike type (trades, $, per $)", ""]
    L += [f"- {k}: {v[0]} tr, ${v[1]:+.0f}, {100 * v[2]:+.1f}%" for k, v in out.get("detail", {}).items()]
    (C.ROOT / "reports" / "gold_bt.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "score"
    if cmd == "fetch":
        fetch(int(sys.argv[2]) if len(sys.argv) > 2 else 640)
    else:
        score()
