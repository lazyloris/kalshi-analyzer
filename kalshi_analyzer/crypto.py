"""Coinbase public prices (no key): spot price and a 30-day realized volatility estimate."""
import datetime as dt
import math
import statistics
import time

from .config import COINBASE_API
from .http import get_json


def spot(product):
    return float(get_json(f"{COINBASE_API}/products/{product}/ticker")["price"])


def realized_vol(product, days=30):
    """Yearly volatility from daily closes: stdev of daily log returns * sqrt(365)."""
    candles = get_json(f"{COINBASE_API}/products/{product}/candles", {"granularity": 86400})
    closes = [c[4] for c in sorted(candles, key=lambda c: c[0])][-(days + 1):]
    rets = [math.log(b / a) for a, b in zip(closes, closes[1:])]
    return statistics.stdev(rets) * math.sqrt(365)


def hourly_closes(product, days=31, now=None):
    """{hour_end_ts: close} for the last `days` days of hourly candles (Coinbase: 300 per call)."""
    end = int((now or dt.datetime.now(dt.timezone.utc)).timestamp()) // 3600 * 3600
    t, out = end - days * 86400, {}
    while t < end:
        e = min(end, t + 300 * 3600)
        rows = get_json(f"{COINBASE_API}/products/{product}/candles", {
            "granularity": 3600, "start": dt.datetime.fromtimestamp(t, dt.timezone.utc).isoformat(),
            "end": dt.datetime.fromtimestamp(e, dt.timezone.utc).isoformat()})
        for r in rows:
            out[int(r[0]) + 3600] = float(r[4])
        t = e
        time.sleep(0.3)
    return out


def settlement_basis(series, product, days=25, n=15, now=None):
    """Median of (Kalshi settlement value / our proxy price at close) over the last n settled events.
    Used for gold, where our price is PAXG (a gold token) but Kalshi settles on spot gold. None if < 5."""
    import bisect
    from .backtest.data import settled_markets
    now = now or dt.datetime.now(dt.timezone.utc)
    rows = settled_markets(series=series, since=(now - dt.timedelta(days=days)).date())
    closes = {}
    for r in rows:
        try:
            v = float(r["value"])
        except (TypeError, ValueError):
            continue
        ts = int(dt.datetime.fromisoformat(r["close_time"].replace("Z", "+00:00")).timestamp())
        closes[r["event_ticker"]] = (ts, v)
    prices = hourly_closes(product, days=days + 1, now=now)
    hours = sorted(prices)
    ratios = []
    for ts, v in sorted(closes.values())[-n:]:
        i = bisect.bisect_right(hours, ts) - 1
        if i >= 0 and ts - hours[i] <= 3 * 3600:
            ratios.append(v / prices[hours[i]])
    return statistics.median(ratios) if len(ratios) >= 5 else None
