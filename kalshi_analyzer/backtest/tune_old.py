"""Loosen/tighten grid for the old crypto model books (bitcoin, ethereum, *_tod) and bitcoin_fav bands.
Runs offline on the backtest-data release: BACKTEST_CACHE=<extracted backtest_cache> python -m kalshi_analyzer.backtest.tune_old
Prints nothing but progress; writes tune_old.json. Results: docs/backtest-log.md (2026-12-21)."""
import os, sys, json, itertools, math, statistics
from kalshi_analyzer import config as C
import pathlib
from kalshi_analyzer.backtest import data as D
D.CACHE = pathlib.Path(os.environ.get("BACKTEST_CACHE", D.CACHE))
from kalshi_analyzer.backtest import engine as E, signals as S
CUT = "2026-03-13"
def m(tr):
    if not tr: return dict(n=0)
    x = E.metrics(tr); return dict(n=x["trades"], wr=x["win_rate"], pnl=x["pnl"], roi=x["roi"], t=x["t_event"], dd=x["max_drawdown"])
def split(tr):
    return m([t for t in tr if t["date"] < CUT]), m([t for t in tr if t["date"] >= CUT])
out = {}
for asset, series in (("BTC", "KXBTCD"), ("ETH", "KXETHD")):
    data = D._load(f"kalshi_{series}", None)
    prices = {int(k): v for k, v in D._load(f"coinbase_close_{asset}-USD", {}).items()}
    evs = E.crypto_events(series, data, prices)
    S.enrich(evs, prices, tod=True)
    days = sorted({e["date"] for e in evs}); print(asset, len(evs), days[0], days[-1], flush=True)
    res = []
    models = [("vol30", k) for k in (0.4, 0.5, 0.6, 0.75)] + [("tod", k) for k in (0.4, 0.5, 0.6)]
    for (mod, k), me, sides, (lo, hi), ent in itertools.product(models, (0.03, 0.05, 0.08, 0.12, 0.16),
            (("yes","no"), ("no",), ("yes",)), ((0.05,0.90),(0.05,0.75),(0.50,0.90),(0.05,0.97)), ("both","4h before","8h before")):
        prob = (lambda e, mm, k=k: E.p_crypto(e, mm, k)) if mod == "vol30" else (lambda e, mm, k=k: S.p_tod(e, mm, k))
        pk = E.edge_picker(prob, min_edge=me, sides=sides, min_price=lo, max_price=hi)
        if mod == "tod": pk = S.skip_spiked(pk)
        tr = E.simulate(evs, pk, None if ent == "both" else ent)
        o, n = split(tr)
        res.append(dict(model=mod, vol=k, edge=me, sides="+".join(sides), band=f"{lo}-{hi}", entry=ent, old=o, new=n, all=m(tr)))
    # favorites (bitcoin_fav style): YES at price band, spread<=5c, 4h
    fav = []
    for lo, hi in [(a, b) for a in (0.60,0.70,0.75,0.80,0.85,0.90,0.93) for b in (0.80,0.85,0.88,0.90,0.93,0.96,0.98) if b > a]:
        for ent in ("4h before", "8h before"):
            def pick(e, lo=lo, hi=hi):
                c = [mm for mm in e["markets"] if lo <= mm["ask"] <= hi and mm["ask"] - mm["bid"] <= 0.05]
                c.sort(key=lambda mm: -mm["ask"])
                return [E._trade(e, mm, "yes", None) for mm in c[:2]]
            tr = E.simulate(evs, pick, ent); o, n = split(tr)
            fav.append(dict(band=f"{lo}-{hi}", entry=ent, old=o, new=n, all=m(tr)))
    out[asset] = dict(grid=res, fav=fav)
json.dump(out, open("tune_old.json", "w"))
print("done")
