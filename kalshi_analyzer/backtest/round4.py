"""Research round 4 (2026-12-16). Step 1: discover which series and free data sources exist.
Rules and pass bars for each idea are written here BEFORE any scoring run (see IDEAS once added)."""
import json
import sys
import urllib.request

from .. import config as C
from ..http import get_json
from . import data as D

OUT = C.ROOT / "reports" / "round4_discover.md"


def fetch_text(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def discover():
    from . import scanner as S
    meta = S.series_meta()
    lines = ["# Round 4 discovery", "", "## Kalshi crypto + financial series", "",
             "| Series | Title | Category | Frequency |", "|---|---|---|---|"]
    for s, m in sorted(meta.items()):
        if m["category"] in ("Crypto", "Financials") or any(k in m["title"].lower() for k in ("bitcoin", "ethereum", "solana", "crypto", "s&p", "nasdaq")):
            lines.append(f"| {s} | {m['title']} | {m['category']} | {m['frequency']} |")
    lines += ["", "## Sample settled markets per crypto series (strike types, close hours)", ""]
    for s, m in sorted(meta.items()):
        if m["category"] != "Crypto":
            continue
        try:
            data = get_json(f"{C.KALSHI_API}/markets", {"series_ticker": s, "status": "settled", "limit": 200})
        except Exception as e:
            lines.append(f"- {s}: error {e}")
            continue
        ms = data.get("markets") or []
        if not ms:
            continue
        st = sorted({x.get("strike_type") or "?" for x in ms})
        closes = sorted({(x.get("close_time") or "")[11:16] for x in ms})[:6]
        evs = len({x["event_ticker"] for x in ms})
        lines.append(f"- {s}: {len(ms)} settled (first page), {evs} events, strike types {st}, close times UTC {closes}, "
                     f"e.g. {ms[0]['ticker']} / {ms[0].get('yes_sub_title') or ms[0].get('subtitle') or ''}")
    lines += ["", "## Free stock/crypto daily data sources", ""]
    for name, url in [("stooq SPY", "https://stooq.com/q/d/l/?s=spy.us&i=d"),
                      ("nasdaq SPY", "https://api.nasdaq.com/api/quote/SPY/historical?assetclass=etf&fromdate=2015-01-01&limit=10"),
                      ("coinbase BTC daily", f"{C.COINBASE_API}/products/BTC-USD/candles?granularity=86400"),
                      ("FRED", "https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500")]:
        try:
            t = fetch_text(url)
            lines.append(f"- {name}: OK, {len(t)} chars, starts `{t[:120].replace(chr(10), ' | ')}`")
        except Exception as e:
            lines.append(f"- {name}: FAILED {e}")
    OUT.write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    {"discover": discover}[sys.argv[1] if len(sys.argv) > 1 else "discover"]()
