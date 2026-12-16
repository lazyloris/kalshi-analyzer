# Gap research round 3: backtests

Run 2026-12-16 03:29 UTC. Rules and pass bars are in `kalshi_analyzer/backtest/gaps.py`,
fixed before the data was looked at. Taker fills at the hourly quote, Kalshi taker fee, $10 a trade.

## New coins: crypto upside NO

**Verdict:** FAIL: new coins 168 trades, +2.8% per $, t 2.56, halves +$27.53 / +$18.23; control +3.7%.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| New coins pooled | 168 | 98% | +$45.76 | +2.8% | 2.56 | +$27.53 | +$18.23 | +$16.96 |
| BTC + ETH control | 873 | 98% | +$311.82 | +3.7% | 6.36 | +$103.30 | +$208.52 | +$44.99 |
| Bitcoin (KXBTCD) - control | 677 | 98% | +$209.37 | +3.2% | 4.93 | +$44.73 | +$164.64 | +$42.37 |
| Ethereum (KXETHD) - control | 196 | 99% | +$102.45 | +5.5% | 9.01 | +$47.49 | +$54.96 | +$9.87 |
| Solana (KXSOLD) | 107 | 98% | +$36.77 | +3.6% | 2.12 | +$16.44 | +$20.33 | +$9.73 |
| XRP (KXXRPD) | 61 | 97% | +$8.99 | +1.5% | 1.32 | +$12.14 | −$3.15 | +$13.35 |

By year (first row): 2025 +$1.86 (+6.6%, 3 tr), 2026 +$43.90 (+2.8%, 165 tr)

## Macro: sell scary tails

**Verdict:** FAIL: 297 trades on 163 releases, -2.0% per $, 1 of 3 years positive, worst release −$58.62 vs −$2.28 average a month.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Bet against bad-news tails 5-30c, 1 day before (main) | 297 | 85% | −$56.94 | -2.0% | 1.42 | +$13.40 | −$70.34 | +$117.17 |
| Same, 7 days before | 200 | 84% | −$68.06 | -3.5% | 1.15 | +$26.91 | −$94.97 | +$132.06 |
| 1 day before: CPI month-over-month (KXCPI) | 25 | 96% | +$19.68 | +8.2% | 1.19 | +$8.51 | +$11.17 | +$9.66 |
| 1 day before: Core CPI month-over-month (KXCPICORE) | 18 | 100% | +$22.44 | +13.1% | 5.59 | +$12.36 | +$10.08 | +$0.00 |
| 1 day before: Core CPI year-over-year (KXCPICOREYOY) | 14 | 79% | −$13.31 | -9.8% | -0.32 | −$11.55 | −$1.76 | +$22.01 |
| 1 day before: CPI year-over-year (KXCPIYOY) | 25 | 96% | +$21.99 | +9.1% | 1.25 | +$5.52 | +$16.47 | +$10.15 |
| 1 day before: GDP growth (KXGDP) | 17 | 65% | −$45.77 | -28.1% | -1.01 | +$8.00 | −$53.77 | +$54.80 |
| 1 day before: Initial jobless claims (KXJOBLESSCLAIMS) | 91 | 91% | +$41.50 | +4.7% | 1.27 | +$1.63 | +$39.87 | +$26.91 |
| 1 day before: Payrolls (KXPAYROLLS) | 78 | 68% | −$146.66 | -19.4% | -1.43 | −$2.85 | −$143.81 | +$158.97 |
| 1 day before: Unemployment rate (KXU3) | 29 | 100% | +$43.19 | +15.3% | 12.02 | +$20.04 | +$23.15 | +$0.00 |

By year (first row): 2024 +$2.16 (+10.9%, 2 tr), 2025 −$1.86 (-0.3%, 69 tr), 2026 −$57.24 (-2.6%, 226 tr)

## Gas: AAA data-lag model

**Verdict:** FAIL: 1019 trades on 241 days, -40.7% per $, t -4.79.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| All gas trades | 1019 | 17% | −$4343.08 | -40.7% | -4.79 | −$2137.68 | −$2205.40 | +$4345.38 |
| Gas model, daily 6h before | 796 | 16% | −$3664.40 | -44.0% | -5.21 | −$1719.21 | −$1945.19 | +$3664.40 |
| Gas model, weekly 72h before | 122 | 28% | −$142.65 | -11.3% | -0.41 | +$43.93 | −$186.58 | +$315.09 |
| Gas model, weekly 24h before | 101 | 13% | −$536.03 | -50.5% | -5.5 | −$389.27 | −$146.76 | +$536.03 |

By year (first row): 2026 −$4343.08 (-40.7%, 1019 tr)

## TSA: data-lag model

**Verdict:** FAIL: 576 trades on 130 weeks, -48.3% per $, t -5.85. 1079 daily counts.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| All TSA trades | 576 | 19% | −$2906.64 | -48.3% | -5.85 | −$1067.99 | −$1838.65 | +$2906.64 |
| TSA model, 96h before close | 246 | 15% | −$1411.94 | -54.9% | -6.25 | −$636.88 | −$775.06 | +$1411.94 |
| TSA model, 48h before close | 190 | 25% | −$850.62 | -43.0% | -2.64 | −$236.57 | −$614.05 | +$887.74 |
| TSA model, 24h before close | 140 | 19% | −$644.08 | -44.0% | -2.88 | −$244.25 | −$399.83 | +$677.56 |

By year (first row): 2024 −$469.46 (-35.4%, 128 tr), 2025 −$973.09 (-48.2%, 193 tr), 2026 −$1464.09 (-54.9%, 255 tr)

## Favorites: politics & companies

**Verdict:** FAIL: 3 days before, 305 trades in 173 events, -2.4% per $, t -0.43, 2025 +$6.56, 2026 −$82.34. 3007 markets closed early (752 had a price at entry).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Buy YES 60-95c, 3 days before (main) | 305 | 81% | −$70.46 | -2.4% | -0.43 | −$38.01 | −$32.45 | +$101.31 |
| Buy YES 60-95c, 7 days before | 265 | 80% | −$132.18 | -5.2% | -0.65 | −$98.09 | −$34.09 | +$166.72 |
| Buy YES 60-95c, 1 day before | 204 | 77% | −$166.90 | -8.5% | -2.14 | −$141.14 | −$25.76 | +$170.28 |
| 3 days before: Entertainment | 54 | 87% | +$24.19 | +4.6% | 1.35 | −$16.13 | +$40.32 | +$42.12 |
| 3 days before: Politics | 182 | 80% | −$37.52 | -2.1% | -0.21 | −$26.23 | −$11.29 | +$73.94 |
| 3 days before: Science and Technology | 69 | 78% | −$57.13 | -8.6% | -1.63 | −$42.37 | −$14.76 | +$78.64 |
| 3 days before: 60-80c only | 135 | 76% | +$50.29 | +3.8% | 0.66 | +$33.39 | +$16.90 | +$44.41 |
| 3 days before: 80-95c only | 188 | 84% | −$128.12 | -7.1% | -1.89 | −$86.10 | −$42.02 | +$137.71 |

By year (first row): 2021 +$3.33 (+34.4%, 1 tr), 2022 +$1.34 (+13.9%, 1 tr), 2024 +$0.65 (+7.0%, 1 tr), 2025 +$6.56 (+33.7%, 2 tr), 2026 −$82.34 (-2.8%, 300 tr)

## Mentions: buy NO (trend check)

**Verdict:** FAIL: 6h before, 421 trades, +9.2% per $, t 0.5. By quarter: 2025-Q1 +15.7%, 2025-Q2 +38.2%, 2025-Q3 +3.8%, 2025-Q4 +9.3%, 2026-Q1 -3.3%, 2026-Q2 +19.1%, 2026-Q3 +36.8%, 2026-Q4 +15.3%. 19905 markets closed early (0 had a price at entry).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Buy NO 10-80c, 24h before close | 1756 | 65% | +$2356.43 | +13.4% | 3.97 | +$1762.26 | +$594.17 | +$211.10 |
| Buy NO 10-80c, 6h before close | 421 | 70% | +$382.57 | +9.2% | 0.5 | +$237.94 | +$144.63 | +$119.91 |
| Buy NO 10-80c, 1h before close | 101 | 69% | +$58.10 | +5.8% | -0.14 | +$44.83 | +$13.27 | +$44.23 |

By year (first row): 2025 +$1106.88 (+21.1%, 524 tr), 2026 +$1249.55 (+10.1%, 1232 tr)
