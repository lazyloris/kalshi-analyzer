# Backtest (2026-12-04)

Flat $10 per trade at the ask plus Kalshi fees, held to settlement. Prices are real hourly Kalshi quotes. Forecasts are archived NWS-blend (NBM) runs 1-2 days old. Bias/sigma learned only from earlier days.

## Live paper books vs backtest

| Book | Settled | Open | Live P&L | Live return/$ | Backtest rule | Backtest return/$ |
|---|---|---|---|---|---|---|
| bitcoin | 50 | 2 | +48.86 | +10.0% | c_vol50 | +0.5% |
| bitcoin_tod | 49 | 2 | +42.59 | +8.9% | s_combo_tod | +2.6% |
| ethereum | 48 | 2 | +42.84 | +9.1% | a_vol50 | -1.5% |
| ethereum_tod | 48 | 2 | +26.88 | +5.7% | s_combo_tod | +1.7% |
| weather_high | 266 | 21 | +7.55 | +0.3% | fade | +0.1% |
| weather_low | 158 | 13 | -28.70 | -1.9% | fade | +0.3% |

Live numbers need ~100 settled trades before they mean much.

## Weather: daily highs

3877 events, 2025-03-21 to 2026-12-02.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Kalshi price-spike fade (no model) (+171 on 497 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 497 | 45% | +171.13 | +3.4% | 0.54 | 0.32 | -149 | +320 | – | – | 0.196 |
| Long-shot fade (no model) | 5121 | 96% | +65.09 | +0.1% | 0.43 | 0.48 | +68 | -3 | – | – | 0.0429 |
| Bayes: market prior + forecast | 2 | 50% | -4.85 | -24.4% | -0.29 | -0.29 | -10 | +5 | 74% | 0.3459 | 0.3305 |
| Market favorite YES (no model) | 4787 | 51% | -45.07 | -0.1% | -0.08 | -0.08 | -241 | +196 | – | – | 0.243 |
| Bayes price-level, 99% sure | 1297 | 91% | -162.82 | -1.3% | -1.52 | -1.57 | -18 | -144 | 94% | 0.0777 | 0.0765 |
| Combined: rolling best (past 6 months) | 2942 | 94% | -210.12 | -0.8% | -1.29 | -1.51 | +78 | -288 | – | – | 0.0494 |
| Heavy-volume move (10c, 5x): fade | 319 | 48% | -226.45 | -7.0% | -0.94 | -0.71 | -161 | -65 | – | – | 0.1844 |
| Bayes price-level, 95% sure | 2255 | 88% | -309.97 | -1.4% | -1.8 | -1.69 | -184 | -126 | 91% | 0.0951 | 0.0938 |
| Heavy-volume move (10c, 5x): follow | 301 | 49% | -394.87 | -13.0% | -2.08 | -1.94 | -283 | -112 | – | – | 0.1951 |
| Long-shot fade, limit order | 2923 | 92% | -471.02 | -1.7% | -3.21 | -3.23 | -189 | -282 | – | – | 0.0725 |
| Combined: 5+ strategies agree | 5190 | 50% | -1020.00 | -1.9% | -1.28 | -0.8 | -330 | -690 | 60% | 0.2196 | 0.2359 |
| Heavy-volume move: fade | 1575 | 48% | -1070.57 | -6.7% | -2.03 | -2.52 | -1051 | -20 | – | – | 0.1881 |
| Heavy-volume move: follow | 1541 | 49% | -1690.91 | -10.9% | -3.79 | -3.55 | -802 | -889 | – | – | 0.1923 |
| Favorite, stop loss 25c | 4787 | 42% | -2428.54 | -5.0% | -3.81 | -3.81 | -2213 | -216 | – | – | 0.242 |
| Favorite, take profit 10c | 4787 | 70% | -3633.00 | -7.5% | -8.24 | -8.24 | -2382 | -1251 | – | – | 0.2606 |
| Forecast bracket YES | 827 | 10% | -4134.82 | -47.5% | -7.41 | -7.41 | -1830 | -2305 | 33% | 0.1439 | 0.0868 |
| Favorite, stop loss 10c | 4787 | 28% | -4374.40 | -9.0% | -8.93 | -8.93 | -3037 | -1338 | – | – | 0.2378 |
| Favorite, take profit 15c / stop 15c | 4787 | 47% | -5534.21 | -11.4% | -15.17 | -15.17 | -3859 | -1675 | – | – | 0.2515 |
| Market favorite, limit order | 3907 | 40% | -6389.25 | -16.6% | -9.75 | -9.75 | -4455 | -1934 | – | – | 0.2369 |
| v2 + disagreement cap | 3486 | 33% | -9091.28 | -25.5% | -8.28 | -7.31 | -4516 | -4575 | 54% | 0.2011 | 0.1571 |
| v1 (what we ran live) | 4845 | 34% | -9807.54 | -19.7% | -7.7 | -7.05 | -4996 | -4812 | 63% | 0.2633 | 0.1665 |
| v2 + 50% market blend | 3928 | 31% | -9985.86 | -24.7% | -8.69 | -7.52 | -5112 | -4874 | 47% | 0.1912 | 0.1659 |
| v2 calibrated | 4419 | 32% | -10778.98 | -23.8% | -8.99 | -7.92 | -5672 | -5107 | 58% | 0.2457 | 0.1684 |
| Combined: 3+ strategies agree | 10037 | 46% | -11019.72 | -10.8% | -7.92 | -5.83 | -4319 | -6701 | 62% | 0.2716 | 0.1934 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| v2 calibrated | 15 | +151.03 | +99.4% |
| v2 + 50% market blend | 13 | +130.80 | +99.7% |
| Long-shot fade (no model) | 2149 | +109.36 | +0.5% |
| Forecast bracket YES | 4 | +104.20 | +249.3% |
| Combined: rolling best (past 6 months) | 1552 | +86.34 | +0.6% |
| v1 (what we ran live) | 12 | +38.08 | +31.2% |
| v2 + disagreement cap | 12 | +37.79 | +31.2% |
| Bayes: market prior + forecast | 0 | +0.00 | – |
| Bayes price-level, 99% sure | 292 | -83.94 | -3.0% |
| Long-shot fade, limit order | 1157 | -122.44 | -1.1% |
| Kalshi price-spike fade (no model) | 222 | -123.93 | -5.5% |
| Heavy-volume move (10c, 5x): fade | 165 | -190.60 | -11.4% |
| Combined: 5+ strategies agree | 2337 | -198.82 | -0.8% |
| Bayes price-level, 95% sure | 767 | -235.73 | -3.2% |
| Market favorite YES (no model) | 2336 | -243.35 | -1.0% |
| Heavy-volume move (10c, 5x): follow | 152 | -269.05 | -17.5% |
| Combined: 3+ strategies agree | 2725 | -288.42 | -1.1% |
| Heavy-volume move: follow | 682 | -570.38 | -8.3% |
| Heavy-volume move: fade | 714 | -1017.50 | -14.1% |
| Favorite, stop loss 25c | 2336 | -2221.02 | -9.4% |
| Favorite, take profit 10c | 2336 | -2320.61 | -9.8% |
| Favorite, stop loss 10c | 2336 | -3076.66 | -13.0% |
| Favorite, take profit 15c / stop 15c | 2336 | -3850.34 | -16.2% |
| Market favorite, limit order | 1835 | -4268.62 | -23.5% |

Sweep: sigma

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 4407 | -10209.38 | -22.7% |
| 0.8 | 4257 | -10536.12 | -24.1% |
| 1.0 | 4419 | -10778.98 | -23.8% |
| 1.25 | 4684 | -9486.33 | -19.8% |
| 1.5 | 4845 | -8431.33 | -17.1% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 5373 | -12428.26 | -22.6% |
| blend 0.0, edge 0.05 | 5036 | -11728.35 | -22.7% |
| blend 0.0, edge 0.08 | 4419 | -10778.98 | -23.8% |
| blend 0.25, edge 0.03 | 5087 | -12161.56 | -23.3% |
| blend 0.25, edge 0.05 | 4563 | -11110.95 | -23.7% |
| blend 0.25, edge 0.08 | 3608 | -9654.54 | -26.1% |
| blend 0.5, edge 0.03 | 4393 | -10931.97 | -24.2% |
| blend 0.5, edge 0.05 | 3428 | -9152.22 | -26.0% |
| blend 0.5, edge 0.08 | 2118 | -5058.48 | -23.2% |
| blend 0.75, edge 0.03 | 2105 | -5750.86 | -26.5% |
| blend 0.75, edge 0.05 | 929 | -2089.46 | -21.8% |
| blend 0.75, edge 0.08 | 247 | -540.31 | -21.1% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q1 | sat out | – |
| 2025-Q2 | sat out | – |
| 2025-Q3 | Long-shot fade (no model) | 0.57 |
| 2025-Q4 | Long-shot fade (no model) | 1.58 |
| 2026-Q1 | Long-shot fade (no model) | 0.16 |
| 2026-Q2 | Long-shot fade (no model) | 0.31 |
| 2026-Q3 | Heavy-volume move (10c, 5x): fade | 1.0 |
| 2026-Q4 | Kalshi price-spike fade (no model) | 1.4 |

Why: v2 calibrated

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q1 | 285 | -591 | 37% |
| Quarter | 2026-Q2 | 1467 | -4421 | 33% |
| Quarter | 2026-Q3 | 1563 | -2938 | 32% |
| Quarter | 2026-Q4 | 1104 | -2829 | 32% |
| Price paid | 0.00-0.10 | 886 | -3475 | 4% |
| Price paid | 0.10-0.30 | 919 | -4171 | 11% |
| Price paid | 0.30-0.50 | 969 | -1471 | 36% |
| Price paid | 0.50-0.70 | 1306 | -1431 | 53% |
| Price paid | 0.70-0.90 | 338 | -221 | 72% |
| Price paid | 0.90-1.01 | 1 | -10 | 0% |
| Model vs market gap | 0.05-0.10 | 62 | -14 | 16% |
| Model vs market gap | 0.10-0.20 | 2185 | -6182 | 31% |
| Model vs market gap | 0.20-0.35 | 1704 | -3722 | 35% |
| Model vs market gap | 0.35-1.01 | 468 | -862 | 30% |
| Side | no | 2703 | -3364 | 48% |
| Side | yes | 1716 | -7415 | 8% |

Why: Kalshi price-spike fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 8 | -46 | 25% |
| Quarter | 2025-Q2 | 60 | +32 | 35% |
| Quarter | 2025-Q3 | 53 | -102 | 40% |
| Quarter | 2025-Q4 | 23 | +22 | 48% |
| Quarter | 2026-Q1 | 99 | -104 | 39% |
| Quarter | 2026-Q2 | 111 | +134 | 50% |
| Quarter | 2026-Q3 | 96 | +272 | 52% |
| Quarter | 2026-Q4 | 47 | -36 | 49% |
| Price paid | 0.10-0.30 | 176 | -34 | 20% |
| Price paid | 0.30-0.50 | 134 | +25 | 42% |
| Price paid | 0.50-0.70 | 145 | +180 | 69% |
| Price paid | 0.70-0.90 | 42 | +0 | 76% |
| Model vs market gap | no model | 497 | +171 | 45% |
| Side | no | 288 | +135 | 58% |
| Side | yes | 209 | +36 | 26% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 37 | -76 | 60% |
| Quarter | 2025-Q3 | 211 | +7 | 95% |
| Quarter | 2025-Q4 | 159 | -19 | 91% |
| Quarter | 2026-Q1 | 484 | -129 | 87% |
| Quarter | 2026-Q2 | 530 | -94 | 88% |
| Quarter | 2026-Q3 | 538 | -33 | 89% |
| Quarter | 2026-Q4 | 296 | +34 | 88% |
| Price paid | 0.30-0.50 | 21 | -85 | 29% |
| Price paid | 0.50-0.70 | 41 | +36 | 56% |
| Price paid | 0.70-0.90 | 695 | -164 | 82% |
| Price paid | 0.90-1.01 | 1498 | -97 | 93% |
| Model vs market gap | 0.00-0.05 | 2019 | -160 | 90% |
| Model vs market gap | 0.05-0.10 | 215 | -65 | 77% |
| Model vs market gap | 0.10-0.20 | 21 | -85 | 29% |
| Side | no | 2191 | -240 | 90% |
| Side | yes | 64 | -70 | 45% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 544 | +57 | 96% |
| Quarter | 2025-Q4 | 268 | -37 | 94% |
| Quarter | 2026-Q1 | 968 | +74 | 96% |
| Quarter | 2026-Q2 | 1056 | -99 | 94% |
| Quarter | 2026-Q3 | 59 | -169 | 41% |
| Quarter | 2026-Q4 | 47 | -36 | 49% |
| Price paid | 0.10-0.30 | 28 | -246 | 4% |
| Price paid | 0.30-0.50 | 24 | +76 | 54% |
| Price paid | 0.50-0.70 | 40 | -10 | 60% |
| Price paid | 0.70-0.90 | 14 | -24 | 64% |
| Price paid | 0.90-1.01 | 2836 | -6 | 95% |
| Model vs market gap | no model | 2942 | -210 | 94% |
| Side | no | 2902 | +4 | 94% |
| Side | yes | 40 | -214 | 20% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 264 | +1.75 | 3.29 |
| Austin | same day 8am | 266 | +1.49 | 2.9 |
| Chicago | day before 10am | 264 | +1.52 | 3.39 |
| Chicago | same day 8am | 262 | +1.31 | 2.82 |
| Denver | day before 10am | 265 | +1.80 | 3.41 |
| Denver | same day 8am | 261 | +1.70 | 2.95 |
| Los Angeles | day before 10am | 263 | +2.23 | 3.76 |
| Los Angeles | same day 8am | 265 | +2.22 | 3.5 |
| Miami | same day 8am | 265 | +1.96 | 2.61 |
| New York | same day 8am | 262 | -0.13 | 2.48 |
| Philadelphia | same day 8am | 261 | +1.71 | 2.86 |

## Weather: daily lows

2361 events, 2025-12-13 to 2026-12-02.

**Verdict:** Long-shot fade (no model): +99 on 3317 trades (+0.3% per $ staked, t=0.89), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 153 | 54% | +265.40 | +17.1% | 1.4 | 1.27 | -53 | +318 | – | – | 0.2107 |
| Combined: rolling best (past 6 months) | 1646 | 78% | +241.53 | +1.5% | 0.83 | 0.9 | +166 | +76 | – | – | 0.123 |
| Long-shot fade (no model) | 3317 | 96% | +98.59 | +0.3% | 0.89 | 0.92 | +86 | +13 | – | – | 0.0368 |
| Heavy-volume move: follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move: fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + forecast | 1 | 0% | -10.25 | -100.0% | – | – | +0 | -10 | 49% | 0.2401 | 0.16 |
| Bayes price-level, 99% sure | 223 | 94% | -23.89 | -1.1% | -0.68 | -0.61 | -19 | -5 | 96% | 0.0556 | 0.0552 |
| Bayes price-level, 95% sure | 392 | 94% | -24.61 | -0.7% | -0.47 | -0.42 | -43 | +18 | 96% | 0.0582 | 0.0579 |
| Long-shot fade, limit order | 1745 | 93% | -220.16 | -1.3% | -2.01 | -1.68 | -71 | -149 | – | – | 0.0671 |
| Combined: 5+ strategies agree | 2314 | 46% | -434.52 | -1.8% | -0.81 | -0.92 | +522 | -957 | 55% | 0.2289 | 0.2379 |
| Market favorite YES (no model) | 2244 | 47% | -612.80 | -2.7% | -1.22 | -1.22 | +397 | -1010 | – | – | 0.2402 |
| Forecast bracket YES | 595 | 15% | -1855.55 | -29.8% | -3.82 | -3.82 | -1081 | -774 | 34% | 0.1613 | 0.1204 |
| Favorite, take profit 10c | 2244 | 62% | -2884.86 | -12.7% | -8.28 | -8.28 | -1150 | -1735 | – | – | 0.2663 |
| Market favorite, limit order | 1858 | 36% | -3182.20 | -17.3% | -6.5 | -6.5 | -926 | -2256 | – | – | 0.2269 |
| v2 + 50% market blend | 2037 | 30% | -4417.73 | -21.0% | -4.73 | -4.46 | -1345 | -3072 | 41% | 0.1575 | 0.1419 |
| Favorite, stop loss 25c | 2244 | 28% | -5629.76 | -24.7% | -13.32 | -13.32 | -2283 | -3346 | – | – | 0.2286 |
| Favorite, stop loss 10c | 2244 | 14% | -6083.71 | -26.7% | -21.31 | -21.31 | -3060 | -3024 | – | – | 0.2165 |
| v2 calibrated | 2807 | 32% | -6362.88 | -22.0% | -6.21 | -5.75 | -2021 | -4341 | 53% | 0.1991 | 0.1481 |
| v2 + disagreement cap | 2428 | 32% | -6538.76 | -26.2% | -7.2 | -7.4 | -2298 | -4241 | 50% | 0.1746 | 0.1413 |
| Combined: 3+ strategies agree | 4815 | 41% | -6776.56 | -13.8% | -6.4 | -5.57 | -2335 | -4441 | 57% | 0.2331 | 0.1848 |
| Favorite, take profit 15c / stop 15c | 2244 | 28% | -6799.53 | -29.8% | -28.4 | -28.4 | -3473 | -3327 | – | – | 0.2348 |
| v1 (what we ran live) | 4089 | 32% | -11593.62 | -27.6% | -10.33 | -9.32 | -4890 | -6703 | 58% | 0.2267 | 0.1473 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| Combined: 5+ strategies agree | 357 | +329.90 | +9.1% |
| Market favorite YES (no model) | 356 | +264.39 | +7.3% |
| Combined: 3+ strategies agree | 373 | +245.97 | +6.5% |
| Forecast bracket YES | 7 | +73.31 | +99.5% |
| v2 + disagreement cap | 17 | +62.01 | +36.3% |
| Heavy-volume move: follow | 0 | +0.00 | – |
| Heavy-volume move: fade | 0 | +0.00 | – |
| Heavy-volume move (10c, 5x): follow | 0 | +0.00 | – |
| Heavy-volume move (10c, 5x): fade | 0 | +0.00 | – |
| Bayes price-level, 95% sure | 0 | +0.00 | – |
| Bayes price-level, 99% sure | 0 | +0.00 | – |
| Bayes: market prior + forecast | 0 | +0.00 | – |
| Combined: rolling best (past 6 months) | 0 | +0.00 | – |
| v2 + 50% market blend | 17 | -18.42 | -10.6% |
| v2 calibrated | 18 | -28.84 | -15.7% |
| v1 (what we ran live) | 17 | -30.72 | -17.7% |
| Long-shot fade (no model) | 718 | -40.35 | -0.6% |
| Long-shot fade, limit order | 431 | -98.02 | -2.4% |
| Kalshi price-spike fade (no model) | 32 | -114.28 | -35.2% |
| Favorite, take profit 10c | 356 | -253.68 | -7.0% |
| Market favorite, limit order | 290 | -306.98 | -10.7% |
| Favorite, stop loss 25c | 356 | -703.87 | -19.4% |
| Favorite, stop loss 10c | 356 | -955.17 | -26.3% |
| Favorite, take profit 15c / stop 15c | 356 | -1099.83 | -30.3% |

Sweep: sigma

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 3580 | -5862.65 | -16.1% |
| 0.8 | 2863 | -5554.76 | -18.9% |
| 1.0 | 2807 | -6362.88 | -22.0% |
| 1.25 | 3255 | -7831.02 | -23.4% |
| 1.5 | 3803 | -9580.87 | -24.6% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 4285 | -10156.41 | -23.1% |
| blend 0.0, edge 0.05 | 3682 | -9054.34 | -23.9% |
| blend 0.0, edge 0.08 | 2807 | -6362.88 | -22.0% |
| blend 0.25, edge 0.03 | 3676 | -8995.88 | -23.8% |
| blend 0.25, edge 0.05 | 2890 | -6460.05 | -21.7% |
| blend 0.25, edge 0.08 | 1888 | -4174.16 | -21.4% |
| blend 0.5, edge 0.03 | 2529 | -5677.40 | -21.8% |
| blend 0.5, edge 0.05 | 1643 | -3646.00 | -21.5% |
| blend 0.5, edge 0.08 | 802 | -890.46 | -10.7% |
| blend 0.75, edge 0.03 | 683 | -1022.19 | -14.4% |
| blend 0.75, edge 0.05 | 273 | -750.03 | -26.4% |
| blend 0.75, edge 0.08 | 58 | -405.86 | -67.1% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q4 | sat out | – |
| 2026-Q1 | sat out | – |
| 2026-Q2 | Market favorite YES (no model) | 0.41 |
| 2026-Q3 | Long-shot fade (no model) | 1.62 |
| 2026-Q4 | Kalshi price-spike fade (no model) | 1.95 |

Why: v2 calibrated

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q1 | 212 | -82 | 43% |
| Quarter | 2026-Q2 | 916 | -1917 | 32% |
| Quarter | 2026-Q3 | 1087 | -3128 | 29% |
| Quarter | 2026-Q4 | 592 | -1236 | 31% |
| Price paid | 0.00-0.10 | 601 | -2471 | 4% |
| Price paid | 0.10-0.30 | 864 | -2763 | 12% |
| Price paid | 0.30-0.50 | 335 | -653 | 35% |
| Price paid | 0.50-0.70 | 691 | -373 | 58% |
| Price paid | 0.70-0.90 | 315 | -103 | 75% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 37 | +39 | 22% |
| Model vs market gap | 0.10-0.20 | 1733 | -4881 | 31% |
| Model vs market gap | 0.20-0.35 | 860 | -838 | 35% |
| Model vs market gap | 0.35-1.01 | 177 | -684 | 24% |
| Side | no | 1324 | -1062 | 56% |
| Side | yes | 1483 | -5301 | 10% |

Why: Long-shot fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q1 | 950 | -40 | 95% |
| Quarter | 2026-Q2 | 1044 | +162 | 97% |
| Quarter | 2026-Q3 | 976 | -12 | 96% |
| Quarter | 2026-Q4 | 347 | -13 | 96% |
| Price paid | 0.90-1.01 | 3317 | +99 | 96% |
| Model vs market gap | no model | 3317 | +99 | 96% |
| Side | no | 3317 | +99 | 96% |

Why: Kalshi price-spike fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q1 | 34 | -22 | 41% |
| Quarter | 2026-Q2 | 53 | +65 | 53% |
| Quarter | 2026-Q3 | 58 | +211 | 60% |
| Quarter | 2026-Q4 | 7 | +21 | 71% |
| Price paid | 0.10-0.30 | 46 | +145 | 26% |
| Price paid | 0.30-0.50 | 29 | +54 | 48% |
| Price paid | 0.50-0.70 | 53 | +25 | 64% |
| Price paid | 0.70-0.90 | 25 | +41 | 88% |
| Model vs market gap | no model | 153 | +265 | 54% |
| Side | no | 96 | +56 | 65% |
| Side | yes | 57 | +210 | 35% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 98 | -13 | 94% |
| Quarter | 2026-Q3 | 195 | +19 | 95% |
| Quarter | 2026-Q4 | 99 | -31 | 90% |
| Price paid | 0.50-0.70 | 2 | -5 | 50% |
| Price paid | 0.70-0.90 | 15 | +14 | 80% |
| Price paid | 0.90-1.01 | 375 | -34 | 94% |
| Model vs market gap | 0.00-0.05 | 310 | +5 | 96% |
| Model vs market gap | 0.05-0.10 | 65 | -39 | 89% |
| Model vs market gap | 0.10-0.20 | 17 | +9 | 76% |
| Side | no | 375 | -34 | 94% |
| Side | yes | 17 | +9 | 76% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 663 | +232 | 51% |
| Quarter | 2026-Q3 | 976 | -12 | 96% |
| Quarter | 2026-Q4 | 7 | +21 | 71% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 445 | +373 | 48% |
| Price paid | 0.50-0.70 | 207 | -114 | 56% |
| Price paid | 0.70-0.90 | 16 | +16 | 81% |
| Price paid | 0.90-1.01 | 976 | -12 | 96% |
| Model vs market gap | no model | 1646 | +242 | 78% |
| Side | no | 980 | +27 | 96% |
| Side | yes | 666 | +215 | 51% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 264 | -2.81 | 4.3 |
| Austin | day before 8pm | 266 | -2.81 | 4.07 |
| Chicago | day before 10am | 264 | -1.55 | 2.95 |
| Chicago | day before 8pm | 266 | -1.37 | 2.6 |
| Denver | day before 10am | 265 | -4.11 | 5.39 |
| Denver | day before 8pm | 266 | -3.92 | 5.16 |
| Los Angeles | day before 10am | 264 | +0.35 | 1.72 |
| Los Angeles | day before 8pm | 266 | +0.45 | 1.62 |
| Miami | day before 8pm | 264 | -0.94 | 2.34 |
| New York | day before 8pm | 266 | -1.46 | 2.7 |
| Philadelphia | day before 8pm | 266 | +0.46 | 2.21 |

## Crypto: Bitcoin 5pm price

621 events, 2025-03-22 to 2026-12-03.

**Verdict:** Vol x0.5, weekends only: +200 on 248 trades (+8.2% per $ staked, t=2.79), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5 | 1606 | 80% | +300.17 | +1.9% | 1.46 | 1.68 | -102 | +403 | 92% | 0.1741 | 0.1596 |
| Time-of-day vol x0.5, skip spikes | 995 | 81% | +252.43 | +2.6% | 1.62 | 1.55 | -123 | +376 | 92% | 0.1651 | 0.1542 |
| Vol x0.5, weekends only | 248 | 85% | +199.96 | +8.2% | 2.79 | 2.62 | +36 | +164 | 91% | 0.1172 | 0.1252 |
| Time-of-day vol x0.5, against trend + skip spikes | 521 | 82% | +175.64 | +3.5% | 1.59 | 1.6 | -108 | +283 | 92% | 0.1573 | 0.1487 |
| Regime-scaled vol x0.5 | 2009 | 78% | +166.77 | +0.9% | 0.72 | 0.7 | -210 | +377 | 93% | 0.1899 | 0.1678 |
| Combined: rolling best (past 6 months) | 371 | 82% | +155.04 | +4.3% | 1.63 | 0.75 | -8 | +163 | 92% | 0.1613 | 0.1504 |
| Bayes price-level, 95% sure | 714 | 92% | +147.18 | +2.1% | 1.85 | 1.08 | +19 | +128 | 93% | 0.0742 | 0.0751 |
| Vol x0.5, skip spiked markets | 1126 | 79% | +129.74 | +1.2% | 0.74 | 0.92 | -148 | +277 | 93% | 0.1837 | 0.1634 |
| Vol x0.5, calm market only | 1066 | 80% | +126.99 | +1.2% | 0.77 | 0.92 | -99 | +226 | 92% | 0.1762 | 0.1599 |
| Vol x0.5, against the 24h trend | 852 | 79% | +125.35 | +1.5% | 0.81 | 1.04 | -182 | +308 | 93% | 0.183 | 0.1638 |
| Long-shot fade (no model) | 1354 | 96% | +93.73 | +0.7% | 1.39 | 1.3 | -36 | +130 | – | – | 0.0337 |
| Vol x0.5 | 1838 | 78% | +86.91 | +0.5% | 0.38 | 0.5 | -309 | +396 | 93% | 0.1907 | 0.1676 |
| Vol x0.5, against trend + skip spikes | 592 | 80% | +84.31 | +1.5% | 0.67 | 0.77 | -70 | +154 | 93% | 0.1776 | 0.1591 |
| Bayes price-level, 99% sure | 370 | 92% | +81.88 | +2.3% | 1.43 | 1.38 | +53 | +29 | 93% | 0.075 | 0.0764 |
| Vol x0.5, skip news in window | 1814 | 78% | +67.51 | +0.4% | 0.3 | 0.42 | -344 | +412 | 93% | 0.1912 | 0.1678 |
| Vol x0.5, skip news days | 1733 | 78% | +56.13 | +0.3% | 0.25 | 0.37 | -280 | +336 | 93% | 0.191 | 0.1673 |
| Vol x0.5, news days only | 105 | 78% | +30.78 | +3.0% | 0.58 | 0.56 | -1 | +32 | 93% | 0.1865 | 0.1727 |
| Bayes: market prior + full vol | 3 | 67% | -6.07 | -20.9% | -0.53 | -0.69 | +2 | -8 | 92% | 0.2927 | 0.2732 |
| Fat-tail, moves x0.5 | 1937 | 73% | -9.38 | -0.1% | -0.04 | -0.16 | -174 | +165 | 89% | 0.2235 | 0.1957 |
| Vol x0.5, with the 24h trend | 986 | 77% | -38.44 | -0.4% | -0.21 | -0.61 | -136 | +97 | 93% | 0.1974 | 0.1709 |
| Vol x0.5, busy market only | 772 | 76% | -40.08 | -0.5% | -0.27 | -0.26 | -202 | +162 | 93% | 0.2107 | 0.1781 |
| Bayes: market prior + fat-tail | 21 | 48% | -79.55 | -38.5% | -2.68 | -1.99 | -22 | -57 | 84% | 0.3692 | 0.3058 |
| Vol x0.5, weekdays only | 1590 | 77% | -113.05 | -0.7% | -0.53 | -0.52 | -334 | +221 | 93% | 0.2022 | 0.1742 |
| Fat-tail, moves x0.75 | 1247 | 73% | -139.56 | -1.1% | -0.61 | -0.54 | -215 | +75 | 86% | 0.2093 | 0.191 |
| Vol x0.5, stop loss 25c | 1838 | 65% | -444.52 | -2.5% | -2.36 | -2.51 | -756 | +311 | 93% | 0.3054 | 0.2339 |
| Vol x0.75 | 843 | 72% | -479.48 | -5.8% | -2.13 | -2.42 | -346 | -133 | 86% | 0.1727 | 0.1546 |
| Heavy-volume move: follow | 1276 | 62% | -704.17 | -5.5% | -2.16 | -1.49 | -609 | -95 | – | – | 0.1829 |
| Vol x0.5, take profit 10c | 1838 | 81% | -705.17 | -3.9% | -3.58 | -3.18 | -683 | -22 | 93% | 0.1652 | 0.1547 |
| Fat-tail (actual past moves) | 695 | 60% | -786.06 | -11.4% | -2.74 | -2.44 | -601 | -185 | 74% | 0.1988 | 0.1777 |
| Heavy-volume move (10c, 5x): follow | 753 | 60% | -867.11 | -11.6% | -3.91 | -2.92 | -501 | -366 | – | – | 0.1818 |
| Combined: 5+ strategies agree | 2342 | 71% | -1031.37 | -4.5% | -2.41 | -3.3 | -1041 | +10 | 85% | 0.1772 | 0.1573 |
| Vol x0.5, stop loss 10c | 1838 | 47% | -1060.89 | -5.9% | -6.86 | -6.85 | -1080 | +19 | 93% | 0.4586 | 0.3241 |
| Vol x0.5, take profit 15c / stop 15c | 1838 | 57% | -1112.90 | -6.2% | -7.39 | -7.54 | -1111 | -2 | 93% | 0.3699 | 0.2741 |
| Options vol x0.85, 5c gap | 859 | 57% | -1123.63 | -13.0% | -2.71 | -2.52 | -846 | -277 | 66% | 0.1257 | 0.1144 |
| v1 + 50% market blend | 309 | 34% | -1140.43 | -36.0% | -4.14 | -3.88 | -629 | -511 | 45% | 0.1204 | 0.1079 |
| Heavy-volume move (10c, 5x): fade | 800 | 37% | -1366.80 | -16.7% | -3.38 | -3.34 | -597 | -770 | – | – | 0.1725 |
| v1 (what we ran live) | 482 | 40% | -1405.09 | -28.6% | -3.97 | -3.59 | -1129 | -276 | 56% | 0.1312 | 0.1032 |
| Options vol, 8c gap | 436 | 25% | -1409.79 | -31.2% | -3.32 | -2.65 | -1140 | -269 | 41% | 0.117 | 0.0892 |
| Options vol, NO only | 626 | 33% | -1698.97 | -26.4% | -3.56 | -3.2 | -1255 | -444 | 47% | 0.1255 | 0.1054 |
| Vol x0.5, limit order | 990 | 60% | -1826.00 | -19.1% | -8.99 | -9.38 | -1174 | -652 | 93% | 0.3456 | 0.2551 |
| Vol x0.5, limit order (strict fill) | 953 | 58% | -1946.04 | -21.1% | -9.71 | -9.88 | -1211 | -735 | 92% | 0.3588 | 0.2626 |
| Vol x0.5 5c edge, limit order | 1086 | 60% | -2057.47 | -19.6% | -9.64 | -10.04 | -1295 | -763 | 92% | 0.3361 | 0.2506 |
| Options vol, 5c gap | 716 | 32% | -2145.53 | -29.1% | -4.46 | -4.4 | -1478 | -667 | 46% | 0.1158 | 0.0954 |
| Heavy-volume move: fade | 1329 | 36% | -2325.67 | -17.1% | -4.33 | -4.43 | -933 | -1392 | – | – | 0.1758 |
| Combined: 3+ strategies agree | 3456 | 66% | -2688.32 | -7.8% | -4.64 | -5.04 | -2038 | -650 | 82% | 0.1744 | 0.1554 |
| Kalshi price-spike fade (no model) | 1289 | 30% | -3291.35 | -24.8% | -6.09 | -5.62 | -1625 | -1666 | – | – | 0.1513 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| Vol x0.5, weekends only | 141 | +56.47 | +4.1% |
| Vol x0.5, news days only | 28 | +6.46 | +2.4% |
| Bayes: market prior + full vol | 3 | -6.07 | -20.9% |
| Bayes price-level, 99% sure | 36 | -10.20 | -3.0% |
| Combined: rolling best (past 6 months) | 181 | -17.12 | -1.0% |
| Bayes: market prior + fat-tail | 14 | -37.12 | -26.9% |
| Bayes price-level, 95% sure | 119 | -55.37 | -4.9% |
| Long-shot fade (no model) | 487 | -72.52 | -1.6% |
| Vol x0.5, against trend + skip spikes | 356 | -75.63 | -2.2% |
| Vol x0.5, calm market only | 595 | -79.49 | -1.4% |
| Time-of-day vol x0.5, against trend + skip spikes | 267 | -98.65 | -3.8% |
| Vol x0.5, with the 24h trend | 544 | -132.77 | -2.5% |
| Time-of-day vol x0.5 | 770 | -133.46 | -1.8% |
| Fat-tail, moves x0.5 | 1077 | -150.61 | -1.4% |
| Time-of-day vol x0.5, skip spikes | 483 | -156.48 | -3.3% |
| Vol x0.5, against the 24h trend | 491 | -158.03 | -3.3% |
| Regime-scaled vol x0.5 | 1115 | -174.03 | -1.6% |
| Vol x0.5, skip spiked markets | 651 | -189.21 | -3.0% |
| Vol x0.5, busy market only | 440 | -211.31 | -4.9% |
| Fat-tail, moves x0.75 | 674 | -233.46 | -3.5% |
| Vol x0.5 | 1035 | -290.80 | -2.9% |
| Vol x0.5, skip news days | 1007 | -297.26 | -3.0% |
| Vol x0.5, skip news in window | 1031 | -308.44 | -3.1% |
| Vol x0.5, weekdays only | 894 | -347.27 | -4.0% |
| Vol x0.75 | 477 | -371.51 | -8.0% |
| v1 + 50% market blend | 97 | -372.90 | -38.1% |
| Heavy-volume move (10c, 5x): follow | 418 | -566.26 | -13.6% |
| Fat-tail (actual past moves) | 348 | -596.59 | -17.3% |
| Heavy-volume move: follow | 641 | -606.88 | -9.5% |
| Options vol x0.85, 5c gap | 391 | -679.92 | -17.4% |
| v1 (what we ran live) | 201 | -707.84 | -34.9% |
| Vol x0.5, take profit 10c | 1035 | -710.01 | -7.0% |
| Heavy-volume move (10c, 5x): fade | 456 | -714.38 | -15.3% |
| Vol x0.5, stop loss 25c | 1035 | -745.19 | -7.4% |
| Options vol, 8c gap | 182 | -761.37 | -40.6% |
| Options vol, NO only | 240 | -869.07 | -35.4% |
| Combined: 5+ strategies agree | 1240 | -964.00 | -7.9% |
| Heavy-volume move: fade | 684 | -993.84 | -14.2% |
| Options vol, 5c gap | 302 | -1012.24 | -32.7% |
| Vol x0.5, stop loss 10c | 1035 | -1109.95 | -11.0% |
| Vol x0.5, take profit 15c / stop 15c | 1035 | -1151.01 | -11.4% |
| Vol x0.5, limit order | 564 | -1292.34 | -23.7% |
| Vol x0.5, limit order (strict fill) | 546 | -1351.26 | -25.6% |
| Vol x0.5 5c edge, limit order | 606 | -1417.97 | -24.2% |
| Kalshi price-spike fade (no model) | 709 | -1905.83 | -26.0% |
| Combined: 3+ strategies agree | 1764 | -1963.76 | -11.2% |

Sweep: vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2043 | +56.36 | +0.3% |
| 0.5 | 1838 | +86.91 | +0.5% |
| 0.6 | 1464 | -226.26 | -1.6% |
| 0.75 | 843 | -479.48 | -5.8% |
| 1.0 | 482 | -1405.09 | -28.6% |
| 1.25 | 574 | -2457.04 | -41.0% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1655 | -204.49 | -1.3% |
| 0.7 | 1339 | -727.54 | -5.5% |
| 0.8 | 997 | -828.38 | -8.3% |
| 0.9 | 788 | -1536.63 | -19.3% |
| 1.0 | 716 | -2145.53 | -29.1% |
| 1.1 | 789 | -3007.10 | -36.6% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2031 | +79.41 | +0.4% |
| 0.5 | 1606 | +300.17 | +1.9% |
| 0.6 | 1086 | +287.76 | +2.7% |
| 0.75 | 467 | -16.88 | -0.4% |
| 1.0 | 347 | -1007.81 | -28.3% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2135 | -13.75 | -0.1% |
| 0.5 | 1937 | -9.38 | -0.1% |
| 0.6 | 1692 | +40.71 | +0.2% |
| 0.75 | 1247 | -139.56 | -1.1% |
| 0.9 | 860 | -575.28 | -6.8% |
| 1.0 | 695 | -786.06 | -11.4% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q1 | sat out | – |
| 2025-Q2 | sat out | – |
| 2025-Q3 | Vol x0.5, with the 24h trend | 0.44 |
| 2025-Q4 | sat out | – |
| 2026-Q1 | Vol x0.5, weekends only | 0.02 |
| 2026-Q2 | Vol x0.5, weekends only | 2.23 |
| 2026-Q3 | Time-of-day vol x0.5, against trend + skip spikes | 4.06 |
| 2026-Q4 | Time-of-day vol x0.5, against trend + skip spikes | 3.88 |

Volatility check: real moves vs the 30-day volatility assumed (1.0 = right, 0.5 = moved half as much)

| Quarter | Events | Ratio |
|---|---|---|
| 2025-Q1 | 20 | 0.364 |
| 2025-Q2 | 182 | 1.377 |
| 2025-Q3 | 184 | 1.255 |
| 2025-Q4 | 176 | 1.288 |
| 2026-Q1 | 180 | 1.329 |
| 2026-Q2 | 182 | 0.994 |
| 2026-Q3 | 184 | 1.018 |
| 2026-Q4 | 126 | 1.349 |

Why: v1 (what we ran live)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 6 | -63 | 0% |
| Quarter | 2025-Q2 | 45 | -142 | 56% |
| Quarter | 2025-Q3 | 37 | -139 | 51% |
| Quarter | 2025-Q4 | 46 | -209 | 37% |
| Quarter | 2026-Q1 | 79 | -281 | 47% |
| Quarter | 2026-Q2 | 92 | +22 | 46% |
| Quarter | 2026-Q3 | 96 | -663 | 12% |
| Quarter | 2026-Q4 | 81 | +70 | 51% |
| Price paid | 0.00-0.10 | 66 | -424 | 3% |
| Price paid | 0.10-0.30 | 197 | -1006 | 8% |
| Price paid | 0.30-0.50 | 3 | -9 | 33% |
| Price paid | 0.50-0.70 | 15 | +4 | 67% |
| Price paid | 0.70-0.90 | 200 | +29 | 82% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 23 | +180 | 56% |
| Model vs market gap | 0.10-0.20 | 418 | -1310 | 40% |
| Model vs market gap | 0.20-0.35 | 41 | -274 | 27% |
| Side | no | 315 | -830 | 41% |
| Side | yes | 167 | -575 | 39% |

Why: Vol x0.5

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 9 | +7 | 89% |
| Quarter | 2025-Q2 | 245 | -2 | 78% |
| Quarter | 2025-Q3 | 271 | -151 | 74% |
| Quarter | 2025-Q4 | 274 | -143 | 75% |
| Quarter | 2026-Q1 | 298 | +21 | 77% |
| Quarter | 2026-Q2 | 298 | +186 | 82% |
| Quarter | 2026-Q3 | 250 | +76 | 81% |
| Quarter | 2026-Q4 | 193 | +93 | 79% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 3 | -32 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 229 | +149 | 72% |
| Price paid | 0.70-0.90 | 1593 | -9 | 79% |
| Price paid | 0.90-1.01 | 9 | -2 | 89% |
| Model vs market gap | 0.05-0.10 | 15 | -12 | 80% |
| Model vs market gap | 0.10-0.20 | 1258 | +33 | 80% |
| Model vs market gap | 0.20-0.35 | 564 | +62 | 74% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 1042 | +72 | 78% |
| Side | yes | 796 | +15 | 78% |

Why: Vol x0.5, weekends only

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 2 | +5 | 100% |
| Quarter | 2025-Q2 | 17 | -11 | 71% |
| Quarter | 2025-Q3 | 37 | -6 | 81% |
| Quarter | 2025-Q4 | 43 | +7 | 81% |
| Quarter | 2026-Q1 | 52 | +90 | 90% |
| Quarter | 2026-Q2 | 48 | +70 | 90% |
| Quarter | 2026-Q3 | 19 | -23 | 74% |
| Quarter | 2026-Q4 | 30 | +68 | 93% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 3 | -32 | 0% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 29 | +115 | 93% |
| Price paid | 0.70-0.90 | 207 | +152 | 86% |
| Price paid | 0.90-1.01 | 6 | -5 | 83% |
| Model vs market gap | 0.05-0.10 | 5 | -17 | 60% |
| Model vs market gap | 0.10-0.20 | 194 | +139 | 86% |
| Model vs market gap | 0.20-0.35 | 48 | +74 | 83% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 156 | +213 | 88% |
| Side | yes | 92 | -13 | 79% |

Why: Kalshi price-spike fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 18 | -67 | 28% |
| Quarter | 2025-Q2 | 185 | -404 | 28% |
| Quarter | 2025-Q3 | 166 | -575 | 22% |
| Quarter | 2025-Q4 | 188 | -821 | 23% |
| Quarter | 2026-Q1 | 191 | -308 | 32% |
| Quarter | 2026-Q2 | 195 | -521 | 33% |
| Quarter | 2026-Q3 | 201 | -309 | 38% |
| Quarter | 2026-Q4 | 145 | -286 | 32% |
| Price paid | 0.10-0.30 | 720 | -3075 | 12% |
| Price paid | 0.30-0.50 | 300 | -485 | 34% |
| Price paid | 0.50-0.70 | 188 | +140 | 65% |
| Price paid | 0.70-0.90 | 81 | +128 | 89% |
| Model vs market gap | no model | 1289 | -3291 | 30% |
| Side | no | 620 | -1289 | 43% |
| Side | yes | 669 | -2002 | 18% |

Why: Time-of-day vol x0.5, against trend + skip spikes

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 4 | +11 | 100% |
| Quarter | 2025-Q2 | 39 | -9 | 77% |
| Quarter | 2025-Q3 | 67 | -6 | 79% |
| Quarter | 2025-Q4 | 88 | -108 | 69% |
| Quarter | 2026-Q1 | 87 | +58 | 85% |
| Quarter | 2026-Q2 | 104 | +156 | 91% |
| Quarter | 2026-Q3 | 77 | +58 | 86% |
| Quarter | 2026-Q4 | 55 | +15 | 80% |
| Price paid | 0.10-0.30 | 1 | -11 | 0% |
| Price paid | 0.50-0.70 | 42 | +34 | 74% |
| Price paid | 0.70-0.90 | 473 | +169 | 83% |
| Price paid | 0.90-1.01 | 5 | -17 | 60% |
| Model vs market gap | 0.05-0.10 | 12 | -4 | 83% |
| Model vs market gap | 0.10-0.20 | 432 | +158 | 83% |
| Model vs market gap | 0.20-0.35 | 77 | +22 | 77% |
| Side | no | 292 | +143 | 83% |
| Side | yes | 229 | +33 | 80% |

Why: Time-of-day vol x0.5

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 6 | +16 | 100% |
| Quarter | 2025-Q2 | 118 | -2 | 78% |
| Quarter | 2025-Q3 | 185 | -15 | 80% |
| Quarter | 2025-Q4 | 248 | -156 | 74% |
| Quarter | 2026-Q1 | 277 | +78 | 80% |
| Quarter | 2026-Q2 | 298 | +191 | 84% |
| Quarter | 2026-Q3 | 258 | +127 | 83% |
| Quarter | 2026-Q4 | 216 | +63 | 80% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 148 | +102 | 72% |
| Price paid | 0.70-0.90 | 1446 | +232 | 81% |
| Price paid | 0.90-1.01 | 8 | -14 | 75% |
| Model vs market gap | 0.05-0.10 | 22 | -1 | 86% |
| Model vs market gap | 0.10-0.20 | 1283 | +242 | 81% |
| Model vs market gap | 0.20-0.35 | 300 | +56 | 75% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 931 | +274 | 80% |
| Side | yes | 675 | +26 | 79% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 93 | -18 | 91% |
| Quarter | 2025-Q3 | 21 | -41 | 71% |
| Quarter | 2025-Q4 | 4 | +2 | 75% |
| Quarter | 2026-Q1 | 7 | +10 | 100% |
| Quarter | 2026-Q2 | 140 | +32 | 91% |
| Quarter | 2026-Q3 | 238 | +115 | 94% |
| Quarter | 2026-Q4 | 211 | +47 | 92% |
| Price paid | 0.50-0.70 | 3 | +21 | 100% |
| Price paid | 0.70-0.90 | 198 | +107 | 89% |
| Price paid | 0.90-1.01 | 513 | +19 | 93% |
| Model vs market gap | 0.00-0.05 | 470 | +98 | 94% |
| Model vs market gap | 0.05-0.10 | 226 | +34 | 88% |
| Model vs market gap | 0.10-0.20 | 18 | +16 | 94% |
| Side | no | 307 | +104 | 94% |
| Side | yes | 407 | +43 | 90% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 139 | -79 | 74% |
| Quarter | 2026-Q1 | 52 | +90 | 90% |
| Quarter | 2026-Q2 | 48 | +70 | 90% |
| Quarter | 2026-Q3 | 77 | +58 | 86% |
| Quarter | 2026-Q4 | 55 | +15 | 80% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 49 | +69 | 78% |
| Price paid | 0.70-0.90 | 319 | +105 | 83% |
| Price paid | 0.90-1.01 | 2 | -9 | 50% |
| Model vs market gap | 0.05-0.10 | 12 | -3 | 83% |
| Model vs market gap | 0.10-0.20 | 276 | +168 | 84% |
| Model vs market gap | 0.20-0.35 | 82 | -15 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 210 | +176 | 84% |
| Side | yes | 161 | -21 | 78% |

## Weather: daily highs: late entries

2738 events, 2025-03-21 to 2026-12-02.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Late long-shot fade 1-4c (+31 on 989 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Late long-shot fade 1-4c | 989 | 99% | +31.13 | +0.3% | 1.0 | 1.48 | -5 | +36 | – | – | 0.0102 |
| Bayes price-level, 99% sure | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Combined: 3+ strategies agree | 694 | 81% | -2.59 | -0.0% | -0.03 | 0.02 | +31 | -33 | 92% | 0.1538 | 0.151 |
| Late long-shot fade | 757 | 96% | -5.40 | -0.1% | -0.09 | -0.26 | -42 | +37 | – | – | 0.043 |
| Late favorite 90-97c | 846 | 95% | -20.67 | -0.3% | -0.29 | -0.29 | +3 | -23 | – | – | 0.0516 |
| Bayes price-level, 95% sure | 69 | 83% | -51.03 | -7.5% | -1.46 | -1.01 | -7 | -44 | 93% | 0.1515 | 0.1409 |
| Combined: rolling best (past 6 months) | 568 | 97% | -57.12 | -1.0% | -1.37 | -1.23 | -64 | +7 | – | – | 0.0303 |
| Late favorite 80-90c | 447 | 85% | -80.93 | -1.9% | -0.95 | -0.95 | +5 | -86 | – | – | 0.127 |
| Combined: 5+ strategies agree | 447 | 85% | -80.93 | -1.9% | -0.95 | -0.95 | +5 | -86 | – | – | 0.127 |
| Late fav 80-90c, stop loss 25c | 447 | 82% | -110.71 | -2.5% | -1.36 | -1.36 | -26 | -84 | – | – | 0.15 |
| Late fav 80-90c, stop loss 10c | 447 | 78% | -121.98 | -2.8% | -1.55 | -1.55 | -27 | -95 | – | – | 0.1763 |
| Late fav 80-90c, take profit 15c / stop 15c | 447 | 80% | -141.32 | -3.2% | -1.77 | -1.77 | -46 | -95 | – | – | 0.1623 |
| Late fav 80-90c, take profit 10c | 447 | 85% | -153.09 | -3.5% | -1.84 | -1.84 | -25 | -128 | – | – | 0.1258 |
| Late favorite 50-80c | 553 | 67% | -178.62 | -3.3% | -1.1 | -1.1 | -98 | -81 | – | – | 0.2138 |
| Heavy-volume move (10c, 5x): follow | 857 | 72% | -474.90 | -5.6% | -2.41 | -2.14 | -348 | -126 | – | – | 0.1647 |
| Heavy-volume move: follow | 1330 | 69% | -533.01 | -4.0% | -1.73 | -1.04 | -490 | -43 | – | – | 0.1693 |
| Heavy-volume move (10c, 5x): fade | 1022 | 25% | -2321.23 | -21.9% | -4.2 | -4.08 | -847 | -1474 | – | – | 0.1482 |
| Heavy-volume move: fade | 1607 | 26% | -3556.79 | -21.4% | -5.17 | -5.02 | -2089 | -1468 | – | – | 0.1505 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| Combined: 3+ strategies agree | 214 | +9.94 | +0.5% |
| Late long-shot fade 1-4c | 377 | +7.88 | +0.2% |
| Bayes price-level, 99% sure | 0 | +0.00 | – |
| Late favorite 90-97c | 341 | -10.77 | -0.3% |
| Bayes price-level, 95% sure | 19 | -13.67 | -7.4% |
| Late favorite 80-90c | 157 | -16.87 | -1.1% |
| Combined: 5+ strategies agree | 157 | -16.87 | -1.1% |
| Late fav 80-90c, take profit 10c | 157 | -30.92 | -2.0% |
| Late fav 80-90c, stop loss 25c | 157 | -46.55 | -3.0% |
| Late fav 80-90c, stop loss 10c | 157 | -49.18 | -3.2% |
| Late long-shot fade | 237 | -53.63 | -2.4% |
| Late fav 80-90c, take profit 15c / stop 15c | 157 | -56.64 | -3.7% |
| Combined: rolling best (past 6 months) | 198 | -73.11 | -3.8% |
| Late favorite 50-80c | 169 | -113.02 | -6.8% |
| Heavy-volume move (10c, 5x): follow | 242 | -190.46 | -8.0% |
| Heavy-volume move: follow | 374 | -308.00 | -8.3% |
| Heavy-volume move (10c, 5x): fade | 320 | -861.38 | -25.9% |
| Heavy-volume move: fade | 507 | -1428.70 | -27.2% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q1 | sat out | – |
| 2025-Q2 | sat out | – |
| 2025-Q3 | Late long-shot fade 1-4c | 25.46 |
| 2025-Q4 | Late long-shot fade 1-4c | 29.08 |
| 2026-Q1 | Late long-shot fade | 0.17 |
| 2026-Q2 | sat out | – |
| 2026-Q3 | Late long-shot fade 1-4c | 1.41 |
| 2026-Q4 | Late long-shot fade 1-4c | 1.81 |

Why: Late favorite 80-90c

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 7 | -1 | 86% |
| Quarter | 2025-Q2 | 44 | +5 | 89% |
| Quarter | 2025-Q3 | 34 | -8 | 85% |
| Quarter | 2025-Q4 | 22 | -11 | 82% |
| Quarter | 2026-Q1 | 78 | -4 | 86% |
| Quarter | 2026-Q2 | 105 | +2 | 87% |
| Quarter | 2026-Q3 | 104 | -30 | 84% |
| Quarter | 2026-Q4 | 53 | -33 | 81% |
| Price paid | 0.70-0.90 | 391 | -84 | 84% |
| Price paid | 0.90-1.01 | 56 | +3 | 91% |
| Model vs market gap | no model | 447 | -81 | 85% |
| Side | yes | 447 | -81 | 85% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 3 | +2 | 100% |
| Quarter | 2025-Q3 | 9 | -24 | 67% |
| Quarter | 2026-Q1 | 9 | +10 | 100% |
| Quarter | 2026-Q2 | 17 | -23 | 76% |
| Quarter | 2026-Q3 | 17 | +2 | 88% |
| Quarter | 2026-Q4 | 14 | -19 | 79% |
| Price paid | 0.50-0.70 | 2 | -2 | 50% |
| Price paid | 0.70-0.90 | 10 | -18 | 70% |
| Price paid | 0.90-1.01 | 57 | -31 | 86% |
| Model vs market gap | 0.00-0.05 | 27 | -5 | 89% |
| Model vs market gap | 0.05-0.10 | 37 | -37 | 81% |
| Model vs market gap | 0.10-0.20 | 5 | -9 | 60% |
| Side | no | 22 | -27 | 77% |
| Side | yes | 47 | -24 | 85% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 47 | +5 | 100% |
| Quarter | 2025-Q4 | 38 | -25 | 92% |
| Quarter | 2026-Q1 | 172 | -48 | 93% |
| Quarter | 2026-Q3 | 216 | +19 | 100% |
| Quarter | 2026-Q4 | 95 | -8 | 98% |
| Price paid | 0.90-1.01 | 568 | -57 | 97% |
| Model vs market gap | no model | 568 | -57 | 97% |
| Side | no | 568 | -57 | 97% |

## Weather: daily lows: late entries

1927 events, 2025-12-13 to 2026-12-02.

**Verdict:** Heavy-volume move (10c, 5x): fade: +174 on 341 trades (+4.9% per $ staked, t=0.45), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy-volume move: fade | 768 | 35% | +429.12 | +5.4% | 0.78 | 0.73 | +456 | -27 | – | – | 0.1662 |
| Heavy-volume move (10c, 5x): fade | 341 | 31% | +173.67 | +4.9% | 0.45 | -0.14 | +87 | +86 | – | – | 0.1619 |
| Bayes price-level, 99% sure | 10 | 60% | +41.84 | +40.6% | 1.07 | 1.07 | +22 | +20 | 58% | 0.2435 | 0.2878 |
| Combined: rolling best (past 6 months) | 349 | 34% | -1.51 | -0.0% | 0.01 | -0.14 | -209 | +208 | – | – | 0.1629 |
| Bayes price-level, 95% sure | 38 | 45% | -15.43 | -4.0% | -0.23 | -0.2 | -20 | +5 | 61% | 0.2999 | 0.2897 |
| Late favorite 90-97c | 912 | 94% | -68.18 | -0.8% | -0.98 | -0.98 | -39 | -30 | – | – | 0.0532 |
| Late long-shot fade 1-4c | 1994 | 98% | -197.56 | -1.0% | -2.95 | -2.76 | -187 | -11 | – | – | 0.0225 |
| Late favorite 80-90c | 382 | 82% | -203.61 | -5.5% | -2.43 | -2.43 | -113 | -91 | – | – | 0.1444 |
| Combined: 5+ strategies agree | 382 | 82% | -203.61 | -5.5% | -2.43 | -2.43 | -113 | -91 | – | – | 0.1444 |
| Combined: 3+ strategies agree | 437 | 80% | -245.62 | -5.8% | -2.42 | -2.54 | -177 | -68 | 55% | 0.1882 | 0.1583 |
| Late fav 80-90c, take profit 10c | 382 | 83% | -254.89 | -6.8% | -3.12 | -3.12 | -136 | -119 | – | – | 0.1426 |
| Heavy-volume move (10c, 5x): follow | 254 | 63% | -350.50 | -13.9% | -2.68 | -2.16 | -215 | -135 | – | – | 0.1732 |
| Late long-shot fade | 1386 | 93% | -358.14 | -2.7% | -3.83 | -3.58 | -268 | -90 | – | – | 0.0624 |
| Late fav 80-90c, stop loss 25c | 382 | 62% | -412.13 | -11.0% | -5.98 | -5.98 | -262 | -150 | – | – | 0.2832 |
| Late fav 80-90c, take profit 15c / stop 15c | 382 | 48% | -447.39 | -12.0% | -7.88 | -7.88 | -267 | -180 | – | – | 0.3752 |
| Late fav 80-90c, stop loss 10c | 382 | 39% | -447.80 | -12.0% | -8.71 | -8.71 | -267 | -181 | – | – | 0.4383 |
| Late favorite 50-80c | 445 | 58% | -653.40 | -14.8% | -4.18 | -4.18 | -218 | -436 | – | – | 0.2376 |
| Heavy-volume move: follow | 606 | 56% | -1209.70 | -20.0% | -5.48 | -5.63 | -601 | -609 | – | – | 0.1764 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| Heavy-volume move: fade | 145 | +171.93 | +11.5% |
| Bayes price-level, 95% sure | 0 | +0.00 | – |
| Bayes price-level, 99% sure | 0 | +0.00 | – |
| Combined: rolling best (past 6 months) | 0 | +0.00 | – |
| Late favorite 50-80c | 66 | -26.78 | -4.1% |
| Late favorite 90-97c | 162 | -32.68 | -2.1% |
| Late long-shot fade 1-4c | 365 | -36.90 | -1.0% |
| Combined: 3+ strategies agree | 64 | -52.53 | -8.4% |
| Late favorite 80-90c | 58 | -59.55 | -10.5% |
| Combined: 5+ strategies agree | 58 | -59.55 | -10.5% |
| Late fav 80-90c, take profit 10c | 58 | -70.59 | -12.5% |
| Heavy-volume move (10c, 5x): follow | 42 | -82.86 | -19.9% |
| Late fav 80-90c, take profit 15c / stop 15c | 58 | -103.31 | -18.3% |
| Late fav 80-90c, stop loss 25c | 58 | -105.82 | -18.7% |
| Late long-shot fade | 258 | -108.97 | -4.4% |
| Late fav 80-90c, stop loss 10c | 58 | -114.36 | -20.3% |
| Heavy-volume move (10c, 5x): fade | 60 | -131.84 | -21.1% |
| Heavy-volume move: follow | 108 | -320.53 | -29.8% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q4 | sat out | – |
| 2026-Q1 | sat out | – |
| 2026-Q2 | sat out | – |
| 2026-Q3 | Heavy-volume move: fade | 0.95 |
| 2026-Q4 | Heavy-volume move: fade | 0.92 |

Why: Late favorite 80-90c

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 3 | -7 | 67% |
| Quarter | 2026-Q1 | 73 | -36 | 82% |
| Quarter | 2026-Q2 | 102 | -43 | 83% |
| Quarter | 2026-Q3 | 145 | -111 | 81% |
| Quarter | 2026-Q4 | 59 | -7 | 86% |
| Price paid | 0.70-0.90 | 338 | -194 | 82% |
| Price paid | 0.90-1.01 | 44 | -10 | 89% |
| Model vs market gap | no model | 382 | -204 | 82% |
| Side | yes | 382 | -204 | 82% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 6 | -61 | 0% |
| Quarter | 2026-Q3 | 20 | +18 | 50% |
| Quarter | 2026-Q4 | 12 | +28 | 58% |
| Price paid | 0.30-0.50 | 25 | +50 | 52% |
| Price paid | 0.50-0.70 | 10 | -36 | 40% |
| Price paid | 0.70-0.90 | 3 | -30 | 0% |
| Model vs market gap | 0.05-0.10 | 2 | -20 | 0% |
| Model vs market gap | 0.10-0.20 | 28 | -11 | 46% |
| Model vs market gap | 0.20-0.35 | 8 | +15 | 50% |
| Side | no | 35 | +14 | 49% |
| Side | yes | 3 | -30 | 0% |

Why: Heavy-volume move (10c, 5x): fade

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 5 | +68 | 40% |
| Quarter | 2026-Q1 | 79 | -270 | 24% |
| Quarter | 2026-Q2 | 85 | +299 | 38% |
| Quarter | 2026-Q3 | 111 | -186 | 26% |
| Quarter | 2026-Q4 | 61 | +262 | 39% |
| Price paid | 0.10-0.30 | 238 | +164 | 18% |
| Price paid | 0.30-0.50 | 40 | -10 | 38% |
| Price paid | 0.50-0.70 | 25 | +6 | 64% |
| Price paid | 0.70-0.90 | 38 | +15 | 84% |
| Model vs market gap | no model | 341 | +174 | 31% |
| Side | no | 214 | +169 | 36% |
| Side | yes | 127 | +4 | 23% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q3 | 224 | -257 | 31% |
| Quarter | 2026-Q4 | 125 | +255 | 38% |
| Price paid | 0.10-0.30 | 227 | -191 | 16% |
| Price paid | 0.30-0.50 | 52 | +172 | 54% |
| Price paid | 0.50-0.70 | 25 | +26 | 68% |
| Price paid | 0.70-0.90 | 42 | -11 | 79% |
| Price paid | 0.90-1.01 | 3 | +3 | 100% |
| Model vs market gap | no model | 349 | -2 | 34% |
| Side | no | 218 | -113 | 37% |
| Side | yes | 131 | +111 | 28% |

## Bitcoin: last 1-3 hours

621 events, 2025-03-22 to 2026-12-03.

**Verdict:** Late long-shot fade 1-4c: +97 on 946 trades (+1.0% per $ staked, t=6.85), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bayes price-level, 95% sure | 1004 | 92% | +153.59 | +1.6% | 1.63 | 2.22 | +96 | +57 | 94% | 0.0712 | 0.0716 |
| Bayes price-level, 99% sure | 577 | 93% | +112.58 | +2.0% | 1.71 | 1.49 | +102 | +11 | 96% | 0.0603 | 0.0609 |
| Late long-shot fade | 806 | 97% | +106.01 | +1.4% | 2.23 | 1.89 | +34 | +72 | – | – | 0.0297 |
| Late long-shot fade 1-4c | 946 | 100% | +97.45 | +1.0% | 6.85 | 6.39 | +41 | +56 | – | – | 0.0024 |
| Combined: rolling best (past 6 months) | 779 | 96% | +67.43 | +0.9% | 1.14 | 0.77 | +24 | +43 | 94% | 0.0789 | 0.0363 |
| Combined: 3+ strategies agree | 273 | 89% | +60.52 | +2.3% | 1.03 | 1.19 | -2 | +62 | 90% | 0.1085 | 0.0924 |
| Late favorite 50-80c | 33 | 70% | +10.29 | +3.1% | 0.26 | 0.26 | -27 | +37 | – | – | 0.2166 |
| Late favorite 90-97c | 213 | 96% | +7.49 | +0.4% | 0.24 | 0.24 | +32 | -24 | – | – | 0.0409 |
| Late favorite 80-90c | 49 | 88% | +2.68 | +0.6% | 0.12 | 0.12 | +0 | +2 | – | – | 0.1105 |
| Combined: 5+ strategies agree | 49 | 88% | +2.68 | +0.6% | 0.12 | 0.12 | +0 | +2 | – | – | 0.1105 |
| Late fav 80-90c, take profit 10c | 49 | 88% | +1.05 | +0.2% | 0.06 | 0.06 | +0 | +1 | – | – | 0.1105 |
| Late fav 80-90c, stop loss 25c | 49 | 76% | -26.83 | -5.6% | -0.98 | -0.98 | -32 | +6 | – | – | 0.1936 |
| Late fav 80-90c, stop loss 10c | 49 | 61% | -44.17 | -9.2% | -1.73 | -1.73 | -48 | +4 | – | – | 0.2834 |
| Late fav 80-90c, take profit 15c / stop 15c | 49 | 65% | -45.95 | -9.6% | -1.71 | -1.71 | -47 | +1 | – | – | 0.2597 |
| Heavy-volume move (10c, 5x): follow | 841 | 65% | -729.70 | -8.8% | -3.37 | -2.48 | -407 | -323 | – | – | 0.1801 |
| Heavy-volume move: follow | 1389 | 66% | -1059.57 | -7.7% | -3.7 | -3.07 | -684 | -375 | – | – | 0.1735 |
| Heavy-volume move (10c, 5x): fade | 913 | 31% | -1721.54 | -18.3% | -3.7 | -3.64 | -1221 | -501 | – | – | 0.1673 |
| Heavy-volume move: fade | 1476 | 30% | -3445.35 | -22.6% | -5.99 | -5.28 | -2280 | -1165 | – | – | 0.1583 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| Late favorite 90-97c | 175 | +40.94 | +2.4% |
| Bayes price-level, 99% sure | 94 | +26.44 | +2.9% |
| Bayes price-level, 95% sure | 246 | +25.38 | +1.1% |
| Late long-shot fade | 246 | +20.99 | +0.9% |
| Late long-shot fade 1-4c | 155 | +19.08 | +1.2% |
| Combined: rolling best (past 6 months) | 161 | +13.34 | +0.9% |
| Late favorite 80-90c | 42 | -7.30 | -1.8% |
| Combined: 5+ strategies agree | 42 | -7.30 | -1.8% |
| Late fav 80-90c, take profit 10c | 42 | -8.57 | -2.1% |
| Late favorite 50-80c | 28 | -11.52 | -4.1% |
| Late fav 80-90c, stop loss 25c | 42 | -36.81 | -8.9% |
| Combined: 3+ strategies agree | 99 | -41.70 | -4.3% |
| Late fav 80-90c, stop loss 10c | 42 | -54.15 | -13.2% |
| Late fav 80-90c, take profit 15c / stop 15c | 42 | -55.93 | -13.6% |
| Heavy-volume move (10c, 5x): follow | 393 | -362.57 | -9.3% |
| Heavy-volume move: follow | 593 | -604.24 | -10.3% |
| Heavy-volume move (10c, 5x): fade | 442 | -1132.69 | -24.9% |
| Heavy-volume move: fade | 659 | -1933.28 | -28.5% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q1 | sat out | – |
| 2025-Q2 | sat out | – |
| 2025-Q3 | Late long-shot fade | 20.4 |
| 2025-Q4 | Late long-shot fade 1-4c | 14.93 |
| 2026-Q1 | Late long-shot fade 1-4c | 20.13 |
| 2026-Q2 | Late long-shot fade 1-4c | 26.98 |
| 2026-Q3 | Bayes price-level, 99% sure | 2.33 |
| 2026-Q4 | Bayes price-level, 99% sure | 4.19 |

Why: Late favorite 80-90c

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 1 | +1 | 100% |
| Quarter | 2025-Q2 | 15 | +1 | 87% |
| Quarter | 2025-Q3 | 11 | +3 | 91% |
| Quarter | 2025-Q4 | 8 | -11 | 75% |
| Quarter | 2026-Q1 | 7 | -2 | 86% |
| Quarter | 2026-Q2 | 2 | +2 | 100% |
| Quarter | 2026-Q3 | 2 | +3 | 100% |
| Quarter | 2026-Q4 | 3 | +5 | 100% |
| Price paid | 0.70-0.90 | 41 | +5 | 88% |
| Price paid | 0.90-1.01 | 8 | -3 | 88% |
| Model vs market gap | no model | 49 | +3 | 88% |
| Side | yes | 49 | +3 | 88% |

Why: Late long-shot fade 1-4c

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 3 | +0 | 100% |
| Quarter | 2025-Q2 | 10 | +1 | 100% |
| Quarter | 2025-Q3 | 31 | +4 | 100% |
| Quarter | 2025-Q4 | 31 | +4 | 100% |
| Quarter | 2026-Q1 | 127 | +17 | 100% |
| Quarter | 2026-Q2 | 260 | +14 | 99% |
| Quarter | 2026-Q3 | 281 | +33 | 100% |
| Quarter | 2026-Q4 | 203 | +25 | 100% |
| Price paid | 0.90-1.01 | 946 | +97 | 100% |
| Model vs market gap | no model | 946 | +97 | 100% |
| Side | no | 946 | +97 | 100% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 11 | -3 | 91% |
| Quarter | 2025-Q3 | 58 | +11 | 93% |
| Quarter | 2025-Q4 | 84 | +11 | 92% |
| Quarter | 2026-Q1 | 142 | +37 | 95% |
| Quarter | 2026-Q2 | 260 | +24 | 92% |
| Quarter | 2026-Q3 | 246 | +192 | 96% |
| Quarter | 2026-Q4 | 203 | -119 | 85% |
| Price paid | 0.50-0.70 | 3 | -15 | 33% |
| Price paid | 0.70-0.90 | 400 | +101 | 86% |
| Price paid | 0.90-1.01 | 601 | +67 | 96% |
| Model vs market gap | 0.00-0.05 | 474 | +52 | 96% |
| Model vs market gap | 0.05-0.10 | 459 | +54 | 88% |
| Model vs market gap | 0.10-0.20 | 71 | +48 | 87% |
| Side | no | 162 | +7 | 90% |
| Side | yes | 842 | +147 | 92% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 50 | -0 | 96% |
| Quarter | 2025-Q4 | 31 | +4 | 100% |
| Quarter | 2026-Q1 | 127 | +17 | 100% |
| Quarter | 2026-Q2 | 260 | +14 | 99% |
| Quarter | 2026-Q3 | 172 | +133 | 96% |
| Quarter | 2026-Q4 | 139 | -99 | 84% |
| Price paid | 0.70-0.90 | 123 | -10 | 83% |
| Price paid | 0.90-1.01 | 656 | +77 | 98% |
| Model vs market gap | 0.00-0.05 | 152 | +40 | 97% |
| Model vs market gap | 0.05-0.10 | 148 | -25 | 84% |
| Model vs market gap | 0.10-0.20 | 11 | +19 | 91% |
| Model vs market gap | no model | 468 | +34 | 99% |
| Side | no | 521 | +40 | 98% |
| Side | yes | 258 | +27 | 91% |

## Ethereum

616 events, 2025-03-27 to 2026-12-03.

**Verdict:** Bayes price-level, 95% sure: +72 on 52 trades (+14.1% per $ staked, t=1.73), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5, against trend + skip spikes | 452 | 84% | +164.60 | +3.7% | 1.7 | 1.55 | -35 | +199 | 93% | 0.1409 | 0.1356 |
| Time-of-day vol x0.5, skip spikes | 824 | 82% | +139.28 | +1.7% | 1.03 | 0.96 | -33 | +173 | 92% | 0.1543 | 0.1443 |
| Vol x0.5, weekends only | 163 | 83% | +87.55 | +5.5% | 1.1 | 1.36 | +4 | +84 | 92% | 0.1316 | 0.1284 |
| Time-of-day vol x0.5 | 1296 | 81% | +74.14 | +0.6% | 0.44 | 1.08 | -104 | +178 | 92% | 0.1614 | 0.1482 |
| Bayes price-level, 95% sure | 52 | 81% | +72.50 | +14.1% | 1.73 | 1.73 | +54 | +19 | 77% | 0.143 | 0.1534 |
| Market favorite (no model) | 119 | 65% | +72.29 | +6.1% | 0.79 | 0.79 | +93 | -21 | – | – | 0.2058 |
| Vol x0.5, against trend + skip spikes | 522 | 80% | +23.15 | +0.4% | 0.17 | 0.02 | -166 | +189 | 93% | 0.1754 | 0.1589 |
| Vol x0.5, skip spiked markets | 959 | 80% | +16.47 | +0.2% | 0.11 | -0.28 | -212 | +229 | 93% | 0.176 | 0.1586 |
| Bayes: market prior + full vol | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + fat-tail | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Long-shot fade (no model) | 629 | 96% | -12.50 | -0.2% | -0.2 | -0.09 | -85 | +73 | – | – | 0.043 |
| Combined: rolling best (past 6 months) | 283 | 79% | -23.13 | -0.8% | -0.27 | -0.41 | -101 | +77 | 93% | 0.163 | 0.1531 |
| Bayes price-level, 99% sure | 3 | 0% | -29.77 | -100.0% | – | – | -10 | -20 | 72% | 0.5155 | 0.3521 |
| Vol x0.5, against the 24h trend | 733 | 79% | -36.54 | -0.5% | -0.25 | -0.34 | -266 | +229 | 93% | 0.1816 | 0.1627 |
| Vol x0.5, news days only | 83 | 75% | -46.16 | -5.7% | -0.93 | -1.27 | -30 | -17 | 92% | 0.2044 | 0.1751 |
| Vol x0.75 | 437 | 77% | -53.18 | -1.2% | -0.33 | -0.49 | -142 | +89 | 88% | 0.1615 | 0.1478 |
| Vol x0.5, calm market only | 789 | 79% | -66.39 | -0.9% | -0.43 | -0.11 | -229 | +162 | 92% | 0.1775 | 0.1597 |
| Fat-tail (actual past moves) | 378 | 68% | -66.45 | -1.8% | -0.28 | -0.16 | -217 | +150 | 79% | 0.1887 | 0.1736 |
| Full vol + 50% market blend | 109 | 28% | -92.35 | -8.2% | -0.32 | -0.1 | -299 | +207 | 39% | 0.1475 | 0.1345 |
| Vol x0.5, 5c edge | 1772 | 79% | -104.60 | -0.6% | -0.46 | -0.12 | -370 | +265 | 92% | 0.1769 | 0.159 |
| Vol x0.5, busy market only | 698 | 78% | -148.19 | -2.2% | -1.07 | -0.85 | -159 | +11 | 93% | 0.1947 | 0.168 |
| Vol x0.5, skip news days | 1404 | 78% | -168.42 | -1.2% | -0.84 | -0.3 | -397 | +229 | 93% | 0.1844 | 0.1629 |
| Vol x0.5, NO only | 936 | 78% | -175.54 | -1.9% | -1.1 | -1.03 | -231 | +55 | 92% | 0.182 | 0.1612 |
| Vol x0.5, with the 24h trend | 754 | 78% | -178.04 | -2.4% | -1.24 | -1.3 | -115 | -63 | 93% | 0.1894 | 0.1645 |
| Regime-scaled vol x0.5 | 1649 | 79% | -186.99 | -1.2% | -0.88 | -0.07 | -356 | +169 | 93% | 0.1818 | 0.1603 |
| Vol x0.5, skip news in window | 1464 | 78% | -209.74 | -1.5% | -1.02 | -0.57 | -389 | +180 | 93% | 0.1859 | 0.1639 |
| Vol x0.5 (Bitcoin's winner) | 1487 | 78% | -214.58 | -1.5% | -1.04 | -0.67 | -412 | +198 | 93% | 0.1856 | 0.1636 |
| Fat-tail, moves x0.75 | 943 | 73% | -219.43 | -2.4% | -1.17 | -1.32 | -200 | -20 | 87% | 0.2046 | 0.1861 |
| Options vol, NO only | 232 | 29% | -243.22 | -10.2% | -0.59 | -0.33 | -680 | +437 | 43% | 0.1297 | 0.1071 |
| Vol x0.5, weekdays only | 1324 | 78% | -302.13 | -2.3% | -1.55 | -1.24 | -389 | +87 | 93% | 0.1922 | 0.1679 |
| Fat-tail, moves x0.5 | 1784 | 74% | -354.48 | -2.0% | -1.43 | -1.29 | -426 | +71 | 90% | 0.2082 | 0.1817 |
| Options vol x0.85, 5c gap | 463 | 57% | -412.78 | -8.9% | -1.06 | -0.84 | -557 | +144 | 68% | 0.137 | 0.1228 |
| Heavy-volume move (10c, 5x): follow | 423 | 60% | -554.35 | -13.2% | -3.3 | -3.16 | -277 | -278 | – | – | 0.1823 |
| Options vol, 8c gap | 204 | 17% | -607.01 | -28.6% | -1.57 | -1.24 | -747 | +140 | 37% | 0.1342 | 0.0973 |
| Vol x0.5, take profit 10c | 1487 | 81% | -616.52 | -4.2% | -3.46 | -2.89 | -588 | -28 | 93% | 0.1648 | 0.1527 |
| Combined: 5+ strategies agree | 1770 | 74% | -735.52 | -4.2% | -2.16 | -1.69 | -747 | +12 | 87% | 0.178 | 0.1608 |
| Full vol (v1 rule) | 235 | 32% | -738.35 | -30.6% | -2.32 | -1.82 | -809 | +70 | 49% | 0.1314 | 0.1002 |
| Vol x0.5, stop loss 25c | 1487 | 65% | -741.11 | -5.1% | -4.18 | -3.81 | -778 | +37 | 93% | 0.3022 | 0.2353 |
| Heavy-volume move (10c, 5x): fade | 472 | 36% | -816.49 | -16.8% | -2.56 | -2.76 | -191 | -626 | – | – | 0.166 |
| Vol x0.5, take profit 15c / stop 15c | 1487 | 58% | -1001.76 | -6.9% | -7.18 | -6.43 | -871 | -130 | 93% | 0.3673 | 0.2783 |
| Heavy-volume move: fade | 840 | 38% | -1028.96 | -12.0% | -2.36 | -2.79 | -407 | -622 | – | – | 0.1731 |
| Heavy-volume move: follow | 776 | 57% | -1034.31 | -13.3% | -4.04 | -3.68 | -437 | -597 | – | – | 0.1865 |
| Vol x0.5, stop loss 10c | 1487 | 48% | -1079.65 | -7.4% | -7.31 | -6.73 | -978 | -102 | 93% | 0.4507 | 0.3283 |
| Options vol, 5c gap | 408 | 24% | -1256.99 | -29.7% | -2.61 | -2.01 | -1318 | +61 | 40% | 0.1255 | 0.0989 |
| Vol x0.5, limit order | 744 | 57% | -1779.91 | -24.8% | -10.2 | -11.49 | -1148 | -632 | 92% | 0.3582 | 0.2676 |
| Combined: 3+ strategies agree | 2507 | 66% | -1803.06 | -7.3% | -3.26 | -2.48 | -1379 | -424 | 84% | 0.1731 | 0.1588 |
| Vol x0.5, limit order (strict fill) | 723 | 56% | -1831.99 | -26.2% | -10.59 | -11.86 | -1177 | -655 | 92% | 0.3684 | 0.2742 |
| Vol x0.5 5c edge, limit order | 870 | 58% | -2014.07 | -24.0% | -10.66 | -12.13 | -1267 | -748 | 91% | 0.3451 | 0.2624 |
| Kalshi price-spike fade (no model) | 1092 | 31% | -2354.33 | -20.9% | -4.73 | -4.34 | -881 | -1474 | – | – | 0.1706 |

Before 2026-03-13 (fresh test: strategies were picked on later data)

| Strategy | Trades | P&L | Return/$ |
|---|---|---|---|
| Market favorite (no model) | 62 | +78.19 | +12.5% |
| Bayes price-level, 99% sure | 0 | +0.00 | – |
| Bayes: market prior + full vol | 0 | +0.00 | – |
| Bayes: market prior + fat-tail | 0 | +0.00 | – |
| Time-of-day vol x0.5, against trend + skip spikes | 257 | -2.57 | -0.1% |
| Bayes price-level, 95% sure | 8 | -3.04 | -3.9% |
| Vol x0.5, weekends only | 100 | -3.06 | -0.3% |
| Vol x0.5, news days only | 24 | -15.54 | -6.6% |
| Time-of-day vol x0.5, skip spikes | 467 | -49.93 | -1.1% |
| Long-shot fade (no model) | 307 | -88.63 | -3.0% |
| Combined: rolling best (past 6 months) | 157 | -89.49 | -5.8% |
| Time-of-day vol x0.5 | 743 | -103.04 | -1.4% |
| Vol x0.5, with the 24h trend | 468 | -114.09 | -2.5% |
| Vol x0.75 | 252 | -143.32 | -5.8% |
| Vol x0.5, against trend + skip spikes | 311 | -146.47 | -4.8% |
| Vol x0.5, busy market only | 452 | -186.03 | -4.2% |
| Vol x0.5, skip spiked markets | 573 | -192.83 | -3.5% |
| Full vol + 50% market blend | 32 | -197.62 | -60.5% |
| Fat-tail (actual past moves) | 203 | -202.95 | -10.1% |
| Fat-tail, moves x0.75 | 564 | -219.73 | -4.0% |
| Vol x0.5, calm market only | 449 | -229.40 | -5.2% |
| Vol x0.5, against the 24h trend | 433 | -301.34 | -7.1% |
| Vol x0.5, NO only | 613 | -312.80 | -5.2% |
| Heavy-volume move (10c, 5x): follow | 251 | -334.68 | -13.4% |
| Regime-scaled vol x0.5 | 1007 | -353.14 | -3.6% |
| Vol x0.5, 5c edge | 1081 | -353.79 | -3.4% |
| Fat-tail, moves x0.5 | 1066 | -387.84 | -3.7% |
| Vol x0.5, skip news days | 877 | -399.89 | -4.7% |
| Vol x0.5, weekdays only | 801 | -412.37 | -5.3% |
| Heavy-volume move (10c, 5x): fade | 286 | -412.75 | -14.0% |
| Vol x0.5 (Bitcoin's winner) | 901 | -415.43 | -4.7% |
| Vol x0.5, skip news in window | 897 | -428.49 | -4.9% |
| Heavy-volume move: fade | 470 | -459.06 | -9.5% |
| Heavy-volume move: follow | 427 | -504.33 | -11.8% |
| Options vol, NO only | 100 | -511.69 | -50.1% |
| Options vol, 8c gap | 78 | -558.56 | -69.4% |
| Options vol x0.85, 5c gap | 244 | -584.42 | -24.2% |
| Vol x0.5, take profit 10c | 901 | -661.20 | -7.5% |
| Full vol (v1 rule) | 105 | -682.19 | -63.4% |
| Combined: 5+ strategies agree | 1038 | -803.84 | -7.9% |
| Vol x0.5, stop loss 25c | 901 | -829.01 | -9.4% |
| Vol x0.5, take profit 15c / stop 15c | 901 | -972.57 | -11.1% |
| Vol x0.5, stop loss 10c | 901 | -1040.07 | -11.8% |
| Options vol, 5c gap | 169 | -1082.45 | -62.3% |
| Vol x0.5, limit order | 447 | -1307.40 | -30.3% |
| Kalshi price-spike fade (no model) | 678 | -1337.76 | -19.1% |
| Vol x0.5, limit order (strict fill) | 433 | -1341.46 | -32.1% |
| Vol x0.5 5c edge, limit order | 522 | -1444.87 | -28.7% |
| Combined: 3+ strategies agree | 1485 | -1627.94 | -11.1% |

Sweep: vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.3 | 2091 | -136.46 | -0.7% |
| 0.4 | 1856 | -319.65 | -1.8% |
| 0.5 | 1487 | -214.58 | -1.5% |
| 0.6 | 1013 | -247.54 | -2.5% |
| 0.75 | 437 | -53.18 | -1.2% |
| 1.0 | 235 | -738.35 | -30.6% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 1759 | -29.80 | -0.2% |
| 0.5 | 1296 | +74.14 | +0.6% |
| 0.6 | 732 | -114.84 | -1.6% |
| 0.75 | 249 | -144.80 | -5.9% |
| 1.0 | 258 | -862.96 | -32.1% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2042 | -179.43 | -0.9% |
| 0.5 | 1784 | -354.48 | -2.0% |
| 0.6 | 1447 | -159.60 | -1.1% |
| 0.75 | 943 | -219.43 | -2.4% |
| 0.9 | 553 | -241.87 | -4.5% |
| 1.0 | 378 | -66.45 | -1.8% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1400 | -410.13 | -3.0% |
| 0.7 | 920 | -372.43 | -4.1% |
| 0.8 | 558 | -423.01 | -7.6% |
| 0.9 | 401 | -734.84 | -18.1% |
| 1.0 | 408 | -1256.99 | -29.7% |
| 1.1 | 546 | -2598.42 | -45.5% |

Rolling best: which strategy it picked each quarter

| Quarter | Picked | Past t |
|---|---|---|
| 2025-Q1 | sat out | – |
| 2025-Q2 | sat out | – |
| 2025-Q3 | Time-of-day vol x0.5, against trend + skip spikes | 1.99 |
| 2025-Q4 | Time-of-day vol x0.5, against trend + skip spikes | 0.7 |
| 2026-Q1 | sat out | – |
| 2026-Q2 | Market favorite (no model) | 0.89 |
| 2026-Q3 | Time-of-day vol x0.5, against trend + skip spikes | 2.27 |
| 2026-Q4 | Time-of-day vol x0.5, against trend + skip spikes | 2.97 |

Why: Kalshi price-spike fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 4 | +5 | 50% |
| Quarter | 2025-Q2 | 109 | -38 | 34% |
| Quarter | 2025-Q3 | 206 | -419 | 29% |
| Quarter | 2025-Q4 | 221 | -457 | 28% |
| Quarter | 2026-Q1 | 171 | -545 | 28% |
| Quarter | 2026-Q2 | 129 | -151 | 36% |
| Quarter | 2026-Q3 | 147 | -445 | 32% |
| Quarter | 2026-Q4 | 105 | -304 | 30% |
| Price paid | 0.10-0.30 | 545 | -2079 | 13% |
| Price paid | 0.30-0.50 | 307 | -286 | 36% |
| Price paid | 0.50-0.70 | 186 | +11 | 60% |
| Price paid | 0.70-0.90 | 54 | -1 | 76% |
| Model vs market gap | no model | 1092 | -2354 | 31% |
| Side | no | 505 | -1254 | 34% |
| Side | yes | 587 | -1101 | 28% |

Why: Time-of-day vol x0.5, against trend + skip spikes

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 2 | +4 | 100% |
| Quarter | 2025-Q2 | 43 | +50 | 88% |
| Quarter | 2025-Q3 | 76 | -4 | 80% |
| Quarter | 2025-Q4 | 81 | -86 | 73% |
| Quarter | 2026-Q1 | 75 | +45 | 87% |
| Quarter | 2026-Q2 | 75 | +74 | 88% |
| Quarter | 2026-Q3 | 46 | +64 | 94% |
| Quarter | 2026-Q4 | 54 | +18 | 83% |
| Price paid | 0.50-0.70 | 40 | +59 | 78% |
| Price paid | 0.70-0.90 | 392 | +107 | 84% |
| Price paid | 0.90-1.01 | 20 | -1 | 90% |
| Model vs market gap | 0.05-0.10 | 8 | +9 | 100% |
| Model vs market gap | 0.10-0.20 | 405 | +156 | 84% |
| Model vs market gap | 0.20-0.35 | 38 | -5 | 74% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 218 | +152 | 87% |
| Side | yes | 234 | +12 | 81% |

Why: Time-of-day vol x0.5

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 6 | +2 | 83% |
| Quarter | 2025-Q2 | 110 | +16 | 82% |
| Quarter | 2025-Q3 | 218 | -58 | 78% |
| Quarter | 2025-Q4 | 247 | -116 | 76% |
| Quarter | 2026-Q1 | 220 | +81 | 84% |
| Quarter | 2026-Q2 | 208 | +40 | 81% |
| Quarter | 2026-Q3 | 122 | +97 | 88% |
| Quarter | 2026-Q4 | 165 | +12 | 80% |
| Price paid | 0.10-0.30 | 4 | -42 | 0% |
| Price paid | 0.50-0.70 | 152 | -10 | 66% |
| Price paid | 0.70-0.90 | 1097 | +104 | 82% |
| Price paid | 0.90-1.01 | 43 | +22 | 95% |
| Model vs market gap | 0.05-0.10 | 18 | -11 | 83% |
| Model vs market gap | 0.10-0.20 | 1142 | +130 | 82% |
| Model vs market gap | 0.20-0.35 | 135 | -49 | 71% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 651 | +8 | 80% |
| Side | yes | 645 | +66 | 81% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 2 | +2 | 100% |
| Quarter | 2025-Q3 | 5 | +5 | 100% |
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q2 | 12 | +24 | 75% |
| Quarter | 2026-Q3 | 17 | +29 | 76% |
| Quarter | 2026-Q4 | 15 | +23 | 87% |
| Price paid | 0.50-0.70 | 35 | +44 | 71% |
| Price paid | 0.70-0.90 | 10 | +22 | 100% |
| Price paid | 0.90-1.01 | 7 | +7 | 100% |
| Model vs market gap | 0.05-0.10 | 30 | +70 | 93% |
| Model vs market gap | 0.10-0.20 | 22 | +2 | 64% |
| Side | no | 2 | -9 | 50% |
| Side | yes | 50 | +81 | 82% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 76 | -4 | 80% |
| Quarter | 2025-Q4 | 81 | -86 | 73% |
| Quarter | 2026-Q2 | 26 | -16 | 62% |
| Quarter | 2026-Q3 | 46 | +64 | 94% |
| Quarter | 2026-Q4 | 54 | +18 | 83% |
| Price paid | 0.30-0.50 | 3 | -5 | 33% |
| Price paid | 0.50-0.70 | 34 | -35 | 59% |
| Price paid | 0.70-0.90 | 232 | +13 | 82% |
| Price paid | 0.90-1.01 | 14 | +3 | 93% |
| Model vs market gap | 0.05-0.10 | 7 | +8 | 100% |
| Model vs market gap | 0.10-0.20 | 227 | +2 | 82% |
| Model vs market gap | 0.20-0.35 | 23 | -17 | 70% |
| Model vs market gap | no model | 26 | -16 | 62% |
| Side | no | 123 | +88 | 88% |
| Side | yes | 160 | -111 | 72% |
