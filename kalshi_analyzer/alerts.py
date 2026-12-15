"""Email alerts through GitHub issues (free: GitHub emails the repo owner about new issues).

  python -m kalshi_analyzer.alerts status    # after each run: open an issue if the live plan is not green
  python -m kalshi_analyzer.alerts deadman   # on its own schedule: open an issue if no hourly run succeeded lately

One open issue per problem (same title is never opened twice). Needs GITHUB_TOKEN and GITHUB_REPOSITORY,
which GitHub Actions provides; does nothing without them.
"""
import datetime as dt
import json
import os
import sys
import urllib.request

from . import config as C

API = "https://api.github.com"
LABEL = "bot-alert"


def _gh(method, path, body=None):
    req = urllib.request.Request(f"{API}{path}", method=method, data=json.dumps(body).encode() if body else None,
                                 headers={"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
                                          "Accept": "application/vnd.github+json", "User-Agent": "kalshi-paper-bot"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read() or b"null")


def open_titles(gh=_gh):
    repo = os.environ["GITHUB_REPOSITORY"]
    return {i["title"] for i in gh("GET", f"/repos/{repo}/issues?state=open&labels={LABEL}&per_page=100")}


def raise_alert(title, body, gh=_gh):
    """Open an issue unless one with this title is already open. Returns True if opened."""
    if title in open_titles(gh):
        return False
    repo = os.environ["GITHUB_REPOSITORY"]
    gh("POST", f"/repos/{repo}/issues", {"title": title, "body": body, "labels": [LABEL]})
    return True


def status_alert(st):
    """(title, body) for a status that needs a person, else None."""
    if st.get("state", "green") == "green":
        return None
    title = f"Kalshi bot {st['state'].upper()}: " + (st["reasons"][0][:90] if st.get("reasons") else "check the dashboard")
    body = ("The live plan (dry run) needs a look.\n\n" + "\n".join(f"- {r}" for r in st.get("reasons", []))
            + f"\n\nBankroll ${st.get('bankroll', '?')}, trades {st.get('trades', '?')}, checked {st.get('checked_at')}."
            + "\n\nDashboard: https://kalshi-analyzer-dashboard.vercel.app/settings"
            + "\nRunbook: docs/runbook.md. Close this issue once handled.")
    return title, body


def deadman_alert(last_success_iso, now, hours):
    if last_success_iso is None:
        return "Kalshi bot: no successful hourly run found", "Check the Actions tab and the clock workflow (docs/runbook.md)."
    last = dt.datetime.fromisoformat(last_success_iso.replace("Z", "+00:00"))
    gap = (now - last).total_seconds() / 3600
    if gap <= hours:
        return None
    return (f"Kalshi bot: no successful run for {int(gap)}+ hours",
            f"Last successful hourly run: {last_success_iso}. If the clock stopped, run clock.yml from the Actions tab "
            "(docs/runbook.md). Close this issue once runs are back.")


def main(argv=None):
    argv = argv or sys.argv[1:]
    if not (os.environ.get("GITHUB_TOKEN") and os.environ.get("GITHUB_REPOSITORY")):
        print("[alerts] no GitHub token here; skipping")
        return
    now = dt.datetime.now(dt.timezone.utc)
    if argv[:1] == ["status"]:
        path = C.DATA_DIR / "live_dry" / "status.json"
        a = status_alert(json.loads(path.read_text())) if path.exists() else None
    elif argv[:1] == ["deadman"]:
        from .live import load_settings
        s, _ = load_settings()
        repo = os.environ["GITHUB_REPOSITORY"]
        runs = _gh("GET", f"/repos/{repo}/actions/workflows/hourly.yml/runs?status=success&per_page=1").get("workflow_runs", [])
        a = deadman_alert(runs[0]["updated_at"] if runs else None, now, s.get("alert_if_no_run_hours", 3))
    else:
        raise SystemExit("usage: alerts status|deadman")
    if a:
        print("[alerts] opened" if raise_alert(*a) else "[alerts] already open", a[0])
    else:
        print("[alerts] all good")


if __name__ == "__main__":
    main()
