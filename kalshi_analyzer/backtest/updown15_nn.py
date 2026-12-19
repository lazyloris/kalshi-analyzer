"""15-minute up/down, follow-up 3 (owner, 2026-12-19): a neural network.

PRE-REGISTERED before scoring (cache from updown15.py, same windows and same day split):

  Inputs  Everything the updown15 models saw, PLUS the raw shape of the last 60 one-minute moves
          (each scaled by recent volatility) so the network can find its own chart patterns.
  Models  (a) neural net on everything incl. Kalshi's mid, (b) neural net on charts only.
          Multi-layer perceptron (64-32 units), early stopping, trained on the first 60% of days.
          The next 20% picks the model and minimum edge (2/4/6/8c after fees). Last 20% held out, scored once.
  Entry   1 minute after the window opens (judged); 5 and 10 minutes as context.
  Trade   $10 at the ask + 0.07 p(1-p) fee, held to settlement, max one per market.
  Pass    Same bar as updown15: >= 150 trades, >= +2%/$, t (by day) >= 2.5, both halves positive,
          and Brier better than Kalshi's mid on the held-out days.
"""
import datetime as dt
import math

from .. import config as C
from . import data as D
from . import updown15 as U

OUT = C.ROOT / "reports" / "updown15_nn.md"
SEQ = 60


def add_seq(rows, cb):
    keep = []
    for r in rows:
        ts = r["ts"]
        closes = []
        for k in range(SEQ + 1, 0, -1):
            x = cb.get(ts - k * 60)
            closes.append(x[3] if x else None)
        if any(c is None for c in closes):
            continue
        rets = [math.log(b / a) for a, b in zip(closes, closes[1:])]
        sd = (sum(v * v for v in rets) / len(rets)) ** 0.5 or 1e-5
        r["x"] = r["x"][:-1] + [v / sd for v in rets] + [r["x"][-1]]  # Kalshi mid stays last
        keep.append(r)
    return keep


def fit(train):
    import numpy as np
    from sklearn.neural_network import MLPClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    X = np.array([r["x"] for r in train])
    y = np.array([r["y"] for r in train])

    def net():
        return make_pipeline(StandardScaler(), MLPClassifier(hidden_layer_sizes=(64, 32), alpha=1e-2, early_stopping=True,
                                                             validation_fraction=0.15, n_iter_no_change=10, max_iter=300,
                                                             random_state=7))
    full, charts = net().fit(X, y), net().fit(X[:, :-1], y)
    return {
        "Kalshi mid only": lambda rs: [r["x"][-1] for r in rs],
        "Neural net (charts + Kalshi price)": lambda rs: list(full.predict_proba(np.array([r["x"] for r in rs]))[:, 1]) if rs else [],
        "Neural net (charts only)": lambda rs: list(charts.predict_proba(np.array([r["x"][:-1] for r in rs]))[:, 1]) if rs else [],
    }


def main():
    rows = []
    for series, product in U.SERIES.items():
        kd = D._load(f"ud15_{series}", None)
        cb = {int(k): v for k, v in (D._load(f"cb1m_{product}", {}) or {}).items()}
        if kd and cb:
            rows += add_seq(U.build_rows(series, kd, cb), cb)
    judged = [r for r in rows if r["entry"] == U.JUDGED]
    if len({r["day"] for r in judged}) < 30:
        OUT.write_text("Not enough cached data. Run updown15 first.\n")
        return
    train, val, test, cut = U.split(judged)
    models = fit(train)
    L = [f"# 15-minute up/down: neural network ({dt.date.today()})\n",
         "Rules: top of kalshi_analyzer/backtest/updown15_nn.py.\n",
         f"Train {len(train)} windows (to {cut[1]}), pick {len(val)} (to {cut[2]}), held-out test {len(test)} (to {cut[3]}).\n",
         "## Step 1: pick on the middle 20%\n", "| Model | Brier | Edge | Trades | Return per $ | t |", "|---|---|---|---|---|---|"]
    best = None
    for name, f in models.items():
        p = f(val)
        for e in U.EDGES:
            s = U.summarize(val, p, e)
            L.append(f"| {name} | {U.brier(val, p):.4f} | {e * 100:.0f}c | {s['n']} | {U.pct(s['ret'])} | {s['t']:.1f} |")
            if name != "Kalshi mid only" and s["n"] >= 60 and (best is None or s["pnl"] > best[2]):
                best = (name, e, s["pnl"])
    best = best or ("Neural net (charts + Kalshi price)", 0.04, 0)
    p = models[best[0]](test)
    s = U.summarize(test, p, best[1])
    bm, bk = U.brier(test, p), U.brier(test, models["Kalshi mid only"](test))
    passed = s["n"] >= 150 and s["ret"] >= 0.02 and s["t"] >= 2.5 and s["h1"] > 0 and s["h2"] > 0 and bm < bk
    L += [f"\nPicked: **{best[0]}**, edge {best[1] * 100:.0f}c.\n", "## Step 2: held-out test (scored once)\n",
          f"- Trades: {s['n']}, win {s['win'] * 100:.1f}%, **{U.pct(s['ret'])}** per $, P&L ${s['pnl']:+.2f}, t {s['t']:.2f}",
          f"- Halves: ${s['h1']:+.2f} / ${s['h2']:+.2f}", f"- Brier: net {bm:.4f} vs Kalshi {bk:.4f}",
          f"- **Verdict: {'PASS' if passed else 'FAIL'}**\n", "## Context: all on the held-out test\n",
          "| Model | Brier | Edge | Trades | Win | Return per $ | t |", "|---|---|---|---|---|---|---|"]
    for name, f in models.items():
        pp = f(test)
        for e in U.EDGES:
            x = U.summarize(test, pp, e)
            L.append(f"| {name} | {U.brier(test, pp):.4f} | {e * 100:.0f}c | {x['n']} | {x['win'] * 100:.0f}% | {U.pct(x['ret'])} | {x['t']:.1f} |")
    for em in (5, 10):
        rs = [r for r in rows if r["entry"] == em]
        tr_, _, te_, _ = U.split(rs)
        ms = fit(tr_)
        L.append(f"\nEntry {em} min after open, held-out: " + "; ".join(
            f"{n}: Brier {U.brier(te_, f(te_)):.4f}, 4c edge {U.pct(U.summarize(te_, f(te_), 0.04)['ret'])} "
            f"({U.summarize(te_, f(te_), 0.04)['n']} tr)" for n, f in ms.items()))
    OUT.write_text("\n".join(L) + "\n")
    D.log(f"nn: {best} -> {s}")


if __name__ == "__main__":
    main()
