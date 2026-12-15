import csv
import datetime as dt
import json

from kalshi_analyzer import config as C, depth

NOW = dt.datetime(2026, 12, 16, 18, 5, tzinfo=dt.timezone.utc)


def test_no_asks_are_flipped_yes_bids_in_any_format():
    cents = {"orderbook": {"yes": [[5, 100], [7, 40], [6, 10]], "no": [[90, 3]]}}
    dollars = {"orderbook_fp": {"yes_dollars": [["0.05", "100.00"], ["0.07", "40.00"], ["0.06", "10.00"]]}}
    for b in (cents, dollars):
        assert depth.asks(b, "no") == [(0.93, 40.0), (0.94, 10.0), (0.95, 100.0)]
    assert depth.asks(cents, "yes") == [(0.1, 3.0)]
    assert depth.available(depth.asks(cents, "no"), 0.94) == (50.0, round(0.93 * 40 + 0.94 * 10, 2))


def test_log_book_records_only_new_recent_open_trades(tmp_path, monkeypatch):
    monkeypatch.setattr(depth, "OUT", tmp_path / "depth")
    d = tmp_path / "crypto_upside"; d.mkdir()
    monkeypatch.setattr(C, "paths", lambda b: {"trades": d / "trades.csv"})
    rows = [
        {"trade_id": "a", "ticker": "T-A", "side": "no", "price": "0.93", "contracts": "10", "status": "open", "opened_at": "2026-12-16T18:00+00:00"},
        {"trade_id": "b", "ticker": "T-B", "side": "no", "price": "0.93", "contracts": "10", "status": "settled", "opened_at": "2026-12-16T18:00+00:00"},
        {"trade_id": "c", "ticker": "T-C", "side": "no", "price": "0.93", "contracts": "10", "status": "open", "opened_at": "2026-12-15T18:00+00:00"},
    ]
    with (d / "trades.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0]); w.writeheader(); w.writerows(rows)
    calls = []
    fetch = lambda url: calls.append(url) or {"orderbook": {"yes": [[7, 40], [6, 10]]}}
    assert depth.log_book("crypto_upside", NOW, fetch) == 1
    assert depth.log_book("crypto_upside", NOW, fetch) == 0          # already logged
    assert calls == [f"{C.KALSHI_API}/markets/T-A/orderbook"]
    row = json.loads((tmp_path / "depth" / "crypto_upside.jsonl").read_text())
    assert row["best_ask"] == 0.93 and row["contracts_at_0c"] == 40 and row["contracts_at_1c"] == 50


def test_log_fees_once_a_day(tmp_path, monkeypatch):
    monkeypatch.setattr(depth, "OUT", tmp_path)
    fetch = lambda url: {"series": {"ticker": "KXBTCD", "fee_type": "quadratic", "fee_multiplier": 1, "title": "x"}}
    depth.log_fees(["KXBTCD"], NOW, fetch)
    depth.log_fees(["KXBTCD"], NOW, fetch)
    lines = (tmp_path / "fees.jsonl").read_text().splitlines()
    assert len(lines) == 1 and json.loads(lines[0]) == {"date": "2026-12-16", "series": "KXBTCD", "fee_type": "quadratic", "fee_multiplier": 1}
