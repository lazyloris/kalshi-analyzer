"""Research round 4 (2026-12-16): new paths, Kalshi plus Robinhood stocks and crypto.

Ideas come from: Burgi, Deng & Whelan "Makers and Takers: The Economics of the Kalshi Prediction Market"
(GWU WP 2026-001: crypto has the strongest favorite-longshot bias of any Kalshi category, coefficient 0.058;
contracts under 10c lose over 60%); the overnight-drift literature (Lou, Polk & Skouras; Knuteson);
turn-of-month (Lakonishok & Smidt; Etula et al. 2020); crypto trend following (Detzel et al.; Liu & Tsyvinski).

PRE-REGISTERED 2026-12-16, written before any of these was scored (do not change after seeing results):

R1  Crypto RANGE brackets (Kalshi KXBTC, KXETH, KXSOLE, KXXRP; 5pm ET events only).
    Rule: 4h before close, a "between" bracket with YES bid 3-12c and spread <= 3c: buy NO as a taker, $10.
    Same as the live upside-NO rule, only the contract shape differs. Tails ("X or above/below") shown as context.
    Pass: >= 150 trades, >= +1.5%/$, t (by day) >= 3, both halves positive.

R2  Crypto ONE-TOUCH markets, weekly and monthly ("how high/low will BTC get this month/week"):
    KX{BTC,ETH,SOL,XRP}{MAXMON,MINMON,MAXM,MINM,MAXW,MINW}.
    Rule: 72h before the event's scheduled close (its latest market close), YES mid 3-15c and spread <= 4c:
    buy NO as a taker, $10. Markets that already touched (closed) before entry are not tradable and skipped.
    24h and 7-day entries shown as context. Pass: >= 100 trades, >= +3%/$, t (by event) >= 2.5, both halves positive.

R3  Robinhood crypto trend: hold BTC / ETH / SOL (equal weight, each on its own) while the daily close (Coinbase,
    UTC) is above its 50-day average, else cash. Trade at that close. Cost 1% per side (Robinhood's default
    routing spread is about 1% each way). Judged on 2022-01-01 onward (after the papers).
    Pass: pooled Sharpe >= buy-and-hold Sharpe + 0.2, max drawdown <= 60% of buy-and-hold's, and profit in
    both halves of the judged period.

R4  Robinhood stocks, overnight drift: buy SPY and QQQ at the close, sell at the next open, every trading day.
    Cost 0.02% per round trip. Data: Nasdaq's free daily history (unadjusted, so dividends count against us).
    Judged on 2021-01-01 onward. Pass: mean net overnight return > 0 with t >= 2, both halves positive, and
    Sharpe above buy-and-hold.

R5  Robinhood stocks, turn of month: hold SPY from the close 4 trading days before month end to the close of
    the 3rd trading day of the new month, else cash. Cost 0.02% per round trip. Judged on 2021-01-01 onward.
    Pass: window days beat other days (difference of mean daily return > 0, t >= 2), both halves positive.

R6  (batch 2, written 2026-12-16 ~10:00Z after batch 1 results, before any hourly data was fetched or looked at)
    Crypto HOURLY one-touch markets ("how high/low will BTC get this hour"): KX{BTC,ETH,SOL,XRP}{MAXH,MINH}.
    Sample: up to 600 events per series spread evenly over its history, up to 6 strikes per event.
    Rule: at the top of the hour (event's scheduled close - 1h), YES mid 3-12c and spread <= 3c: buy NO, taker, $10.
    Context (not judged): 2h before. Pass: >= 200 trades, >= +1.5%/$, t (by day) >= 3, both halves positive.
"""
import bisect
import datetime as dt
import json
import math
import statistics
import sys
import time
import urllib.request
from collections import defaultdict

from .. import config as C
from ..http import get_json
from . import data as D
from . import engine as E
from . import gaps as G

OUT = C.ROOT / "reports" / "round4.md"
TODAY = dt.date.today()
RANGES = {"KXBTC": ("Bitcoin", "BTC-USD"), "KXETH": ("Ethereum", "ETH-USD"),
          "KXSOLE": ("Solana", "SOL-USD"), "KXXRP": ("XRP", "XRP-USD")}
RANGE_DAYS = 620
TOUCH = [f"KX{c}{k}" for c in ("BTC", "ETH", "SOL", "XRP") for k in ("MAXMON", "MINMON", "MAXM", "MINM", "MAXW", "MINW")]


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


# ---------------------------------------------------------------- R1 ranges

def fetch_ranges(deadline):
    for s, (name, product) in RANGES.items():
        if time.time() > deadline:
            return
        start = TODAY - dt.timedelta(days=RANGE_DAYS)
        try:
            prices = D.coinbase_hourly(product, start - dt.timedelta(days=3), TODAY)
        except Exception as e:
            D.log(f"ranges: {product} prices failed: {e}")
            prices = {}
        hours = sorted(prices)

        def near(m, prices=prices, hours=hours):
            lo, hi = E._f(m["floor"]), E._f(m["cap"])
            k = (lo + hi) / 2 if lo is not None and hi is not None else (lo if lo is not None else hi)
            if k is None:
                return False
            ts = D._ts(m["close_time"]) - 6 * 3600
            i = bisect.bisect_right(hours, ts) - 1
            if i < 0 or ts - hours[i] > 6 * 3600:
                return True
            return abs(k / prices[hours[i]] - 1) <= 0.04
        try:
            D.kalshi_events(s, D.btc_event_tickers(start, TODAY - dt.timedelta(days=1), "17", s), keep=near, deadline=deadline)
        except Exception as e:
            D.log(f"ranges: {s} failed: {e}")


def score_ranges():
    mains, tails, per = [], [], defaultdict(list)
    for s, (name, _) in RANGES.items():
        data = D._load(f"kalshi_{s}", None)
        if not data:
            continue
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not cs or not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            if dt.datetime.fromtimestamp(close, G.ET).hour != 17:
                continue
            q = E.quote(cs, close - 4 * 3600, max_age_h=1)
            if not q or not (0.03 <= q[0] < 0.12) or q[1] - q[0] > 0.03 + 1e-9:
                continue
            b = G.bet("no", q[0], q[1], m["result"] == "yes")
            if not b:
                continue
            tr = {**b, "date": G.iso(close), "group": G.iso(close), "coin": name}
            if m["strike_type"] == "between":
                mains.append(tr)
                per[name].append(tr)
            else:
                tails.append(tr)
    m0 = G.summarize("Range brackets: buy NO at YES bid 3-12c, 4h before 5pm (judged)", "BTC/ETH/SOL/XRP pooled", mains)
    strategies = [m0, G.summarize("Context: tail brackets (X or above / below), same rule", "Not judged", tails)]
    strategies += [G.summarize(f"Range brackets: {c}", "One coin", per[c]) for c in sorted(per)]
    if m0["trades"] < 150:
        return G.book("Round 4: crypto range brackets", strategies, f"NOT ENOUGH DATA: {m0['trades']} trades (need 150).", mains, False)
    ok = (m0["roi"] or -1) >= 0.015 and (m0["t"] or 0) >= 3 and m0["first_half"] > 0 and m0["second_half"] > 0
    v = ("PASS" if ok else "FAIL") + (f": {m0['trades']} trades, {G.pct(m0['roi'])} per $, t {m0['t']}, halves "
                                      f"{G.money(m0['first_half'])} / {G.money(m0['second_half'])}.")
    return G.book("Round 4: crypto range brackets", strategies, v, mains, ok)


# ---------------------------------------------------------------- R2 one-touch

def fetch_touch(deadline):
    for s in TOUCH:
        if time.time() > deadline:
            return
        G.fetch_series(f"r4touch_{s}", s, deadline, 7 * 24 + 6)


def score_touch():
    by_h = {72: [], 24: [], 168: []}
    per = defaultdict(list)
    for s in TOUCH:
        data = D._load(f"r4touch_{s}", None)
        if not data or not data["candles"]:
            continue
        evc = G.event_close(data["markets"])
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not cs or not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            for h in by_h:
                e = G.entry_ts(m, h, evc)
                q = E.quote(cs, e, max_age_h=6) if e else None
                if not q or q[1] - q[0] > 0.04 + 1e-9:
                    continue
                mid = (q[0] + q[1]) / 2
                if not (0.03 <= mid <= 0.15):
                    continue
                b = G.bet("no", q[0], q[1], m["result"] == "yes")
                if b:
                    tr = {**b, "date": G.iso(e), "group": m["event_ticker"], "series": s}
                    by_h[h].append(tr)
                    if h == 72:
                        per[s].append(tr)
    m0 = G.summarize("One-touch long shots: buy NO at YES 3-15c, 3 days before close (judged)", "Weekly + monthly, 4 coins", by_h[72], "group")
    strategies = [m0, G.summarize("Context: 1 day before", "Not judged", by_h[24], "group"),
                  G.summarize("Context: 7 days before", "Not judged", by_h[168], "group")]
    strategies += [G.summarize(f"3 days before: {s}", "One series", per[s], "group") for s in sorted(per)]
    if m0["trades"] < 100:
        return G.book("Round 4: crypto one-touch long shots", strategies, f"NOT ENOUGH DATA: {m0['trades']} trades (need 100).", by_h[72], False)
    ok = (m0["roi"] or -1) >= 0.03 and (m0["t"] or 0) >= 2.5 and m0["first_half"] > 0 and m0["second_half"] > 0
    v = ("PASS" if ok else "FAIL") + (f": {m0['trades']} trades on {m0['groups']} events, {G.pct(m0['roi'])} per $, t {m0['t']}, "
                                      f"halves {G.money(m0['first_half'])} / {G.money(m0['second_half'])}.")
    return G.book("Round 4: crypto one-touch long shots", strategies, v, by_h[72], ok)


# ---------------------------------------------------------------- daily price data (Robinhood ideas)

def coinbase_daily(product):
    name = f"r4daily_{product}"
    cached = {int(k): v for k, v in D._load(name, {}).items()}
    t = int(dt.datetime(2016, 1, 1, tzinfo=G.UTC).timestamp())
    stop = int(dt.datetime.combine(TODAY, dt.time(), G.UTC).timestamp())
    while t < stop:
        e = min(stop, t + 290 * 86400)
        try:
            rows = get_json(f"{C.COINBASE_API}/products/{product}/candles", {
                "granularity": 86400, "start": dt.datetime.fromtimestamp(t, G.UTC).isoformat(),
                "end": dt.datetime.fromtimestamp(e, G.UTC).isoformat()}, retries=5)
        except Exception as ex:
            D.log(f"coinbase daily {product}: {ex}")
            rows = []
        for r in rows:
            cached[int(r[0])] = float(r[4])
        t = e
        time.sleep(0.35)
    D._save(name, {str(k): v for k, v in cached.items()})
    return [(dt.datetime.fromtimestamp(k, G.UTC).date(), v) for k, v in sorted(cached.items())]


def nasdaq_daily(sym):
    name = f"r4nasdaq_{sym}"
    url = (f"https://api.nasdaq.com/api/quote/{sym}/historical?assetclass=etf&fromdate=2014-01-01"
           f"&todate={TODAY.isoformat()}&limit=9999")
    try:
        rows = json.loads(fetch_text(url))["data"]["tradesTable"]["rows"]
        D._save(name, rows)
    except Exception as e:
        D.log(f"nasdaq {sym}: {e}")
        rows = D._load(name, [])
    num = lambda x: float(str(x).replace("$", "").replace(",", ""))
    out = []
    for r in rows:
        try:
            m, d, y = r["date"].split("/")
            out.append((dt.date(int(y), int(m), int(d)), num(r["open"]), num(r["close"])))
        except Exception:
            continue
    return sorted(out)


def stats(rets, per_year):
    if len(rets) < 3:
        return {"cagr": None, "sharpe": None, "mdd": None, "total": None}
    eq, peak, mdd = 1.0, 1.0, 0.0
    for r in rets:
        eq *= 1 + r
        peak = max(peak, eq)
        mdd = max(mdd, 1 - eq / peak)
    sd = statistics.stdev(rets)
    years = len(rets) / per_year
    return {"cagr": round(eq ** (1 / years) - 1, 4) if eq > 0 else -1, "total": round(eq - 1, 4),
            "sharpe": round(statistics.fmean(rets) / sd * math.sqrt(per_year), 2) if sd else None, "mdd": round(mdd, 4)}


def tstat(xs):
    if len(xs) < 3:
        return None
    sd = statistics.stdev(xs)
    return round(statistics.fmean(xs) / sd * math.sqrt(len(xs)), 2) if sd else None


def fmt(s):
    p = lambda v: "–" if v is None else f"{v * 100:+.1f}%"
    return f"CAGR {p(s['cagr'])}, Sharpe {s['sharpe']}, max drop {p(s['mdd'])}"


# ---------------------------------------------------------------- R3 crypto trend

def score_trend(lines):
    judged = dt.date(2022, 1, 1)
    pooled_s, pooled_b, per_strats, rows = defaultdict(list), defaultdict(list), [], []
    for prod in ("BTC-USD", "ETH-USD", "SOL-USD"):
        px = coinbase_daily(prod)
        if len(px) < 60:
            lines.append(f"- {prod}: not enough data ({len(px)} days)")
            continue
        closes = [c for _, c in px]
        pos_prev = 0
        for i in range(50, len(px) - 1):
            d = px[i][0]
            sma = sum(closes[i - 49:i + 1]) / 50
            pos = 1 if closes[i] > sma else 0
            cost = 0.01 if pos != pos_prev else 0.0
            r_next = closes[i + 1] / closes[i] - 1
            s_ret = pos * r_next - cost
            pos_prev = pos
            if d >= judged:
                pooled_s[d].append(s_ret)
                pooled_b[d].append(r_next)
        per_strats.append(prod)
    days = sorted(d for d in pooled_s)
    s_r = [statistics.fmean(pooled_s[d]) for d in days]
    b_r = [statistics.fmean(pooled_b[d]) for d in days]
    half = len(days) // 2
    s, b = stats(s_r, 365), stats(b_r, 365)
    h1, h2 = stats(s_r[:half], 365), stats(s_r[half:], 365)
    ok = (s["sharpe"] is not None and b["sharpe"] is not None and s["sharpe"] >= b["sharpe"] + 0.2
          and s["mdd"] <= 0.6 * b["mdd"] and (h1["total"] or -1) > 0 and (h2["total"] or -1) > 0)
    v = ("PASS" if ok else "FAIL") + (f": 50-day trend (2022+, {', '.join(per_strats)} equal weight): {fmt(s)}; "
                                      f"buy-and-hold: {fmt(b)}; halves {h1['total']:+.1%} / {h2['total']:+.1%}.")
    lines += ["## R3: Robinhood crypto trend (50-day average, 1% per side)", "", f"**Verdict:** {v}", ""]
    return {"ok": ok, "verdict": v}


# ---------------------------------------------------------------- R4 overnight, R5 turn of month

def score_stocks(lines):
    out = {}
    judged = dt.date(2021, 1, 1)
    data = {s: nasdaq_daily(s) for s in ("SPY", "QQQ")}
    lines += ["## R4: Robinhood stocks, overnight drift (buy close, sell next open)", ""]
    pooled_n, pooled_bh, overall_ok = defaultdict(list), defaultdict(list), True
    for s, px in data.items():
        if len(px) < 300:
            lines.append(f"- {s}: not enough data ({len(px)} rows)")
            overall_ok = False
            continue
        for i in range(1, len(px)):
            d, o, c = px[i]
            if d < judged:
                continue
            pooled_n[d].append(o / px[i - 1][2] - 1 - 0.0002)
            pooled_bh[d].append(c / px[i - 1][2] - 1)
        lines.append(f"- {s}: {len(px)} days, {px[0][0]} to {px[-1][0]}")
    days = sorted(pooled_n)
    n = [statistics.fmean(pooled_n[d]) for d in days]
    bh = [statistics.fmean(pooled_bh[d]) for d in days]
    half = len(n) // 2
    t = tstat(n)
    sn, sb = stats(n, 252), stats(bh, 252)
    ok = bool(n) and overall_ok and statistics.fmean(n) > 0 and (t or 0) >= 2 and sum(n[:half]) > 0 and sum(n[half:]) > 0 \
        and (sn["sharpe"] or -9) > (sb["sharpe"] or 9)
    v = ("PASS" if ok else "FAIL") + (f": SPY+QQQ overnight 2021+, {len(n)} nights, mean {statistics.fmean(n) * 1e4:+.1f} bp/night net, "
                                      f"t {t}, halves {sum(n[:half]):+.1%} / {sum(n[half:]):+.1%}; overnight {fmt(sn)}; "
                                      f"buy-and-hold {fmt(sb)}." if n else ": no data.")
    lines += ["", f"**Verdict:** {v}", ""]
    out["overnight"] = {"ok": ok, "verdict": v}
    # turn of month on SPY
    px = data["SPY"]
    lines += ["## R5: Robinhood stocks, turn of month on SPY", ""]
    if len(px) < 300:
        v = "NOT ENOUGH DATA."
        out["tom"] = {"ok": False, "verdict": v}
        lines += [f"**Verdict:** {v}", ""]
        return out
    months = defaultdict(list)
    for i, (d, o, c) in enumerate(px):
        months[(d.year, d.month)].append(i)
    inwin = set()
    keys = sorted(months)
    for a, b in zip(keys, keys[1:]):
        last4 = months[a][-3:]  # returns earned on day -3, -2, -1(last) are from closes -4..-1
        first3 = months[b][:3]
        inwin.update(last4 + first3)
    win, other, strat, bhr = [], [], [], []
    prev_in = False
    for i in range(1, len(px)):
        d = px[i][0]
        r = px[i][2] / px[i - 1][2] - 1
        is_in = i in inwin
        if d >= judged:
            (win if is_in else other).append(r)
            cost = 0.0002 if is_in and not prev_in else 0.0
            strat.append((r if is_in else 0.0) - cost)
            bhr.append(r)
        prev_in = is_in
    diff = statistics.fmean(win) - statistics.fmean(other)
    se = math.sqrt(statistics.variance(win) / len(win) + statistics.variance(other) / len(other))
    t = round(diff / se, 2) if se else None
    half = len(strat) // 2
    ok = diff > 0 and (t or 0) >= 2 and sum(strat[:half]) > 0 and sum(strat[half:]) > 0
    v = ("PASS" if ok else "FAIL") + (f": SPY 2021+, window days {statistics.fmean(win) * 1e4:+.1f} bp vs other days "
                                      f"{statistics.fmean(other) * 1e4:+.1f} bp (t {t}); strategy {fmt(stats(strat, 252))}; "
                                      f"buy-and-hold {fmt(stats(bhr, 252))}.")
    lines += [f"**Verdict:** {v}", ""]
    out["tom"] = {"ok": ok, "verdict": v}
    return out


# ---------------------------------------------------------------- R6 hourly one-touch

HOURLY = [f"KX{c}{k}" for c in ("BTC", "ETH", "SOL", "XRP") for k in ("MAXH", "MINH")]


def fetch_hourly(deadline):
    share = max(60, (deadline - time.time()) / len(HOURLY))
    for s in HOURLY:
        if time.time() > deadline:
            return
        G.fetch_series(f"r4hourly_{s}", s, min(deadline, time.time() + share), 4, 600, 6)


def score_hourly():
    by_h = {1: [], 2: []}
    per = defaultdict(list)
    for s in HOURLY:
        data = D._load(f"r4hourly_{s}", None)
        if not data or not data["candles"]:
            continue
        evc = G.event_close(data["markets"])
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not cs or not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            for h in by_h:
                e = G.entry_ts(m, h, evc)
                q = E.quote(cs, e, max_age_h=1) if e else None
                if not q or q[1] - q[0] > 0.03 + 1e-9:
                    continue
                if not (0.03 <= (q[0] + q[1]) / 2 <= 0.12):
                    continue
                b = G.bet("no", q[0], q[1], m["result"] == "yes")
                if b:
                    tr = {**b, "date": G.iso(e), "group": G.iso(e), "series": s}
                    by_h[h].append(tr)
                    if h == 1:
                        per[s].append(tr)
    m0 = G.summarize("Hourly one-touch long shots: buy NO at YES 3-12c, top of the hour (judged)", "4 coins, highs and lows", by_h[1])
    strategies = [m0, G.summarize("Context: 2h before close", "Not judged", by_h[2])]
    strategies += [G.summarize(f"Top of hour: {s}", "One series", per[s]) for s in sorted(per)]
    if m0["trades"] < 200:
        return G.book("Round 4: crypto hourly one-touch", strategies, f"NOT ENOUGH DATA: {m0['trades']} trades (need 200).", by_h[1], False)
    ok = (m0["roi"] or -1) >= 0.015 and (m0["t"] or 0) >= 3 and m0["first_half"] > 0 and m0["second_half"] > 0
    v = ("PASS" if ok else "FAIL") + (f": {m0['trades']} trades, {G.pct(m0['roi'])} per $, t {m0['t']}, "
                                      f"halves {G.money(m0['first_half'])} / {G.money(m0['second_half'])}.")
    return G.book("Round 4: crypto hourly one-touch", strategies, v, by_h[1], ok)


def run_hourly(budget_min=200):
    fetch_hourly(time.time() + budget_min * 60)
    b = score_hourly()
    lines = [f"## {b['name']} (batch 2)", "", f"**Verdict:** {b['verdict']['text']}", "",
             "| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |", "|---|---|---|---|---|---|---|---|"]
    for s in b["strategies"]:
        if s["trades"]:
            lines.append(f"| {s['name']} | {s['trades']} | {s['win_rate']:.0%} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | "
                         f"{s['t']} | {G.money(s['first_half'])} | {G.money(s['second_half'])} |")
    (C.ROOT / "reports" / "round4_hourly.md").write_text("\n".join(lines) + "\n")
    G.write({"r4hourly": b})
    D.log("\n".join(lines))


# ---------------------------------------------------------------- main

def run(budget_min=280):
    deadline = time.time() + budget_min * 60
    for name, f in (("ranges", fetch_ranges), ("touch", fetch_touch)):
        D.log(f"=== fetch {name}")
        try:
            f(min(deadline, time.time() + budget_min * 30))
        except Exception as e:
            D.log(f"fetch {name} failed: {e}")
    books, lines = {}, ["# Research round 4: backtests", "",
                        f"Run {dt.datetime.now(G.UTC):%Y-%m-%d %H:%M} UTC. Rules and pass bars were fixed before scoring: "
                        "`kalshi_analyzer/backtest/round4.py`.", ""]
    for key, f in (("r4ranges", score_ranges), ("r4touch", score_touch)):
        try:
            books[key] = f()
            b = books[key]
            lines += [f"## {b['name']}", "", f"**Verdict:** {b['verdict']['text']}", "",
                      "| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |", "|---|---|---|---|---|---|---|---|"]
            for s in b["strategies"]:
                if s["trades"]:
                    lines.append(f"| {s['name']} | {s['trades']} | {s['win_rate']:.0%} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | "
                                 f"{s['t']} | {G.money(s['first_half'])} | {G.money(s['second_half'])} |")
            lines.append("")
        except Exception as e:
            import traceback
            traceback.print_exc()
            lines += [f"## {key}: scoring failed ({e})", ""]
    for f in (score_trend, score_stocks):
        try:
            f(lines)
        except Exception as e:
            import traceback
            traceback.print_exc()
            lines += [f"## {f.__name__} failed ({e})", ""]
    OUT.write_text("\n".join(lines) + "\n")
    if books:
        G.write(books)
    D.log("\n".join(lines))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    if cmd == "run":
        run()
    elif cmd == "hourly":
        run_hourly()
