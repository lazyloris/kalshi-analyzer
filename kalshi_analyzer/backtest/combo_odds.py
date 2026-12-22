"""What were the odds BEFORE the game? (owner, 12-21 night: "I just don't know the pre odds, just results")
Runs in GitHub Actions: python -m kalshi_analyzer.backtest.combo_odds

RULES (written before any of this data was seen): sample combo buys from random one-minute windows 4-40 days ago
(fixed seed, all combos in a window, capped evenly at 40 per window). For every leg, take the last trade on that leg's
own market in the 3 hours before the combo was bought. Multiply the legs together = what the bets are worth one by one.
  markup = combo price / that product. 1.10 means 10% dearer than the separate bets.
Only combos whose legs are ALL in different games are a clean markup test. In same-game combos the legs help each other,
so a higher price can be fair there; for those the honest check is price against how often they won.
The first run hit its 2-hour limit before scoring anything, so combos are now priced in random order for 50 minutes.
Combos with any missing leg price are left out and counted. Fees not included.
"""
import json
import random
import statistics
import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

from .. import config as C
from ..http import get_json
from . import data as D
from . import fav_extra as F
from . import gaps as G

K = C.KALSHI_API
OUT_MD = C.ROOT / "reports" / "combo_odds.md"
OUT_JSON = C.ROOT / "reports" / "combo_odds.json"
WINDOWS, PER_WINDOW = 80, 40
BUDGET_S = 50 * 60


def sample():
    rng = random.Random(77)
    now = int(time.time()) // 86400 * 86400
    out = []
    for _ in range(WINDOWS):
        start, cursor, seen = now - rng.randint(4 * 86400, 40 * 86400), None, {}
        for _ in range(30):
            p = {"min_ts": start, "max_ts": start + 60, "limit": 1000, **({"cursor": cursor} if cursor else {})}
            d = get_json(f"{K}/markets/trades", p, retries=5, timeout=40)
            for t in d.get("trades") or []:
                if t["ticker"].startswith("KXMVE") and t.get("taker_side") != "no":
                    r = F.trade_rows([t])
                    if r and 0 < r[0][1] < 1:
                        seen.setdefault(t["ticker"], r[0])
            cursor = d.get("cursor")
            if not cursor or not d.get("trades"):
                break
        for tk in rng.sample(sorted(seen), min(PER_WINDOW, len(seen))):
            out.append({"ticker": tk, "ts": seen[tk][0], "p": seen[tk][1], "n": seen[tk][2]})
    return out


def lookup(cs):
    info, ts = {}, sorted({c["ticker"] for c in cs})
    for i in range(0, len(ts), 40):
        d = get_json(f"{K}/markets", {"tickers": ",".join(ts[i:i + 40]), "limit": 100}, retries=4, timeout=40)
        for m in d.get("markets") or []:
            info[m["ticker"]] = m
    return info


def leg_price(tk, ts):
    try:
        d = get_json(f"{K}/markets/trades", {"ticker": tk, "min_ts": ts - 3 * 3600, "max_ts": ts, "limit": 1}, retries=3)
    except Exception:
        return None
    r = F.trade_rows(d.get("trades") or [])
    return r[-1][1] if r else None


def row(name, x):
    spent, back = sum(c["p"] * c["n"] for c in x), sum(c["n"] for c in x if c["won"])
    mk = sorted(c["p"] / c["fair"] for c in x)
    return (f"| {name} | {len(x)} | {statistics.fmean(c['fair'] for c in x) * 100:.1f}% | {statistics.fmean(c['p'] for c in x) * 100:.1f}% | "
            f"{sum(c['won'] for c in x) / len(x) * 100:.1f}% | {statistics.median(mk):.2f} | {mk[len(mk) // 4]:.2f}-{mk[3 * len(mk) // 4]:.2f} | {G.pct(back / spent - 1)} |")


def run():
    cs = sample()
    D.log(f"{len(cs)} combos sampled")
    info = lookup(cs)
    keep, unsettled = [], 0
    for c in cs:
        m = info.get(c["ticker"]) or {}
        legs = m.get("mve_selected_legs") or []
        if m.get("result") not in ("yes", "no") or len(legs) < 2:
            unsettled += 1
            continue
        keep.append({**c, "won": m["result"] == "yes", "legs": legs})
    if keep:
        D.log(f"example legs: {json.dumps(keep[0]['legs'])[:600]}")
    random.Random(5).shuffle(keep)
    px, stop, done = {}, time.time() + BUDGET_S, 0
    with ThreadPoolExecutor(6) as ex:
        while done < len(keep) and time.time() < stop:
            batch = keep[done:done + 50]
            jobs = sorted({(l["market_ticker"], c["ts"]) for c in batch for l in c["legs"]} - set(px))
            px.update(zip(jobs, ex.map(lambda j: leg_price(*j), jobs)))
            done += len(batch)
    D.log(f"priced {done} of {len(keep)} settled combos, {len(px)} leg prices")
    keep = keep[:done]
    good, missing = [], 0
    for c in keep:
        f = 1.0
        for l in c["legs"]:
            p = px[(l["market_ticker"], c["ts"])]
            if p is None:
                f = None
                break
            f *= p if l.get("side", "yes") == "yes" else 1 - p
        if not f:
            missing += 1
            continue
        games = [l["event_ticker"].split("-", 1)[-1] for l in c["legs"]]
        c.update(fair=f, k=len(c["legs"]), games=len(set(games)))
        good.append(c)
    H = ["| Combos | Count | Separate bets say | Combo price says | Really won | Typical markup | Middle half | Buyer per $ |", "|---|---|---|---|---|---|---|---|"]
    L = ["# Combo odds before the game", "", f"{len(cs)} combos sampled, {done} of them priced in random order, {unsettled} unsettled or odd, {missing} left out for a missing leg price, {len(good)} scored. Fees not included.", ""]
    for title, g in (("Legs all in different games", [c for c in good if c["games"] == c["k"]]), ("All in one game", [c for c in good if c["games"] == 1]),
                     ("Mixed", [c for c in good if 1 < c["games"] < c["k"]])):
        L += [f"## {title}", ""] + H
        by = defaultdict(list)
        for c in g:
            by["2" if c["k"] == 2 else "3-4" if c["k"] < 5 else "5-7" if c["k"] < 8 else "8+"].append(c)
        L += [row(f"{b} legs", by[b]) for b in ("2", "3-4", "5-7", "8+") if by[b]] + ([row("all", g)] if g else []) + [""]
    OUT_MD.write_text("\n".join(L) + "\n")
    OUT_JSON.write_text(json.dumps([{k: c[k] for k in ("ts", "p", "n", "won", "fair", "k", "games")} for c in good], separators=(",", ":")))
    print("\n".join(L))


if __name__ == "__main__":
    run()
