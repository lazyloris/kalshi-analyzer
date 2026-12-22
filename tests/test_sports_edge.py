import datetime as dt

from kalshi_analyzer import sports_edge as E


def _ev(books):
    return {"home_team": "Boston Celtics", "away_team": "Los Angeles Lakers", "commence_time": "2026-12-23T00:30:00Z",
            "bookmakers": [{"key": k, "markets": [{"key": "h2h", "outcomes": [
                {"name": "Boston Celtics", "price": 1.5}, {"name": "Los Angeles Lakers", "price": 2.7}]}]} for k in books]}


def test_fair_removes_fee_and_needs_three_books():
    f, src, n = E.fair_from_books(_ev(["draftkings", "fanduel", "betmgm"]), False)
    assert src == "median" and n == 3 and abs(sum(f.values()) - 1) < 1e-9
    assert E.fair_from_books(_ev(["draftkings", "fanduel"]), False)[0] is None
    assert E.fair_from_books(_ev(["pinnacle"]), False)[1] == "pinnacle"


def test_match_kalshi_short_names():
    f, _, _ = E.fair_from_books(_ev(["draftkings", "fanduel", "betmgm"]), False)
    lo = dt.datetime(2026, 12, 22, 20, tzinfo=E.UTC)
    oe, s = E.match_game({"markets": [{"name": "Los Angeles L"}, {"name": "Boston"}]}, [_ev([])], lo, lo + dt.timedelta(hours=6))
    assert oe is not None and s > 0.9
    assert E.team_for("Los Angeles L", f) == "Los Angeles Lakers"
    assert E.match_game({"markets": [{"name": "Denver"}, {"name": "Miami"}]}, [_ev([])], lo, lo + dt.timedelta(hours=6))[0] is None


def test_budget_spreads_credits():
    now = dt.datetime(2026, 12, 1, tzinfo=E.UTC)
    assert 1 <= E.run_budget(500, now) <= 3
    assert E.run_budget(4, now) == 0
