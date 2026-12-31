# Funding carry on Coinbase US perps (backtest)

Hold spot, short the same amount of the perp, collect funding. Costs and pass bar are in `kalshi_analyzer/funding_carry.py` (fixed before fetching). Returns are per year on cash used (spot plus 25% margin).

| Coin | Contract | Days | Gross funding | Always on, net/yr | Switched, net/yr | Switches | 1st half | 2nd half | Negative days | Pass? |
|---|---|---|---|---|---|---|---|---|---|---|
| BTC | BTC-PERPETUAL (Deribit proxy) | 1461 (2023-01-01 to 2026-12-31) | 24.07% | 4.57% | -18.17% | 195 | 17.11% | 6.96% | 282 | FAIL |
| ETH | ETH-PERPETUAL (Deribit proxy) | 1461 (2023-01-01 to 2026-12-31) | 18.45% | 3.45% | -25.17% | 245 | 16.3% | 2.15% | 397 | FAIL |
