# Gap research round 3: backtests

Run 2026-12-16 03:03 UTC. Rules and pass bars are in `kalshi_analyzer/backtest/gaps.py`,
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

**Verdict:** FAIL: 3 days before, 262 trades in 149 events, -1.4% per $, t -0.12, 2025 +$6.56, 2026 −$45.67. 3007 early-closed markets left out.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Buy YES 60-95c, 3 days before (main) | 262 | 81% | −$34.44 | -1.4% | -0.12 | −$76.69 | +$42.25 | +$100.81 |
| Buy YES 60-95c, 7 days before | 260 | 77% | −$217.12 | -8.6% | -1.59 | −$111.96 | −$105.16 | +$234.33 |
| Buy YES 60-95c, 1 day before | 204 | 77% | −$169.03 | -8.6% | -1.96 | −$140.95 | −$28.08 | +$180.61 |
| 3 days before: Entertainment | 53 | 87% | +$22.49 | +4.4% | 1.27 | −$16.28 | +$38.77 | +$42.27 |
| 3 days before: Politics | 182 | 80% | −$40.44 | -2.3% | -0.48 | −$35.78 | −$4.66 | +$77.78 |
| 3 days before: 60-80c only | 121 | 76% | +$51.42 | +4.3% | 1.14 | +$15.67 | +$35.75 | +$39.95 |
| 3 days before: 80-95c only | 162 | 85% | −$98.68 | -6.3% | -1.32 | −$89.04 | −$9.64 | +$101.83 |

By year (first row): 2021 +$3.33 (+34.4%, 1 tr), 2022 +$1.34 (+13.9%, 1 tr), 2025 +$6.56 (+33.7%, 2 tr), 2026 −$45.67 (-1.8%, 258 tr)

## Mentions: buy NO (trend check)

**Verdict:** FAIL: 6h before, 430 trades, +9.3% per $, t 0.59. By quarter: 2025-Q1 +15.7%, 2025-Q2 +38.2%, 2025-Q3 +3.8%, 2025-Q4 +14.7%, 2026-Q1 -3.3%, 2026-Q2 +19.1%, 2026-Q3 +36.8%, 2026-Q4 +8.3%. 19905 early-closed markets left out.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Buy NO 10-80c, 24h before close | 762 | 70% | +$1567.71 | +20.6% | 3.39 | +$718.07 | +$849.64 | +$80.64 |
| Buy NO 10-80c, 6h before close | 430 | 70% | +$395.40 | +9.3% | 0.59 | +$258.73 | +$136.67 | +$119.91 |
| Buy NO 10-80c, 1h before close | 103 | 70% | +$70.26 | +6.9% | 0.63 | +$44.83 | +$25.43 | +$39.87 |

By year (first row): 2025 +$718.07 (+19.8%, 363 tr), 2026 +$849.64 (+21.3%, 399 tr)
