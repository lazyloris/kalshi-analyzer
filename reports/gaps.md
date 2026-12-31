# Gap research round 3: backtests

Run 2026-12-30 16:02 UTC. Rules and pass bars are in `kalshi_analyzer/backtest/gaps.py`,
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

**Verdict:** FAIL: 3 days before, 345 trades in 204 events, -3.9% per $, t -0.97, 2025 +$6.00, 2026 −$132.36. 286 markets closed early (23 had a price at entry).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Buy YES 60-95c, 3 days before (main) | 345 | 79% | −$130.55 | -3.9% | -0.97 | −$38.23 | −$92.32 | +$144.46 |
| Buy YES 60-95c, 7 days before | 280 | 78% | −$203.10 | -7.5% | -1.45 | −$114.10 | −$89.00 | +$223.51 |
| Buy YES 60-95c, 1 day before | 265 | 79% | −$141.63 | -5.5% | -2.08 | −$159.22 | +$17.59 | +$174.71 |
| 3 days before: Entertainment | 62 | 85% | +$19.43 | +3.2% | 0.83 | −$27.83 | +$47.26 | +$43.23 |
| 3 days before: Politics | 201 | 79% | −$58.00 | -3.0% | -0.78 | −$27.68 | −$30.32 | +$86.51 |
| 3 days before: Science and Technology | 82 | 74% | −$91.98 | -11.6% | -1.48 | −$33.68 | −$58.30 | +$113.46 |
| 3 days before: 60-80c only | 165 | 73% | −$0.47 | -0.0% | 0.19 | +$38.03 | −$38.50 | +$96.44 |
| 3 days before: 80-95c only | 207 | 84% | −$142.02 | -7.1% | -1.14 | −$63.23 | −$78.79 | +$145.75 |

By year (first row): 2021 +$3.33 (+34.4%, 1 tr), 2022 +$1.34 (+13.9%, 1 tr), 2024 −$8.86 (-47.0%, 2 tr), 2025 +$6.00 (+12.2%, 5 tr), 2026 −$132.36 (-4.1%, 336 tr)

## Mentions: buy NO (trend check)

**Verdict:** FAIL: 6h before, 5061 trades, +3.0% per $, t 1.4. By quarter: 2025-Q1 +8.2%, 2025-Q2 +0.8%, 2025-Q3 -3.3%, 2025-Q4 +19.0%, 2026-Q1 +6.8%, 2026-Q2 +1.2%, 2026-Q3 +2.6%, 2026-Q4 -2.2%. 2912 markets closed early (735 had a price at entry).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Buy NO 10-80c, 24h before close | 5156 | 61% | +$2754.80 | +5.3% | 3.12 | +$3318.28 | −$563.48 | +$840.20 |
| Buy NO 10-80c, 6h before close | 5061 | 60% | +$1535.38 | +3.0% | 1.4 | +$1238.51 | +$296.87 | +$733.27 |
| Buy NO 10-80c, 1h before close | 1413 | 65% | +$547.06 | +3.9% | 1.85 | +$488.72 | +$58.34 | +$425.61 |

By year (first row): 2025 +$1372.99 (+16.3%, 839 tr), 2026 +$1381.81 (+3.2%, 4317 tr)

## Macro tails round 2: CPI + unemployment, unseen data

**Verdict:** FAIL: unseen 60 trades on 39 releases, -0.7% per $, t -0.44, halves −$37.08 / +$33.02.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| UNSEEN markets: bet against CPI/unemployment tails 5-30c, 1 day before (judged) | 60 | 87% | −$4.06 | -0.7% | -0.44 | −$37.08 | +$33.02 | +$40.83 |
| Seen markets (round 3 again, context only) | 111 | 96% | +$93.99 | +8.8% | 3.2 | +$35.25 | +$58.74 | +$27.62 |
| Unseen: US airline fares CPI in [month] (KXAIRFARECPI) | 3 | 100% | +$5.23 | +18.2% | None | +$0.00 | +$5.23 | +$0.00 |
| Unseen: CPI-U index in [month] (KXCPINDEX) | 4 | 100% | +$5.78 | +15.1% | None | +$1.97 | +$3.81 | +$0.00 |
| Unseen: South Africa MoM inflation (KXSAMOMINF) | 8 | 88% | +$0.22 | +0.3% | -0.24 | +$5.90 | −$5.68 | +$9.09 |
| Unseen: US shelter CPI in [month] (KXSHELTERCPI) | 3 | 67% | −$7.09 | -24.4% | None | +$0.00 | −$7.09 | +$9.70 |
| Unseen: Monthly Unemployment (KXUE) | 34 | 82% | −$17.11 | -5.2% | -0.87 | −$40.88 | +$23.77 | +$42.43 |
| Unseen: United Kingdom Inflation Rate YoY (KXUKCPIYOY) | 3 | 100% | +$3.50 | +12.3% | None | +$0.00 | +$3.50 | +$0.00 |
| Unseen: US used cars and trucks CPI in [month] (KXUSEDCARCPI) | 3 | 100% | +$3.03 | +10.5% | 2.32 | +$0.65 | +$2.38 | +$0.00 |
| Unseen: US gasoline CPI in [month] (KXUSGASCPI) | 2 | 100% | +$2.38 | +12.1% | None | +$0.00 | +$2.38 | +$0.00 |

By year (first row): 2026 −$4.06 (-0.7%, 60 tr)

## Round 4: crypto range brackets

**Verdict:** FAIL: 1207 trades, +0.4% per $, t 1.32, halves +$33.28 / +$16.18.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Range brackets: buy NO at YES bid 3-12c, 4h before 5pm (judged) | 1207 | 95% | +$49.46 | +0.4% | 1.32 | +$33.28 | +$16.18 | +$77.18 |
| Range brackets: Bitcoin | 944 | 94% | −$8.53 | -0.1% | 0.31 | −$1.04 | −$7.49 | +$69.06 |
| Range brackets: Ethereum | 172 | 97% | +$40.19 | +2.4% | 2.47 | +$15.14 | +$25.05 | +$12.81 |
| Range brackets: Solana | 16 | 94% | −$2.80 | -1.8% | -0.31 | +$3.99 | −$6.79 | +$9.26 |
| Range brackets: XRP | 75 | 99% | +$20.60 | +2.9% | 1.82 | +$15.63 | +$4.97 | +$9.73 |

By year (first row): 2025 +$23.20 (+0.8%, 295 tr), 2026 +$26.26 (+0.3%, 912 tr)

## Round 4: crypto one-touch long shots

**Verdict:** NOT ENOUGH DATA: 72 trades (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| One-touch long shots: buy NO at YES 3-15c, 3 days before close (judged) | 72 | 93% | −$18.75 | -2.7% | -0.55 | −$7.31 | −$11.44 | +$28.17 |
| Context: 1 day before | 20 | 90% | −$10.86 | -5.6% | -0.18 | −$16.52 | +$5.66 | +$19.27 |
| Context: 7 days before | 124 | 99% | +$51.14 | +4.3% | 2.21 | +$20.59 | +$30.55 | +$5.84 |
| 3 days before: KXBTCMAXM | 2 | 100% | +$0.83 | +4.3% | None | +$0.56 | +$0.27 | +$0.00 |
| 3 days before: KXBTCMAXMON | 5 | 100% | +$2.69 | +5.7% | 4.42 | +$1.11 | +$1.58 | +$0.00 |
| 3 days before: KXBTCMINMON | 15 | 73% | −$32.92 | -22.9% | -1.19 | −$6.77 | −$26.15 | +$32.92 |
| 3 days before: KXETHMAXMON | 3 | 100% | +$1.00 | +3.5% | 5.07 | +$0.27 | +$0.73 | +$0.00 |
| 3 days before: KXETHMINMON | 6 | 83% | −$7.79 | -13.2% | -0.82 | −$9.18 | +$1.39 | +$9.82 |
| 3 days before: KXSOLMAXMON | 11 | 100% | +$5.19 | +4.9% | 4.12 | +$1.38 | +$3.81 | +$0.00 |
| 3 days before: KXSOLMINMON | 8 | 100% | +$3.13 | +4.1% | 5.88 | +$1.95 | +$1.18 | +$0.00 |
| 3 days before: KXXRPMAXMON | 14 | 100% | +$5.14 | +3.8% | 15.17 | +$2.57 | +$2.57 | +$0.00 |
| 3 days before: KXXRPMINMON | 8 | 100% | +$3.98 | +5.2% | 4.93 | +$2.04 | +$1.94 | +$0.00 |

By year (first row): 2025 +$0.83 (+4.3%, 2 tr), 2026 −$19.58 (-2.9%, 70 tr)

## Round 4: crypto hourly one-touch

**Verdict:** NOT ENOUGH DATA: 0 trades (need 200).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|

## Round 5: crypto 'after economic events' ladders

**Verdict:** NOT ENOUGH DATA: 0 trades (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|

## Round 5: daily crypto breakout / high-of-day long shots

**Verdict:** NOT ENOUGH DATA: 0 trades (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|

## Round 5: resting orders for Crypto upside NO

**Verdict:** PASS: fill rate 55% (484 of 873), filled +5.0% per $ vs taker +3.7%, t 6.79, halves +$63.41 / +$165.12.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Maker, filled after 500 contracts (judged) | 484 | 97% | +$228.53 | +5.0% | 6.79 | +$63.41 | +$165.12 | +$44.57 |
| Taker rule on the same candidates (live rule) | 873 | 98% | +$311.82 | +3.7% | 6.36 | +$103.30 | +$208.52 | +$44.99 |
| Maker, filled after 100 contracts | 597 | 97% | +$289.71 | +5.1% | 7.23 | +$92.13 | +$197.58 | +$45.81 |
| Maker, filled after 2000 contracts | 308 | 97% | +$131.83 | +4.5% | 4.21 | +$31.07 | +$100.76 | +$33.84 |
| Maker, else taker at 2h (context) | 730 | 98% | +$254.36 | +3.6% | 5.76 | +$73.15 | +$181.21 | +$49.13 |

By year (first row): 2025 −$1.37 (-0.7%, 21 tr), 2026 +$229.90 (+5.2%, 463 tr)

## Switching between strategies

**Verdict:** FAIL: switching made more per $ (+4.5% vs +3.7%) but had a bigger worst drop ($62 vs $45) and less profit in the second half.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Switch to the winner, 7-day cooldown | 798 | 97% | +$346.97 | +4.5% | 5.6 | +$114.51 | +$232.46 | +$61.52 |
| Stick with Crypto upside NO | 875 | 98% | +$313.31 | +3.7% | 6.4 | +$103.30 | +$210.01 | +$44.99 |
| Switch to the winner, 3-day cooldown | 777 | 96% | +$306.57 | +4.1% | 3.89 | +$78.28 | +$228.29 | +$59.83 |
| Switch to the winner, 14-day cooldown | 779 | 97% | +$353.15 | +4.7% | 5.49 | +$130.02 | +$223.13 | +$61.37 |
| Upside first, others during its 3-day cooldown | 855 | 98% | +$319.08 | +3.9% | 5.69 | +$103.32 | +$215.76 | +$51.93 |
| Upside first, others during its 7-day cooldown | 837 | 97% | +$296.92 | +3.7% | 4.88 | +$90.86 | +$206.06 | +$59.86 |
| Upside first, others during its 14-day cooldown | 796 | 97% | +$314.74 | +4.1% | 5.71 | +$76.90 | +$237.84 | +$49.92 |
| All strategies side by side | 3016 | 89% | +$944.67 | +3.2% | 2.94 | +$179.46 | +$765.21 | +$144.40 |

By year (first row): 2025 +$45.11 (+4.3%, 109 tr), 2026 +$301.86 (+4.6%, 689 tr)

## Crypto upside NO, one bet per coin per day

**Verdict:** PASS: one per coin +3.8%/$ vs +3.6%, worst drop +$15.07 vs +$44.99, worst day −$9.97 vs −$29.23.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| One per coin per day, highest strike | 549 | 99% | +$200.48 | +3.8% | 7.31 | +$88.93 | +$111.55 | +$15.07 |
| Every qualifying strike (paper test) | 878 | 98% | +$304.70 | +3.6% | 6.21 | +$94.16 | +$210.54 | +$44.99 |
| One per coin per day, lowest strike | 549 | 98% | +$224.35 | +4.3% | 5.33 | +$82.89 | +$141.46 | +$28.82 |
| Max 3 a day, nearest first (live cap) | 805 | 98% | +$281.38 | +3.6% | 6.35 | +$90.87 | +$190.51 | +$44.99 |

By year (first row): 2025 +$25.65 (+2.9%, 91 tr), 2026 +$174.83 (+4.0%, 458 tr)

## Player overs (NFL, NBA, NHL): buy NO

**Verdict:** FAIL on the older 70% (-1.8%/$, t -1.3); newest 30% left unseen.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Player overs (NFL, NBA, NHL): buy NO | 5326 | 66% | −$2985.66 | -1.8% | -0.43 | −$1518.62 | −$1467.04 | +$3236.46 |

By year (first row): 2026 −$2985.66 (-1.8%, 5326 tr)

## Game totals: bet under

**Verdict:** FAIL on the older 70% (-9.1%/$, t -1.97); newest 30% left unseen.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Game totals: bet under | 314 | 47% | −$875.71 | -9.0% | -1.42 | −$733.41 | −$142.30 | +$949.34 |

By year (first row): 2026 −$875.71 (-9.0%, 314 tr)

## Bet against famous teams

**Verdict:** NOT ENOUGH DATA: 64 bets (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|

## Movies, songs, videos: buy NO

**Verdict:** NOT ENOUGH DATA: 11 bets (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|

## Hedging ideas for Crypto upside NO

**Verdict:** PASS as smoother money, not a new edge: $30 per coin per day, shared, Skip a coin after a big day.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| $30 per coin per day, shared | 878 | 98% | +$653.65 | +4.1% | 7.9 | +$269.38 | +$384.27 | +$62.65 |
| Skip a coin after a big day | 633 | 99% | +$788.15 | +4.2% | 7.46 | +$343.66 | +$444.49 | +$63.67 |
| Every bet at $30 (now) | 878 | 98% | +$955.07 | +3.7% | 5.84 | +$297.66 | +$657.41 | +$138.33 |
| Buy a little YES as insurance | 878 | 63% | +$590.50 | +2.2% | 3.7 | +$201.78 | +$388.72 | +$112.06 |
| Half at 4h, half at 2h | 878 | 98% | +$673.02 | +3.5% | 4.23 | +$171.03 | +$501.99 | +$151.72 |
| Cash out at 99c with 2h left | 878 | 98% | +$955.07 | +3.7% | 5.84 | +$297.66 | +$657.41 | +$138.33 |
| Skip Fed decision days | 847 | 98% | +$902.90 | +3.6% | 5.53 | +$270.23 | +$632.67 | +$138.33 |

By year (first row): 2025 +$97.01 (+3.6%, 116 tr), 2026 +$556.64 (+4.2%, 762 tr)

## Price-drop bet (mirror of upside NO)

**Verdict:** FAIL for a full paper test, but it qualifies as a WATCHING book: +2.4%/$, t 2.71 (need 3.3), newer half +0.4%, at 1c worse -0.6%.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Price-drop bet | 908 | 97% | +$397.13 | +2.4% | 2.71 | +$359.20 | +$37.93 | +$132.44 |
| Price-drop bet, 1c worse | 908 | 97% | +$229.95 | +1.4% | 1.59 | +$286.57 | −$56.62 | +$144.48 |
| Crypto upside NO | 878 | 98% | +$653.65 | +4.1% | 7.9 | +$222.84 | +$430.81 | +$62.65 |
| Both together | 1786 | 97% | +$1050.78 | +3.2% | 6.28 | +$582.04 | +$468.74 | +$94.77 |

By year (first row): 2025 +$143.60 (+4.3%, 140 tr), 2026 +$253.53 (+1.9%, 768 tr)

## Crypto upside NO: enter later in the day

**Verdict:** FAIL: no later entry met the bar.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Enter 4h before the close (now) | 968 | 98% | +$969.71 | +3.4% | 5.11 | +$367.11 | +$602.60 | +$136.35 |
| Enter 3h before the close | 837 | 97% | +$608.08 | +2.5% | 2.76 | +$252.86 | +$355.22 | +$87.75 |
| Enter 2h before the close | 653 | 94% | −$97.72 | -0.5% | -0.36 | −$58.41 | −$39.31 | +$265.11 |
| Enter 1h before the close | 374 | 95% | +$9.66 | +0.1% | 0.06 | −$11.95 | +$21.61 | +$160.85 |

By year (first row): 2025 +$132.72 (+3.5%, 130 tr), 2026 +$836.99 (+3.4%, 838 tr)

## Exact score, first scorer, margin: buy NO

**Verdict:** FAIL on the older 70% (-1.7%/$, t -4.02); newest 30% left unseen.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| Exact score, first scorer, margin: buy NO | 1856 | 92% | −$918.13 | -1.7% | -1.14 | −$555.69 | −$362.44 | +$974.80 |

By year (first row): 2026 −$918.13 (-1.7%, 1856 tr)
