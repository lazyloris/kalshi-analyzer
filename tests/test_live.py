import csv
import datetime as dt
import json

import pytest

from kalshi_analyzer import alerts, config as C, live

NOW = dt.datetime(2026, 12, 16, 18, 10, tzinfo=dt.timezone.utc)
BASE = json.loads((C.ROOT / "live" / "settings.json").read_text())


def paper(i, price, status="open", won="", pnl="", day="2026-12-16", opened="2026-12-16T18:00+00:00", closed=""):
    return {"trade_id": f"T{i}-no", "ticker": f"T{i}", "target_date": day, "opened_at": opened, "side": "no",
            "price": str(price), "status": status, "won": won, "pnl": pnl, "closed_at": closed}


@pytest.fixture
def env(tmp_path, monkeypatch):
    monkeypatch.setattr(live, "OUT", tmp_path / "out")
    monkeypatch.setattr(live, "DASH", tmp_path / "dash")
    d = tmp_path / "book"; d.mkdir()
    monkeypatch.setattr(C, "paths", lambda b: {"trades": d / "trades.csv"})
    def write(rows, settings=None):
        with (d / "trades.csv").open("w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
        sp = tmp_path / "settings.json"; sp.write_text(json.dumps({**BASE, **(settings or {})}))
        return sp
    return write


def test_committed_settings_are_valid_and_off():
    s, bad = live.load_settings()
    assert bad == [] and s["live_enabled"] is False


def test_bad_settings_never_trade(tmp_path):
    p = tmp_path / "s.json"; p.write_text(json.dumps({**BASE, "hard_cap_per_bet": 5000}))
    assert live.load_settings(p)[1]
    p.write_text("{not json")
    assert live.load_settings(p)[1]


def test_takes_three_closest_flat_bets_once(env, tmp_path):
    sp = env([paper(1, 0.95), paper(2, 0.89), paper(3, 0.92), paper(4, 0.90)])
    st = live.run(NOW, sp)
    rows = list(csv.DictReader((tmp_path / "out" / "orders.csv").open()))
    assert [r["ticker"] for r in rows] == ["T2", "T4", "T3"]           # cheapest NO = closest strike
    assert all(r["phase"] == "learn" and float(r["cost"]) <= 25 for r in rows)
    assert st["new_orders"] == 3 and st["learn_progress"] == "3/40"
    live.run(NOW + dt.timedelta(minutes=17), sp)                       # second pass: no duplicates
    assert len(list(csv.DictReader((tmp_path / "out" / "orders.csv").open()))) == 3


def test_hard_caps_limit_spend(env, tmp_path):
    sp = env([paper(1, 0.90), paper(2, 0.91)], {"flat_bet": 100, "hard_cap_per_bet": 40, "hard_cap_per_day": 60})
    live.run(NOW, sp)
    rows = list(csv.DictReader((tmp_path / "out" / "orders.csv").open()))
    assert float(rows[0]["cost"]) <= 40 and sum(float(r["cost"]) for r in rows) <= 60


def test_losses_pause_and_override(env, tmp_path):
    old = [paper(i, 0.9, "settled", "0", "-9", day=f"2026-12-1{i}", opened=f"2026-12-1{i}T18:00+00:00",
                 closed=f"2026-12-1{i}T22:00+00:00") for i in range(3, 6)]
    # seed dry-run orders that lost on 12-13..12-15
    (tmp_path / "out").mkdir()
    live.write_orders(tmp_path / "out" / "orders.csv", [
        {"order_id": f"o{i}", "trade_id": t["trade_id"], "ticker": t["ticker"], "target_date": t["target_date"],
         "opened_at": t["opened_at"], "side": "no", "price": 0.9, "stake_target": 25, "contracts": 27, "fee": 0.17,
         "cost": 24.47, "phase": "learn", "status": "open", "won": "", "pnl": "", "closed_at": ""} for i, t in enumerate(old)])
    sp = env(old + [paper(9, 0.9)])
    st = live.run(NOW, sp)
    assert st["state"] == "paused" and not st["can_trade"] and st["new_orders"] == 0
    sp = env(old + [paper(9, 0.9)], {"ignore_pause_until": "2026-12-31"})
    assert live.run(NOW, sp)["new_orders"] == 1


def test_loss_pause_lasts_the_full_week():
    lost = lambda d: {"order_id": d, "status": "settled", "won": "0", "pnl": "-1", "cost": "25",
                      "opened_at": f"{d}T18:00+00:00", "closed_at": f"{d}T22:00+00:00", "target_date": d}
    orders = [lost("2026-12-16"), lost("2026-12-19"), lost("2026-12-22")]   # 6 days apart end to end
    can = {d: live.status(BASE, [], orders, [], dt.datetime(2026, 12, d, 23, tzinfo=dt.timezone.utc))["can_trade"]
           for d in range(22, 31)}
    assert can == {**{d: False for d in range(22, 29)}, 29: True, 30: True}
    spread = [lost("2026-12-10"), lost("2026-12-16"), lost("2026-12-19")]
    assert live.status(BASE, [], spread, [], dt.datetime(2026, 12, 19, 23, tzinfo=dt.timezone.utc))["can_trade"]


def test_weekly_cap_fits_the_agreed_plan():
    # 3 bets a day at 4% of $1,000 for 7 days must fit, or the cap silently drops picks
    assert BASE["hard_cap_per_week"] >= 7 * BASE["max_bets_per_day"] * BASE["percent_of_bankroll"] * BASE["bankroll_start"]


def test_edge_check_levels():
    s = BASE
    mk = lambda losses, n: [paper(i, 0.9, "settled", "0" if i < losses else "1", "-9" if i < losses else "0.9",
                                 closed=f"2026-12-01T{i % 24:02d}:00") for i in range(n)]
    assert live.edge_level(s, mk(1, 94))[0] == "green"
    assert live.edge_level(s, mk(4, 50))[0] == "yellow"
    assert live.edge_level(s, mk(5, 100))[0] == "red"


def test_alert_text_and_dedupe(monkeypatch):
    assert alerts.status_alert({"state": "green"}) is None
    title, body = alerts.status_alert({"state": "paused", "reasons": ["PAUSE: 3 losses in 7 days"], "bankroll": 900})
    assert "PAUSED" in title and "3 losses" in body
    monkeypatch.setenv("GITHUB_REPOSITORY", "o/r")
    calls = []
    gh = lambda m, p, b=None: calls.append((m, p)) or ([{"title": title}] if m == "GET" else {})
    assert alerts.raise_alert(title, body, gh) is False and all(m == "GET" for m, _ in calls)
    now = dt.datetime(2026, 12, 16, 12, tzinfo=dt.timezone.utc)
    assert alerts.deadman_alert("2026-12-16T10:30:00Z", now, 3) is None
    assert "no successful run" in alerts.deadman_alert("2026-12-16T07:00:00Z", now, 3)[0]
