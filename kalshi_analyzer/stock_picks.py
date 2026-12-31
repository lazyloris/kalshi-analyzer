"""AI stock picks paper test vs holding SPY (paper only, started 2026-12-31).

Owner asked (2026-12-30): one AI makes a few stock picks a week, paper only, and we compare it with simply
holding an S&P 500 fund. If it can't beat the fund after a few months, we drop it. "OK to not get the best
price" -> we charge a realistic cost on every buy and sell and judge on profit, not perfect fills.

How it works
- Once a week (Sunday evening Arizona time) a scheduled Claude run reads the week's news, picks 3-5 US stocks and
  logs them with `add`. Picks live on their own branch (claude/stock-picks-log, data/stock_picks/picks.jsonl),
  so the weekly run never pushes to main. The hourly workflow copies that file here and runs `score`.
- Each pick is bought at the OPEN of the first trading day of its week and sold at the CLOSE of the last trading
  day of that week. The book splits evenly across that week's picks and compounds from $1,000.
- SPY is bought and sold at the very same times, so the comparison is fair.
- Cost: 0.05% of the money on every buy and every sell (spread + slippage at a commission-free broker). A stock
  kept from one week to the next pays no sell/buy for the switch, like a real account.
- Prices: free Nasdaq daily history (open/close), fetched only in GitHub Actions.

Pre-registered rules (fixed 2026-12-31, before the first pick)
- Test runs 26 weeks: weeks starting 2027-01-04 through 2027-06-28. Check-in at 13 weeks.
- STOP early if, after week 8, the AI book is 8 or more points behind SPY (total return).
- PASS at 26 weeks only if the AI book beats SPY after costs AND beats it in at least 13 of the 26 weeks.
  Even a pass can't prove skill on 26 weeks; it only earns a longer paper run, never real money by itself.

  python -m kalshi_analyzer.stock_picks context              # rules, target week, recent results (for the AI run)
  python -m kalshi_analyzer.stock_picks add SYM "reason"     # log one pick for the coming week
  python -m kalshi_analyzer.stock_picks score                # fetch prices, write dashboard/data/stock_picks.json
"""
from __future__ import annotations

import json
import re
import sys
import urllib.request
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PICKS = ROOT / "data" / "stock_picks" / "picks.jsonl"
PRICES = ROOT / "data" / "stock_picks" / "prices.json"
OUT = ROOT / "dashboard" / "data" / "stock_picks.json"

BENCH = "SPY"
START_CASH = 1000.0
COST = 0.0005            # each buy and each sell
MIN_PICKS, MAX_PICKS = 3, 5
FIRST_WEEK = date(2027, 1, 4)
TEST_WEEKS = 26
STOP_AFTER_WEEK, STOP_BEHIND = 8, 8.0     # points behind SPY
PASS_WEEKS_WON = 13
# Picks must be in before the US open on the week's Monday. 13:30 UTC is 9:30 ET in summer (14:30 in winter),
# so this is safe all year.
CUTOFF = time(13, 30)
REFRESH_HOURS = 3
SYM_RE = re.compile(r"^[A-Z]{1,5}(\.[A-Z])?$")
NOT_ALLOWED = {"SPY", "VOO", "IVV", "QQQ", "TQQQ", "SQQQ", "SPXL", "SPXS", "UPRO", "SSO", "SDS", "DIA", "IWM"}


def _now() -> datetime:
    return datetime.now(timezone.utc)


def monday(d: date) -> date:
    return d - timedelta(days=d.weekday())


def target_week(now: datetime | None = None) -> date:
    """The week new picks are for: this week's Monday if it's Monday before the cutoff, else next Monday."""
    now = now or _now()
    d = now.date()
    if d.weekday() == 0 and now.time() < CUTOFF:
        return d
    return monday(d) + timedelta(days=7)


# ---------------------------------------------------------------- picks

def load_picks(path: Path = PICKS) -> list[dict]:
    if not path.exists():
        return []
    out = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            p = json.loads(line)
        except json.JSONDecodeError:
            continue
        if valid_pick(p):
            out.append(p)
    return out


def valid_pick(p: dict) -> bool:
    """A pick counts only if it was logged before its week's Monday cutoff (no hindsight)."""
    try:
        wk = date.fromisoformat(p["week"])
        made = datetime.fromisoformat(p["made_at"].replace("Z", "+00:00"))
    except (KeyError, ValueError, AttributeError):
        return False
    return wk.weekday() == 0 and made < datetime.combine(wk, CUTOFF, tzinfo=timezone.utc)


def weeks_of(picks: list[dict]) -> dict[date, list[dict]]:
    """Picks per week, first MAX_PICKS distinct symbols in logged order."""
    out: dict[date, list[dict]] = {}
    for p in picks:
        wk = date.fromisoformat(p["week"])
        lst = out.setdefault(wk, [])
        if len(lst) < MAX_PICKS and p["symbol"] not in {q["symbol"] for q in lst}:
            lst.append(p)
    return dict(sorted(out.items()))


def add(symbol: str, reason: str, path: Path = PICKS, now: datetime | None = None) -> dict:
    now = now or _now()
    sym = symbol.strip().upper()
    if not SYM_RE.match(sym):
        raise SystemExit(f"refused: {symbol!r} doesn't look like a US stock ticker")
    if sym in NOT_ALLOWED:
        raise SystemExit(f"refused: {sym} is an index fund or leveraged fund; pick single stocks")
    wk = target_week(now)
    have = weeks_of(load_picks(path)).get(wk, [])
    if any(p["symbol"] == sym for p in have):
        raise SystemExit(f"refused: {sym} is already picked for the week of {wk}")
    if len(have) >= MAX_PICKS:
        raise SystemExit(f"refused: the week of {wk} already has {MAX_PICKS} picks")
    rec = {"week": wk.isoformat(), "symbol": sym, "reason": " ".join(reason.split())[:300],
           "made_at": now.strftime("%Y-%m-%dT%H:%M:%SZ")}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(rec) + "\n")
    print(f"logged {sym} for the week of {wk} ({len(have) + 1} of {MAX_PICKS} max)")
    return rec


# ---------------------------------------------------------------- prices

def _num(x) -> float:
    return float(str(x).replace("$", "").replace(",", ""))


def fetch_nasdaq(sym: str, start: date, end: date) -> list[list]:
    """Daily [iso_date, open, close] from Nasdaq's free history. Tries stocks, then ETFs (SPY)."""
    last = None
    for cls in (("etf", "stocks") if sym == BENCH else ("stocks", "etf")):
        url = (f"https://api.nasdaq.com/api/quote/{sym}/historical?assetclass={cls}"
               f"&fromdate={start.isoformat()}&todate={end.isoformat()}&limit=9999")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)",
                                                       "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=30) as r:
                data = json.loads(r.read().decode("utf-8", "replace"))
            rows = ((data.get("data") or {}).get("tradesTable") or {}).get("rows") or []
            out = []
            for row in rows:
                try:
                    m, d, y = row["date"].split("/")
                    out.append([date(int(y), int(m), int(d)).isoformat(), _num(row["open"]), _num(row["close"])])
                except (KeyError, ValueError):
                    continue
            if out:
                return sorted(out)
        except Exception as e:  # noqa: BLE001 - network errors just mean "use the cache"
            last = e
    raise RuntimeError(f"no prices for {sym}: {last}")


def load_prices(path: Path = PRICES) -> dict:
    return json.loads(path.read_text()) if path.exists() else {}


def refresh_prices(weeks: dict[date, list[dict]], cache: dict, now: datetime | None = None,
                   fetch=fetch_nasdaq) -> list[str]:
    """Fetch symbols whose weeks are still open or settled in the last 10 days. Returns error notes."""
    now = now or _now()
    today = now.date()
    errors = []
    need: set[str] = set()
    for wk, picks in weeks.items():
        if wk <= today and wk + timedelta(days=14) >= today:
            need.update(p["symbol"] for p in picks)
    if need:
        need.add(BENCH)
    start = min(weeks) - timedelta(days=7) if weeks else today
    for sym in sorted(need):
        c = cache.get(sym) or {}
        fetched = c.get("fetched")
        if fetched and now - datetime.fromisoformat(fetched) < timedelta(hours=REFRESH_HOURS):
            continue
        try:
            rows = fetch(sym, start, today)
            cache[sym] = {"fetched": now.isoformat(timespec="seconds"), "rows": rows}
        except Exception as e:  # noqa: BLE001
            errors.append(f"{sym}: {e}")
    return errors


# ---------------------------------------------------------------- scoring

def week_prices(rows: list[list], wk: date) -> tuple[list, list] | None:
    """(first row, last row) of trading days inside Mon..Fri of the week, or None if no trading yet."""
    fri = wk + timedelta(days=4)
    days = [r for r in rows if wk.isoformat() <= r[0] <= fri.isoformat()]
    if not days:
        return None
    return days[0], days[-1]


def score(weeks: dict[date, list[dict]], cache: dict, today: date | None = None) -> dict:
    today = today or _now().date()
    ai_eq = spy_eq = START_CASH
    rows_out, curve = [], []
    prev_syms: set[str] = set()
    week_list = list(weeks.items())
    bench = (cache.get(BENCH) or {}).get("rows", [])
    for i, (wk, picks) in enumerate(week_list):
        fri = wk + timedelta(days=4)
        bp = week_prices(bench, wk)
        if bp is None:
            rows_out.append({"week": wk.isoformat(), "status": "waiting", "picks": [
                {"symbol": p["symbol"], "reason": p["reason"]} for p in picks]})
            continue
        # A week is settled once its Friday has passed and SPY has a row on or after its last trading day.
        settled = today > fri
        next_syms = {p["symbol"] for p in week_list[i + 1][1]} if i + 1 < len(week_list) else set()
        legs, rets = [], []
        for p in picks:
            wp = week_prices((cache.get(p["symbol"]) or {}).get("rows", []), wk)
            if wp is None:
                legs.append({"symbol": p["symbol"], "reason": p["reason"], "ret": None, "note": "no price"})
                continue
            buy, sell = wp[0][1], wp[1][2]
            gross = sell / buy - 1
            cost = (0 if p["symbol"] in prev_syms else COST) + (0 if p["symbol"] in next_syms else COST)
            net = (1 + gross) * (1 - cost) - 1 if cost else gross
            rets.append(net)
            legs.append({"symbol": p["symbol"], "reason": p["reason"], "buy": buy, "sell": sell,
                         "ret": round(net * 100, 2)})
        if not rets:
            rows_out.append({"week": wk.isoformat(), "status": "no prices", "picks": legs})
            continue
        ai_ret = sum(rets) / len(rets)
        spy_ret = bp[1][2] / bp[0][1] - 1
        ai_eq *= 1 + ai_ret
        spy_eq *= 1 + spy_ret
        rows_out.append({"week": wk.isoformat(), "status": "settled" if settled else "open",
                         "ai": round(ai_ret * 100, 2), "spy": round(spy_ret * 100, 2),
                         "beat": ai_ret > spy_ret, "picks": legs, "through": bp[1][0]})
        curve.append({"date": bp[1][0], "ai": round(ai_eq, 2), "spy": round(spy_eq, 2)})
        prev_syms = {p["symbol"] for p in picks}

    done = [r for r in rows_out if r.get("status") == "settled"
            and FIRST_WEEK.isoformat() <= r["week"] < (FIRST_WEEK + timedelta(weeks=TEST_WEEKS)).isoformat()]
    won = sum(1 for r in done if r["beat"])
    ai_total = (ai_eq / START_CASH - 1) * 100
    spy_total = (spy_eq / START_CASH - 1) * 100
    gap = ai_total - spy_total
    if len(done) > STOP_AFTER_WEEK and gap <= -STOP_BEHIND:
        verdict = f"STOP: {abs(gap):.1f} points behind SPY after week {STOP_AFTER_WEEK}. Drop the idea."
    elif len(done) >= TEST_WEEKS:
        ok = gap > 0 and won >= PASS_WEEKS_WON
        verdict = ("PASS: beat SPY after costs and won at least half the weeks. Earns a longer paper run."
                   if ok else "FAIL: didn't beat SPY over 26 weeks. Drop the idea.")
    elif not done:
        verdict = "Waiting for the first full week (picks start the week of 2027-01-04)."
    else:
        verdict = f"Running: week {len(done)} of {TEST_WEEKS}."
    return {
        "updated": _now().strftime("%Y-%m-%dT%H:%MZ"),
        "rules": {"cost_each_way_pct": COST * 100, "start": FIRST_WEEK.isoformat(), "weeks": TEST_WEEKS,
                  "stop": f"{STOP_BEHIND:g}+ points behind SPY after week {STOP_AFTER_WEEK}",
                  "pass": f"beat SPY after costs and win {PASS_WEEKS_WON}+ of {TEST_WEEKS} weeks"},
        "ai": {"equity": round(ai_eq, 2), "total_pct": round(ai_total, 2)},
        "spy": {"equity": round(spy_eq, 2), "total_pct": round(spy_total, 2)},
        "gap_pts": round(gap, 2), "weeks_done": len(done), "weeks_won": won,
        "verdict": verdict, "weeks": rows_out[::-1], "curve": curve,
    }


# ---------------------------------------------------------------- CLI

def context(now: datetime | None = None) -> str:
    now = now or _now()
    wk = target_week(now)
    weeks = weeks_of(load_picks())
    lines = [f"Picks are for the week of {wk} (bought at Monday's open, sold at Friday's close).",
             f"Already logged for that week: {', '.join(p['symbol'] for p in weeks.get(wk, [])) or 'none'}.",
             f"Pick {MIN_PICKS}-{MAX_PICKS} US-listed single stocks (no index or leveraged funds). "
             f"Cost {COST * 100:g}% each buy and sell; keeping a stock from last week costs nothing.",
             f"Benchmark: holding {BENCH} over the same days."]
    if OUT.exists():
        s = json.loads(OUT.read_text())
        lines.append(f"Score so far: AI {s['ai']['total_pct']:+.2f}% vs SPY {s['spy']['total_pct']:+.2f}% "
                     f"({s['weeks_won']} of {s['weeks_done']} weeks won). {s['verdict']}")
        for r in s["weeks"][:4]:
            if "ai" in r:
                legs = ", ".join(f"{l['symbol']} {l['ret']:+.1f}%" for l in r["picks"] if l.get("ret") is not None)
                lines.append(f"  week {r['week']} ({r['status']}): AI {r['ai']:+.2f}% vs SPY {r['spy']:+.2f}% [{legs}]")
    return "\n".join(lines)


def main(argv: list[str]) -> None:
    cmd = argv[0] if argv else "score"
    if cmd == "context":
        print(context())
    elif cmd == "add":
        if len(argv) < 3:
            raise SystemExit('usage: add SYMBOL "reason"')
        add(argv[1], argv[2])
    elif cmd == "score":
        weeks = weeks_of(load_picks())
        cache = load_prices()
        errors = refresh_prices(weeks, cache)
        PRICES.parent.mkdir(parents=True, exist_ok=True)
        PRICES.write_text(json.dumps(cache, separators=(",", ":")))
        s = score(weeks, cache)
        s["fetch_errors"] = errors
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(s, indent=1))
        print(s["verdict"], *errors, sep="\n")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
