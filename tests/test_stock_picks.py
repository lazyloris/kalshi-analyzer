from datetime import date, datetime, timezone

import pytest

from kalshi_analyzer import stock_picks as sp


def _utc(*a):
    return datetime(*a, tzinfo=timezone.utc)


def test_target_week_and_cutoff():
    assert sp.target_week(_utc(2027, 1, 3, 1, 0)) == date(2027, 1, 4)      # Sunday evening AZ
    assert sp.target_week(_utc(2027, 1, 4, 13, 0)) == date(2027, 1, 4)     # Monday before open
    assert sp.target_week(_utc(2027, 1, 4, 15, 0)) == date(2027, 1, 11)    # Monday after open -> next week


def test_add_rules(tmp_path):
    p = tmp_path / "picks.jsonl"
    now = _utc(2027, 1, 3, 1, 0)
    sp.add("nvda", "AI demand", p, now)
    for bad in ("NVDA", "SPY", "TQQQ", "not a ticker"):
        with pytest.raises(SystemExit):
            sp.add(bad, "x", p, now)
    for s in ("AAPL", "MSFT", "AMZN", "GOOGL"):
        sp.add(s, "x", p, now)
    with pytest.raises(SystemExit):
        sp.add("META", "sixth", p, now)
    assert [x["symbol"] for x in sp.weeks_of(sp.load_picks(p))[date(2027, 1, 4)]] == \
        ["NVDA", "AAPL", "MSFT", "AMZN", "GOOGL"]


def test_late_pick_ignored():
    late = {"week": "2027-01-04", "symbol": "AAPL", "reason": "", "made_at": "2027-01-04T15:00:00Z"}
    assert not sp.valid_pick(late)


def _rows(*days):
    return [[d, o, c] for d, o, c in days]


def test_score_vs_spy_with_costs():
    wk = date(2027, 1, 4)
    picks = {wk: [{"symbol": "AAA", "reason": "r"}, {"symbol": "BBB", "reason": "r"}]}
    cache = {
        "SPY": {"rows": _rows(("2027-01-04", 100, 101), ("2027-01-08", 102, 101))},     # +1%
        "AAA": {"rows": _rows(("2027-01-04", 10, 10), ("2027-01-08", 11, 11))},         # +10%
        "BBB": {"rows": _rows(("2027-01-04", 20, 20), ("2027-01-08", 20, 19))},         # -5%
    }
    s = sp.score(picks, cache, today=date(2027, 1, 9))
    w = s["weeks"][0]
    assert w["status"] == "settled" and w["spy"] == 1.0
    # each leg pays a buy and a sell: (1.10 * 0.999 - 1 + 0.95 * 0.999 - 1) / 2
    assert w["ai"] == pytest.approx(round(((1.10 * 0.999 - 1) + (0.95 * 0.999 - 1)) / 2 * 100, 2))
    assert s["weeks_done"] == 1 and s["weeks_won"] == 1 and w["beat"]


def test_kept_stock_pays_no_switch_cost():
    w1, w2 = date(2027, 1, 4), date(2027, 1, 11)
    picks = {w1: [{"symbol": "AAA", "reason": ""}], w2: [{"symbol": "AAA", "reason": ""}]}
    rows = _rows(("2027-01-04", 10, 10), ("2027-01-08", 10, 10), ("2027-01-11", 10, 10), ("2027-01-15", 10, 10))
    s = sp.score(picks, {"SPY": {"rows": rows}, "AAA": {"rows": rows}}, today=date(2027, 1, 16))
    by = {r["week"]: r for r in s["weeks"]}
    assert by["2027-01-04"]["ai"] == pytest.approx(-0.05)   # buy only
    assert by["2027-01-11"]["ai"] == pytest.approx(-0.05)   # sell only


def test_refresh_only_recent_and_throttled():
    calls = []

    def fake(sym, start, end):
        calls.append(sym)
        return [["2027-01-04", 1, 1]]

    weeks = {date(2027, 1, 4): [{"symbol": "AAA", "reason": ""}]}
    cache = {}
    now = _utc(2027, 1, 5, 20)
    assert sp.refresh_prices(weeks, cache, now, fake) == []
    assert sorted(calls) == ["AAA", "SPY"]
    sp.refresh_prices(weeks, cache, _utc(2027, 1, 5, 21), fake)          # within 3h: no refetch
    assert len(calls) == 2
    sp.refresh_prices(weeks, cache, _utc(2027, 2, 1), fake)              # old week: frozen
    assert len(calls) == 2
