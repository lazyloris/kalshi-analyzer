"""Read-only scan of Kalshi's Liquidity Incentive Program (no orders, no keys).

Answers two questions:
1. Is the program still running after its scheduled end (2027-01-01)?  -> counts of
   active and upcoming programs and the latest end date.
2. If we rested N contracts at the best bid on BOTH sides of a rewarded market,
   about how much would we earn per day, per $ tied up?

The share estimate is rough on purpose: it treats each side's existing bids (up to the
target size) as competitors, scored size * discount^ticks from the best bid, and assumes
our N contracts sit at the best bid. It ignores pick-off losses and spread income, which
the shadow test measures later.

Usage: python -m kalshi_analyzer.lip_scan [max_markets]
Writes data/lip/scan-<UTC>.json and reports/lip_scan.md.
"""
import datetime as dt
import json
import os
import sys
import time

from . import config as C
from .depth import bids
from .http import get_json

SIZES = (100, 500)


def programs(status, ptype="all"):
    out, cursor = [], None
    while True:
        params = {"status": status, "type": ptype, "limit": 1000}
        if cursor:
            params["cursor"] = cursor
        page = get_json(f"{C.KALSHI_API}/incentive_programs", params)
        out += page.get("incentive_programs") or []
        cursor = page.get("next_cursor")
        if not cursor:
            return out


def _ts(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def side_score(levels, target, df):
    """Competing score on one side: size * df^ticks below the best bid, up to `target` contracts."""
    if not levels:
        return 0.0, None
    best = levels[0][0]
    left, score = target, 0.0
    for p, q in levels:
        if left <= 0:
            break
        take = min(q, left)
        ticks = round((best - p) * 100)
        score += take * (df ** ticks)
        left -= take
    return score, best


def estimate(prog, book, now):
    df = (prog.get("discount_factor_bps") or 5000) / 10000
    target = float(prog.get("target_size_fp") or 1000)
    start, end = _ts(prog["start_date"]), _ts(prog["end_date"])
    days = max((end - start).total_seconds() / 86400, 1 / 24)
    per_day = prog["period_reward"] / 10000 / days
    ys, yb = side_score(bids(book, "yes"), target, df)
    ns, nb = side_score(bids(book, "no"), target, df)
    row = {"ticker": prog["market_ticker"], "desc": prog.get("incentive_description"),
           "reward_total": round(prog["period_reward"] / 10000, 2), "reward_per_day": round(per_day, 2),
           "end": prog["end_date"], "days_left": round((end - now).total_seconds() / 86400, 2),
           "target": target, "discount": df, "yes_bid": yb, "no_bid": nb,
           "yes_competing": round(ys, 1), "no_competing": round(ns, 1)}
    # Kalshi skips a snapshot unless BOTH sides reach the target size, so in thin books we must post
    # enough to fill the target ourselves. "fill" = max(100, target - what's already there) per side.
    if yb and nb and 0.05 <= yb <= 0.95 and 0.05 <= nb <= 0.95:
        fy, fn = max(100, target - ys), max(100, target - ns)
        share = (fy / (fy + ys) + fn / (fn + ns)) / 2
        cash = fy * yb + fn * nb
        row.update(fill_yes=fy, fill_no=fn, share_fill=round(share, 3), usd_day_fill=round(per_day * share, 2),
                   cash_fill=round(cash, 2), pct_day_fill=round(100 * per_day * share / cash, 3) if cash else None)
    for n in SIZES:
        share = (n / (n + ys) + n / (n + ns)) / 2
        cash = n * ((yb or 0.5) + (nb or 0.5))
        usd = per_day * share
        row[f"share_{n}"] = round(share, 3)
        row[f"usd_day_{n}"] = round(usd, 2)
        row[f"cash_{n}"] = round(cash, 2)
        row[f"pct_day_{n}"] = round(100 * usd / cash, 3) if cash else None
    return row


def main(max_markets=2000):
    now = dt.datetime.now(dt.timezone.utc)
    active = programs("active", "liquidity")
    upcoming = programs("upcoming")
    print(f"active liquidity programs: {len(active)}; upcoming (any type): {len(upcoming)}")
    rows, errors = [], 0
    for prog in active[:max_markets]:
        try:
            book = get_json(f"{C.KALSHI_API}/markets/{prog['market_ticker']}/orderbook", retries=2)
            rows.append(estimate(prog, book, now))
        except Exception as e:  # keep scanning; count failures
            errors += 1
            print("skip", prog.get("market_ticker"), e)
        time.sleep(0.08)
    rows.sort(key=lambda r: -(r.get("pct_day_fill") or 0))
    stamp = now.strftime("%Y-%m-%dT%H%MZ")
    os.makedirs("data/lip", exist_ok=True)
    with open(f"data/lip/scan-{stamp}.json", "w") as f:
        json.dump({"scanned_at": now.isoformat(timespec="seconds"), "active": active, "upcoming": upcoming,
                   "estimates": rows, "errors": errors}, f)
    write_report(now, active, upcoming, rows, errors)


def write_report(now, active, upcoming, rows, errors):
    ends = sorted(p["end_date"] for p in active)
    up_types = {}
    for p in upcoming:
        up_types[p["incentive_type"]] = up_types.get(p["incentive_type"], 0) + 1
    total_day = sum(r["reward_per_day"] for r in rows)
    lines = [
        "# Kalshi liquidity rewards scan (read-only)", "",
        f"Scanned {now.isoformat(timespec='minutes')}. No orders placed.", "",
        "## Is the program still running?", "",
        f"- Active liquidity programs: **{len(active)}**, paying about **${total_day:,.0f}/day** in total.",
        f"- Latest end date among active programs: **{ends[-1] if ends else 'none'}**.",
        f"- Upcoming programs (start later, any type): **{len(upcoming)}** {up_types or ''}.",
        f"- Order books that failed to load: {errors}.", "",
        "## Best markets if we post enough to meet the target size (estimate, before pick-off losses)", "",
        "Only markets with both sides bid between 5c and 95c and at least ~1 day left. Our orders sit at the best bid; "
        "competing size is scored like Kalshi does (size x discount^ticks, up to the target). One snapshot: real "
        "competition changes all day.", "",
        "| Market | Reward/day | Days left | YES/NO bid | Competing YES/NO | We post YES/NO | Our share | $/day | Cash tied | %/day |",
        "|---|---|---|---|---|---|---|---|---|---|",
    ]
    for r in [r for r in rows if r.get("pct_day_fill") is not None and r["days_left"] >= 0.9][:30]:
        lines.append(f"| {r['ticker']} | ${r['reward_per_day']:.2f} | {r['days_left']} | {r['yes_bid']}/{r['no_bid']} | "
                     f"{r['yes_competing']:.0f}/{r['no_competing']:.0f} | {r['fill_yes']:.0f}/{r['fill_no']:.0f} | "
                     f"{r['share_fill']:.0%} | ${r['usd_day_fill']:.2f} | ${r['cash_fill']:.0f} | {r['pct_day_fill']}% |")
    os.makedirs("reports", exist_ok=True)
    with open("reports/lip_scan.md", "w") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines[:12]))


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
