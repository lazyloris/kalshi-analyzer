"""Edge scan that starts from "why would the market pay us?" (owner, 12-21). Cache only, no Kalshi calls.

python -m kalshi_analyzer.backtest.payer_scan

PRE-REGISTERED (written before scoring, 2026-12-21 evening AZ). Each idea names who overpays:

  props   Fans like betting that their player goes OVER a number. We buy NO on "player gets X+" (NFL, NBA,
          NHL), YES mid 15-60c. Big traders may skip these: small markets, low limits.
  overs   Same habit for game totals: we buy NO on "over X points", the strike nearest 50c in each game.
  popular Fans overpay for famous teams. We bet against a fixed list of popular NFL and NBA teams on the
          winner market, when their YES mid is 20-80c.
  hype    Fans overrate their movie, song or video. We buy NO on entertainment "at least X" / "will win"
          markets, YES mid 10-60c, 24h before close.

  Entry for sports: 6h before the event's latest close (before kickoff for nearly every game).
  Spread <= 4c. Taker price = 1 - YES bid. $30 a bet, Kalshi fee rounded up to the cent.
  Bets on the same day count as ONE result (t is computed on daily returns).
  We've already tried 50+ ideas, so luck alone throws up t = 2-3. The bar here is t >= 3.3.
  The newest 30% of days stays unseen. It's opened only for an idea that, on the older 70%, makes
  money with t >= 2 AND still makes money when every price is 1c worse.
  PASS = opened, newest 30% profitable even at 1c worse, whole-period t >= 3.3, 100+ bets.
  Caveat known up front: an earlier review looked at cheap (<15c) props in part of this data and found them fair.

  Crypto upside NO, does the REASON hold? (explanation check, never a new filter for the locked test)
   A. Not just a falling market: replace what happened with a symmetric, no-trend version of the same
      1pm-5pm moves (every move counted once up and once down, scaled by recent volatility).
      NO should still beat its price.
   B. People overpay for "moons" more than for crashes: NO on upside long shots should beat the mirror
      bet against downside long shots (YES at 88-97c).
   C. More hopeful buyers, more edge: larger after the coin rose in the last 24h, on weekends, and in
      busier contracts.
"""
import datetime as dt
import json
import math
import statistics
from collections import defaultdict

from .. import config as C
from . import data as D
from . import engine as E
from . import gaps as G
from . import round5 as R5

OUT_MD = C.ROOT / "reports" / "payer_scan.md"
STAKE = 30.0
T_BAR, T_OPEN = 3.3, 2.0
PROPS = ("KXNFLRSHYDS", "KXNFLRECYDS", "KXNFLREC", "KXNFLPASSYDS", "KXNFLTD", "KXNFLRSHATT", "KXNFLPASSTDS",
         "KXNBAPTS", "KXNBAREB", "KXNBAAST", "KXNBA3PT", "KXNBAPRA", "KXNHLGOAL", "KXNHLPTS", "KXNHLAST")
TOTALS = ("KXNFLTOTAL", "KXNBATOTAL", "KXNCAAFTOTAL", "KXNCAAMBTOTAL", "KXNCAAWBTOTAL", "KXNHLTOTAL")
POPULAR = {"KXNFLGAME": {"DAL", "KC", "PHI", "SF", "GB", "PIT"}, "KXNBAGAME": {"LAL", "GSW", "NYK", "BOS"}}
HYPE = ("KXRT", "KXTOPSONG", "KXYTVIEWSW", "KXYTVIEWSD", "KXTOPALBUM", "KXTOPARTIST", "KXTOPMODEL", "KXSPOTIFYD",
        "KXSPOTIFYW", "KXNETFLIXRANKSHOW", "KXNETFLIXRANKMOVIE", "KXDANCINGWITHTHESTARS")


def fee(n, p):
    """Kalshi: 7% x contracts x p x (1-p), whole order rounded up to the cent (retail accounts)."""
    return math.ceil(0.07 * n * p * (1 - p) * 100 - 1e-9) / 100


def bet(price, won, stake=STAKE, worse=0.0):
    p = min(0.99, price + worse)
    n = max(1, math.floor(stake / p))
    cost = n * p + fee(n, p)
    return {"price": p, "won": won, "cost": cost, "pnl": (n if won else 0) - cost}


def quotes(series, hours):
    """Every market in a scan cache with a fresh quote `hours` before its event's latest close."""
    d = D._load(f"scan_{series}", None)
    if not d:
        return
    last = defaultdict(int)
    for m in d["markets"].values():
        if m.get("close_time"):
            last[m["event_ticker"]] = max(last[m["event_ticker"]], D._ts(m["close_time"]))
    for t, cs in d["candles"].items():
        m = d["markets"].get(t)
        if not m or m["result"] not in ("yes", "no"):
            continue
        ts = last[m["event_ticker"]] - hours * 3600
        if D._ts(m["close_time"]) <= ts:
            continue
        q = E.quote(cs, ts, max_age_h=2)
        if q and 0 < q[0] < q[1] < 1 and q[1] - q[0] <= 0.04 + 1e-9:
            yield {"series": series, "ticker": t, "event": m["event_ticker"], "bid": q[0], "ask": q[1],
                   "mid": (q[0] + q[1]) / 2, "yes": m["result"] == "yes", "date": G.iso(ts)}


def picks():
    out = {"props": [], "overs": [], "popular": [], "hype": []}
    for s in PROPS:
        out["props"] += [q for q in quotes(s, 6) if 0.15 <= q["mid"] <= 0.60]
    for s in TOTALS:
        by = defaultdict(list)
        for q in quotes(s, 6):
            by[q["event"]].append(q)
        near = [min(v, key=lambda q: abs(q["mid"] - 0.5)) for v in by.values()]
        out["overs"] += [q for q in near if 0.35 <= q["mid"] <= 0.65]
    for s, teams in POPULAR.items():
        out["popular"] += [q for q in quotes(s, 6) if q["ticker"].rsplit("-", 1)[1] in teams and 0.2 <= q["mid"] <= 0.8]
    for s in HYPE:
        out["hype"] += [q for q in quotes(s, 24) if 0.10 <= q["mid"] <= 0.60]
    return out


def day_t(ts):
    g = defaultdict(lambda: [0.0, 0.0])
    for t in ts:
        g[t["date"]][0] += t["pnl"]
        g[t["date"]][1] += t["cost"]
    if len(g) < 5 or not ts:
        return None
    # cost-weighted ratio with day clusters, so a day with one bet doesn't count like a day with forty
    r = sum(p for p, _ in g.values()) / sum(c for _, c in g.values())
    c = [p - r * k for p, k in g.values()]
    se = math.sqrt(sum(x * x for x in c) * len(c) / (len(c) - 1)) / sum(k for _, k in g.values())
    return round(r / se, 2) if se else None


def score(qs, worse=0.0, stake=STAKE):
    ts = [{**bet(1 - q["bid"], not q["yes"], stake, worse), "date": q["date"]} for q in qs]
    cost = sum(t["cost"] for t in ts)
    return {"n": len(ts), "days": len({t["date"] for t in ts}), "won": sum(t["won"] for t in ts),
            "pnl": sum(t["pnl"] for t in ts), "roi": sum(t["pnl"] for t in ts) / cost if cost else 0.0, "t": day_t(ts), "ts": ts}


def judge(qs):
    days = sorted({q["date"] for q in qs})
    if len(qs) < 100:
        return {"verdict": f"NOT ENOUGH DATA: {len(qs)} bets (need 100).", "old": None, "ok": False}
    cut = days[int(len(days) * 0.7)]
    old = [q for q in qs if q["date"] < cut]
    a, a1 = score(old), score(old, 0.01)
    r = {"cut": cut, "old": a, "old1": a1, "ok": False}
    if not (a["roi"] > 0 and (a["t"] or 0) >= T_OPEN and a1["roi"] > 0):
        r["verdict"] = f"FAIL on the older 70% ({G.pct(a['roi'])}/$, t {a['t']}); newest 30% left unseen."
        return r
    new, full = score([q for q in qs if q["date"] >= cut], 0.01), score(qs)
    r.update(new1=new, full=full, ok=new["roi"] > 0 and (full["t"] or 0) >= T_BAR)
    r["verdict"] = (f"{'PASS' if r['ok'] else 'FAIL'}: older {G.pct(a['roi'])}/$, newest at 1c worse {G.pct(new['roi'])}/$, "
                    f"whole-period t {full['t']} (need {T_BAR}).")
    return r


# ---------------------------------------------------------------- crypto upside: does the reason hold?

def crypto_reason():
    moves, cands = {}, []
    for s, prod in (("KXBTCD", "BTC-USD"), ("KXETHD", "ETH-USD")):
        px = {int(k): v for k, v in D._load(f"coinbase_close_{prod}", {}).items()}
        hrs = sorted(px)
        at = lambda ts: E._price_at(px, hrs, ts)
        data = D._load(f"kalshi_{s}", None)
        closes = sorted({D._ts(m["close_time"]) for m in data["markets"].values()
                         if m.get("close_time") and dt.datetime.fromtimestamp(D._ts(m["close_time"]), G.ET).hour == 17})
        raw = {}
        for c in closes:
            a, b = at(c - 4 * 3600), at(c)
            past = [(at(c - k * 86400 - 4 * 3600), at(c - k * 86400)) for k in range(1, 31)]
            past = [math.log(y / x) for x, y in past if x and y]
            day = at(c - 28 * 3600)
            if a and b and day and len(past) >= 20:
                vol = math.sqrt(statistics.fmean(r * r for r in past))
                raw[c] = {"z": math.log(b / a) / vol, "vol": vol, "spot": a, "day": math.log(a / day), "move": math.log(b / a)}
        moves[s] = raw
    pool = sorted([z["z"] for r in moves.values() for z in r.values()] + [-z["z"] for r in moves.values() for z in r.values()])

    def fair(z):  # chance a no-trend move beats z
        import bisect
        return (len(pool) - bisect.bisect_right(pool, z)) / len(pool)

    for s in moves:
        data = D._load(f"kalshi_{s}", None)
        for t, cs in data["candles"].items():
            m = data["markets"].get(t)
            if not m or m["strike_type"] != "greater" or m["result"] not in ("yes", "no") or not m.get("close_time"):
                continue
            close = D._ts(m["close_time"])
            mv = moves[s].get(close)
            q = E.quote(cs, close - 4 * 3600, max_age_h=1)
            if not mv or not q or q[1] - q[0] > 0.03 + 1e-9:
                continue
            up = 0.03 <= q[0] < 0.12
            down = 0.03 <= 1 - q[1] < 0.12
            if not (up or down):
                continue
            z = math.log(float(m["floor"]) / mv["spot"]) / mv["vol"]
            pyes = fair(z)
            price = 1 - q[0] if up else q[1]
            d = dt.datetime.fromtimestamp(close, G.ET).date()
            cands.append({"side": "up" if up else "down", "price": price, "won": (m["result"] == "no") if up else (m["result"] == "yes"),
                          "fair": 1 - pyes if up else pyes, "date": d.isoformat(), "coin": s, "day_move": mv["day"],
                          "weekend": d.weekday() >= 5, "vol24": q[2] or 0.0})
    return cands, moves


def roi_rows(cs):
    ts = [{**bet(c["price"], c["won"]), "date": c["date"]} for c in cs]
    cost = sum(t["cost"] for t in ts)
    exp = 0.0
    for c in cs:
        b = bet(c["price"], True)
        exp += (b["pnl"] + b["cost"]) * c["fair"] - b["cost"]
    return {"n": len(cs), "losses": sum(not c["won"] for c in cs), "roi": sum(t["pnl"] for t in ts) / cost if cost else 0,
            "t": day_t(ts), "fair_roi": exp / cost if cost else 0,
            "price": statistics.fmean(c["price"] for c in cs) if cs else 0, "fair": statistics.fmean(c["fair"] for c in cs) if cs else 0}


def run():
    P = picks()
    res = {k: judge(v) for k, v in P.items()}
    L = ['# Edge scan: "why would the market pay us?"', "", "Rules, reasons and pass bars were fixed in `payer_scan.py` before scoring. "
         "$30 bets, taker price, fee included, same-day bets counted as one result.", "",
         "| Idea | Bets | Older 70%: per $ | t | At 1c worse | Verdict |", "|---|---|---|---|---|---|"]
    label = {"props": "Player overs (NFL, NBA, NHL): buy NO", "overs": "Game totals: bet under", "popular": "Bet against famous teams",
             "hype": "Movies, songs, videos: buy NO"}
    books = {}
    for k, r in res.items():
        a = r["old"]
        L.append(f"| {label[k]} | {len(P[k])} | " + (f"{G.pct(a['roi'])} | {a['t']} | {G.pct(r['old1']['roi'])}" if a else "– | – | –") + f" | {r['verdict']} |")
        shown = P[k] if "full" in r else [q for q in P[k] if q["date"] < r["cut"]] if a else []
        ts = [{**bet(1 - q["bid"], not q["yes"]), "date": q["date"]} for q in shown]
        books[f"payer_{k}"] = G.book(label[k], [G.summarize(label[k], "$30 bets" + ("" if "full" in r else ", older 70% of days only"), ts)],
                                     r["verdict"], ts, r["ok"])
    cs, moves = crypto_reason()
    up, down = [c for c in cs if c["side"] == "up"], [c for c in cs if c["side"] == "down"]
    med = {s: statistics.median([c["vol24"] for c in up if c["coin"] == s] or [0]) for s in moves}
    groups = [("Upside NO, all", up), ("Mirror: against downside long shots", down),
              ("Upside, coin up last 24h", [c for c in up if c["day_move"] > 0]), ("Upside, coin down last 24h", [c for c in up if c["day_move"] <= 0]),
              ("Upside, weekend", [c for c in up if c["weekend"]]), ("Upside, weekday", [c for c in up if not c["weekend"]]),
              ("Upside, busier contracts", [c for c in up if c["vol24"] > med[c["coin"]]]), ("Upside, quieter contracts", [c for c in up if c["vol24"] <= med[c["coin"]]])]
    L += ["", "## Crypto upside NO: does the reason hold?", ""]
    for s, r in moves.items():
        L.append(f"- {s}: {len(r)} days, average 1pm-5pm move {statistics.fmean(x['move'] for x in r.values()) * 100:+.3f}%")
    L += ["", "| Group | Bets | Losses | Avg price | No-trend win chance | Per $ (happened) | t | Per $ (no-trend) |", "|---|---|---|---|---|---|---|---|"]
    for n, g in groups:
        x = roi_rows(g)
        L.append(f"| {n} | {x['n']} | {x['losses']} | {x['price']:.3f} | {x['fair']:.3f} | {G.pct(x['roi'])} | {x['t']} | {G.pct(x['fair_roi'])} |")
    L += ["", "## Same Crypto upside NO bets at different sizes", "", "| Bet | Per $ | Fee share |", "|---|---|---|"]
    for st in (1, 5, 10, 30, 100, 300):
        b = [bet(c["price"], c["won"], st) for c in up]
        f = sum(fee(max(1, math.floor(st / c["price"])), c["price"]) for c in up)
        L.append(f"| ${st} | {G.pct(sum(x['pnl'] for x in b) / sum(x['cost'] for x in b))} | {f / sum(x['cost'] for x in b) * 100:.2f}% |")
    OUT_MD.write_text("\n".join(L) + "\n")
    print("\n".join(L))
    G.write(books)
    return res


if __name__ == "__main__":
    run()
