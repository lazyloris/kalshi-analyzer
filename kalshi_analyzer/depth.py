"""Read-only fill check for the paper books (owner request 2026-12-15, before going live).

Paper trades assume we buy any size at the best price shown. Real orders can only take what is for sale.
Right after each paper run, this looks up the order book for every new paper trade and logs how many
contracts were actually for sale at the paper price, 1c worse and 2c worse. It never changes a trade.

Kalshi's order book lists BIDS only. Buying NO at price p means selling into a YES bid at 1 - p,
so the NO asks are the YES bids flipped: NO ask = 1 - YES bid price, same size.

Also logs each series' fee settings once a day, so the 7% fee assumption is checked against Kalshi's own data.

Run:  python -m kalshi_analyzer.depth --books crypto_upside
Output: data/depth/<book>.jsonl (one line per paper trade), data/depth/fees.jsonl
"""
import argparse
import csv
import datetime as dt
import json

from . import config as C
from .http import get_json

OUT = C.DATA_DIR / "depth"
LEVELS = (0.0, 0.01, 0.02)   # paper price, 1c worse, 2c worse


def _levels(raw):
    """[[price, size], ...] in dollars from any of Kalshi's formats (cents ints or dollar strings)."""
    out = []
    for lv in raw or []:
        try:
            p, q = float(lv[0]), float(lv[1])
        except (TypeError, ValueError, IndexError):
            continue
        out.append((p / 100 if p > 1 else p, q))
    return out


def bids(book, side):
    """Bid levels for `side` ("yes"/"no") from an /orderbook response, best (highest) first."""
    ob = book.get("orderbook_fp") or book.get("orderbook") or {}
    raw = ob.get(f"{side}_dollars") or ob.get(side) or []
    return sorted(_levels(raw), key=lambda x: -x[0])


def asks(book, side):
    """Ask levels (price, size) for buying `side`, cheapest first: the other side's bids flipped."""
    other = "yes" if side == "no" else "no"
    return [(round(1 - p, 4), q) for p, q in bids(book, other)]


def available(asks, limit):
    """Contracts and dollars for sale at or below `limit`."""
    n = sum(q for p, q in asks if p <= limit + 1e-9)
    usd = sum(p * q for p, q in asks if p <= limit + 1e-9)
    return round(n, 2), round(usd, 2)


def record(trade, book, now):
    side = trade["side"]
    a = asks(book, side)
    price = float(trade["price"])
    row = {"trade_id": trade["trade_id"], "ticker": trade["ticker"], "side": side, "paper_price": price,
           "paper_contracts": float(trade["contracts"]), "opened_at": trade["opened_at"],
           "checked_at": now.isoformat(timespec="seconds"), "best_ask": a[0][0] if a else None,
           "top_levels": a[:5]}
    for extra in LEVELS:
        n, usd = available(a, price + extra)
        row[f"contracts_at_{int(round(extra * 100))}c"] = n
        row[f"usd_at_{int(round(extra * 100))}c"] = usd
    return row


def _logged(path):
    if not path.exists():
        return set()
    return {json.loads(line)["trade_id"] for line in path.read_text(encoding="utf-8").splitlines() if line.strip()}


def log_book(book_id, now, fetch=get_json, max_age_hours=2.0):
    """Log depth for open paper trades opened in the last `max_age_hours` that aren't logged yet."""
    trades_path = C.paths(book_id)["trades"]
    if not trades_path.exists():
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{book_id}.jsonl"
    done = _logged(out)
    n = 0
    for t in csv.DictReader(trades_path.open(encoding="utf-8")):
        if t["status"] != "open" or t["trade_id"] in done:
            continue
        opened = dt.datetime.fromisoformat(t["opened_at"])
        if opened.tzinfo is None:
            opened = opened.replace(tzinfo=dt.timezone.utc)
        if (now - opened).total_seconds() > max_age_hours * 3600:
            continue
        try:
            book = fetch(f"{C.KALSHI_API}/markets/{t['ticker']}/orderbook")
        except Exception as e:  # never break the paper run over a depth lookup
            print(f"[depth] {t['ticker']}: {e}")
            continue
        with out.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record(t, book, now)) + "\n")
        n += 1
    return n


def log_fees(series_list, now, fetch=get_json):
    """Once a day: Kalshi's fee settings for each series (fee_type, fee_multiplier)."""
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / "fees.jsonl"
    today = now.date().isoformat()
    if out.exists() and any(json.loads(l).get("date") == today for l in out.read_text(encoding="utf-8").splitlines() if l.strip()):
        return
    rows = []
    for s in series_list:
        try:
            info = fetch(f"{C.KALSHI_API}/series/{s}").get("series", {})
        except Exception as e:
            print(f"[depth] fees {s}: {e}")
            continue
        rows.append({"date": today, "series": s, **{k: v for k, v in info.items() if "fee" in k.lower()}})
    with out.open("a", encoding="utf-8") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--books", default="crypto_upside_safe")
    a = ap.parse_args()
    now = dt.datetime.now(dt.timezone.utc)
    series = set()
    for b in a.books.split(","):
        print(f"[depth] {b}: logged {log_book(b, now)} new paper trades")
        series |= set(C.BOOKS[b].get("series", {}))
    log_fees(sorted(series), now)


if __name__ == "__main__":
    main()
