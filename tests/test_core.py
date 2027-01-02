import csv
import datetime as dt
import json

import pytest

from kalshi_analyzer import __main__ as app, analysis, config as C, kalshi, ledger, nws, settle, strategy
from kalshi_analyzer.explain import explain
from kalshi_analyzer.model import bracket_probability, lognormal_probability, taker_fee

NOW = dt.datetime(2026, 11, 7, 13, 0, tzinfo=dt.timezone.utc)  # 8am New York


@pytest.fixture
def tmp_repo(tmp_path, monkeypatch):
    monkeypatch.setattr(C, "ROOT", tmp_path)
    monkeypatch.setattr(C, "DATA_DIR", tmp_path / "data")
    monkeypatch.setattr(C, "DASHBOARD_DATA", tmp_path / "dash")
    monkeypatch.setattr(C, "REPORTS_DIR", tmp_path / "reports")
    return tmp_path


def test_target_date():
    assert kalshi.target_date_from_event("KXHIGHNY-26NOV08") == dt.date(2026, 11, 8)
    assert kalshi.target_date_from_event("KXBTCD-26NOV0717") == dt.date(2026, 11, 7)


def test_probabilities_sum_to_one():
    brackets = [("less", None, 50)] + [("between", a, a + 1) for a in range(50, 60, 2)] + [("greater", 59, None)]
    assert sum(bracket_probability(t, f, c, 55.3, 2.5) for t, f, c in brackets) == pytest.approx(1.0)


def test_lognormal():
    assert lognormal_probability("greater", 100, None, 100, 0.5, 24) == pytest.approx(0.5, abs=0.01)
    assert lognormal_probability("greater", 110, None, 100, 0.5, 24) < 0.05
    up = lognormal_probability("greater", 102, None, 100, 0.5, 24)
    assert up + lognormal_probability("less", None, 102, 100, 0.5, 24) == pytest.approx(1.0)


def test_fee_rounds_up():
    assert taker_fee(20, 0.50, 0.07) == 0.35
    assert taker_fee(1, 0.50, 0.07) == 0.02


def test_price_fields():
    m = {"ticker": "X", "event_ticker": "KXHIGHNY-26NOV08", "strike_type": "between", "floor_strike": 55,
         "cap_strike": 56, "yes_bid_dollars": "0.2000", "yes_ask": 25, "no_bid_dollars": "0.7500", "no_ask_dollars": "0.8000"}
    n = kalshi.normalize(m, "KXHIGHNY")
    assert (n["yes_bid"], n["yes_ask"], n["no_ask"]) == (0.2, 0.25, 0.8)
    assert kalshi.normalize(dict(m, volume_fp="1234.00"), "KXHIGHNY")["volume"] == 1234.0


def test_nws_low_belongs_to_next_morning(monkeypatch):
    periods = [
        {"isDaytime": True, "temperature": 60, "temperatureUnit": "F", "startTime": "2026-11-07T06:00:00-05:00"},
        {"isDaytime": False, "temperature": 45, "temperatureUnit": "F", "startTime": "2026-11-07T18:00:00-05:00"},
        {"isDaytime": False, "temperature": 47, "temperatureUnit": "F", "startTime": "2026-11-07T01:00:00-05:00"},
    ]
    monkeypatch.setattr(nws, "get_json", lambda url, *a, **k: {"properties": {"forecast": "x", "periods": periods}})
    ex = nws.daily_extremes(1, 2)
    assert ex["high"] == {"2026-11-07": 60}
    assert ex["low"] == {"2026-11-08": 45, "2026-11-07": 47}


def mk(ticker, st, floor, cap, yb, ya, day="2026-11-08", series="KXHIGHNY", close=None, event=None):
    d = dt.date.fromisoformat(day)
    return {"ticker": ticker, "event_ticker": event or f"{series}-{d:%y}{d.strftime('%b').upper()}{d:%d}", "series": series,
            "target_date": day, "strike_type": st, "floor": floor, "cap": cap, "yes_bid": yb, "yes_ask": ya,
            "no_bid": round(1 - ya, 2), "no_ask": round(1 - yb, 2), "volume": 500, "status": "open",
            "result": "", "expiration_value": "",
            "close_time": close or f"{d + dt.timedelta(days=1)}T05:00:00Z", "yes_sub_title": ""}


def _model_mode(monkeypatch, book):
    monkeypatch.setitem(C.BOOKS, book, {k: v for k, v in C.BOOKS[book].items() if k != "strategy"})


def test_weather_buys_underpriced_yes(monkeypatch):
    _model_mode(monkeypatch, "weather_high")
    snap, cand = strategy.evaluate("weather_high", mk("T55", "between", 55, 56, 0.10, 0.12), {"forecasts": {"2026-11-08": 55.5}}, NOW)
    assert cand and cand["side"] == "yes" and cand["edge"] >= 0.08 and cand["book"] == "weather_high"
    _, cand = strategy.evaluate("weather_high", mk("T55", "between", 55, 56, 0.28, 0.30), {"forecasts": {"2026-11-08": 55.5}}, NOW)
    assert cand is None


def test_weather_skips_wide_spread_and_late(monkeypatch):
    _model_mode(monkeypatch, "weather_high")
    ctx = {"forecasts": {"2026-11-08": 55.5}}
    assert strategy.evaluate("weather_high", mk("T", "between", 55, 56, 0.01, 0.15), ctx, NOW)[1] is None
    late = dt.datetime(2026, 11, 8, 18, 0, tzinfo=dt.timezone.utc)
    assert strategy.evaluate("weather_high", mk("T", "between", 55, 56, 0.10, 0.12), ctx, late)[1] is None


def test_low_book_stops_before_sunrise(monkeypatch):
    _model_mode(monkeypatch, "weather_low")
    m = mk("L", "between", 40, 41, 0.10, 0.12, series="KXLOWTNYC")
    ctx = {"forecasts": {"2026-11-08": 40.5}}
    assert strategy.evaluate("weather_low", m, ctx, NOW)[1] is not None          # 8am the day before
    late = dt.datetime(2026, 11, 8, 7, 0, tzinfo=dt.timezone.utc)                 # 2am NY on the day
    assert strategy.evaluate("weather_low", m, ctx, late)[1] is None


def test_crypto_buys_cheap_near_money():
    m = mk("B", "greater", 75000, None, 0.20, 0.22, day="2026-11-07", series="KXBTCD",
           close="2026-11-07T22:00:00Z", event="KXBTCD-26NOV0717")
    snap, cand = strategy.evaluate("bitcoin", m, {"spot": 75500, "vol": 0.5}, NOW)
    assert snap["model_p"] > 0.6 and cand["side"] == "yes" and cand["city"] == "Bitcoin"
    late = dt.datetime(2026, 11, 7, 21, 0, tzinfo=dt.timezone.utc)
    assert strategy.evaluate("bitcoin", m, {"spot": 75500, "vol": 0.5}, late)[1] is None


def test_weather_fade_mode_logs_forecast_but_fades():
    ctx = {"forecasts": {"2026-11-08": 55.5}}
    snap, cand = strategy.evaluate("weather_high", mk("G60", "greater", 60, None, 0.05, 0.07), ctx, NOW)
    assert snap["forecast"] != "" and snap["model_p"] != ""
    assert cand["side"] == "no" and cand["city"] == "New York" and cand["forecast"] == ""
    assert strategy.evaluate("weather_high", mk("B55", "between", 55, 56, 0.10, 0.12), ctx, NOW)[1] is None


def test_learned_calibration_shrinks_toward_default():
    fc = [{"series": "KXHIGHNY", "target_date": f"2026-10-{d:02d}", "lead_days": 0, "forecast": 60} for d in range(1, 31)]
    act = [{"series": "KXHIGHNY", "target_date": f"2026-10-{d:02d}", "actual": 62} for d in range(1, 31)]
    cal = analysis.learned_calibration("KXHIGHNY", fc, act, C.BOOKS["weather_high"], NOW)
    bias, sigma = cal[0]
    assert 1.4 < bias < 2.0 and 1.0 <= sigma < 1.5 and 1 not in cal


def test_fade_buys_no_on_longshot():
    m = mk("S", "custom", None, None, 0.04, 0.06, series="KXSPOTIFYARTIST", close="2026-11-08T04:00:00Z")
    _, cand = strategy.evaluate("trending", m, {}, NOW)
    assert cand["side"] == "no" and cand["price"] == 0.96
    assert strategy.evaluate("trending", mk("S", "custom", None, None, 0.30, 0.32, series="KXSPOTIFYARTIST",
                                            close="2026-11-08T04:00:00Z"), {}, NOW)[1] is None


def test_explain_close_call():
    t = {"side": "yes", "bracket": "55-56F", "model_p": "0.3", "price": "0.12", "won": "0", "forecast": "55.5", "unit": "F",
         "sigma": "2.5", "actual": "57", "result": "no", "strike_type": "between", "floor": "55", "cap": "56"}
    cause, why = explain(t)
    assert cause == "close_call" and "Missed by 1F" in why


def test_actual_from_above_ladder():
    ms = [{"strike_type": "greater", "floor": k, "cap": None, "result": "yes" if k < 75600 else "no", "expiration_value": ""}
          for k in (75000, 75500, 76000)]
    assert settle.actual_from_event(ms) == (75750, True)


class FakeFetcher(app.Fetcher):
    def __init__(self, markets):
        super().__init__(markets=lambda s: markets.get(s, []), extremes=lambda la, lo: {"high": {"2026-11-08": 55.5}, "low": {}},
                         spot=lambda p: 75500.0, vol=lambda p: 0.5,
                         hourly=lambda p: None, mid_before=lambda s, t, h: None)


def test_full_run_offline(tmp_repo, monkeypatch):
    monkeypatch.delitem(C.BOOKS["weather_high"], "retired", raising=False)  # exercise the weather path here
    hi = [mk("NY-B53", "between", 53, 54, 0.30, 0.32), mk("NY-B55", "between", 55, 56, 0.10, 0.12),
          mk("NY-B57", "between", 57, 58, 0.30, 0.32), mk("NY-G58", "greater", 58, None, 0.05, 0.07)]
    btc = [mk("BTC-75000", "greater", 75000, None, 0.20, 0.22, day="2026-11-07", series="KXBTCD",
              close="2026-11-07T22:00:00Z", event="KXBTCD-26NOV0717"),
           mk("BTC-HOURLY", "greater", 75000, None, 0.20, 0.22, day="2026-11-07", series="KXBTCD",
              close="2026-11-07T15:00:00Z", event="KXBTCD-26NOV0710")]
    app.run(now=NOW, fetcher=FakeFetcher({"KXHIGHNY": hi, "KXBTCD": btc}), do_settle=False)
    t_hi = ledger.read(C.paths("weather_high")["trades"])
    t_btc = ledger.read(C.paths("bitcoin")["trades"])
    assert [(t["ticker"], t["side"]) for t in t_hi] == [("NY-G58", "no")]  # weather books fade long shots in v2
    assert [t["ticker"] for t in t_btc] == ["BTC-75000"]  # hourly 10am contract filtered out
    assert t_btc[0]["closes_at"] == "2026-11-07T22:00:00Z" and t_btc[0]["results_by"] == "2026-11-07T23:00+00:00"
    assert float(t_btc[0]["expected_pnl"]) > 0
    idx = json.loads((C.DASHBOARD_DATA / "books.json").read_text())
    assert [b["id"] for b in idx["books"]] == [k for k in C.BOOKS if not (C.BOOKS[k].get("retired") or C.BOOKS[k].get("hidden"))]
    assert all(b["bankroll"] == 1000 for b in idx["books"])

    def fake_event(event, series):
        src = hi if series == "KXHIGHNY" else btc
        out = []
        for m in src:
            m = dict(m, status="finalized", expiration_value="56" if series == "KXHIGHNY" else "75800")
            m["result"] = ("yes" if m["ticker"] == "NY-B55" else "no") if series == "KXHIGHNY" else "yes"
            out.append(m)
        return out
    # An hour later, still open: the bot values the position at the current bid.
    monkeypatch.setattr(settle, "event_markets", lambda e, sr: [dict(m, yes_bid=0.30) for m in (btc if sr == "KXBTCD" else hi)])
    app.run(now=NOW + dt.timedelta(hours=1), fetcher=FakeFetcher({}), do_settle=True)
    b = ledger.read(C.paths("bitcoin")["trades"])[0]
    assert b["status"] == "open" and float(b["mark_price"]) == 0.30
    assert float(b["mark_pnl"]) == round(45 * 0.30 - float(b["cost"]), 2)
    s = json.loads((C.paths("bitcoin")["dash"] / "summary.json").read_text())
    assert s["upcoming"][0]["n"] == 1 and s["open_mark_pnl"] == float(b["mark_pnl"])
    assert next(b for b in json.loads((C.DASHBOARD_DATA / "books.json").read_text())["books"] if b["id"] == "bitcoin")["next_results_by"] == "2026-11-07T23:00+00:00"

    monkeypatch.setattr(settle, "event_markets", fake_event)
    app.run(now=NOW + dt.timedelta(days=1, hours=12), fetcher=FakeFetcher({}), do_settle=True)
    t = next(t for t in ledger.read(C.paths("weather_high")["trades"]) if t["ticker"] == "NY-G58")
    assert t["status"] == "settled" and t["won"] == "1" and float(t["pnl"]) > 0 and t["cause"] == "longshot_held"
    b = ledger.read(C.paths("bitcoin")["trades"])[0]
    assert b["won"] == "1" and "Price at entry $75,500.00" in b["why"]
    s = json.loads((C.paths("weather_high")["dash"] / "summary.json").read_text())
    assert s["forecast_accuracy"][0]["bias"] == 0.5
    assert list(C.paths("weather_high")["reports"].glob("*.md"))

    app.reset("bitcoin", now=NOW + dt.timedelta(days=2))
    assert not C.paths("bitcoin")["trades"].exists()
    assert list((C.paths("bitcoin")["dir"] / "archive").glob("trades-*.csv"))
    idx = json.loads((C.DASHBOARD_DATA / "books.json").read_text())
    assert next(b for b in idx["books"] if b["id"] == "bitcoin")["bankroll"] == 1000


def test_migrates_weather_v1_files(tmp_repo):
    (C.DATA_DIR / "snapshots").mkdir(parents=True)
    with (C.DATA_DIR / "trades.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["trade_id", "status", "forecast_high", "distance_f", "event_ticker", "ticker", "opened_at", "target_date"])
        w.writerow(["x", "open", "51.0", "0.5", "E", "T", "2026-11-07T04:28", "2026-11-07"])
    app.migrate()
    rows = ledger.read(C.paths("weather_high")["trades"])
    assert rows[0]["forecast"] == "51.0" and rows[0]["distance"] == "0.5"
    assert not (C.DATA_DIR / "trades.csv").exists()


def test_hourly_vol_book_models_and_skips_spikes():
    import math
    from kalshi_analyzer import strategy
    from kalshi_analyzer.backtest import signals as S
    now = dt.datetime(2026, 11, 7, 14, tzinfo=dt.timezone.utc)
    ts = int(now.timestamp())
    prices = {ts - h * 3600: 75500 * math.exp(0.004 * math.sin(h * 1.7)) for h in range(0, 32 * 24)}
    m = mk("BTC-76500", "greater", 76500, None, 0.20, 0.22, day="2026-11-07", series="KXBTCD",
           close="2026-11-07T22:00:00Z", event="KXBTCD-26NOV0717")
    ctx = {"spot": 75500.0, "vol": 0.5, "hourly": prices}
    res = strategy.model("bitcoin_tod", m, ctx, now)
    assert res is not None and 0 < res[0] < 0.5
    assert S.live_tod_vol(prices, ts, ts + 8 * 3600) > 0
    assert strategy.model("bitcoin_tod", m, {"spot": 75500.0, "vol": 0.5}, now) is None  # no hourly prices: no trade
    _, cand = strategy.evaluate("bitcoin_tod", m, ctx, now)
    assert cand is not None and cand["side"] == "no"
    _, spiked = strategy.evaluate("bitcoin_tod", m, {**ctx, "mid_before": lambda s, t: 0.40}, now)
    assert spiked is None  # a market that just jumped 15c+ is skipped
    _, calm = strategy.evaluate("bitcoin_tod", m, {**ctx, "mid_before": lambda s, t: 0.22}, now)
    assert calm is not None


def _fav_market(ticker, ask, bid=None, close="2026-11-10T22:00:00Z"):
    return mk(ticker, "greater", 75000, None, bid if bid is not None else ask - 0.01, ask, day="2026-11-10",
              series="KXBTCD", close=close, event="KXBTCD-26NOV1017")


def test_favorite_buys_band_only_in_window():
    at4h = dt.datetime(2026, 11, 10, 18, 0, tzinfo=dt.timezone.utc)
    _, c = strategy.evaluate("bitcoin_fav", _fav_market("A", 0.80), {}, at4h)
    assert c["side"] == "yes" and c["price"] == 0.80 and c["cap_key"].endswith("|0.75")
    assert strategy.evaluate("bitcoin_fav", _fav_market("B", 0.90), {}, at4h)[1] is None   # between bands
    assert strategy.evaluate("bitcoin_fav", _fav_market("C", 0.97), {}, at4h)[1] is None   # above top band
    assert strategy.evaluate("bitcoin_fav", _fav_market("D", 0.94, bid=0.85), {}, at4h)[1] is None  # wide spread
    assert strategy.evaluate("bitcoin_fav", _fav_market("A", 0.80), {}, at4h - dt.timedelta(hours=2))[1] is None  # 6h out
    assert strategy.evaluate("bitcoin_fav", _fav_market("A", 0.80), {}, at4h + dt.timedelta(hours=1))[1] is None  # 3h out


def test_favorite_kill_rules(monkeypatch):
    monkeypatch.setitem(C.BOOKS["bitcoin_fav"], "kill", {"min_days": 60, "min_trades": 120, "losing_days": 3, "window_days": 10})
    now = dt.datetime(2026, 11, 20, tzinfo=dt.timezone.utc)
    t = lambda day, pnl: {"status": "settled", "target_date": day, "pnl": pnl, "cost": 10}
    ok = [t(f"2026-11-{d:02d}", 0.5) for d in range(10, 20)]
    assert strategy.kill_reason("bitcoin_fav", ok, now) is None
    bad = ok[:5] + [t("2026-11-15", -9), t("2026-11-16", -9), t("2026-11-18", -9)]
    assert "losing days" in strategy.kill_reason("bitcoin_fav", bad, now)
    late = dt.datetime(2027, 1, 10, tzinfo=dt.timezone.utc)
    assert "finished" in strategy.kill_reason("bitcoin_fav", ok, late)
    assert strategy.kill_reason("bitcoin", [t("2026-11-15", -9)] * 5, now) is None  # other books: no kill rules
    monkeypatch.setitem(C.BOOKS["bitcoin_fav"], "kill", None)
    assert strategy.kill_reason("bitcoin_fav", bad, late) is None  # unofficial data log: never stops


def test_favorite_run_one_per_band_and_only_its_book(tmp_repo):
    at4h = dt.datetime(2026, 11, 10, 18, 0, tzinfo=dt.timezone.utc)
    ms = [_fav_market("A", 0.80), _fav_market("B", 0.82), _fav_market("C", 0.94), _fav_market("D", 0.95)]
    app.run(now=at4h, fetcher=FakeFetcher({"KXBTCD": ms}), do_settle=False, books=["bitcoin_fav"])
    got = ledger.read(C.paths("bitcoin_fav")["trades"])
    assert sorted(t["cap_key"][-4:] for t in got) == ["0.75", "0.93"] and len(got) == 2
    assert not C.paths("bitcoin")["trades"].exists()  # other books not traded
    app.run(now=at4h + dt.timedelta(minutes=15), fetcher=FakeFetcher({"KXBTCD": ms}), do_settle=False, books=["bitcoin_fav"])
    assert len(ledger.read(C.paths("bitcoin_fav")["trades"])) == 2  # cap survives a second look
    idx = json.loads((C.DASHBOARD_DATA / "books.json").read_text())
    assert [b["id"] for b in idx["books"]] == [k for k in C.BOOKS if not (C.BOOKS[k].get("retired") or C.BOOKS[k].get("hidden"))]


def test_upside_no_rule():
    at4h = dt.datetime(2026, 11, 10, 18, 0, tzinfo=dt.timezone.utc)
    mkt = lambda t, bid, ask, st="greater": mk(t, st, 80000, None, bid, ask, day="2026-11-10", series="KXBTCD",
                                              close="2026-11-10T22:00:00Z", event="KXBTCD-26NOV1017")
    _, c = strategy.evaluate("crypto_upside", mkt("A", 0.05, 0.07), {}, at4h)
    assert c["side"] == "no" and c["price"] == 0.95 and c["cap_key"] == "A"
    assert strategy.evaluate("crypto_upside", mkt("B", 0.02, 0.04), {}, at4h)[1] is None    # bid under 3c
    assert strategy.evaluate("crypto_upside", mkt("C", 0.12, 0.14), {}, at4h)[1] is None    # bid at 12c
    assert strategy.evaluate("crypto_upside", mkt("D", 0.05, 0.09), {}, at4h)[1] is None    # spread 4c
    assert strategy.evaluate("crypto_upside", mkt("E", 0.05, 0.07, "less"), {}, at4h)[1] is None
    assert strategy.evaluate("crypto_upside", mkt("A", 0.05, 0.07), {}, at4h - dt.timedelta(hours=2))[1] is None


def test_upside_kill_rules():
    now = dt.datetime(2026, 11, 25, tzinfo=dt.timezone.utc)
    t = lambda day, pnl: {"status": "settled", "target_date": day, "pnl": pnl, "cost": 10, "closed_at": day}
    ok = [t(f"2026-11-{d:02d}", 0.5) for d in range(17, 25)]
    assert strategy.kill_reason("crypto_upside", ok, now) is None
    assert "drop from peak" in strategy.kill_reason("crypto_upside", ok + [t("2026-11-25", -9.5)] * 5, now)
    sev = ok + [t("2026-11-25", -1)] * 7
    assert "7 losses" in strategy.kill_reason("crypto_upside", sev, now)
    after = dt.datetime(2027, 1, 17, tzinfo=dt.timezone.utc)
    assert strategy.kill_reason("crypto_upside", ok, after) is None            # keeps paper trading after the test
    assert strategy.kill_reason("crypto_upside", sev, after) is None
    assert "7 losses" in strategy.kill_reason("crypto_upside", sev, dt.datetime(2027, 1, 15, tzinfo=dt.timezone.utc))


def test_core_cpi_nowcast_rule():
    import datetime as dt
    from kalshi_analyzer import strategy
    now = dt.datetime(2026, 12, 10, 10, 30, tzinfo=dt.timezone.utc)
    m = {"series": "KXCPICORE", "ticker": "KXCPICORE-26NOV-T0.2", "event_ticker": "KXCPICORE-26NOV", "target_date": "2026-12-10",
         "strike_type": "greater", "floor": 0.2, "cap": None, "yes_bid": 0.40, "yes_ask": 0.42, "no_bid": 0.58, "no_ask": 0.60,
         "volume": 100, "close_time": "2026-12-10T13:29:00Z"}
    # nowcast 0.35: P(value >= 0.25) = Phi(1.0) ~ 0.84, YES at 42c is a big edge
    snap, c = strategy.evaluate("core_cpi", m, {"nowcast": {"KXCPICORE-26NOV": 0.35}}, now)
    assert c and c["side"] == "yes" and abs(c["model_p"] - 0.8413) < 0.001 and c["bracket"] == ">0.2%"
    # nowcast 0.15: P ~ 0.16, NO at 60c is the edge
    _, c = strategy.evaluate("core_cpi", m, {"nowcast": {"KXCPICORE-26NOV": 0.15}}, now)
    assert c and c["side"] == "no"
    # outside the 2.5-3.5h window: no trade, but the snapshot still logs the model chance
    snap, c = strategy.evaluate("core_cpi", m, {"nowcast": {"KXCPICORE-26NOV": 0.35}}, now - dt.timedelta(hours=5))
    assert c is None and snap["model_p"] != ""


def test_retired_book_opens_nothing(tmp_repo):
    assert C.BOOKS["weather_high"].get("retired") and C.BOOKS["weather_low"].get("retired")
    hi = [mk("NY-G58", "greater", 58, None, 0.05, 0.07)]
    app.run(now=NOW, fetcher=FakeFetcher({"KXHIGHNY": hi}), do_settle=False)
    assert ledger.read(C.paths("weather_high")["trades"]) == []


def test_retired_settled_book_makes_no_outside_calls(tmp_repo):
    calls = []
    f = app.Fetcher(markets=lambda s: calls.append(s) or [], extremes=lambda la, lo: calls.append("nws") or {},
                    spot=lambda p: 75500.0, vol=lambda p: 0.5, hourly=lambda p: None, mid_before=lambda s, t, h: None)
    app.run(now=NOW, fetcher=f, do_settle=False)
    assert "nws" not in calls and not {s for s in calls if s.startswith("KXHIGH") or s.startswith("KXLOWT")}


def test_retired_books_hidden_from_dashboard(tmp_repo):
    app.run(now=NOW, fetcher=FakeFetcher({}), do_settle=False)
    ids = [b["id"] for b in json.loads((C.DASHBOARD_DATA / "books.json").read_text())["books"]]
    assert not {"weather_high", "weather_low", "trending", "bitcoin_fav"} & set(ids) and "crypto_upside" not in ids and "crypto_upside_safe" in ids


def test_crypto_upside_alts_uses_same_rule(tmp_repo):
    b = C.BOOKS["crypto_upside_alts"]
    assert b["strategy"] == "upside_no" and b["name"].startswith("TESTING") and not b.get("hidden")
    assert b["kill"] == C.BOOKS["crypto_upside"]["kill"] and b["test_days"] == 60
    assert set(b["series"]) == {"KXSOLD", "KXXRPD"}
    for k in ("lead_hours", "yes_bid_band", "rules"):
        assert b[k] == C.BOOKS["crypto_upside"][k]


def test_maker_shadow_replay_fills_only_after_queue():
    from kalshi_analyzer import maker_shadow as M
    t = {"price": "0.89", "spread": "0.01", "opened_at": "2026-12-01T18:00+00:00", "closes_at": "2026-12-01T22:00:00Z", "won": "1"}
    e = M.ts(t["opened_at"])
    assert M.replay(t, [[e + 60, 0.12, 400, "yes"]]) == {"filled": False}
    r = M.replay(t, [[e + 60, 0.12, 400, "yes"], [e + 120, 0.11, 999, "yes"], [e + 180, 0.13, 100, "yes"]])
    assert r["filled"] and r["price"] == 0.88 and r["contracts"] == 11 and r["pnl"] == round(11 - 11 * 0.88, 2)
    late = M.ts(t["closes_at"]) - 3600  # inside the last 2h: the order was already cancelled
    assert M.replay(t, [[late, 0.2, 5000, "yes"]]) == {"filled": False}


def test_explain_upside_no_loss_says_what_happened():
    t = {"side": "no", "bracket": ">$1,560", "model_p": "0.98", "price": "0.9", "won": "0", "forecast": "", "unit": "$",
         "city": "Ethereum", "actual": "1560.48", "distance": "21", "lead_hours": "3.94", "strike_type": "greater",
         "floor": "1559.99", "cap": "", "book": "crypto_upside"}
    cause, why = explain(t)
    assert cause == "longshot_hit"
    assert "$0.48" in why and "above the $1,560 strike" in why and "near $1,539" in why and "near miss" in why


def test_implied_spot_from_ladder():
    rows = [{"ticker": f"E-T{k}", "strike_type": "greater", "floor": str(k), "time": "T1",
             "yes_bid": str(p - 0.01), "yes_ask": str(p + 0.01)} for k, p in ((100, 0.8), (110, 0.4), (120, 0.1))]
    assert abs(settle.implied_spot(rows, "E", "T1") - 107.5) < 1e-6
    assert settle.implied_spot(rows, "E", "T0") is None


def test_crypto_drop_mirrors_upside_no():
    now = dt.datetime.fromisoformat("2026-12-19T18:00:00+00:00")  # 4h before close
    def cand(bid, ask, strike="greater", at=now):
        m = mk("B", strike, 40000, None, bid, ask, day="2026-12-19", series="KXBTCD",
               close="2026-12-19T22:00:00Z", event="KXBTCD-26DEC1917")
        return strategy.evaluate("crypto_drop", m, {"spot": 42000, "vol": 0.5}, at)[1]
    c = cand(0.91, 0.94)
    assert c["side"] == "yes" and c["price"] == 0.94 and c["contracts"] == 10 and c["cap_key"] == c["ticker"]
    assert cand(0.95, 0.97) and cand(0.86, 0.89)
    assert not cand(0.86, 0.88) and not cand(0.97, 0.98)      # crash ticket must cost 3c up to (not including) 12c
    assert not cand(0.90, 0.94) and not cand(0.91, 0.94, "less")
    assert not cand(0.91, 0.94, at=now - dt.timedelta(hours=2))


def test_watching_books_weekend_and_gold_no():
    # 2026-12-19 is a Saturday, 2026-12-18 a Friday. 5pm ET = 22:00 UTC. Entry 6h before close.
    sat = mk("B", "greater", 75000, None, 0.20, 0.22, day="2026-12-19", series="KXBTCD",
             close="2026-12-19T22:00:00Z", event="KXBTCD-26DEC1917")
    fri = mk("B", "greater", 75000, None, 0.20, 0.22, day="2026-12-18", series="KXBTCD",
             close="2026-12-18T22:00:00Z", event="KXBTCD-26DEC1817")
    at = lambda d: dt.datetime.fromisoformat(d + "T16:00:00+00:00")
    assert strategy.evaluate("bitcoin_weekend", sat, {"spot": 75500, "vol": 0.5}, at("2026-12-19"))[1]["side"] == "yes"
    assert strategy.evaluate("bitcoin_weekend", fri, {"spot": 75500, "vol": 0.5}, at("2026-12-18"))[1] is None
    # 12h out is past the 8.5h window
    assert strategy.evaluate("bitcoin_weekend", sat, {"spot": 75500, "vol": 0.5}, at("2026-12-19") - dt.timedelta(hours=6))[1] is None
    # Gold: NO only, needs a basis; YES-looking market gives nothing, NO-looking one trades
    g = mk("G", "greater", 3650, None, 0.45, 0.47, day="2026-12-19", series="KXGOLDD",
           close="2026-12-19T22:00:00Z", event="KXGOLDD-26DEC1917")
    now = at("2026-12-19")
    assert strategy.evaluate("gold_no", g, {"spot": 3600, "vol": 0.18}, now)[1] is None           # no basis yet
    cand = strategy.evaluate("gold_no", g, {"spot": 3600, "vol": 0.18, "basis": 1.0}, now)[1]
    assert cand["side"] == "no" and cand["price"] <= 0.75
    assert strategy.evaluate("gold_no", g, {"spot": 3700, "vol": 0.18, "basis": 1.0}, now)[1] is None  # would be YES


def test_settlement_basis(monkeypatch):
    from kalshi_analyzer import crypto
    from kalshi_analyzer.backtest import data as D
    base = int(dt.datetime(2026, 12, 1, 22, tzinfo=dt.timezone.utc).timestamp())
    rows = [{"event_ticker": f"E{i}", "close_time": dt.datetime.fromtimestamp(base + i * 86400, dt.timezone.utc).isoformat(),
             "value": str(101.0 + i * 0.0)} for i in range(8)]
    monkeypatch.setattr(D, "settled_markets", lambda **k: rows)
    monkeypatch.setattr(crypto, "hourly_closes", lambda *a, **k: {base + i * 86400: 100.0 for i in range(8)})
    assert crypto.settlement_basis("KXGOLDD", "PAXG-USD") == pytest.approx(1.01)
    monkeypatch.setattr(D, "settled_markets", lambda **k: rows[:3])
    assert crypto.settlement_basis("KXGOLDD", "PAXG-USD") is None


def test_crypto_upside_safe_one_round_and_30_per_coin(tmp_repo):
    b, old = C.BOOKS["crypto_upside_safe"], C.BOOKS["crypto_upside"]
    assert old.get("retired") and b["strategy"] == "upside_no" and b["coin_day_budget"] == 30.0
    for k in ("lead_hours", "yes_bid_band", "rules", "series"):
        assert b[k] == old[k]
    at4h = dt.datetime(2026, 11, 10, 18, 0, tzinfo=dt.timezone.utc)
    mkt = lambda t, bid, ev="KXBTCD-26NOV1017", s="KXBTCD": mk(t, "greater", 80000, None, bid, bid + 0.02, day="2026-11-10",
                                                          series=s, close="2026-11-10T22:00:00Z", event=ev)
    cands = [strategy.evaluate("crypto_upside_safe", m, {}, at4h)[1]
             for m in (mkt("A", 0.05), mkt("B", 0.06), mkt("C", 0.08), mkt("E", 0.05, "KXETHD-26NOV1017", "KXETHD"))]
    got = strategy.day_budget("crypto_upside_safe", cands, [])
    btc = [c for c in got if c["event_ticker"] == "KXBTCD-26NOV1017"]
    eth = [c for c in got if c["event_ticker"] == "KXETHD-26NOV1017"]
    assert len(btc) == 3 and sum(c["contracts"] * c["price"] for c in btc) <= 30.0 + 1e-9
    assert all(c["contracts"] == 10 for c in btc)            # $10 each at 90-95c -> 10 contracts
    assert len(eth) == 1 and eth[0]["contracts"] == 31       # whole $30 on the one ETH strike at 95c
    assert eth[0]["expected_pnl"] == round(31 * 0.98 - eth[0]["cost"], 2)
    # A later run the same day: BTC already bet, so only fresh events get trades.
    later = strategy.day_budget("crypto_upside_safe", cands, [{"event_ticker": "KXBTCD-26NOV1017", "ticker": "A"}])
    assert {c["event_ticker"] for c in later} == {"KXETHD-26NOV1017"}
    assert strategy.day_budget("crypto_upside_alts", cands, []) == cands     # other books unchanged


def test_new_record_archives_2026_trades_once(tmp_repo):
    P = C.paths("bitcoin")
    row = lambda tid, day, status="settled", pnl="1.0": {"trade_id": tid, "book": "bitcoin", "ticker": tid, "event_ticker": "E",
        "target_date": day, "opened_at": day + "T10:00+00:00", "status": status, "won": "1", "pnl": pnl, "cost": "9.0",
        "fee": "0.1", "edge": "0.05", "model_p": "0.9", "price": "0.85", "unit": "$"}
    ledger.write(P["trades"], [row("a", "2026-12-30"), row("b", "2026-12-31", pnl="-9.0"), row("c", "2027-01-01"),
                               row("d", "2027-01-02", "open", "")], ledger.TRADE_FIELDS)
    assert app.new_record("bitcoin") == 2
    assert app.new_record("bitcoin") == 0                     # idempotent
    assert [t["trade_id"] for t in ledger.read(P["trades"])] == ["c", "d"]
    arch = ledger.read(P["dir"] / "archive" / C.RECORD_ARCHIVE)
    assert [t["trade_id"] for t in arch] == ["a", "b"]
    br = app.before_restart("bitcoin")
    assert br["n"] == 2 and br["pnl"] == -8.0
    # Retired books keep their old record.
    Pw = C.paths("weather_high")
    ledger.write(Pw["trades"], [row("w", "2026-12-01")], ledger.TRADE_FIELDS)
    assert app.new_record("weather_high") == 0 and len(ledger.read(Pw["trades"])) == 1
