"""Gap research round 3 (2026-12-15): backtests of the ideas in the "Kalshi gap research, round 3" doc.
python -m kalshi_analyzer.backtest.gaps [fetch|score|all] [--only coins,macro,gas,tsa,fav,mentions] [--budget 280]

Every rule and pass bar below was written BEFORE any of this data was looked at. Don't tune them after.
Taker fills at the hourly quote (buy YES at the ask, NO at 1 - bid), Kalshi taker fee, $10 a trade,
held to settlement. Read-only paper research; nothing here trades.

coins     Crypto upside NO, unchanged, on coins it never saw (SOL, XRP, DOGE, ...): 4h before the 5pm ET
          close, buy NO on "greater" strikes with YES bid 3-12c and spread <= 3c. BTC/ETH are re-run as a
          control. Pass: new coins pooled >= +1.5%/$, day t >= 3, both halves positive, control >= +2%.
fav       Favorites in politics / company / culture markets: buy YES when the mid is 60-95c, spread <= 5c,
          at 7d, 3d and 1d before close (3d is the pre-chosen main entry). Entry is timed from the
          SCHEDULED close, so markets that closed early still count (fix 2026-12-16: the first run left
          them out, which biases results because early closes are mostly YES). Pass (3d): >= +3%/$, event t >= 3, positive in 2025 and in 2026.
macro     Sell the scary tail: on unemployment, CPI, payrolls, GDP and jobless-claims ladders, bet against
          the bad-news side of a strike when that side costs 5-30c (mid), spread <= 5c, 1 day before the
          release (7 days also shown). Bad news = higher unemployment / inflation / claims, lower payrolls
          / GDP. Pass (1d): >= +3%/$, positive in >= 4 of 5 years (all years if fewer, >= 3 years), and
          the worst single release loses less than 3 months of average profit.
gas       AAA gas price model (data-lag idea). Yesterday's AAA national average is public before the
          daily market closes. Model: next value ~ Normal(last known + h * 7-day mean change,
          30-day stdev of daily changes * sqrt(h)). Buy the side with >= 5c edge after fee, spread <= 5c.
          Daily ladders 6h before close; weekly ladders 72h and 24h before close.
tsa       TSA weekly average check-ins (data-lag idea). Known days (TSA posts each day's count the next
          morning) + unknown days estimated as last week's same weekday times this week's ratio so far.
          Sigma = stdev of the same estimate's past errors (walk-forward, same number of known days).
          Buy the side with >= 5c edge, spread <= 5c, 96h / 48h / 24h before close.
          Pass for gas and tsa (each): >= +5%/$, >= 30 trading days or weeks, t >= 2.5.
mentions  Mentions trend check: buy NO when the mid is 10-80c, spread <= 5c, 24h / 6h / 1h before close,
          reported by quarter. Pass: >= +3%/$ overall, t >= 3, and positive in each of the last 2 quarters.
"""
import argparse
import bisect
import datetime as dt
import json
import math
import re
import statistics
import time
import urllib.error
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo

from .. import config as C
from ..http import get_json
from ..model import taker_fee
from . import data as D
from . import engine as E

K = C.KALSHI_API
ET = ZoneInfo("America/New_York")
UTC = dt.timezone.utc
STAKE = 10.0
OUT_MD = C.ROOT / "reports" / "gaps.md"
OUT_JSON = C.DASHBOARD_DATA / "gaps.json"
TODAY = dt.date.today()

COINS = {"KXSOLD": ("Solana", "SOL-USD"), "KXXRPD": ("XRP", "XRP-USD"), "KXDOGED": ("Dogecoin", "DOGE-USD"),
         "KXADAD": ("Cardano", "ADA-USD"), "KXLTCD": ("Litecoin", "LTC-USD"), "KXAVAXD": ("Avalanche", "AVAX-USD"),
         "KXLINKD": ("Chainlink", "LINK-USD"), "KXSHIBAD": ("Shiba Inu", "SHIB-USD"), "KXBCHD": ("Bitcoin Cash", "BCH-USD")}
CONTROL = {"KXBTCD": ("Bitcoin", "BTC-USD"), "KXETHD": ("Ethereum", "ETH-USD")}
COIN_DAYS = 620
COIN_BAND = 0.10

# series -> (name, bad-news direction). Old non-KX names are tried too; missing ones are skipped.
MACRO = {"KXU3": ("Unemployment rate", "up"), "U3": ("Unemployment rate (old)", "up"),
         "KXCPI": ("CPI month-over-month", "up"), "CPI": ("CPI (old)", "up"),
         "KXCPIYOY": ("CPI year-over-year", "up"), "CPIYOY": ("CPI YoY (old)", "up"),
         "KXCPICORE": ("Core CPI month-over-month", "up"), "CPICORE": ("Core CPI (old)", "up"),
         "KXCPICOREYOY": ("Core CPI year-over-year", "up"),
         "KXPAYROLLS": ("Payrolls", "down"), "PAYROLLS": ("Payrolls (old)", "down"),
         "KXGDP": ("GDP growth", "down"), "GDP": ("GDP (old)", "down"),
         "KXJOBLESSCLAIMS": ("Initial jobless claims", "up"), "KXJOBLESS": ("Jobless claims", "up"),
         "KXICSA": ("Jobless claims (ICSA)", "up"), "JOBLESS": ("Jobless claims (old)", "up")}

FAV_CATS = {"Politics", "Elections", "Companies", "Entertainment", "World", "Social", "Science and Technology",
            "Culture", "Health", "Transportation", "Education"}
FAV_TOP_SERIES, FAV_EVENTS_PER_SERIES, FAV_MARKETS_PER_EVENT = 90, 40, 12
MENTION_EVENTS_PER_SERIES = 60


# ---------------------------------------------------------------- helpers

_orig_row = D._market_row


def _row(m, source):  # keep the scheduled close so early-closed markets can be spotted
    r = _orig_row(m, source)
    r["expected"] = m.get("expected_expiration_time") or ""
    r["can_close_early"] = bool(m.get("can_close_early"))
    return r


D._market_row = _row


def closed_early(m, ev_close=None):
    if not m.get("close_time"):
        return False
    close = D._ts(m["close_time"])
    if ev_close and m["event_ticker"] in ev_close:
        return close < ev_close[m["event_ticker"]] - 3600
    exp = m.get("expected") or ""
    return bool(exp) and close < D._ts(exp) - 6 * 3600


def event_close(markets):
    """{event: scheduled close} = the latest close of any market in the event (the ones that ran to the end).
    Kalshi's expected_expiration is often a loose placeholder, so the event's own markets are the better clock."""
    out = {}
    for m in markets.values():
        if m.get("close_time"):
            out[m["event_ticker"]] = max(out.get(m["event_ticker"], 0), D._ts(m["close_time"]))
    return out


def entry_ts(m, h, ev_close=None):
    """Entry h hours before the event's SCHEDULED close, so a market that later closed early (mostly YES)
    still counts. Returns None if the market had already closed by then (it wasn't tradeable)."""
    close = D._ts(m["close_time"])
    sched = max(close, (ev_close or {}).get(m["event_ticker"], close))
    e = sched - h * 3600
    return e if e < close else None


def fill(series, cached, name, hours_before, keep=None, deadline=None, workers=4):
    todo = [m for t, m in cached["markets"].items() if t not in cached["candles"] and (keep is None or keep(m))]
    D.log(f"{series}: {len(cached['markets'])} markets, {len(todo)} need candles")

    def job(m):
        try:
            return m["ticker"], D.candles(series, m, hours_before=hours_before)
        except Exception as e:
            D.log(f"  candles {m['ticker']}: {e}")
            return m["ticker"], None
    done = 0
    with ThreadPoolExecutor(workers) as ex:
        for i in range(0, len(todo), 400):
            if deadline and time.time() > deadline:
                D.log(f"  {series}: time budget used up at {done}/{len(todo)}; next run continues")
                break
            for t, cs in ex.map(job, todo[i:i + 400]):
                if cs is not None:
                    cached["candles"][t] = cs
                done += 1
            D._save(name, cached)
    D._save(name, cached)
    return cached


def bet(side, bid, ask, won_yes):
    price = ask if side == "yes" else round(1 - bid, 4)
    if not (0 < price < 1):
        return None
    n = max(1, math.floor(STAKE / price))
    fee = taker_fee(n, price, C.FEE_RATE)
    won = won_yes if side == "yes" else not won_yes
    cost = n * price + fee
    return {"pnl": (n if won else 0) - cost, "cost": cost, "won": won, "price": price}


def tstat(xs):
    if len(xs) < 3:
        return None
    sd = statistics.stdev(xs)
    return round(statistics.fmean(xs) / sd * math.sqrt(len(xs)), 2) if sd else None


def summarize(name, desc, trades, group_key="date"):
    """trades: dicts with pnl, cost, won, price, date (ISO), group, claimed?"""
    trades = sorted(trades, key=lambda t: t["date"])
    if not trades:
        return {"name": name, "desc": desc, "trades": 0, "win_rate": None, "pnl": 0, "roi": None,
                "first_half": 0, "second_half": 0, "max_drawdown": 0, "avg_claimed": None, "avg_price": None,
                "curve": [], "t": None, "groups": 0, "by_year": {}}
    pnl = sum(t["pnl"] for t in trades)
    cost = sum(t["cost"] for t in trades)
    mid = trades[len(trades) // 2]["date"]
    by_group = defaultdict(lambda: [0.0, 0.0])
    for t in trades:
        g = by_group[t[group_key] if group_key in t else t["date"]]
        g[0] += t["pnl"]
        g[1] += t["cost"]
    by_year = defaultdict(lambda: [0.0, 0.0, 0])
    by_q = defaultdict(lambda: [0.0, 0.0, 0])
    for t in trades:
        y = by_year[t["date"][:4]]
        y[0] += t["pnl"]; y[1] += t["cost"]; y[2] += 1
        q = by_q[f"{t['date'][:4]}-Q{(int(t['date'][5:7]) - 1) // 3 + 1}"]
        q[0] += t["pnl"]; q[1] += t["cost"]; q[2] += 1
    curve, run, peak, dd, daily = [], 0.0, 0.0, 0.0, defaultdict(float)
    for t in trades:
        daily[t["date"]] += t["pnl"]
    for d in sorted(daily):
        run += daily[d]
        peak = max(peak, run)
        dd = max(dd, peak - run)
        curve.append([d, round(run, 2)])
    claimed = [t["claimed"] for t in trades if t.get("claimed") is not None]
    return {"name": name, "desc": desc, "trades": len(trades),
            "win_rate": round(sum(t["won"] for t in trades) / len(trades), 4),
            "pnl": round(pnl, 2), "roi": round(pnl / cost, 4) if cost else None,
            "first_half": round(sum(t["pnl"] for t in trades if t["date"] < mid), 2),
            "second_half": round(sum(t["pnl"] for t in trades if t["date"] >= mid), 2),
            "max_drawdown": round(dd, 2), "avg_claimed": round(statistics.fmean(claimed), 4) if claimed else None,
            "avg_price": round(statistics.fmean(t["price"] for t in trades), 4), "curve": curve,
            "t": tstat([p / c for p, c in by_group.values() if c]), "groups": len(by_group),
            "worst_group": round(min(p for p, c in by_group.values()), 2),
            "by_year": {y: {"pnl": round(v[0], 2), "roi": round(v[0] / v[1], 4) if v[1] else None, "trades": v[2]}
                        for y, v in sorted(by_year.items())},
            "by_quarter": {q: {"pnl": round(v[0], 2), "roi": round(v[0] / v[1], 4) if v[1] else None, "trades": v[2]}
                           for q, v in sorted(by_q.items())}}


def iso(ts):
    return dt.datetime.fromtimestamp(ts, ET).date().isoformat()


def calib(rows):
    """rows: (mid, won_yes). Market calibration table for the page."""
    out = []
    for lo, hi in ((0, .1), (.1, .3), (.3, .5), (.5, .7), (.7, .9), (.9, 1.0001)):
        s = [w for m, w in rows if lo <= m < hi]
        if s:
            out.append({"range": f"{int(lo * 100)}-{min(100, int(hi * 100))}c", "n": len(s),
                        "market": round(statistics.fmean(m for m, w in rows if lo <= m < hi), 3),
                        "actual": round(sum(s) / len(s), 3)})
    return out


def series_exists(s):
    try:
        get_json(f"{K}/series/{s}", {}, retries=2)
        return True
    except Exception:
        return False


# ---------------------------------------------------------------- 1. coins

def fetch_coins(deadline):
    for s, (name, product) in {**CONTROL, **COINS}.items():
        if time.time() > deadline:
            return
        if s not in CONTROL and not series_exists(s):
            D.log(f"coins: {s} ({name}) not on Kalshi, skipped")
            continue
        start = TODAY - dt.timedelta(days=COIN_DAYS)
        try:
            prices = D.coinbase_hourly(product, start - dt.timedelta(days=3), TODAY)
        except Exception as e:
            D.log(f"coins: {product} prices failed: {e}")
            prices = {}
        hours = sorted(prices)

        def near(m, prices=prices, hours=hours):
            k = E._f(m["floor"])
            if k is None or m["strike_type"] != "greater":
                return False
            ts = D._ts(m["close_time"]) - 8 * 3600
            i = bisect.bisect_right(hours, ts) - 1
            if i < 0 or ts - hours[i] > 6 * 3600:
                return True  # no price: fetch anyway, the rule itself filters on price
            return abs(k / prices[hours[i]] - 1) <= COIN_BAND
        if s in CONTROL:
            continue  # control data comes from the backtest-data release (kalshi_KXBTCD / kalshi_KXETHD)
        try:
            D.kalshi_events(s, D.btc_event_tickers(start, TODAY - dt.timedelta(days=1), "17", s),
                            keep=near, deadline=deadline)
        except Exception as e:
            D.log(f"coins: {s} failed: {e}")


def score_coins():
    strategies, per, all_trades, ctrl_trades = [], [], [], []
    for s, (name, _) in {**CONTROL, **COINS}.items():
        data = D._load(f"kalshi_{s}", None)
        if not data:
            continue
        trades = []
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["strike_type"] != "greater" or not m.get("close_time") or m["result"] not in ("yes", "no"):
                continue
            close = D._ts(m["close_time"])
            if dt.datetime.fromtimestamp(close, ET).hour != 17:
                continue
            q = E.quote(cs, close - 4 * 3600, max_age_h=1)
            if not q or not (0.03 <= q[0] < 0.12) or q[1] - q[0] > 0.03 + 1e-9:
                continue
            b = bet("no", q[0], q[1], m["result"] == "yes")
            if b:
                trades.append({**b, "date": iso(close), "group": iso(close), "coin": s})
        if not trades:
            continue
        sm = summarize(f"{name} ({s})" + (" - control" if s in CONTROL else ""), "Buy NO, YES bid 3-12c, 4h before 5pm ET", trades)
        strategies.append(sm)
        (ctrl_trades if s in CONTROL else all_trades).extend(trades)
    pooled = summarize("New coins pooled", "All new coins together; the pass bar is judged here", all_trades)
    ctrl = summarize("BTC + ETH control", "Should reproduce about +3.5%", ctrl_trades)
    strategies = [pooled, ctrl] + strategies
    ok = (pooled["trades"] >= 100 and (pooled["roi"] or -1) >= 0.015 and (pooled["t"] or 0) >= 3
          and pooled["first_half"] > 0 and pooled["second_half"] > 0 and (ctrl["roi"] or -1) >= 0.02)
    if pooled["trades"] < 100:
        verdict = f"NOT ENOUGH DATA: only {pooled['trades']} new-coin trades."
    else:
        verdict = ("PASS" if ok else "FAIL") + (f": new coins {pooled['trades']} trades, {pct(pooled['roi'])} per $, t {pooled['t']}, "
                                                f"halves {money(pooled['first_half'])} / {money(pooled['second_half'])}; control {pct(ctrl['roi'])}.")
    return book("New coins: crypto upside NO", strategies, verdict, all_trades + ctrl_trades, ok)


# ---------------------------------------------------------------- shared: series with full history

def fetch_series(name, s, deadline, hours_before, events_cap=None, markets_cap=None, since=None):
    cached = D._load(name, {"markets": {}, "candles": {}})
    if not cached.get("listed"):
        try:
            rows = D.settled_markets(series=s, since=since)
        except Exception as e:
            D.log(f"  {s}: {e}")
            return cached
        by_event = defaultdict(list)
        for r in rows:
            by_event[r["event_ticker"]].append(r)
        events = sorted(by_event, key=lambda e: max(m["close_time"] or "" for m in by_event[e]))
        if events_cap and len(events) > events_cap:
            step = len(events) / events_cap
            events = [events[int(k * step)] for k in range(events_cap)]
        for ev in events:
            ms = by_event[ev]
            if markets_cap and len(ms) > markets_cap:
                ms = sorted(ms, key=lambda m: m["ticker"])
                step = len(ms) / markets_cap
                ms = [ms[int(k * step)] for k in range(markets_cap)]
            for m in ms:
                cached["markets"].setdefault(m["ticker"], m)
        cached["listed"] = TODAY.isoformat()
        D._save(name, cached)
    if not cached["markets"]:
        D.log(f"  {s}: no settled markets")
        return cached
    return fill(s, cached, name, hours_before, deadline=deadline)


# ---------------------------------------------------------------- 2. favorites

def fav_series():
    meta = D._load("gaps_series_meta", None)
    if not meta:
        from . import scanner as S
        meta = S.series_meta()
        D._save("gaps_series_meta", meta)
    pick = D._load("gaps_fav_pick", None)
    if pick is None:
        from . import scanner as S
        agg = S.active_series()
        rows = [(s, a["vol24"]) for s, a in agg.items() if meta.get(s, {}).get("category") in FAV_CATS
                and "MENTION" not in s and a["vol24"] > 0]
        rows.sort(key=lambda x: -x[1])
        pick = [s for s, _ in rows[:FAV_TOP_SERIES]]
        D._save("gaps_fav_pick", pick)
    return pick, meta


def fetch_fav(deadline):
    pick, _ = fav_series()
    for s in pick:
        if time.time() > deadline:
            return
        fetch_series(f"gapsfav_{s}", s, deadline, 7 * 24 + 6, FAV_EVENTS_PER_SERIES, FAV_MARKETS_PER_EVENT)


def score_fav():
    pick, meta = fav_series()
    by_entry = {h: [] for h in (168, 72, 24)}
    cal, early, early_priced = [], 0, 0
    for s in pick:
        data = D._load(f"gapsfav_{s}", None)
        if not data:
            continue
        evc = event_close(data["markets"])
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            early += closed_early(m, evc)
            for h in by_entry:
                e = entry_ts(m, h, evc)
                q = E.quote(cs, e, max_age_h=3) if e else None
                if h == 72 and closed_early(m, evc) and q:
                    early_priced += 1
                if not q or q[1] - q[0] > 0.05 + 1e-9:
                    continue
                mid = (q[0] + q[1]) / 2
                if h == 72:
                    cal.append((mid, m["result"] == "yes"))
                if 0.60 <= mid < 0.95:
                    b = bet("yes", q[0], q[1], m["result"] == "yes")
                    if b:
                        by_entry[h].append({**b, "date": iso(close), "group": m["event_ticker"],
                                            "cat": meta.get(s, {}).get("category", "?")})
    strategies = []
    for h, label in ((72, "3 days before (main)"), (168, "7 days before"), (24, "1 day before")):
        strategies.append(summarize(f"Buy YES 60-95c, {label}", "Politics, company, culture markets; not closed early",
                                    by_entry[h], "group"))
    main = by_entry[72]
    for cat in sorted({t["cat"] for t in main}):
        sub = [t for t in main if t["cat"] == cat]
        if len(sub) >= 30:
            strategies.append(summarize(f"3 days before: {cat}", "Same rule, one category", sub, "group"))
    for lo, hi in ((0.60, 0.80), (0.80, 0.95)):
        strategies.append(summarize(f"3 days before: {int(lo*100)}-{int(hi*100)}c only", "Price band split",
                                    [t for t in main if lo <= t["price"] < hi + 0.02], "group"))
    s0 = strategies[0]
    y25 = (s0["by_year"].get("2025") or {}).get("pnl", 0)
    y26 = (s0["by_year"].get("2026") or {}).get("pnl", 0)
    ok = s0["trades"] >= 150 and (s0["roi"] or -1) >= 0.03 and (s0["t"] or 0) >= 3 and y25 > 0 and y26 > 0
    verdict = ("PASS" if ok else "FAIL") + (f": 3 days before, {s0['trades']} trades in {s0['groups']} events, {pct(s0['roi'])} per $, "
                                            f"t {s0['t']}, 2025 {money(y25)}, 2026 {money(y26)}. {early} markets closed early ({early_priced} had a price at entry).")
    if s0["trades"] < 150:
        verdict = f"NOT ENOUGH DATA: {s0['trades']} trades at 3 days before. " + verdict
    return book("Favorites: politics & companies", strategies, verdict, main, ok, cal)


# ---------------------------------------------------------------- 3. macro tails

def fetch_macro(deadline):
    for s in MACRO:
        if time.time() > deadline:
            return
        fetch_series(f"gapsmacro_{s}", s, deadline, 8 * 24 + 6)


def bad_side_price(m, mid, bad):
    """Return (price of the bad-news contract, side that bets AGAINST it) for a strike, or None."""
    st = m["strike_type"]
    if st in ("greater", "greater_or_equal"):
        yes_is_bad = bad == "up"
    elif st in ("less", "less_or_equal"):
        yes_is_bad = bad == "down"
    else:
        return None
    return (mid, "no") if yes_is_bad else (1 - mid, "yes")


def score_macro():
    by_entry = {24: [], 168: []}
    names, cal = {}, []
    for s, (name, bad) in MACRO.items():
        data = D._load(f"gapsmacro_{s}", None)
        if not data or not data["candles"]:
            continue
        names[s] = name
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            for h in by_entry:
                q = E.quote(cs, close - h * 3600, max_age_h=6)
                if not q or q[1] - q[0] > 0.05 + 1e-9:
                    continue
                mid = (q[0] + q[1]) / 2
                r = bad_side_price(m, mid, bad)
                if not r:
                    continue
                if h == 24:
                    cal.append((r[0], (m["result"] == "yes") == (r[1] == "no")))
                if 0.05 <= r[0] <= 0.30:
                    b = bet(r[1], q[0], q[1], m["result"] == "yes")
                    if b:
                        by_entry[h].append({**b, "date": iso(close), "group": m["event_ticker"], "series": s})
    strategies = [summarize("Bet against bad-news tails 5-30c, 1 day before (main)", "All macro series pooled", by_entry[24], "group"),
                  summarize("Same, 7 days before", "All macro series pooled", by_entry[168], "group")]
    main = by_entry[24]
    for s in sorted({t["series"] for t in main}):
        sub = [t for t in main if t["series"] == s]
        strategies.append(summarize(f"1 day before: {names[s]} ({s})", "One series", sub, "group"))
    s0 = strategies[0]
    years = s0["by_year"]
    pos = sum(1 for v in years.values() if v["pnl"] > 0)
    months = max(1, len({t["date"][:7] for t in main}))
    avg_month = s0["pnl"] / months
    worst = s0.get("worst_group", 0)
    year_ok = (pos >= 4) if len(years) >= 5 else (len(years) >= 3 and pos == len(years))
    ok = s0["trades"] >= 60 and (s0["roi"] or -1) >= 0.03 and year_ok and (avg_month > 0 and -worst < 3 * avg_month)
    verdict = ("PASS" if ok else "FAIL") + (f": {s0['trades']} trades on {s0['groups']} releases, {pct(s0['roi'])} per $, "
                                            f"{pos} of {len(years)} years positive, worst release {money(worst)} vs "
                                            f"{money(avg_month)} average a month.")
    return book("Macro: sell scary tails", strategies, verdict, main, ok, cal)


# ---------------------------------------------------------------- 4a. gas

GAS = {"KXAAAGASD": "daily", "KXAAAGASW": "weekly"}
MONTHS = {m: i + 1 for i, m in enumerate(["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"])}


def ev_date(event):
    s = event.split("-")[1][:7]
    return dt.date(2000 + int(s[:2]), MONTHS[s[2:5]], int(s[5:7]))


def fetch_gas(deadline):
    for s in GAS:
        if time.time() > deadline:
            return
        fetch_series(f"gapsgas_{s}", s, deadline, 4 * 24 + 6)


def ncdf(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def model_trade(m, q, p_yes):
    best = None
    for side, price, chance in (("yes", q[1], p_yes), ("no", 1 - q[0], 1 - p_yes)):
        if not (0.03 <= price <= 0.97):
            continue
        n = max(1, math.floor(STAKE / price))
        edge = chance - price - taker_fee(n, price, C.FEE_RATE) / n
        if edge >= 0.05 and (best is None or edge > best[1]):
            best = (side, edge, chance)
    return best


def score_gas():
    daily = D._load("gapsgas_KXAAAGASD", {"markets": {}, "candles": {}})
    values = {}
    for m in daily["markets"].values():
        v = E._f(str(m.get("value") or "").replace("$", ""))
        if v:
            values[ev_date(m["event_ticker"])] = v
    days = sorted(values)
    out = {"daily 6h before": [], "weekly 72h before": [], "weekly 24h before": []}
    for s, kind in GAS.items():
        data = D._load(f"gapsgas_{s}", None)
        if not data:
            continue
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["result"] not in ("yes", "no") or m["strike_type"] != "greater" or E._f(m["floor"]) is None:
                continue
            close = D._ts(m["close_time"])
            target = ev_date(m["event_ticker"])
            for h in ((6,) if kind == "daily" else (72, 24)):
                entry = close - h * 3600
                known_day = dt.datetime.fromtimestamp(entry, ET).date()
                if dt.datetime.fromtimestamp(entry, ET).hour < 10:   # AAA posts in the morning
                    known_day -= dt.timedelta(days=1)
                hist = [d for d in days if d <= known_day][-31:]
                if len(hist) < 20 or (known_day - hist[-1]).days > 2:
                    continue
                last = values[hist[-1]]
                ch = [values[b] - values[a] for a, b in zip(hist, hist[1:]) if (b - a).days == 1]
                if len(ch) < 15:
                    continue
                mu = statistics.fmean(ch[-7:])
                sd = max(0.003, statistics.stdev(ch))
                hzn = max(1, (target - hist[-1]).days)
                p = 1 - ncdf((float(m["floor"]) - (last + hzn * mu)) / (sd * math.sqrt(hzn)))
                q = E.quote(cs, entry, max_age_h=3)
                if not q or q[1] - q[0] > 0.05 + 1e-9:
                    continue
                best = model_trade(m, q, p)
                if best:
                    b = bet(best[0], q[0], q[1], m["result"] == "yes")
                    key = f"{kind} {h}h before"
                    if b and key in out:
                        out[key].append({**b, "date": iso(close), "group": iso(close), "claimed": best[2]})
    strategies = [summarize(f"Gas model, {k}", "Normal(last AAA + drift, recent daily stdev), 5c edge", v) for k, v in out.items()]
    pooled = [t for v in out.values() for t in v]
    s0 = summarize("All gas trades", "Pass bar judged here", pooled)
    ok = s0["groups"] >= 30 and (s0["roi"] or -1) >= 0.05 and (s0["t"] or 0) >= 2.5
    verdict = ("PASS" if ok else "FAIL") + f": {s0['trades']} trades on {s0['groups']} days, {pct(s0['roi'])} per $, t {s0['t']}."
    if s0["groups"] < 30:
        verdict = f"NOT ENOUGH DATA ({s0['groups']} days, {len(values)} AAA values). " + verdict
    return book("Gas: AAA data-lag model", [s0] + strategies, verdict, pooled, ok)


# ---------------------------------------------------------------- 4b. TSA

TSA = {"KXTSAW": "weekly", "KXTSAD": "daily"}


def tsa_counts():
    """{date: travelers}: from Kalshi's daily TSA markets' settled values, topped up from tsa.gov."""
    out = {}
    data = D._load("gapstsa_KXTSAD", {"markets": {}})
    for m in data["markets"].values():
        v = E._f(str(m.get("value") or "").replace(",", ""))
        if v and v > 1000:
            out[ev_date(m["event_ticker"])] = v
    scraped = D._load("gaps_tsa_gov", {})
    for d, v in scraped.items():
        out.setdefault(dt.date.fromisoformat(d), v)
    return out


def fetch_tsa(deadline):
    for s in TSA:
        if time.time() > deadline:
            return
        fetch_series(f"gapstsa_{s}", s, deadline, 5 * 24 + 6)
    import urllib.request
    have = D._load("gaps_tsa_gov", {})
    for url in ["https://www.tsa.gov/travel/passenger-volumes"] + [f"https://www.tsa.gov/travel/passenger-volumes/{y}" for y in (2025, 2024)]:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"})
            html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
            n = 0
            for mo, dd, yy, num in re.findall(r"(\d{1,2})/(\d{1,2})/(\d{4})\s*</td>\s*<td[^>]*>\s*([\d,]+)", html):
                have[dt.date(int(yy), int(mo), int(dd)).isoformat()] = float(num.replace(",", ""))
                n += 1
            D.log(f"tsa.gov {url}: {n} days")
        except Exception as e:
            D.log(f"tsa.gov {url}: {e}")
    D._save("gaps_tsa_gov", have)


def score_tsa():
    counts = tsa_counts()
    weekly = D._load("gapstsa_KXTSAW", None)
    out = {96: [], 48: [], 24: []}
    errs = defaultdict(list)   # known-day count -> past relative errors (walk-forward)
    if weekly:
        rows = []
        for t, cs in weekly["candles"].items():
            m = weekly["markets"].get(t)
            if m and m["result"] in ("yes", "no") and m["strike_type"] in ("greater", "greater_or_equal") and E._f(m["floor"]):
                rows.append((D._ts(m["close_time"]), m, cs))
        rows.sort(key=lambda r: r[0])
        seen_err = set()
        for close, m, cs in rows:
            end = ev_date(m["event_ticker"])              # last day of the week (Sunday)
            week = [end - dt.timedelta(days=6 - i) for i in range(7)]
            actual = statistics.fmean(counts[d] for d in week) if all(d in counts for d in week) else None
            for h in out:
                entry = close - h * 3600
                now = dt.datetime.fromtimestamp(entry, ET)
                known_until = now.date() - dt.timedelta(days=1 if now.hour >= 10 else 2)
                known = [d for d in week if d <= known_until and d in counts]
                prev = {d: counts.get(d - dt.timedelta(days=7)) for d in week}
                if any(v is None for v in prev.values()):
                    continue
                ratio = (sum(counts[d] for d in known) / sum(prev[d] for d in known)) if known else 1.0
                est = statistics.fmean(counts[d] if d in known else prev[d] * ratio for d in week)
                k = len(known)
                past = [e for c, e in errs[k] if c < close - 7 * 86400]
                if actual and (m["event_ticker"], h) not in seen_err:
                    errs[k].append((close, actual / est - 1))
                    seen_err.add((m["event_ticker"], h))
                if len(past) < 8:
                    continue
                sd = max(0.003, statistics.pstdev(past))
                p = 1 - ncdf((float(m["floor"]) / est - 1) / sd)
                q = E.quote(cs, entry, max_age_h=3)
                if not q or q[1] - q[0] > 0.05 + 1e-9:
                    continue
                best = model_trade(m, q, p)
                if best:
                    b = bet(best[0], q[0], q[1], m["result"] == "yes")
                    if b:
                        out[h].append({**b, "date": iso(close), "group": m["event_ticker"], "claimed": best[2]})
    pooled = [t for v in out.values() for t in v]
    s0 = summarize("All TSA trades", "Pass bar judged here", pooled, "group")
    strategies = [s0] + [summarize(f"TSA model, {h}h before close", "Known days + last week's pattern, 5c edge", v, "group")
                         for h, v in out.items()]
    ok = s0["groups"] >= 30 and (s0["roi"] or -1) >= 0.05 and (s0["t"] or 0) >= 2.5
    verdict = ("PASS" if ok else "FAIL") + f": {s0['trades']} trades on {s0['groups']} weeks, {pct(s0['roi'])} per $, t {s0['t']}. {len(counts)} daily counts."
    if s0["groups"] < 30:
        verdict = f"NOT ENOUGH DATA ({s0['groups']} weeks). " + verdict
    return book("TSA: data-lag model", strategies, verdict, pooled, ok)


# ---------------------------------------------------------------- 5. mentions

def mention_series():
    meta = D._load("gaps_series_meta", None)
    if not meta:
        from . import scanner as S
        meta = S.series_meta()
        D._save("gaps_series_meta", meta)
    return sorted(s for s, v in meta.items() if "MENTION" in s or v.get("category") == "Mentions")


def fetch_mentions(deadline):
    for s in mention_series():
        if time.time() > deadline:
            return
        fetch_series(f"gapsmen_{s}", s, deadline, 30, MENTION_EVENTS_PER_SERIES, 40)


def score_mentions():
    out = {24: [], 6: [], 1: []}
    cal, early, early_priced = [], 0, 0
    for s in mention_series():
        data = D._load(f"gapsmen_{s}", None)
        if not data:
            continue
        evc = event_close(data["markets"])
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            early += closed_early(m, evc)
            for h in out:
                e = entry_ts(m, h, evc)
                q = E.quote(cs, e, max_age_h=2) if e else None
                if h == 6 and closed_early(m, evc) and q:
                    early_priced += 1
                if not q or q[1] - q[0] > 0.05 + 1e-9:
                    continue
                mid = (q[0] + q[1]) / 2
                if h == 6:
                    cal.append((mid, m["result"] == "yes"))
                if 0.10 <= mid < 0.80:
                    b = bet("no", q[0], q[1], m["result"] == "yes")
                    if b:
                        out[h].append({**b, "date": iso(close), "group": m["event_ticker"]})
    strategies = [summarize(f"Buy NO 10-80c, {h}h before close", "All mention series", v, "group") for h, v in out.items()]
    s0 = strategies[1]   # 6h is the middle entry
    qs = list(s0.get("by_quarter", {}).values())
    last2 = qs[-2:] if len(qs) >= 2 else []
    ok = (s0["roi"] or -1) >= 0.03 and (s0["t"] or 0) >= 3 and len(last2) == 2 and all(v["pnl"] > 0 for v in last2)
    trend = ", ".join(f"{q} {pct(v['roi'])}" for q, v in s0.get("by_quarter", {}).items())
    verdict = ("PASS" if ok else "FAIL") + f": 6h before, {s0['trades']} trades, {pct(s0['roi'])} per $, t {s0['t']}. By quarter: {trend}. {early} markets closed early ({early_priced} had a price at entry)."
    return book("Mentions: buy NO (trend check)", strategies, verdict, out[6], ok, cal)


# ---------------------------------------------------------------- output

def pct(v):
    return "–" if v is None else f"{v * 100:+.1f}%"


def money(v):
    return f"{'+' if v >= 0 else '−'}${abs(v):.2f}"


def book(name, strategies, verdict, trades, ok, cal=None):
    dates = sorted(t["date"] for t in trades)
    return {"name": name, "events": len({t.get("group", t["date"]) for t in trades}),
            "first": dates[0] if dates else "–", "last": dates[-1] if dates else "–",
            "verdict": {"text": verdict, "pass": ok}, "strategies": strategies, "sweeps": {},
            "market_calibration": calib(cal or [])}


FETCH = {"coins": fetch_coins, "macro": fetch_macro, "gas": fetch_gas, "tsa": fetch_tsa, "fav": fetch_fav, "mentions": fetch_mentions}
SCORE = {"coins": score_coins, "fav": score_fav, "macro": score_macro, "gas": score_gas, "tsa": score_tsa, "mentions": score_mentions}


def write(books):
    old = {}
    if OUT_JSON.exists():
        try:
            old = json.loads(OUT_JSON.read_text()).get("books", {})
        except Exception:
            old = {}
    old.update(books)
    OUT_JSON.write_text(json.dumps({"generated_at": dt.datetime.now(UTC).isoformat(timespec="seconds"),
                                    "stake": STAKE, "books": old}, indent=1))
    lines = ["# Gap research round 3: backtests", "",
             f"Run {dt.datetime.now(UTC):%Y-%m-%d %H:%M} UTC. Rules and pass bars are in `kalshi_analyzer/backtest/gaps.py`,",
             "fixed before the data was looked at. Taker fills at the hourly quote, Kalshi taker fee, $10 a trade.", ""]
    for key, b in old.items():
        lines += [f"## {b['name']}", "", f"**Verdict:** {b['verdict']['text']}", "",
                  "| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for s in b["strategies"]:
            if not s["trades"]:
                continue
            lines.append(f"| {s['name']} | {s['trades']} | {s['win_rate']:.0%} | {money(s['pnl'])} | {pct(s['roi'])} | "
                         f"{s['t']} | {money(s['first_half'])} | {money(s['second_half'])} | {money(s['max_drawdown'])} |")
        s0 = next((s for s in b["strategies"] if s["trades"]), None)
        if s0 and s0.get("by_year"):
            lines += ["", "By year (first row): " + ", ".join(f"{y} {money(v['pnl'])} ({pct(v['roi'])}, {v['trades']} tr)"
                                                              for y, v in s0["by_year"].items())]
        lines.append("")
    OUT_MD.write_text("\n".join(lines))
    D.log(f"wrote {OUT_MD} and {OUT_JSON}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="all", choices=["fetch", "score", "all"])
    ap.add_argument("--only", default="")
    ap.add_argument("--budget", type=float, default=280, help="minutes of downloading")
    a = ap.parse_args()
    only = [x for x in a.only.split(",") if x] or list(FETCH)
    deadline = time.time() + a.budget * 60
    if a.cmd in ("fetch", "all"):
        # pass 1: each idea gets an equal share so every one gets some data early; pass 2: the rest of the time
        share = a.budget * 60 / max(1, len(only))
        for rnd in (1, 2):
            for k in only:
                if k in FETCH and time.time() < deadline:
                    D.log(f"=== fetch {k} (pass {rnd})")
                    try:
                        FETCH[k](min(deadline, time.time() + share) if rnd == 1 else deadline)
                    except Exception as e:
                        D.log(f"fetch {k} failed: {e}")
    if a.cmd in ("score", "all"):
        books = {}
        for k in only:
            if k in SCORE:
                try:
                    books[k] = SCORE[k]()
                    D.log(f"{k}: {books[k]['verdict']['text']}")
                except Exception as e:
                    import traceback
                    traceback.print_exc()
                    D.log(f"score {k} failed: {e}")
        write(books)


if __name__ == "__main__":
    main()
