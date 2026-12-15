"""Paper scanner: Kalshi KXBTCD/KXETHD vs Polymarket US "BTC/ETH price at or above $X" on the same close. Read-only.

Unlike global Polymarket, Polymarket US is legal for US users, and its crypto Above/Below markets settle on the same
CF Benchmarks real-time index as Kalshi (60-second average before the close). So there's no Binance-vs-US price gap:
YES on one venue plus NO on the other at the same (or a higher) strike always pays at least $1.

Kalshi "T47249.99" means "above 47,249.99", the same as Polymarket US "at or above $47,250".
Fees: Kalshi 0.07 p(1-p); Polymarket US API taker 0.0695 p(1-p) (the temporary 70% rebate is ignored).

Writes data/arb_us/YYYY-MM-DD.jsonl: "loop" rows per matched close and "pair" rows with edge after fees above -2c.
Called from arb_scan's loop, so it shares that workflow's schedule and save step.
"""
import datetime as dt
import json
import pathlib
import urllib.parse
import urllib.request

from . import config as C
from .arb_scan import kalshi_quotes, kalshi_depth, fee as kfee, KEEP_ABOVE
from .http import get_json

PMUS = "https://gateway.polymarket.us"
OUT = pathlib.Path("data/arb_us")
SERIES = {"KXBTCD": "btc", "KXETHD": "eth"}


def pfee(p):
    return 0.0695 * p * (1 - p)


def _get(path, **q):
    url = PMUS + path + ("?" + urllib.parse.urlencode(q) if q else "")
    req = urllib.request.Request(url, headers={"User-Agent": C.USER_AGENT, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


_cache = {"t": 0.0, "v": None}


def pmus_markets(max_age=600):
    """Open Above/Below markets, grouped by (symbol, windowEnd ISO). Cached for 10 minutes."""
    import time
    if _cache["v"] is not None and time.time() - _cache["t"] < max_age:
        return _cache["v"]
    out, off = {}, 0
    while off < 4000:
        ms = _get("/v1/markets", categories="crypto", closed="false", limit=200, offset=off).get("markets") or []
        for m in ms:
            t = m.get("assetPriceTerms") or {}
            if t.get("marketType") != "ASSET_PRICE_MARKET_TYPE_ABOVE_BELOW" or not t.get("windowEnd"):
                continue
            try:
                k = float(t["strike"]["value"])
            except (KeyError, TypeError, ValueError):
                continue
            key = (t["asset"]["symbol"], t["windowEnd"].replace("Z", "+00:00"))
            out.setdefault(key, []).append({"slug": m["slug"], "strike": k, "horizon": t.get("horizon")})
        if len(ms) < 200:
            break
        off += 200
    _cache.update(t=time.time(), v=out)
    return out


def book(slug):
    """YES ask and NO ask (1 - best YES bid) with sizes."""
    d = _get(f"/v1/markets/{slug}/book").get("marketData") or {}
    offers = sorted((float(o["px"]["value"]), float(o["qty"])) for o in d.get("offers") or [])
    bids = sorted(((float(b["px"]["value"]), float(b["qty"])) for b in d.get("bids") or []), reverse=True)
    return {"yes_ask": offers[0][0] if offers else None, "yes_ask_size": offers[0][1] if offers else 0.0,
            "no_ask": round(1 - bids[0][0], 4) if bids else None, "no_ask_size": bids[0][1] if bids else 0.0,
            "_offers": offers, "_bids": bids}


def depth(q, side_yes, price):
    lv = q["_offers"] if side_yes else [(round(1 - p, 4), s) for p, s in q["_bids"]]
    return round(sum(s for p, s in lv if p <= price + 1e-9), 1)


def pairs(kal, pol):
    found = []
    for yes_side, no_side in ((kal, pol), (pol, kal)):
        for y in yes_side:
            if y.get("yes_ask") is None:
                continue
            for n in no_side:
                if n.get("no_ask") is None or n["strike"] < y["strike"]:
                    continue
                fy = kfee(y["yes_ask"]) if y["venue"] == "kalshi" else pfee(y["yes_ask"])
                fn = kfee(n["no_ask"]) if n["venue"] == "kalshi" else pfee(n["no_ask"])
                edge = 1 - y["yes_ask"] - n["no_ask"] - fy - fn
                if edge > KEEP_ABOVE:
                    found.append({"yes_venue": y["venue"], "yes_id": y["id"], "yes_strike": y["strike"], "yes_ask": y["yes_ask"],
                                  "no_venue": n["venue"], "no_id": n["id"], "no_strike": n["strike"], "no_ask": n["no_ask"],
                                  "edge": round(edge, 4), "room_usd": round(n["strike"] - y["strike"], 2),
                                  "_y": y, "_n": n})
    return found


def loop_once(now):
    rows = []
    try:
        pm = pmus_markets()
    except Exception as e:
        return [{"kind": "error", "where": "pmus markets", "err": str(e)[:200]}]
    for series, sym in SERIES.items():
        try:
            evs = get_json(f"{C.KALSHI_API}/events", {"series_ticker": series, "status": "open", "limit": 50}).get("events") or []
        except Exception as e:
            rows.append({"kind": "error", "where": series, "err": str(e)[:200]})
            continue
        for e in evs:
            et = e.get("event_ticker")
            try:
                kal, close_s = kalshi_quotes(et)
            except Exception as ex:
                rows.append({"kind": "error", "where": et, "err": str(ex)[:200]})
                continue
            if not close_s:
                continue
            close = dt.datetime.fromisoformat(close_s.replace("Z", "+00:00"))
            if close - now > dt.timedelta(hours=26):
                continue
            plist = pm.get((sym, close.isoformat()))
            if not plist:
                continue
            ks = [q["strike"] for q in kal]
            lo, hi = (min(ks), max(ks)) if ks else (0, 0)
            pol = []
            for p in plist:
                if not (lo <= p["strike"] <= hi):
                    continue
                try:
                    b = book(p["slug"])
                except Exception as ex:
                    rows.append({"kind": "error", "where": p["slug"], "err": str(ex)[:200]})
                    continue
                pol.append({"venue": "pmus", "id": p["slug"], "strike": p["strike"], **b})
            ps = pairs(kal, pol)
            mins = round((close - now).total_seconds() / 60, 1)
            rows.append({"kind": "loop", "asset": sym.upper(), "kalshi_event": et, "close": close.isoformat(), "mins_left": mins,
                         "n_kalshi": len(kal), "n_pmus": len(pol), "horizon": plist[0]["horizon"],
                         "best_edge": max([p["edge"] for p in ps], default=None)})
            for p in ps:
                y, n = p.pop("_y"), p.pop("_n")
                if p["edge"] > 0:
                    p["yes_depth"] = (kalshi_depth(y["id"], True, y["yes_ask"]) if y["venue"] == "kalshi" else depth(y, True, y["yes_ask"]))
                    p["no_depth"] = (kalshi_depth(n["id"], False, n["no_ask"]) if n["venue"] == "kalshi" else depth(n, False, n["no_ask"]))
                rows.append({"kind": "pair", "asset": sym.upper(), "kalshi_event": et, "close": close.isoformat(), "mins_left": mins, **p})
    return rows


def write(now, rows):
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / f"{now:%Y-%m-%d}.jsonl").open("a") as f:
        for r in rows:
            f.write(json.dumps({"t": now.isoformat(timespec="seconds"), **r}) + "\n")


if __name__ == "__main__":
    now = dt.datetime.now(dt.timezone.utc)
    rows = loop_once(now)
    for r in rows:
        if r["kind"] != "pair" or r["edge"] > 0:
            print(json.dumps(r)[:300])
