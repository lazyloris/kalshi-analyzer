"""Scary economic tails, round 2: CPI and unemployment only, judged on data round 3 never scored.

Why a round 2: round 3 (gaps.py, 12-16) pooled 8 macro series and FAILED (-2.0%/$ on 297 trades), but its
CPI and unemployment rows looked good (U3 +15%, core CPI +13%, CPI +8-9%, core CPI YoY -10%). Re-testing
those rows on the SAME markets would be cherry-picking, so this test only counts markets round 3 did not score.

PRE-REGISTERED 2026-12-16, before this script was run (do not change after seeing results):
  series: every Kalshi series (any category) whose ticker or title names US CPI / inflation or the US
          unemployment rate, found by name search, plus the round-3 tickers. Other countries and daily
          "Truflation"-style indexes are left out. Higher inflation and higher unemployment are the bad news.
  rule:   1 day (24h) before close, if the bad-news side of a strike ("above X" YES for these) has a mid of 5-30c
          and the spread is <= 5c, bet AGAINST it as a taker at the quote, $10, Kalshi taker fee.
          Identical to round 3's rule. Every market counts, early-closed ones included.
  unseen: a market is unseen if round 3's cache has no scored candles for it (older listings, renamed series).
  pass:   on UNSEEN markets only: >= 40 trades, return >= +3% per $, t (grouped by release) >= 2.0, and both
          halves (by date) positive. Fewer than 40 unseen trades = NOT ENOUGH DATA (then the only honest test
          left is forward paper trading).
  Also reported for context, NOT judged: the same rule on the seen markets (round 3's numbers again).
"""
import argparse
import datetime as dt
import json
import re
import time
from collections import Counter, defaultdict

from .. import config as C
from . import data as D
from . import engine as E
from . import gaps as G

OUT_MD = C.ROOT / "reports" / "macro_tails.md"
NAME_RE = re.compile(r"CPI|INFLATION|UNEMPLOY|\bU-?3\b|JOBLESS RATE", re.I)
SKIP_RE = re.compile(r"truflation|uk\b|britain|canada|china|euro|japan|german|australia|india|mexico|brazil|"
                     r"argentin|turk|france|ital|spain|korea|russia|venezuela|pce|ppi|gdp|claims|payroll|fed\b|"
                     r"mention|say|said", re.I)
ROUND3 = [s for s in G.MACRO if any(k in s for k in ("CPI", "U3"))]


def discover():
    from . import scanner as S
    meta = S.series_meta()
    found = {}
    for s, m in meta.items():
        text = f"{s} {m['title']}"
        if NAME_RE.search(text) and not SKIP_RE.search(m["title"]):
            found[s] = m
    for s in ROUND3:
        found.setdefault(s, {"title": G.MACRO[s][0], "category": "?"})
    return found


def seen_tickers():
    seen = set()
    for s in G.MACRO:
        data = D._load(f"gapsmacro_{s}", None)
        if data:
            seen |= set(data.get("candles", {}))
    return seen


def fetch(found, deadline):
    for s in sorted(found):
        if time.time() > deadline:
            D.log("time budget used up")
            return
        G.fetch_series(f"macro2_{s}", s, deadline, 24 + 6)


def probe(found, seen):
    rows = []
    for s in sorted(found):
        data = D._load(f"macro2_{s}", {"markets": {}, "candles": {}})
        years, cyears, src = Counter(), Counter(), Counter()
        for t, m in data["markets"].items():
            y = (m.get("close_time") or "????")[:4]
            years[y] += 1
            src[m.get("source", "?")] += 1
            if data["candles"].get(t):
                cyears[y] += 1
        new = sum(1 for t in data["candles"] if t not in seen and data["candles"][t])
        rows.append((s, found[s].get("title", ""), found[s].get("category", ""), dict(sorted(years.items())),
                     dict(sorted(cyears.items())), dict(src), new))
    return rows


def score(found, seen):
    unseen, seen_tr = [], []
    per = defaultdict(list)
    for s in sorted(found):
        data = D._load(f"macro2_{s}", None)
        if not data:
            continue
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not cs or not m or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            q = E.quote(cs, close - 24 * 3600, max_age_h=6)
            if not q or q[1] - q[0] > 0.05 + 1e-9:
                continue
            mid = (q[0] + q[1]) / 2
            r = G.bad_side_price(m, mid, "up")
            if not r or not (0.05 <= r[0] <= 0.30):
                continue
            b = G.bet(r[1], q[0], q[1], m["result"] == "yes")
            if not b:
                continue
            tr = {**b, "date": G.iso(close), "group": m["event_ticker"], "series": s}
            (seen_tr if t in seen else unseen).append(tr)
            if t not in seen:
                per[s].append(tr)
    u = G.summarize("UNSEEN markets: bet against CPI/unemployment tails 5-30c, 1 day before (judged)",
                    "Markets round 3 never scored", unseen, "group")
    sv = G.summarize("Seen markets (round 3 again, context only)", "Same rule on round-3 markets", seen_tr, "group")
    strategies = [u, sv] + [G.summarize(f"Unseen: {found[s].get('title', s)} ({s})", "One series", per[s], "group")
                            for s in sorted(per)]
    if u["trades"] < 40:
        verdict = f"NOT ENOUGH DATA: {u['trades']} unseen trades (need 40)."
        ok = False
    else:
        ok = (u["roi"] or -1) >= 0.03 and (u["t"] or 0) >= 2.0 and u["first_half"] > 0 and u["second_half"] > 0
        verdict = ("PASS" if ok else "FAIL") + (f": unseen {u['trades']} trades on {u['groups']} releases, "
                                                f"{G.pct(u['roi'])} per $, t {u['t']}, halves "
                                                f"{G.money(u['first_half'])} / {G.money(u['second_half'])}.")
    return G.book("Macro tails round 2: CPI + unemployment, unseen data", strategies, verdict, unseen, ok)


def report(rows, b):
    lines = ["# Scary economic tails, round 2 (CPI + unemployment, unseen data)", "",
             f"Run {dt.datetime.now(G.UTC):%Y-%m-%d %H:%M} UTC. Pre-registered rules and pass bar: "
             "`kalshi_analyzer/backtest/macro_tails.py`.", "", f"**Verdict:** {b['verdict']['text']}", "",
             "| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |",
             "|---|---|---|---|---|---|---|---|---|"]
    for s in b["strategies"]:
        if s["trades"]:
            lines.append(f"| {s['name']} | {s['trades']} | {s['win_rate']:.0%} | {G.money(s['pnl'])} | {G.pct(s['roi'])} | "
                         f"{s['t']} | {G.money(s['first_half'])} | {G.money(s['second_half'])} | {G.money(s['max_drawdown'])} |")
    s0 = b["strategies"][0]
    if s0.get("by_year"):
        lines += ["", "Unseen by year: " + ", ".join(f"{y} {G.money(v['pnl'])} ({G.pct(v['roi'])}, {v['trades']} tr)"
                                                     for y, v in s0["by_year"].items())]
    lines += ["", "## Data found", "", "| Series | Title | Category | Settled markets by year | With candles | Source | Unseen with candles |",
              "|---|---|---|---|---|---|---|"]
    for r in rows:
        lines.append("| " + " | ".join(str(x) for x in r) + " |")
    OUT_MD.write_text("\n".join(lines) + "\n")
    G.write({"macro2": b})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=150)
    a = ap.parse_args()
    deadline = time.time() + a.budget * 60
    found = discover()
    D.log(f"series found: {json.dumps({s: m.get('title') for s, m in found.items()})}")
    seen = seen_tickers()
    D.log(f"round-3 scored tickers: {len(seen)}")
    fetch(found, deadline)
    rows = probe(found, seen)
    b = score(found, seen)
    D.log(b["verdict"]["text"])
    report(rows, b)


if __name__ == "__main__":
    main()
