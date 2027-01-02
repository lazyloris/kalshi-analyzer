from kalshi_analyzer import sports_paper as P


def _nba(period, clock, hs, as_):
    return {"id": "1", "name": "BOS @ NY", "period": period, "clock": clock,
            "home": {"names": ["NY", "New York Knicks", "Knicks", "New York"], "score": hs},
            "away": {"names": ["BOS", "Boston Celtics", "Celtics", "Boston"], "score": as_}}


def test_nba_rule():
    assert P.nba_signal(_nba(3, 600, 60, 58), 200) == ("lead 1-2", "home")
    assert P.nba_signal(_nba(4, 300, 70, 74), 200) == ("lead 3-4", "away")
    assert P.nba_signal(_nba(3, 600, 60, 58), 100) is None      # score changed too recently
    assert P.nba_signal(_nba(2, 600, 60, 58), 500) is None      # first half
    assert P.nba_signal(_nba(5, 200, 90, 88), 500) is None      # overtime
    assert P.nba_signal(_nba(3, 600, 60, 55), 500) is None      # lead 5
    assert P.nba_signal(_nba(3, 600, 60, 60), 500) is None      # tied


def _soc(minute, score, goals):
    return {"state": "in", "minute": minute, "score": score, "goals": goals}


def test_soccer_rule():
    assert P.soccer_signal(_soc(60, (1, 0), [30])) == ("lead 1", 2.5)
    assert P.soccer_signal(_soc(70, (0, 0), [])) == ("level", 1.5)
    assert P.soccer_signal(_soc(80, (2, 0), [20, 55])) == ("lead 2+", 3.5)
    assert P.soccer_signal(_soc(60, (1, 0), [52])) is None       # goal 8 min ago
    assert P.soccer_signal(_soc(45, (0, 0), [])) is None
    assert P.soccer_signal(_soc(90, (0, 0), [])) is None
    assert P.soccer_signal(_soc(60, (1, 0), [])) is None         # goal list incomplete


def test_quote_rules():
    assert P.quote_ok(0.60, 0.62, "yes") == 0.62
    assert P.quote_ok(0.80, 0.82, "no") == 0.2
    assert P.quote_ok(0.50, 0.60, "yes") is None                  # spread too wide
    assert P.quote_ok(0.98, 0.99, "yes") is None                  # above 97c


def test_match_nba_codes():
    evs = [{"event": "E1", "markets": [{"ticker": "KXNBAGAME-26DEC24BOSNYK-BOS", "name": "Boston"},
                                         {"ticker": "KXNBAGAME-26DEC24BOSNYK-NYK", "name": "New York"}]}]
    mk = P.match_nba(_nba(3, 600, 1, 0), evs)
    assert mk["home"]["ticker"].endswith("NYK") and mk["away"]["ticker"].endswith("BOS")


def test_combos_pair_close_picks_only():
    def b(g, t, won, price=0.6):
        return {"game": g, "game_name": g, "bet": "x", "t": t, "start": "2026-12-24", "price": price, "won": won, "cost": 10.0,
                "pnl": 6.0 if won else -10.0}
    c = P.combos([b("a", 0, True), b("b", 600, True), b("c", 5000, False), b("d", 9000, True)])
    assert c["pairs"] == 1 and c["wins"] == 1 and c["combo_pnl"] > 0
    assert P.combos([b("a", 0, True), b("a", 60, True)])["pairs"] == 0   # same game never pairs


def test_late_window():
    assert P.late_window(_nba(4, 300, 90, 80))
    assert P.late_window(_nba(5, 200, 100, 98))
    assert not P.late_window(_nba(4, 400, 90, 80))
    assert not P.late_window(_nba(3, 100, 90, 80))


def test_soccer_late_signal():
    assert P.soccer_late_signal(_soc(85, (3, 1), [10, 20, 30, 84])) == ("lead 2+", 4.5)
    assert P.soccer_late_signal(_soc(82, (0, 2), [])) == ("lead 2+", 2.5)
    assert P.soccer_late_signal(_soc(85, (2, 1), [])) is None      # lead only 1
    assert P.soccer_late_signal(_soc(75, (2, 0), [])) is None      # too early
    assert P.soccer_late_signal(_soc(90, (2, 0), [])) is None      # stoppage time: skip


def test_soccer_lead2_signal():
    assert P.soccer_lead2_signal(_soc(86, (3, 1), [10, 20, 30, 60])) == 0
    assert P.soccer_lead2_signal(_soc(87, (0, 2), [5, 40])) == 1
    assert P.soccer_lead2_signal(_soc(86, (3, 1), [10, 20, 30, 75])) is None   # goal 11 min ago
    assert P.soccer_lead2_signal(_soc(86, (2, 1), [10, 20, 30])) is None       # lead 1
    assert P.soccer_lead2_signal(_soc(80, (2, 0), [10, 20])) is None           # too early
    assert P.soccer_lead2_signal(_soc(86, (2, 0), [10])) is None               # goal list incomplete


def test_pregame_helpers():
    r = [("2026-12-20T03:00:00Z", False), ("2026-12-22T03:00:00Z", True), ("2026-12-24T03:00:00Z", True), ("2026-12-26T03:00:00Z", True)]
    assert P.win_streak(r) == 3 and P.win_streak(r[:2]) == 1 and P.win_streak([]) == 0
    import datetime as dt
    last = dt.datetime(2026, 12, 26, 3, tzinfo=dt.timezone.utc).timestamp()
    assert P.played_yesterday(r, last + 22 * 3600) and not P.played_yesterday(r, last + 46 * 3600)
