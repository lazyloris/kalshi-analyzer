from datetime import datetime, timezone

import pytest

from kalshi_analyzer import news_check as nc


def _t(tid, status="settled", won="1", pnl="1.0", day="2026-12-22"):
    return {"trade_id": tid, "target_date": day, "status": status, "won": won, "pnl": pnl, "city": "Bitcoin",
            "bracket": ">$1", "price": "0.9", "closes_at": f"{day}T22:00:00Z"}


def test_add_refuses_after_close(tmp_path):
    trades = [_t("a", status="open", pnl="")]
    p = tmp_path / "v.jsonl"
    nc.add("a", "skip", "ETF news", trades, p, now=datetime(2026, 12, 22, 18, 40, tzinfo=timezone.utc))
    with pytest.raises(SystemExit):
        nc.add("a", "keep", "late", trades, p, now=datetime(2026, 12, 22, 22, 1, tzinfo=timezone.utc))
    assert nc.load_verdicts(p)["a"]["verdict"] == "skip"


def test_score_compares_all_kept_skipped():
    trades = [_t("w"), _t("l", won="0", pnl="-9.5"), _t("w2", pnl="0.5"), _t("open", status="open", pnl="")]
    v = {k: {"trade_id": k, "date": "2026-12-22", "verdict": vd, "decided_at": "2026-12-22T18:40:00Z"}
         for k, vd in [("w", "keep"), ("l", "skip"), ("w2", "skip"), ("open", "keep")]}
    s = nc.score(trades, v)
    assert s["all"] == {"n": 3, "losses": 1, "pnl": -8.0}
    assert s["kept"]["pnl"] == 1.0 and s["skipped"]["pnl"] == -9.0
    assert s["check_value"] == 9.0 and s["losses_dodged"] == 1 and s["wins_given_up"] == 1
    assert s["pending"] == 1


def test_score_ignores_verdicts_after_close():
    v = {"w": {"trade_id": "w", "date": "2026-12-22", "verdict": "skip", "decided_at": "2026-12-22T23:00:00Z"}}
    assert nc.score([_t("w")], v)["checked"] == 0
