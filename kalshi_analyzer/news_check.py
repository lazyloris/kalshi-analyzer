"""Daily news check on the Crypto upside NO paper picks (paper only, started 2026-12-22).

Owner asked (2026-12-22) for a second opinion before each day's picks: once a day, around the 11 AM Arizona
picks, Claude reads the day's Bitcoin/Ethereum news and marks each open crypto_upside pick "keep" or "skip"
with a short reason. Rallies are what sink upside NO, so a skip means "news could push the price through the
strike before 5pm ET". Nothing here changes any book or the live bot: this only logs verdicts and scores
"take every bet" against "leave out the skipped ones".

Verdicts live on their own branch (claude/news-check-log, file data/news_check/verdicts.jsonl) so the daily
check never pushes to main. The hourly workflow copies that file here and runs `score`.

  python -m kalshi_analyzer.news_check picks             # today's open picks, one line each (for the daily check)
  python -m kalshi_analyzer.news_check add ID keep|skip "reason"   # append one verdict (refused after the close)
  python -m kalshi_analyzer.news_check score             # write dashboard/data/news_check.json
"""
from __future__ import annotations

import csv
import io
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRADES = ROOT / "data" / "crypto_upside_safe" / "trades.csv"  # 2027-01-01: v1 retired, safer version replaces it
VERDICTS = ROOT / "data" / "news_check" / "verdicts.jsonl"
OUT = ROOT / "dashboard" / "data" / "news_check.json"


def _now() -> datetime:
    return datetime.now(timezone.utc)


def _ts(s: str) -> datetime | None:
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def _from_main(path: Path) -> str | None:
    """The file as committed on origin/main. The daily check runs on the log branch and (until its prompt is
    updated) restores only the retired v1 book's file, so read the current book straight from main when we can."""
    try:
        out = subprocess.run(["git", "show", f"origin/main:{path.relative_to(ROOT).as_posix()}"], cwd=ROOT,
                             capture_output=True, text=True, timeout=30)
    except (OSError, ValueError, subprocess.SubprocessError):
        return None
    return out.stdout if out.returncode == 0 and out.stdout.strip() else None


def load_trades(path: Path = TRADES) -> list[dict]:
    text = _from_main(path) if path == TRADES else None
    if text is None:
        if not path.exists():
            return []
        text = path.read_text(encoding="utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def load_verdicts(path: Path = VERDICTS) -> dict[str, dict]:
    """Latest valid verdict per trade. A verdict counts only if it was made before that market closed."""
    out: dict[str, dict] = {}
    if not path.exists():
        return out
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            v = json.loads(line)
        except json.JSONDecodeError:
            continue
        if v.get("verdict") in ("keep", "skip") and v.get("trade_id"):
            out[v["trade_id"]] = v
    return out


def picks(trades: list[dict], now: datetime | None = None) -> list[dict]:
    now = now or _now()
    day = now.strftime("%Y-%m-%d")
    return [t for t in trades if t.get("status") == "open" and t.get("target_date") == day]


def add(trade_id: str, verdict: str, reason: str, trades: list[dict], path: Path = VERDICTS,
        now: datetime | None = None) -> dict:
    now = now or _now()
    if verdict not in ("keep", "skip"):
        raise SystemExit("verdict must be keep or skip")
    t = next((x for x in trades if x["trade_id"] == trade_id), None)
    if t is None:
        raise SystemExit(f"unknown trade {trade_id}")
    closes = _ts(t.get("closes_at", ""))
    if t.get("status") != "open" or (closes and now >= closes):
        raise SystemExit(f"{trade_id} is already closed; verdicts must come before the result")
    row = {"trade_id": trade_id, "date": t["target_date"], "verdict": verdict, "reason": reason.strip()[:300],
           "decided_at": now.strftime("%Y-%m-%dT%H:%M:%SZ")}
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a") as f:
        f.write(json.dumps(row) + "\n")
    return row


def score(trades: list[dict], verdicts: dict[str, dict]) -> dict:
    rows, first_day = [], min((v["date"] for v in verdicts.values()), default=None)
    for t in trades:
        v = verdicts.get(t["trade_id"])
        if v is None:
            continue
        closes, decided = _ts(t.get("closes_at", "")), _ts(v.get("decided_at", ""))
        if closes and decided and decided >= closes:
            continue   # made after the close: doesn't count
        settled = t.get("status") == "settled"
        rows.append({"trade_id": t["trade_id"], "date": t["target_date"], "market": t.get("city", ""),
                     "bracket": t.get("bracket", ""), "price": float(t.get("price") or 0),
                     "verdict": v["verdict"], "reason": v.get("reason", ""),
                     "settled": settled, "won": settled and t.get("won") == "1",
                     "pnl": round(float(t.get("pnl") or 0), 2) if settled else None})

    def tot(sel):
        s = [r for r in sel if r["settled"]]
        return {"n": len(s), "losses": sum(not r["won"] for r in s), "pnl": round(sum(r["pnl"] for r in s), 2)}

    skipped = [r for r in rows if r["verdict"] == "skip"]
    every, kept, skip = tot(rows), tot([r for r in rows if r["verdict"] == "keep"]), tot(skipped)
    return {"generated_at": _now().strftime("%Y-%m-%dT%H:%M:%SZ"), "since": first_day,
            "checked": len(rows), "pending": sum(not r["settled"] for r in rows),
            "all": every, "kept": kept, "skipped": skip,
            # Positive = the news check would have made money by skipping (it dodged losses worth more than the wins it gave up).
            "check_value": round(-skip["pnl"], 2),
            "losses_dodged": skip["losses"], "wins_given_up": skip["n"] - skip["losses"],
            "rows": sorted(rows, key=lambda r: (r["date"], r["trade_id"]), reverse=True)[:60]}


def main(argv: list[str]) -> None:
    cmd = argv[0] if argv else "score"
    trades = load_trades()
    if cmd == "picks":
        ps = picks(trades)
        if not ps:
            print("no open crypto_upside picks for today yet")
        for t in ps:
            print(f'{t["trade_id"]} | {t["city"]} {t["bracket"]} | NO at {float(t["price"]):.2f} | '
                  f'closes {t["closes_at"]}')
    elif cmd == "add":
        if len(argv) < 4:
            raise SystemExit('usage: add TRADE_ID keep|skip "reason"')
        print(json.dumps(add(argv[1], argv[2], " ".join(argv[3:]), trades)))
    elif cmd == "score":
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(score(trades, load_verdicts()), indent=1))
        print(f"wrote {OUT.relative_to(ROOT)}")
    else:
        raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    main(sys.argv[1:])
