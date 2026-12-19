"""15-minute crypto up/down markets (KXBTC15M, KXETH15M): can chart patterns beat Kalshi's price?

Owner's idea (2026-12-19): watch the 1h / 15m / 5m charts and let a pattern-recognition model call
"up" or "down" for each 15-minute window.

PRE-REGISTERED before any of this data was fetched or scored:

  Data   Every settled KXBTC15M and KXETH15M market (up to ~200 days), Kalshi 1-minute bid/ask candles,
         Coinbase 1-minute BTC-USD / ETH-USD candles (features only; labels are Kalshi's own result).
  Entry  JUDGED: 1 minute after the window opens (price ~50c, a pure "up or down" call).
         Context only (not judged): 5 and 10 minutes after open.
  Inputs Only what was known at entry: moves over the last 1/5/15/60/240 min, 5m/15m/1h candle shapes
         (last 3 bars up/down, body vs range), RSI on 5m bars, realized volatility, where price sits in
         its 1h and 4h range, volume vs normal, hour of day, distance from the strike in volatility
         units, last 3 windows' results, and Kalshi's own mid price.
  Models (a) Kalshi mid alone (the bar to beat), (b) logistic regression, (c) gradient-boosted trees
         ("pattern recognition"), each trained on the first 60% of days. The next 20% picks the
         model and the minimum edge (2, 4, 6 or 8c after fees). The last 20% is HELD OUT and scored once.
  Trade  $10 at the ask (YES or NO side, whichever the model says is cheap) plus the 0.07 p(1-p)
         taker fee, held to settlement. Max one trade per market.
  Pass   On the held-out 20%: >= 150 trades, >= +2%/$ after fees, t (by day) >= 2.5, both halves of the
         held-out period positive, and the model's Brier score better than Kalshi's mid.

Simple chart rules are also shown on the held-out period for context (not judged): follow the last
15m move, follow the last 1h move, fade the last 15m move.
"""
import datetime as dt
import math
import statistics
import time
import urllib.error
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from . import data as D

OUT = C.ROOT / "reports" / "updown15.md"
SERIES = {"KXBTC15M": "BTC-USD", "KXETH15M": "ETH-USD"}
DAYS_BACK = 200
STAKE = 10.0
FEE = 0.07
ENTRY_MIN = (1, 5, 10)
JUDGED = 1
EDGES = (0.02, 0.04, 0.06, 0.08)
UTC = dt.timezone.utc
K = C.KALSHI_API


# ---------------------------------------------------------------- fetch

def market_candles(series, m):
    end = D._ts(m["close_time"])
    params = {"start_ts": end - 16 * 60, "end_ts": end, "period_interval": 1}
    urls = [f"{K}/series/{series}/markets/{m['ticker']}/candlesticks", f"{K}/historical/markets/{m['ticker']}/candlesticks"]
    if m["source"] == "historical":
        urls.reverse()
    for u in urls:
        try:
            return D._parse_candles(get_json(u, params, retries=5))
        except urllib.error.HTTPError as e:
            if e.code not in (404, 400):
                raise
        except RuntimeError:
            time.sleep(2)
    return []


def fetch_kalshi(series, since, deadline):
    name = f"ud15_{series}"
    cached = D._load(name, {"markets": {}, "candles": {}})
    for r in D.settled_markets(series=series, since=since):
        cached["markets"].setdefault(r["ticker"], r)
    todo = [m for t, m in cached["markets"].items() if t not in cached["candles"]]
    D.log(f"{series}: {len(cached['markets'])} settled markets, {len(todo)} need candles")
    done = 0
    with ThreadPoolExecutor(8) as ex:
        for i in range(0, len(todo), 400):
            if time.time() > deadline:
                D.log(f"{series}: out of time, {len(todo) - i} markets left for next run")
                break
            chunk = todo[i:i + 400]
            for m, cs in zip(chunk, ex.map(lambda m: market_candles(series, m), chunk)):
                cached["candles"][m["ticker"]] = cs
            done += len(chunk)
            D._save(name, cached)
            D.log(f"  {series}: {done}/{len(todo)}")
    D._save(name, cached)
    return cached


def fetch_coinbase_1m(product, start_ts, end_ts):
    name = f"cb1m_{product}"
    c = {int(k): v for k, v in D._load(name, {}).items()}
    t = start_ts - start_ts % 60
    step = 300 * 60
    n = 0
    while t < end_ts:
        e = min(end_ts, t + step)
        if sum(1 for x in range(t, e, 60) if x in c) >= (e - t) // 60 * 0.9 and e < end_ts - 3600:
            t = e
            continue
        try:
            rows = get_json(f"{C.COINBASE_API}/products/{product}/candles", {
                "granularity": 60, "start": dt.datetime.fromtimestamp(t, UTC).isoformat(),
                "end": dt.datetime.fromtimestamp(e, UTC).isoformat()}, retries=5)
        except RuntimeError as err:
            D.log(f"  coinbase {product}: {err}")
            rows = []
        for r in rows:  # [time, low, high, open, close, volume], keyed by START of the minute
            c[int(r[0])] = [float(r[3]), float(r[2]), float(r[1]), float(r[4]), float(r[5])]
        t = e
        n += 1
        if n % 200 == 0:
            D._save(name, {str(k): v for k, v in c.items()})
        time.sleep(0.25)
    D._save(name, {str(k): v for k, v in c.items()})
    return c


# ---------------------------------------------------------------- features

def bars(cb, end_ts, width, count):
    """Last `count` bars of `width` minutes that ENDED at or before end_ts: [open, high, low, close, vol]."""
    out = []
    stop = end_ts - end_ts % (width * 60)
    for k in range(count, 0, -1):
        s = stop - k * width * 60
        mins = [cb.get(s + j * 60) for j in range(width)]
        mins = [x for x in mins if x]
        if len(mins) < max(1, width // 2):
            return None
        out.append([mins[0][0], max(x[1] for x in mins), min(x[2] for x in mins), mins[-1][3], sum(x[4] for x in mins)])
    return out


def last_close(cb, ts):
    for k in range(1, 4):
        x = cb.get(ts - k * 60)
        if x:
            return x[3]
    return None


def rsi(closes):
    ups = [max(0, b - a) for a, b in zip(closes, closes[1:])]
    dns = [max(0, a - b) for a, b in zip(closes, closes[1:])]
    u, d = sum(ups), sum(dns)
    return 0.5 if u + d == 0 else u / (u + d)


def features(cb, ts, strike, mid, prev, close_ts):
    px = last_close(cb, ts)
    m1 = bars(cb, ts, 1, 240)
    b5 = bars(cb, ts, 5, 15)
    b15 = bars(cb, ts, 15, 4)
    b60 = bars(cb, ts, 60, 4)
    if not (px and m1 and b5 and b15 and b60):
        return None
    cl = [b[3] for b in m1]
    rets = [math.log(b / a) for a, b in zip(cl, cl[1:]) if a > 0 and b > 0]
    vol60 = statistics.pstdev(rets[-60:]) or 1e-5
    vol15 = statistics.pstdev(rets[-15:]) or 1e-5

    def mv(n):
        return math.log(px / cl[-n]) / (vol60 * math.sqrt(n))

    def shape(bs):
        f = []
        for b in bs[-3:]:
            rng = b[1] - b[2] or 1e-9
            f += [1.0 if b[3] > b[0] else -1.0, (b[3] - b[0]) / rng]
        return f

    hi60, lo60 = max(b[1] for b in m1[-60:]), min(b[2] for b in m1[-60:])
    hi240, lo240 = max(b[1] for b in m1), min(b[2] for b in m1)
    v5 = sum(b[4] for b in m1[-5:]) / 5
    v60 = sum(b[4] for b in m1[-60:]) / 60 or 1e-9
    left = max(1, (close_ts - ts) / 60)
    dist = math.log(px / strike) / (vol60 * math.sqrt(left)) if strike else 0.0
    hour = dt.datetime.fromtimestamp(ts, UTC).hour
    f = [mv(1), mv(5), mv(15), mv(60), mv(239), *shape(b5), *shape(b15), *shape(b60),
         rsi([b[3] for b in b5]), vol15 / vol60, math.log(vol60 * 1e4),
         (px - lo60) / ((hi60 - lo60) or 1e-9), (px - lo240) / ((hi240 - lo240) or 1e-9),
         math.log((v5 + 1e-9) / v60), math.sin(hour / 24 * 2 * math.pi), math.cos(hour / 24 * 2 * math.pi),
         dist, *prev, mid]
    return f


NAMES = (["move1", "move5", "move15", "move60", "move240"]
         + [f"{w}_{k}_{x}" for w in ("5m", "15m", "1h") for k in (1, 2, 3) for x in ("dir", "body")]
         + ["rsi5m", "vol15/60", "logvol", "pos1h", "pos4h", "volume5/60", "hour_sin", "hour_cos",
            "dist_strike", "prev1", "prev2", "prev3", "kalshi_mid"])


def quote_at(cs, ts):
    best = None
    for c in cs:
        if ts - 120 <= c[0] <= ts and (best is None or c[0] > best[0]):
            best = c
    if not best or best[1] is None or best[2] is None or best[1] <= 0 or best[2] >= 1 or best[2] < best[1]:
        return None
    return best[1], best[2]


def build_rows(series, kd, cb):
    ms = sorted((m for m in kd["markets"].values() if m.get("close_time")), key=lambda m: m["close_time"])
    results = {D._ts(m["close_time"]): 1.0 if m["result"] == "yes" else 0.0 for m in ms}
    rows = []
    for m in ms:
        cs = kd["candles"].get(m["ticker"])
        if not cs:
            continue
        close = D._ts(m["close_time"])
        opn = close - 900
        try:
            strike = float(m.get("floor")) if m.get("floor") not in (None, "") else None
        except (TypeError, ValueError):
            strike = None
        if strike is None:
            strike = last_close(cb, opn + 60)
        prev = [results.get(opn - k * 900, 0.5) * 2 - 1 for k in range(1, 4)]
        y = 1.0 if m["result"] == "yes" else 0.0
        for em in ENTRY_MIN:
            ts = opn + em * 60
            q = quote_at(cs, ts)
            if not q:
                continue
            mid = (q[0] + q[1]) / 2
            f = features(cb, ts, strike, mid, prev, close)
            if f is None:
                continue
            rows.append({"series": series, "ticker": m["ticker"], "ts": ts, "day": dt.datetime.fromtimestamp(ts, UTC).date().isoformat(),
                         "entry": em, "bid": q[0], "ask": q[1], "y": y, "x": f})
    return rows


# ---------------------------------------------------------------- models and scoring

def fee(p):
    contracts = STAKE / p
    return math.ceil(FEE * contracts * p * (1 - p) * 100 - 1e-9) / 100


def trade(r, p_up, edge):
    """Bet the side whose model probability beats its ask by `edge` after fees. Returns P&L or None."""
    yes_cost, no_cost = r["ask"], 1 - r["bid"]
    if yes_cost <= 0.01 or no_cost <= 0.01 or yes_cost >= 0.99 or no_cost >= 0.99:
        return None
    e_yes = p_up - yes_cost - fee(yes_cost) / (STAKE / yes_cost)
    e_no = (1 - p_up) - no_cost - fee(no_cost) / (STAKE / no_cost)
    if max(e_yes, e_no) < edge:
        return None
    side_yes = e_yes >= e_no
    cost = yes_cost if side_yes else no_cost
    won = (r["y"] == 1.0) == side_yes
    return ("yes" if side_yes else "no", STAKE / cost * (1.0 if won else 0.0) - STAKE - fee(cost))


def tstat(xs):
    if len(xs) < 3:
        return 0.0
    sd = statistics.stdev(xs)
    return 0.0 if sd == 0 else statistics.mean(xs) / (sd / math.sqrt(len(xs)))


def summarize(rows, preds, edge):
    tr = []
    for r, p in zip(rows, preds):
        t = trade(r, p, edge)
        if t:
            tr.append((r, t[0], t[1]))
    pnl = [x[2] for x in tr]
    by_day = defaultdict(float)
    for r, _, v in tr:
        by_day[r["day"]] += v
    days = sorted(by_day)
    half = len(days) // 2
    h1 = sum(by_day[d] for d in days[:half])
    h2 = sum(by_day[d] for d in days[half:])
    n = len(tr)
    return {"n": n, "ret": (sum(pnl) / (n * STAKE)) if n else 0.0, "pnl": sum(pnl),
            "win": sum(1 for v in pnl if v > 0) / n if n else 0.0, "t": tstat([by_day[d] for d in days]),
            "h1": h1, "h2": h2, "yes": sum(1 for x in tr if x[1] == "yes")}


def brier(rows, preds):
    return sum((p - r["y"]) ** 2 for r, p in zip(rows, preds)) / max(1, len(rows))


def split(rows):
    days = sorted({r["day"] for r in rows})
    a, b = days[int(len(days) * 0.6)], days[int(len(days) * 0.8)]
    return ([r for r in rows if r["day"] < a], [r for r in rows if a <= r["day"] < b],
            [r for r in rows if r["day"] >= b], (days[0], a, b, days[-1]))


def fit_models(train):
    import numpy as np
    from sklearn.ensemble import HistGradientBoostingClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler

    X = np.array([r["x"] for r in train])
    y = np.array([r["y"] for r in train])
    lr = make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=2000)).fit(X, y)
    gb = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.03, max_leaf_nodes=15,
                                        min_samples_leaf=200, l2_regularization=1.0, random_state=7).fit(X, y)
    gb_nomkt = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.03, max_leaf_nodes=15,
                                              min_samples_leaf=200, l2_regularization=1.0, random_state=7).fit(X[:, :-1], y)
    return {
        "Kalshi mid only": lambda rs: [r["x"][-1] for r in rs],
        "Logistic regression": lambda rs: list(lr.predict_proba(np.array([r["x"] for r in rs]))[:, 1]) if rs else [],
        "Pattern model (trees)": lambda rs: list(gb.predict_proba(np.array([r["x"] for r in rs]))[:, 1]) if rs else [],
        "Pattern model, charts only (no Kalshi price)": lambda rs: list(gb_nomkt.predict_proba(np.array([r["x"][:-1] for r in rs]))[:, 1]) if rs else [],
    }, gb


def rule_preds(rows, which):
    i = {"follow15": NAMES.index("move15"), "follow60": NAMES.index("move60")}
    out = []
    for r in rows:
        if which == "fade15":
            out.append(0.0 if r["x"][i["follow15"]] > 0 else 1.0)
        else:
            out.append(1.0 if r["x"][i[which]] > 0 else 0.0)
    return out


def rule_trades(rows, preds):
    """Chart rule: always buy the side it points at, at the ask."""
    tr = []
    for r, p in zip(rows, preds):
        yes = p >= 0.5
        cost = r["ask"] if yes else 1 - r["bid"]
        if not (0.02 < cost < 0.98):
            continue
        won = (r["y"] == 1.0) == yes
        tr.append((r, "yes" if yes else "no", STAKE / cost * (1.0 if won else 0.0) - STAKE - fee(cost)))
    pnl = [x[2] for x in tr]
    n = len(tr)
    return {"n": n, "ret": sum(pnl) / (n * STAKE) if n else 0.0, "win": sum(1 for v in pnl if v > 0) / n if n else 0.0,
            "hit": sum(1 for r, p in zip(rows, preds) if (p >= 0.5) == (r["y"] == 1.0)) / max(1, len(rows))}


def pct(v):
    return f"{v * 100:+.1f}%"


def score(all_rows):
    lines = []
    out = {}
    judged = [r for r in all_rows if r["entry"] == JUDGED]
    train, val, test, cut = split(judged)
    lines.append(f"Judged entry: {JUDGED} min after open. Days {cut[0]} .. {cut[-1]}. "
                 f"Train {len(train)} windows (to {cut[1]}), pick {len(val)} (to {cut[2]}), held-out test {len(test)}.\n")
    lines.append(f"Up rate: train {statistics.mean(r['y'] for r in train):.3f}, test {statistics.mean(r['y'] for r in test):.3f}. "
                 f"Avg spread at entry {statistics.mean(r['ask'] - r['bid'] for r in judged) * 100:.1f}c.\n")
    models, gb = fit_models(train)

    lines.append("\n## Step 1: pick the model and edge on the middle 20% (not the test)\n")
    lines.append("| Model | Brier (lower=better) | Edge | Trades | Return per $ | t (by day) |\n|---|---|---|---|---|---|")
    best = None
    for name, f in models.items():
        p = f(val)
        b = brier(val, p)
        for e in EDGES:
            s = summarize(val, p, e)
            lines.append(f"| {name} | {b:.4f} | {e * 100:.0f}c | {s['n']} | {pct(s['ret'])} | {s['t']:.1f} |")
            if name != "Kalshi mid only" and s["n"] >= 60 and (best is None or s["pnl"] > best[2]):
                best = (name, e, s["pnl"])
    if best is None:
        best = ("Pattern model (trees)", 0.04, 0)
    lines.append(f"\nPicked: **{best[0]}**, minimum edge {best[1] * 100:.0f}c.\n")

    lines.append("\n## Step 2: held-out test (scored once)\n")
    p_test = models[best[0]](test)
    s = summarize(test, p_test, best[1])
    b_model, b_mkt = brier(test, p_test), brier(test, models["Kalshi mid only"](test))
    passed = (s["n"] >= 150 and s["ret"] >= 0.02 and s["t"] >= 2.5 and s["h1"] > 0 and s["h2"] > 0 and b_model < b_mkt)
    lines.append(f"- Trades: {s['n']} ({s['yes']} up / {s['n'] - s['yes']} down), win rate {s['win'] * 100:.1f}%")
    lines.append(f"- Return per $: **{pct(s['ret'])}** after fees, P&L ${s['pnl']:+.2f} at $10 a bet, t (by day) {s['t']:.2f}")
    lines.append(f"- Halves: ${s['h1']:+.2f} / ${s['h2']:+.2f}")
    lines.append(f"- Brier: model {b_model:.4f} vs Kalshi mid {b_mkt:.4f}")
    lines.append(f"- **Verdict: {'PASS' if passed else 'FAIL'}** (bar: 150+ trades, +2%/$, t >= 2.5, both halves up, Brier beats Kalshi)\n")
    out["judged"] = {"model": best[0], "edge": best[1], **s, "brier_model": b_model, "brier_kalshi": b_mkt, "pass": passed}

    lines.append("\n## Context (not judged)\n")
    lines.append("All models on the held-out test, every edge level:\n")
    lines.append("| Model | Brier | Edge | Trades | Win | Return per $ | t |\n|---|---|---|---|---|---|---|")
    for name, f in models.items():
        p = f(test)
        for e in EDGES:
            x = summarize(test, p, e)
            lines.append(f"| {name} | {brier(test, p):.4f} | {e * 100:.0f}c | {x['n']} | {x['win'] * 100:.0f}% | {pct(x['ret'])} | {x['t']:.1f} |")

    lines.append("\nSimple chart rules on the held-out test (buy every window at the ask):\n")
    lines.append("| Rule | Called direction right | Trades | Return per $ |\n|---|---|---|---|")
    for key, label in (("follow15", "Follow the last 15m move"), ("follow60", "Follow the last 1h move"), ("fade15", "Fade the last 15m move")):
        x = rule_trades(test, rule_preds(test, key))
        lines.append(f"| {label} | {x['hit'] * 100:.1f}% | {x['n']} | {pct(x['ret'])} |")

    for em in ENTRY_MIN:
        if em == JUDGED:
            continue
        rs = [r for r in all_rows if r["entry"] == em]
        if len(rs) < 500:
            continue
        tr_, va_, te_, _ = split(rs)
        ms, _ = fit_models(tr_)
        lines.append(f"\nEntry {em} min after open (trained the same way, test period):\n")
        lines.append("| Model | Brier | Edge 4c trades | Return per $ | t |\n|---|---|---|---|---|")
        for name, f in ms.items():
            p = f(te_)
            x = summarize(te_, p, 0.04)
            lines.append(f"| {name} | {brier(te_, p):.4f} | {x['n']} | {pct(x['ret'])} | {x['t']:.1f} |")

    for sname in SERIES:
        sub = [r for r in test if r["series"] == sname]
        if sub:
            x = summarize(sub, models[best[0]](sub), best[1])
            lines.append(f"\n{sname} alone (picked model, test): {x['n']} trades, {pct(x['ret'])}, t {x['t']:.1f}")

    try:
        from sklearn.inspection import permutation_importance
        import numpy as np
        X = np.array([r["x"] for r in test])
        y = np.array([r["y"] for r in test])
        imp = permutation_importance(gb, X, y, scoring="neg_brier_score", n_repeats=3, random_state=1)
        top = sorted(zip(NAMES, imp.importances_mean), key=lambda z: -z[1])[:8]
        lines.append("\nWhat the tree model leaned on (test, Brier gain): " + ", ".join(f"{n} {v * 1e4:.1f}" for n, v in top))
    except Exception as e:  # context only
        lines.append(f"\n(importance skipped: {e})")
    return lines, out


def main():
    start = time.time()
    deadline = start + 4.3 * 3600
    since = dt.date.today() - dt.timedelta(days=DAYS_BACK)
    all_rows = []
    for series, product in SERIES.items():
        kd = fetch_kalshi(series, since, deadline)
        closes = [D._ts(m["close_time"]) for m in kd["markets"].values() if m.get("close_time")]
        if not closes:
            continue
        cb = fetch_coinbase_1m(product, min(closes) - 6 * 3600, max(closes) + 60)
        rows = build_rows(series, kd, cb)
        D.log(f"{series}: {len(rows)} rows, {len({r['ticker'] for r in rows})} windows with data")
        all_rows += rows
    OUT.parent.mkdir(exist_ok=True)
    head = [f"# 15-minute crypto up/down test ({dt.date.today()})\n",
            "Pre-registered rules: see the top of kalshi_analyzer/backtest/updown15.py.\n"]
    if len({r["day"] for r in all_rows if r["entry"] == JUDGED}) < 30:
        OUT.write_text("\n".join(head + [f"Not enough data yet: {len(all_rows)} rows. Fetch continues next run."]))
        return
    lines, _ = score(all_rows)
    OUT.write_text("\n".join(head + lines) + "\n")
    D.log(f"done in {(time.time() - start) / 60:.0f} min")


if __name__ == "__main__":
    main()
