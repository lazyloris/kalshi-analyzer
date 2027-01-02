"""Forward (out-of-sample) shadow test of RESTING orders for the Crypto upside NO rule.

Round 5 (2026-12-16, reports/round5.md) found that resting a NO bid at 1 - YES ask instead of paying the bid
would have filled 55% of the time and made +5.0% per $ vs +3.7% for the taker rule (pre-registered pass).
This script replays each settled PAPER trade of the upside books against Kalshi's real trade feed:
the resting order is placed when the paper trade opened, at 1 - (YES bid + spread), and fills only after
500 contracts trade at or through that price before 2h ahead of the close (last in line). Unfilled = no trade.
Kalshi charges these series taker-only fees ("quadratic"), so a filled resting order pays no fee.
It never places orders and never changes the paper books. Writes data/maker_shadow/<book>.json,
dashboard/data/maker_shadow.json and reports/maker_shadow.md.
"""
import datetime as dt
import json
import math

from . import config as C, ledger
from .backtest import fav_extra as F

BOOKS = ("crypto_upside", "crypto_upside_safe", "crypto_upside_alts")
Q, STAKE = 500, 10.0
OUT = C.DATA_DIR / "maker_shadow"


def ts(s):
    return int(dt.datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp())


def replay(t, trades):
    yes_bid = round(1 - float(t["price"]), 4)
    ask = round(yes_bid + float(t["spread"] or 0), 4)
    entry, close = ts(t["opened_at"]), ts(t["closes_at"])
    cum = 0.0
    for when, p, n, side in trades:
        if entry < when <= close - 2 * 3600 and side == "yes" and p >= ask - 1e-9:
            cum += n
            if cum >= Q:
                price = round(1 - ask, 4)
                k = math.floor(STAKE / price)
                won = str(t["won"]) == "1"
                return {"filled": True, "price": price, "contracts": k, "cost": round(k * price, 2),
                        "pnl": round((k if won else 0) - k * price, 2), "won": won}
    return {"filled": False}


def run():
    OUT.mkdir(parents=True, exist_ok=True)
    summary = {"generated_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "queue": Q, "books": {}}
    lines = ["# Resting-order shadow test (Crypto upside NO)", "",
             "Each settled paper trade replayed as a resting order at 1 - YES ask (filled after 500 contracts trade at our price "
             "before 2h ahead of the close). Read-only: no orders, paper books unchanged. Backtest: +5.0%/$ maker vs +3.7% taker, 55% filled.", ""]
    for b in BOOKS:
        path = OUT / f"{b}.json"
        done = json.loads(path.read_text()) if path.exists() else {}
        rows = [t for t in ledger.read(C.paths(b)["trades"]) if t.get("status") == "settled"]
        for t in rows:
            if t["trade_id"] in done:
                continue
            try:
                tr = F.market_trades(t["ticker"], ts(t["opened_at"]) - 60, ts(t["closes_at"]) - 2 * 3600)
            except Exception as e:
                print(f"{t['ticker']}: {e}")
                continue
            done[t["trade_id"]] = {"day": t["target_date"], "taker_pnl": float(t["pnl"]), "taker_cost": float(t["cost"]), **replay(t, tr)}
        path.write_text(json.dumps(done, indent=1, sort_keys=True))
        v = list(done.values())
        f = [x for x in v if x["filled"]]
        tk_cost = sum(x["taker_cost"] for x in v)
        mk_cost = sum(x["cost"] for x in f)
        s = {"trades": len(v), "filled": len(f), "fill_rate": round(len(f) / len(v), 3) if v else None,
             "maker_pnl": round(sum(x["pnl"] for x in f), 2), "maker_roi": round(sum(x["pnl"] for x in f) / mk_cost, 4) if mk_cost else None,
             "maker_losses": sum(1 for x in f if not x["won"]),
             "taker_pnl": round(sum(x["taker_pnl"] for x in v), 2), "taker_roi": round(sum(x["taker_pnl"] for x in v) / tk_cost, 4) if tk_cost else None}
        summary["books"][b] = s
        pct = lambda r: "–" if r is None else f"{r * 100:+.1f}%"
        lines += [f"## {C.BOOKS[b]['short']}", "",
                  f"- Paper trades replayed: {s['trades']}; resting order would have filled {s['filled']} ({pct(s['fill_rate']).lstrip('+')})",
                  f"- Resting orders: ${s['maker_pnl']:+.2f}, {pct(s['maker_roi'])} per $, {s['maker_losses']} losses",
                  f"- Paper (taker) on all trades: ${s['taker_pnl']:+.2f}, {pct(s['taker_roi'])} per $", ""]
    (C.DASHBOARD_DATA / "maker_shadow.json").write_text(json.dumps(summary, indent=1))
    (C.ROOT / "reports" / "maker_shadow.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    run()
