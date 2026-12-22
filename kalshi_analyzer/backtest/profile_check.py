"""Is a trader's profit repeatable, or one lucky ticket? Reads a PUBLIC Kalshi profile, read-only, prints to the log only.
Runs in GitHub Actions: python -m kalshi_analyzer.backtest.profile_check <nickname>
"""
import json
import sys

from ..http import get_json

V1 = "https://api.elections.kalshi.com/v1/social"


def get(path, **p):
    try:
        return get_json(f"{V1}/{path}", p, retries=2, timeout=40)
    except Exception as e:
        return {"error": str(e)[:200]}


def run(nick):
    print("PROFILE", json.dumps(get("profile", nickname=nick))[:1500])
    for days in (0, 1, 7, 30, 365):
        print("METRICS", days, json.dumps(get("profile/metrics", nickname=nick, since_day_before=days))[:2500])
    rows, cursor = [], None
    for _ in range(60):
        d = get("profile/holdings", nickname=nick, limit=100, closed_positions="true", **({"cursor": cursor} if cursor else {}))
        got = d.get("holdings") or []
        if not rows:
            print("HOLDINGS", json.dumps(d)[:2500])
        rows += got
        cursor = d.get("cursor")
        if not cursor or not got:
            break
    print("CLOSED POSITIONS", len(rows))
    print("ALL", json.dumps(rows, separators=(",", ":"))[:400000])
    print("TRADES", json.dumps(get("trades", nickname=nick, limit=100))[:4000])


if __name__ == "__main__":
    run(sys.argv[1])
