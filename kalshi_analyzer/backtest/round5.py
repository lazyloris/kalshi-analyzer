"""Research round 5 (2026-12-16). PRE-REGISTERED before any of these was fetched or scored:

R7  Crypto "after economic events" ladders (KXBTCEVENT, KXETHEVENT, KXSOLEVENT: "above $X" at short closes
    around data releases). The live upside-NO rule UNCHANGED: 4h before close, "above" strike with YES bid 3-12c,
    spread <= 3c, buy NO as a taker, $10. Context (not judged): 1h before.
    Pass: >= 100 trades, >= +1.5%/$, t (by event) >= 2.5, both halves positive.

R8  Daily upside touch / breakout long shots (KXBTCRALLY2/5/10, KXBTCMAXD, KXETHMAXD, KXSOLMAXD, KXXRPMAXD):
    4h before the event's scheduled close, YES mid 3-12c, spread <= 3c: buy NO, taker, $10. Markets already closed
    (touched) at entry are skipped. Pass: >= 100 trades, >= +1.5%/$, t (by day) >= 2.5, both halves positive.

R9  Resting-order (maker) version of the live Crypto upside NO rule, on the BTC/ETH backtest candidates:
    at 4h before the 5pm close, on each strike the taker rule would buy (YES bid 3-12c, spread <= 3c), rest a NO bid
    at 1 - YES ask (i.e. offer YES at the ask) until 2h before close; cancel if unfilled. A fill counts only after
    500 contracts have traded at or through our price (last in line). Kalshi maker fee 0.0175 p(1-p) unless the
    series is taker-only. 100 and 2,000 contracts shown as context, plus "maker, else taker at 2h".
    Pass: fill rate >= 40%, filled orders' return per $ >= the taker rule's on the same candidates + 1 point,
    t (by day) >= 3, both halves positive.
"""
import datetime as dt
import math
import statistics
import sys
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from ..model import taker_fee
from . import data as D
from . import engine as E
from . import fav_extra as F
from . import gaps as G

OUT = C.ROOT / "reports" / "round5.md"
EVENTS = ["KXBTCEVENT", "KXETHEVENT", "KXSOLEVENT"]
TOUCHD = ["KXBTCRALLY2", "KXBTCRALLY5", "KXBTCRALLY10", "KXBTCMAXD", "KXETHMAXD", "KXSOLMAXD", "KXXRPMAXD"]
Q_MAIN, QS = 500, (100, 500, 2000)


# ---------------------------------------------------------------- R7 / R8

def fetch_kalshi(deadline):
    for s in EVENTS + TOUCHD:
        if time.time() > deadline:
            return
        G.fetch_series(f"r5_{s}", s, deadline, 6)


def score_ladders(series, label, hours, key, use_event_close, need_greater, bar_group):
    by_h = {h: [] for h in hours}
    per = defaultdict(list)
    for s in series:
        data = D._load(f"r5_{s}", None)
        if not data or not data["candles"]:
            continue
        evc = G.event_close(data["markets"])
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not cs or not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            if need_greater and m["strike_type"] not in ("greater", "greater_or_equal"):
                continue
            for h in hours:
                e = G.entry_ts(m, h, evc) if use_event_close else D._ts(m["close_time"]) - h * 3600
                q = E.quote(cs, e, max_age_h=1) if e else None
                if not q or q[1] - q[0] > 0.03 + 1e-9:
                    continue
                p = q[0] if need_greater else (q[0] + q[1]) / 2
                if not (0.03 <= p < 0.12 + (0 if need_greater else 1e-9)):
                    continue
                b = G.bet("no", q[0], q[1], m["result"] == "yes")
                if b:
                    tr = {**b, "date": G.iso(e), "group": m["event_ticker"] if bar_group == "event" else G.iso(e), "series": s}
                    by_h[h].append(tr)
                    if h == hours[0]:
                        per[s].append(tr)
    main = by_h[hours[0]]
    m0 = G.summarize(f"{label}: buy NO on long shots, {hours[0]}h before close (judged)", "Pooled", main, "group")
    strategies = [m0] + [G.summarize(f"Context: {h}h before", "Not judged", by_h[h], "group") for h in hours[1:]]
    strategies += [G.summarize(f"{hours[0]}h: {s}", "One series", per[s], "group") for s in sorted(per)]
    if m0["trades"] < 100:
        return G.book(f"Round 5: {label}", strategies, f"NOT ENOUGH DATA: {m0['trades']} trades (need 100).", main, False)
    ok = (m0["roi"] or -1) >= 0.015 and (m0["t"] or 0) >= 2.5 and m0["first_half"] > 0 and m0["second_half"] > 0
    v = ("PASS" if ok else "FAIL") + (f": {m0['trades']} trades, {G.pct(m0['roi'])} per $, t {m0['t']}, halves "
                                      f"{G.money(m0['first_half'])} / {G.money(m0['second_half'])}.")
    return G.book(f"Round 5: {label}", strategies, v, main, ok)


# ---------------------------------------------------------------- R9 maker upside NO

def maker_fee(n, p, fee_type):
    return 0.0 if fee_type == "quadratic" else math.ceil(0.0175 * n * p * (1 - p) * 100 - 1e-9) / 100


def upside_candidates():
    out = []
    for s in ("KXBTCD", "KXETHD"):
        data = D._load(f"kalshi_{s}", None)
        if not data:
            D.log(f"{s}: no cache")
            continue
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["strike_type"] != "greater" or not m.get("close_time") or m["result"] not in ("yes", "no"):
                continue
            close = D._ts(m["close_time"])
            if dt.datetime.fromtimestamp(close, G.ET).hour != 17:
                continue
            e = close - 4 * 3600
            q = E.quote(cs, e, max_age_h=1)
            if not q or not (0.03 <= q[0] < 0.12) or q[1] - q[0] > 0.03 + 1e-9:
                continue
            q2 = E.quote(cs, close - 2 * 3600, max_age_h=1)
            out.append({"series": s, "ticker": t, "entry": e, "close": close, "bid": q[0], "ask": q[1], "won_yes": m["result"] == "yes",
                        "source": m.get("source", "live"), "day": G.iso(close), "late": q2})
    return out


def fetch_trades(cands, deadline, workers=6):
    cache = D._load("r5_trades", {})
    todo = [c for c in cands if c["ticker"] not in cache]
    D.log(f"maker: {len(todo)} markets need trades ({len(cache)} cached)")

    def job(c):
        try:
            return c["ticker"], F.market_trades(c["ticker"], c["entry"] - 60, c["close"] - 2 * 3600, c["source"] == "historical")
        except Exception as e:
            D.log(f"  trades {c['ticker']}: {e}")
            return c["ticker"], None
    with ThreadPoolExecutor(workers) as ex:
        for i in range(0, len(todo), 200):
            if time.time() > deadline:
                D.log("  maker: trade budget used up")
                break
            for t, rows in ex.map(job, todo[i:i + 200]):
                if rows is not None:
                    cache[t] = rows
            D._save("r5_trades", cache)
    D._save("r5_trades", cache)
    return cache


def score_maker(fees):
    cands = upside_candidates()
    trades = D._load("r5_trades", {})
    have = [c for c in cands if c["ticker"] in trades]
    taker, rows = [], {q: [] for q in QS}
    fallback = []
    for c in have:
        tb = G.bet("no", c["bid"], c["ask"], c["won_yes"])
        if tb:
            taker.append({**tb, "date": c["day"], "group": c["day"]})
        for q in QS:
            cum, filled = 0.0, False
            for ts, p, n, side in trades[c["ticker"]]:
                if c["entry"] < ts <= c["close"] - 2 * 3600 and side == "yes" and p >= c["ask"] - 1e-9:
                    cum += n
                    if cum >= q:
                        filled = True
                        break
            price = round(1 - c["ask"], 4)
            if filled:
                k = math.floor(G.STAKE / price)
                cost = k * price + maker_fee(k, price, fees.get(c["series"], "unknown"))
                rows[q].append({"pnl": (0 if c["won_yes"] else k) - cost, "cost": cost, "won": not c["won_yes"], "price": price,
                                "date": c["day"], "group": c["day"]})
                if q == Q_MAIN:
                    fallback.append(rows[q][-1])
            elif q == Q_MAIN and c["late"] and 0 < c["late"][0] and c["late"][1] - c["late"][0] <= 0.05:
                b = G.bet("no", c["late"][0], c["late"][1], c["won_yes"])
                if b:
                    fallback.append({**b, "date": c["day"], "group": c["day"]})
    tk = G.summarize("Taker rule on the same candidates (live rule)", "Benchmark", taker)
    mk = {q: G.summarize(f"Maker, filled after {q} contracts" + (" (judged)" if q == Q_MAIN else ""), "Resting NO bid at 1 - YES ask, 4h to 2h before close",
                         rows[q]) for q in QS}
    fb = G.summarize("Maker, else taker at 2h (context)", "Not judged", fallback)
    m0 = mk[Q_MAIN]
    fill_rate = (m0["trades"] / len(have)) if have else 0
    strategies = [m0, tk, mk[100], mk[2000], fb]
    if not have or m0["trades"] < 50:
        return G.book("Round 5: resting orders for Crypto upside NO", strategies,
                      f"NOT ENOUGH DATA: {len(have)} candidates with trade data, {m0['trades']} fills.", rows[Q_MAIN], False), fill_rate, len(cands), len(have)
    ok = (fill_rate >= 0.40 and (m0["roi"] or -1) >= (tk["roi"] or 0) + 0.01 and (m0["t"] or 0) >= 3
          and m0["first_half"] > 0 and m0["second_half"] > 0)
    v = ("PASS" if ok else "FAIL") + (f": fill rate {fill_rate:.0%} ({m0['trades']} of {len(have)}), filled {G.pct(m0['roi'])} per $ "
                                      f"vs taker {G.pct(tk['roi'])}, t {m0['t']}, halves {G.money(m0['first_half'])} / {G.money(m0['second_half'])}.")
    return G.book("Round 5: resting orders for Crypto upside NO", strategies, v, rows[Q_MAIN], ok), fill_rate, len(cands), len(have)


# ---------------------------------------------------------------- main

def fee_types():
    out = {}
    for s in ("KXBTCD", "KXETHD"):
        try:
            out[s] = (get_json(f"{C.KALSHI_API}/series/{s}", {}).get("series") or {}).get("fee_type") or "unknown"
        except Exception:
            out[s] = "unknown"
    return out


def run(budget_min=280):
    t0 = time.time()
    fetch_kalshi(t0 + budget_min * 60 * 0.4)
    cands = upside_candidates()
    D.log(f"maker candidates: {len(cands)}")
    fetch_trades(cands, t0 + budget_min * 60)
    fees = fee_types()
    books = {}
    books["r5events"] = score_ladders(EVENTS, "crypto 'after economic events' ladders", (4, 1), "events", False, True, "event")
    books["r5touchd"] = score_ladders(TOUCHD, "daily crypto breakout / high-of-day long shots", (4, 2), "touchd", True, False, "day")
    mk, fr, nc, nh = score_maker(fees)
    books["r5maker"] = mk
    lines = ["# Research round 5: backtests", "", f"Run {dt.datetime.now(G.UTC):%Y-%m-%d %H:%M} UTC. Rules fixed before scoring: "
             "`kalshi_analyzer/backtest/round5.py`. Fee types: " + str(fees) + f". Maker candidates {nc}, with trade data {nh}.", ""]
    for b in books.values():
        lines += [f"## {b['name']}", "", f"**Verdict:** {b['verdict']['text']}", "",
                  "| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |", "|---|---|---|---|---|---|---|---|"]
        for s in b["strategies"]:
            if s["trades"]:
                lines.append(f"| {s['name']} | {s['trades']} | {s['win_rate']:.0%} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | "
                             f"{s['t']} | {G.money(s['first_half'])} | {G.money(s['second_half'])} |")
        lines.append("")
    OUT.write_text("\n".join(lines) + "\n")
    G.write(books)
    D.log("\n".join(lines))


if __name__ == "__main__":
    run()
