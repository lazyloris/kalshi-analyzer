"""15-minute up/down, follow-up (owner, 2026-12-19): is a 70/30 price with 3 minutes left a different game
from 70/30 with 10 minutes left, and does it depend on whether the bigger chart is trending up or down?

PRE-REGISTERED before scoring (data is the cache from updown15.py):

  Grid   Minute into the window m in {3, 5, 7, 10, 12, 13} (12 down to 2 minutes left)
         x favorite's ask band {60-70c, 70-80c, 80-90c, 90-97c}
         x 1h trend before entry (Coinbase last 60 min) AGREES or DISAGREES with the favorite
         x side: buy the FAVORITE or buy the UNDERDOG. Taker at the ask + 0.07 p(1-p) fee, $10, held.
         One trade per market per (minute) cell.
  Split  Same days as updown15: first 80% of days = search, last 20% = held-out test.
  Pick   The single cell with the highest t (by day) on the search days, needing >= 300 trades there.
  Pass   That one cell on the held-out days: >= 100 trades, >= +2%/$ after fees, t (by day) >= 2.5,
         both halves positive. The full grid on the test days is context only (96 cells: some will look
         good by luck).
"""
import datetime as dt
import math
import statistics
from collections import defaultdict

from .. import config as C
from . import data as D
from . import updown15 as U

OUT = C.ROOT / "reports" / "updown15_late.md"
MINUTES = (3, 5, 7, 10, 12, 13)
BANDS = ((0.60, 0.70), (0.70, 0.80), (0.80, 0.90), (0.90, 0.97))


def trades():
    out = []
    for series, product in U.SERIES.items():
        kd = D._load(f"ud15_{series}", None)
        cb = {int(k): v for k, v in (D._load(f"cb1m_{product}", {}) or {}).items()}
        if not kd or not cb:
            continue
        for t, m in kd["markets"].items():
            cs = kd["candles"].get(t)
            if not cs or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            opn = close - 900
            up = m["result"] == "yes"
            for mi in MINUTES:
                ts = opn + mi * 60
                q = U.quote_at(cs, ts)
                px, old = U.last_close(cb, ts), U.last_close(cb, ts - 3600)
                if not q or not px or not old:
                    continue
                fav_yes = (q[0] + q[1]) / 2 >= 0.5
                fav_ask = q[1] if fav_yes else 1 - q[0]
                dog_ask = 1 - q[0] if fav_yes else q[1]
                band = next((b for b in BANDS if b[0] <= fav_ask < b[1] + 1e-9), None)
                if not band:
                    continue
                agree = (px > old) == fav_yes
                fav_won = up == fav_yes
                day = dt.datetime.fromtimestamp(ts, dt.timezone.utc).date().isoformat()
                for side, cost, won in (("favorite", fav_ask, fav_won), ("underdog", dog_ask, not fav_won)):
                    if not (0.02 < cost < 0.98):
                        continue
                    pnl = U.STAKE / cost * (1.0 if won else 0.0) - U.STAKE - U.fee(cost)
                    out.append({"cell": (mi, band, "agrees" if agree else "against", side), "day": day, "pnl": pnl, "won": won})
    return out


def stats(rows):
    by_day = defaultdict(float)
    for r in rows:
        by_day[r["day"]] += r["pnl"]
    days = sorted(by_day)
    half = len(days) // 2
    n = len(rows)
    return {"n": n, "ret": sum(r["pnl"] for r in rows) / (n * U.STAKE) if n else 0.0,
            "win": sum(r["won"] for r in rows) / n if n else 0.0, "t": U.tstat([by_day[d] for d in days]),
            "h1": sum(by_day[d] for d in days[:half]), "h2": sum(by_day[d] for d in days[half:])}


def label(c):
    mi, b, tr, side = c
    return f"{mi} min in ({15 - mi} left), fav {b[0] * 100:.0f}-{b[1] * 100:.0f}c, 1h trend {tr}, buy {side}"


def main():
    rows = trades()
    days = sorted({r["day"] for r in rows})
    if len(days) < 30:
        OUT.write_text("Not enough cached data. Run updown15 first.\n")
        return
    cut = days[int(len(days) * 0.8)]
    search = defaultdict(list)
    test = defaultdict(list)
    for r in rows:
        (search if r["day"] < cut else test)[r["cell"]].append(r)
    s_stats = {c: stats(v) for c, v in search.items()}
    ok = [c for c, s in s_stats.items() if s["n"] >= 300]
    best = max(ok, key=lambda c: s_stats[c]["t"])
    t = stats(test.get(best, []))
    passed = t["n"] >= 100 and t["ret"] >= 0.02 and t["t"] >= 2.5 and t["h1"] > 0 and t["h2"] > 0
    L = [f"# 15-minute up/down: late-window favorites x trend ({dt.date.today()})\n",
         "Rules: top of kalshi_analyzer/backtest/updown15_late.py.\n",
         f"Search days {days[0]} .. before {cut}; held-out test {cut} .. {days[-1]}.\n",
         f"## Judged cell\n\nPicked on search days: **{label(best)}** "
         f"(search: {s_stats[best]['n']} trades, {U.pct(s_stats[best]['ret'])}, t {s_stats[best]['t']:.1f})\n",
         f"- Held-out: {t['n']} trades, win {t['win'] * 100:.1f}%, **{U.pct(t['ret'])}** per $, t {t['t']:.2f}, halves ${t['h1']:+.0f} / ${t['h2']:+.0f}",
         f"- **Verdict: {'PASS' if passed else 'FAIL'}** (bar: 100+ trades, +2%/$, t >= 2.5, both halves up)\n",
         "## Whole grid (context only; with 96 cells a few will look good by luck)\n",
         "Win% vs price: a fair price means win% is about equal to the average price paid.\n",
         "| Minute (left) | Fav band | 1h trend | Buy | Search trades | Search ret | Test trades | Test win | Test ret | Test t |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for c in sorted(set(search) | set(test), key=lambda c: (c[3], c[0], c[1], c[2])):
        s, x = s_stats.get(c, stats([])), stats(test.get(c, []))
        mi, b, tr, side = c
        L.append(f"| {mi} ({15 - mi}) | {b[0] * 100:.0f}-{b[1] * 100:.0f}c | {tr} | {side} | {s['n']} | {U.pct(s['ret'])} | "
                 f"{x['n']} | {x['win'] * 100:.0f}% | {U.pct(x['ret'])} | {x['t']:.1f} |")
    agg = defaultdict(list)
    for r in rows:
        if r["day"] >= cut:
            agg[(r["cell"][2], r["cell"][3])].append(r)
    L.append("\nPooled over all minutes and bands, held-out days:\n")
    for k in sorted(agg):
        x = stats(agg[k])
        L.append(f"- 1h trend {k[0]}, buy {k[1]}: {x['n']} trades, win {x['win'] * 100:.1f}%, {U.pct(x['ret'])}, t {x['t']:.1f}")
    OUT.write_text("\n".join(L) + "\n")
    D.log(f"late: best {label(best)} -> {t}")


if __name__ == "__main__":
    main()
