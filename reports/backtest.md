# Backtest (2026-12-11)

Flat $10 per trade at the ask plus Kalshi fees, held to settlement. Prices are real hourly Kalshi quotes. Forecasts are archived NWS-blend (NBM) runs 1-2 days old. Bias/sigma learned only from earlier days.

## Live paper books vs backtest

| Book | Settled | Open | Live P&L | Live return/$ | Backtest rule | Backtest return/$ |
|---|---|---|---|---|---|---|
| bitcoin | 64 | 2 | +41.40 | +6.6% | c_vol50 | +0.7% |
| bitcoin_tod | 63 | 2 | +34.56 | +5.6% | s_combo_tod | +2.8% |
| ethereum | 62 | 2 | +21.10 | +3.5% | a_vol50 | -1.3% |
| ethereum_tod | 62 | 2 | +4.86 | +0.8% | s_combo_tod | +1.8% |
| weather_high | 351 | 23 | -30.14 | -0.9% | fade | +0.1% |
| weather_low | 222 | 17 | -52.13 | -2.4% | fade | +0.3% |

Live numbers need ~100 settled trades before they mean much.

## Weather: daily highs

3926 events, 2025-03-21 to 2026-12-09.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Kalshi price-spike fade (no model) (+138 on 502 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 502 | 45% | +137.92 | +2.7% | 0.44 | 0.24 | -155 | +293 | – | – | 0.1959 |
| Long-shot fade (no model) | 5165 | 96% | +54.13 | +0.1% | 0.36 | 0.4 | +69 | -15 | – | – | 0.0431 |
| Bayes: market prior + forecast | 2 | 50% | -4.85 | -24.4% | -0.29 | -0.29 | -10 | +5 | 74% | 0.3459 | 0.3305 |
| Market favorite YES (no model) | 4858 | 51% | -93.65 | -0.2% | -0.14 | -0.14 | -159 | +65 | – | – | 0.2428 |
| Bayes price-level, 99% sure | 1315 | 91% | -177.76 | -1.4% | -1.64 | -1.67 | -53 | -125 | 94% | 0.0787 | 0.0774 |
| Heavy-volume move (10c, 5x): fade | 328 | 48% | -241.58 | -7.3% | -1.0 | -0.72 | -181 | -61 | – | – | 0.1846 |
| Combined: rolling best (past 6 months) | 2947 | 93% | -243.33 | -0.9% | -1.48 | -1.67 | +79 | -322 | – | – | 0.0496 |
| Bayes price-level, 95% sure | 2283 | 88% | -351.30 | -1.6% | -2.01 | -1.91 | -185 | -166 | 91% | 0.0958 | 0.0943 |
| Heavy-volume move (10c, 5x): follow | 310 | 49% | -404.30 | -12.9% | -2.11 | -2.01 | -287 | -117 | – | – | 0.195 |
| Long-shot fade, limit order | 2946 | 92% | -486.84 | -1.8% | -3.3 | -3.33 | -202 | -285 | – | – | 0.0728 |
| Combined: 5+ strategies agree | 5272 | 50% | -961.67 | -1.8% | -1.2 | -0.76 | -267 | -694 | 60% | 0.2191 | 0.2359 |
| Heavy-volume move: fade | 1594 | 48% | -1132.67 | -7.0% | -2.14 | -2.53 | -961 | -172 | – | – | 0.1882 |
| Heavy-volume move: follow | 1561 | 50% | -1673.95 | -10.6% | -3.72 | -3.54 | -841 | -833 | – | – | 0.1923 |
| Favorite, stop loss 25c | 4858 | 42% | -2517.27 | -5.1% | -3.93 | -3.93 | -2170 | -347 | – | – | 0.2421 |
| Favorite, take profit 10c | 4858 | 70% | -3730.36 | -7.6% | -8.4 | -8.4 | -2351 | -1379 | – | – | 0.2604 |
| Forecast bracket YES | 852 | 10% | -4068.64 | -45.4% | -7.06 | -7.06 | -1967 | -2101 | 33% | 0.1452 | 0.0889 |
| Favorite, stop loss 10c | 4858 | 28% | -4477.63 | -9.1% | -9.11 | -9.11 | -2981 | -1496 | – | – | 0.2383 |
| Favorite, take profit 15c / stop 15c | 4858 | 47% | -5641.00 | -11.5% | -15.37 | -15.37 | -3819 | -1822 | – | – | 0.2516 |
| Market favorite, limit order | 3969 | 40% | -6472.54 | -16.5% | -9.82 | -9.82 | -4427 | -2045 | – | – | 0.2369 |
| v2 + disagreement cap | 3574 | 34% | -8934.46 | -24.4% | -8.01 | -7.1 | -4728 | -4206 | 54% | 0.2004 | 0.1575 |
| v2 + 50% market blend | 4042 | 31% | -9990.84 | -24.1% | -8.57 | -7.37 | -5211 | -4780 | 47% | 0.1916 | 0.1665 |
| v1 (what we ran live) | 4971 | 34% | -10039.61 | -19.7% | -7.82 | -7.14 | -5269 | -4771 | 63% | 0.2628 | 0.1664 |
| v2 calibrated | 4544 | 33% | -10781.76 | -23.1% | -8.86 | -7.82 | -5861 | -4921 | 58% | 0.2458 | 0.1688 |
| Combined: 3+ strategies agree | 10244 | 46% | -11125.74 | -10.7% | -7.91 | -5.84 | -4607 | -6519 | 62% | 0.2712 | 0.1933 |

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
| 0.6 | 4526 | -10079.43 | -21.8% |
| 0.8 | 4382 | -10457.37 | -23.2% |
| 1.0 | 4544 | -10781.76 | -23.1% |
| 1.25 | 4807 | -9357.79 | -19.0% |
| 1.5 | 4971 | -8484.18 | -16.7% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 5520 | -12297.76 | -21.7% |
| blend 0.0, edge 0.05 | 5175 | -11653.07 | -21.9% |
| blend 0.0, edge 0.08 | 4544 | -10781.76 | -23.1% |
| blend 0.25, edge 0.03 | 5227 | -12081.27 | -22.5% |
| blend 0.25, edge 0.05 | 4692 | -11143.53 | -23.1% |
| blend 0.25, edge 0.08 | 3715 | -9659.16 | -25.3% |
| blend 0.5, edge 0.03 | 4515 | -10959.84 | -23.6% |
| blend 0.5, edge 0.05 | 3529 | -9125.90 | -25.2% |
| blend 0.5, edge 0.08 | 2189 | -5203.63 | -23.1% |
| blend 0.75, edge 0.03 | 2179 | -5781.81 | -25.7% |
| blend 0.75, edge 0.05 | 969 | -2246.64 | -22.4% |
| blend 0.75, edge 0.08 | 254 | -612.87 | -23.2% |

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
| Quarter | 2026-Q4 | 1229 | -2832 | 33% |
| Price paid | 0.00-0.10 | 906 | -3577 | 4% |
| Price paid | 0.10-0.30 | 940 | -4053 | 11% |
| Price paid | 0.30-0.50 | 1011 | -1542 | 36% |
| Price paid | 0.50-0.70 | 1342 | -1396 | 54% |
| Price paid | 0.70-0.90 | 344 | -204 | 72% |
| Price paid | 0.90-1.01 | 1 | -10 | 0% |
| Model vs market gap | 0.05-0.10 | 64 | -23 | 17% |
| Model vs market gap | 0.10-0.20 | 2238 | -6006 | 32% |
| Model vs market gap | 0.20-0.35 | 1758 | -3831 | 35% |
| Model vs market gap | 0.35-1.01 | 484 | -921 | 30% |
| Side | no | 2792 | -3392 | 48% |
| Side | yes | 1752 | -7389 | 8% |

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
| Quarter | 2026-Q4 | 52 | -69 | 46% |
| Price paid | 0.10-0.30 | 178 | -55 | 20% |
| Price paid | 0.30-0.50 | 135 | +15 | 42% |
| Price paid | 0.50-0.70 | 147 | +177 | 69% |
| Price paid | 0.70-0.90 | 42 | +0 | 76% |
| Model vs market gap | no model | 502 | +138 | 45% |
| Side | no | 292 | +112 | 58% |
| Side | yes | 210 | +26 | 26% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 37 | -76 | 60% |
| Quarter | 2025-Q3 | 211 | +7 | 95% |
| Quarter | 2025-Q4 | 159 | -19 | 91% |
| Quarter | 2026-Q1 | 484 | -129 | 87% |
| Quarter | 2026-Q2 | 530 | -94 | 88% |
| Quarter | 2026-Q3 | 538 | -33 | 89% |
| Quarter | 2026-Q4 | 324 | -7 | 87% |
| Price paid | 0.30-0.50 | 21 | -85 | 29% |
| Price paid | 0.50-0.70 | 46 | +4 | 52% |
| Price paid | 0.70-0.90 | 701 | -155 | 82% |
| Price paid | 0.90-1.01 | 1515 | -115 | 93% |
| Model vs market gap | 0.00-0.05 | 2038 | -175 | 90% |
| Model vs market gap | 0.05-0.10 | 224 | -92 | 76% |
| Model vs market gap | 0.10-0.20 | 21 | -85 | 29% |
| Side | no | 2214 | -250 | 90% |
| Side | yes | 69 | -101 | 44% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 544 | +57 | 96% |
| Quarter | 2025-Q4 | 268 | -37 | 94% |
| Quarter | 2026-Q1 | 968 | +74 | 96% |
| Quarter | 2026-Q2 | 1056 | -99 | 94% |
| Quarter | 2026-Q3 | 59 | -169 | 41% |
| Quarter | 2026-Q4 | 52 | -69 | 46% |
| Price paid | 0.10-0.30 | 30 | -267 | 3% |
| Price paid | 0.30-0.50 | 25 | +66 | 52% |
| Price paid | 0.50-0.70 | 42 | -13 | 60% |
| Price paid | 0.70-0.90 | 14 | -24 | 64% |
| Price paid | 0.90-1.01 | 2836 | -6 | 95% |
| Model vs market gap | no model | 2947 | -243 | 93% |
| Side | no | 2906 | -19 | 94% |
| Side | yes | 41 | -224 | 20% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 271 | +1.74 | 3.29 |
| Austin | same day 8am | 273 | +1.46 | 2.9 |
| Chicago | day before 10am | 271 | +1.48 | 3.36 |
| Chicago | same day 8am | 269 | +1.28 | 2.79 |
| Denver | day before 10am | 272 | +1.82 | 3.42 |
| Denver | same day 8am | 268 | +1.68 | 2.95 |
| Los Angeles | day before 10am | 270 | +2.22 | 3.73 |
| Los Angeles | same day 8am | 272 | +2.20 | 3.47 |
| Miami | same day 8am | 272 | +1.95 | 2.59 |
| New York | same day 8am | 269 | -0.10 | 2.47 |
| Philadelphia | same day 8am | 268 | +1.71 | 2.84 |

## Weather: daily lows

2410 events, 2025-12-13 to 2026-12-09.

**Verdict:** Combined: rolling best (past 6 months): +278 on 1650 trades (+1.7% per $ staked, t=0.95), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 157 | 54% | +302.09 | +19.0% | 1.57 | 1.39 | -59 | +361 | – | – | 0.214 |
| Combined: rolling best (past 6 months) | 1650 | 78% | +278.22 | +1.7% | 0.95 | 0.97 | +157 | +122 | – | – | 0.1235 |
| Long-shot fade (no model) | 3345 | 96% | +90.53 | +0.3% | 0.81 | 0.92 | +92 | -2 | – | – | 0.037 |
| Heavy-volume move: follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move: fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + forecast | 1 | 0% | -10.25 | -100.0% | – | – | +0 | -10 | 49% | 0.2401 | 0.16 |
| Bayes price-level, 95% sure | 402 | 94% | -16.62 | -0.4% | -0.32 | -0.27 | -37 | +21 | 96% | 0.0569 | 0.0569 |
| Bayes price-level, 99% sure | 232 | 94% | -19.75 | -0.9% | -0.56 | -0.49 | -17 | -3 | 96% | 0.0535 | 0.0533 |
| Long-shot fade, limit order | 1761 | 93% | -230.30 | -1.4% | -2.09 | -1.77 | -65 | -165 | – | – | 0.0675 |
| Combined: 5+ strategies agree | 2353 | 46% | -470.33 | -2.0% | -0.87 | -0.97 | +520 | -990 | 55% | 0.2278 | 0.2378 |
| Market favorite YES (no model) | 2281 | 47% | -644.35 | -2.8% | -1.27 | -1.27 | +409 | -1053 | – | – | 0.2402 |
| Forecast bracket YES | 603 | 15% | -1873.05 | -29.6% | -3.83 | -3.83 | -1123 | -750 | 35% | 0.1621 | 0.1208 |
| Favorite, take profit 10c | 2281 | 62% | -2950.22 | -12.7% | -8.4 | -8.4 | -1180 | -1771 | – | – | 0.2661 |
| Market favorite, limit order | 1889 | 36% | -3260.13 | -17.4% | -6.61 | -6.61 | -937 | -2323 | – | – | 0.2269 |
| v2 + 50% market blend | 2083 | 30% | -4536.50 | -21.1% | -4.8 | -4.39 | -1339 | -3198 | 41% | 0.1586 | 0.1426 |
| Favorite, stop loss 25c | 2281 | 28% | -5755.06 | -24.9% | -13.51 | -13.51 | -2305 | -3450 | – | – | 0.2291 |
| Favorite, stop loss 10c | 2281 | 14% | -6190.88 | -26.7% | -21.51 | -21.51 | -3081 | -3110 | – | – | 0.2171 |
| v2 calibrated | 2871 | 31% | -6508.08 | -22.1% | -6.27 | -5.8 | -2109 | -4399 | 53% | 0.2005 | 0.1488 |
| v2 + disagreement cap | 2488 | 32% | -6629.79 | -25.9% | -7.18 | -7.38 | -2516 | -4113 | 50% | 0.176 | 0.1424 |
| Favorite, take profit 15c / stop 15c | 2281 | 28% | -6942.71 | -30.0% | -28.82 | -28.82 | -3518 | -3425 | – | – | 0.2353 |
| Combined: 3+ strategies agree | 4913 | 41% | -6981.39 | -13.9% | -6.53 | -5.64 | -2355 | -4626 | 57% | 0.2336 | 0.1847 |
| v1 (what we ran live) | 4161 | 32% | -11762.28 | -27.5% | -10.4 | -9.28 | -4523 | -7239 | 58% | 0.2268 | 0.1478 |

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
| 0.6 | 3654 | -5853.32 | -15.7% |
| 0.8 | 2928 | -5643.50 | -18.8% |
| 1.0 | 2871 | -6508.08 | -22.1% |
| 1.25 | 3325 | -7996.98 | -23.4% |
| 1.5 | 3881 | -9798.51 | -24.6% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 4380 | -10334.66 | -23.0% |
| blend 0.0, edge 0.05 | 3767 | -9223.94 | -23.8% |
| blend 0.0, edge 0.08 | 2871 | -6508.08 | -22.1% |
| blend 0.25, edge 0.03 | 3760 | -9191.63 | -23.8% |
| blend 0.25, edge 0.05 | 2956 | -6609.11 | -21.7% |
| blend 0.25, edge 0.08 | 1931 | -4387.32 | -22.1% |
| blend 0.5, edge 0.03 | 2590 | -5806.47 | -21.8% |
| blend 0.5, edge 0.05 | 1680 | -3840.81 | -22.1% |
| blend 0.5, edge 0.08 | 820 | -1026.25 | -12.1% |
| blend 0.75, edge 0.03 | 699 | -1171.36 | -16.2% |
| blend 0.75, edge 0.05 | 276 | -780.63 | -27.2% |
| blend 0.75, edge 0.08 | 59 | -416.30 | -67.7% |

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
| Quarter | 2026-Q4 | 656 | -1382 | 31% |
| Price paid | 0.00-0.10 | 610 | -2442 | 5% |
| Price paid | 0.10-0.30 | 888 | -2850 | 12% |
| Price paid | 0.30-0.50 | 345 | -686 | 35% |
| Price paid | 0.50-0.70 | 705 | -400 | 58% |
| Price paid | 0.70-0.90 | 322 | -131 | 74% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 37 | +39 | 22% |
| Model vs market gap | 0.10-0.20 | 1771 | -4930 | 31% |
| Model vs market gap | 0.20-0.35 | 884 | -913 | 35% |
| Model vs market gap | 0.35-1.01 | 179 | -704 | 24% |
| Side | no | 1354 | -1168 | 55% |
| Side | yes | 1517 | -5340 | 10% |

Why: Kalshi price-spike fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q1 | 34 | -22 | 41% |
| Quarter | 2026-Q2 | 53 | +65 | 53% |
| Quarter | 2026-Q3 | 58 | +211 | 60% |
| Quarter | 2026-Q4 | 11 | +58 | 73% |
| Price paid | 0.10-0.30 | 46 | +145 | 26% |
| Price paid | 0.30-0.50 | 32 | +84 | 50% |
| Price paid | 0.50-0.70 | 54 | +32 | 65% |
| Price paid | 0.70-0.90 | 25 | +41 | 88% |
| Model vs market gap | no model | 157 | +302 | 54% |
| Side | no | 97 | +62 | 65% |
| Side | yes | 60 | +240 | 37% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 98 | -13 | 94% |
| Quarter | 2026-Q3 | 195 | +19 | 95% |
| Quarter | 2026-Q4 | 109 | -23 | 91% |
| Price paid | 0.50-0.70 | 2 | -5 | 50% |
| Price paid | 0.70-0.90 | 16 | +18 | 81% |
| Price paid | 0.90-1.01 | 384 | -30 | 94% |
| Model vs market gap | 0.00-0.05 | 317 | +9 | 96% |
| Model vs market gap | 0.05-0.10 | 67 | -38 | 90% |
| Model vs market gap | 0.10-0.20 | 18 | +13 | 78% |
| Side | no | 384 | -30 | 94% |
| Side | yes | 18 | +13 | 78% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 663 | +232 | 51% |
| Quarter | 2026-Q3 | 976 | -12 | 96% |
| Quarter | 2026-Q4 | 11 | +58 | 73% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 448 | +403 | 48% |
| Price paid | 0.50-0.70 | 208 | -108 | 56% |
| Price paid | 0.70-0.90 | 16 | +16 | 81% |
| Price paid | 0.90-1.01 | 976 | -12 | 96% |
| Model vs market gap | no model | 1650 | +278 | 78% |
| Side | no | 981 | +33 | 96% |
| Side | yes | 669 | +245 | 51% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 271 | -2.81 | 4.31 |
| Austin | day before 8pm | 273 | -2.81 | 4.08 |
| Chicago | day before 10am | 271 | -1.53 | 2.94 |
| Chicago | day before 8pm | 273 | -1.35 | 2.59 |
| Denver | day before 10am | 272 | -4.04 | 5.33 |
| Denver | day before 8pm | 273 | -3.86 | 5.11 |
| Los Angeles | day before 10am | 271 | +0.35 | 1.75 |
| Los Angeles | day before 8pm | 273 | +0.44 | 1.65 |
| Miami | day before 8pm | 271 | -0.93 | 2.32 |
| New York | day before 8pm | 273 | -1.43 | 2.7 |
| Philadelphia | day before 8pm | 273 | +0.45 | 2.2 |

## Crypto: Bitcoin 5pm price

628 events, 2025-03-22 to 2026-12-10.

**Verdict:** Vol x0.5, weekends only: +186 on 256 trades (+7.4% per $ staked, t=2.51), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5 | 1634 | 80% | +329.41 | +2.1% | 1.59 | 1.8 | -79 | +408 | 92% | 0.1739 | 0.1593 |
| Time-of-day vol x0.5, skip spikes | 1010 | 81% | +276.20 | +2.8% | 1.76 | 1.69 | -97 | +373 | 92% | 0.1644 | 0.1538 |
| Time-of-day vol x0.5, against trend + skip spikes | 528 | 82% | +198.06 | +3.9% | 1.78 | 1.75 | -106 | +304 | 92% | 0.1553 | 0.1476 |
| Regime-scaled vol x0.5 | 2037 | 78% | +187.72 | +0.9% | 0.8 | 0.78 | -226 | +414 | 93% | 0.1894 | 0.1674 |
| Vol x0.5, weekends only | 256 | 84% | +185.60 | +7.4% | 2.51 | 2.38 | +48 | +138 | 91% | 0.1241 | 0.1276 |
| Combined: rolling best (past 6 months) | 378 | 82% | +177.46 | +4.8% | 1.86 | 0.93 | +5 | +172 | 92% | 0.1585 | 0.1489 |
| Bayes price-level, 95% sure | 733 | 92% | +165.72 | +2.4% | 2.06 | 1.33 | +16 | +150 | 93% | 0.0736 | 0.0747 |
| Vol x0.5, skip spiked markets | 1140 | 79% | +160.16 | +1.4% | 0.91 | 1.09 | -165 | +325 | 93% | 0.1823 | 0.1626 |
| Vol x0.5, against the 24h trend | 865 | 79% | +149.52 | +1.8% | 0.96 | 1.19 | -190 | +339 | 93% | 0.1814 | 0.1626 |
| Vol x0.5, calm market only | 1072 | 80% | +139.96 | +1.3% | 0.84 | 0.99 | -91 | +231 | 92% | 0.1753 | 0.1592 |
| Vol x0.5 | 1866 | 78% | +121.81 | +0.7% | 0.53 | 0.65 | -276 | +398 | 93% | 0.1898 | 0.1669 |
| Vol x0.5, against trend + skip spikes | 599 | 80% | +103.23 | +1.8% | 0.82 | 0.88 | -63 | +166 | 93% | 0.1756 | 0.1579 |
| Vol x0.5, skip news in window | 1838 | 78% | +102.21 | +0.6% | 0.45 | 0.57 | -315 | +417 | 93% | 0.1902 | 0.167 |
| Long-shot fade (no model) | 1362 | 96% | +98.37 | +0.8% | 1.46 | 1.37 | -35 | +133 | – | – | 0.0335 |
| Bayes price-level, 99% sure | 382 | 92% | +88.73 | +2.4% | 1.52 | 1.53 | +58 | +30 | 93% | 0.0749 | 0.0763 |
| Vol x0.5, skip news days | 1749 | 78% | +63.60 | +0.4% | 0.28 | 0.41 | -295 | +358 | 93% | 0.1908 | 0.1669 |
| Vol x0.5, news days only | 117 | 80% | +58.21 | +5.1% | 1.02 | 0.99 | +6 | +52 | 93% | 0.1748 | 0.1665 |
| Bayes: market prior + full vol | 3 | 67% | -6.07 | -20.9% | -0.53 | -0.69 | +2 | -8 | 92% | 0.2927 | 0.2732 |
| Fat-tail, moves x0.5 | 1965 | 73% | -17.42 | -0.1% | -0.08 | -0.18 | -194 | +177 | 90% | 0.2247 | 0.1959 |
| Vol x0.5, busy market only | 794 | 76% | -18.15 | -0.2% | -0.12 | -0.12 | -203 | +185 | 93% | 0.2094 | 0.1772 |
| Vol x0.5, with the 24h trend | 1001 | 77% | -27.71 | -0.3% | -0.14 | -0.55 | -141 | +114 | 93% | 0.1971 | 0.1705 |
| Vol x0.5, weekdays only | 1610 | 77% | -63.79 | -0.4% | -0.31 | -0.29 | -325 | +261 | 93% | 0.2003 | 0.1731 |
| Bayes: market prior + fat-tail | 32 | 53% | -94.62 | -30.0% | -2.53 | -1.9 | -45 | -50 | 82% | 0.3273 | 0.2762 |
| Fat-tail, moves x0.75 | 1275 | 72% | -143.51 | -1.1% | -0.62 | -0.55 | -216 | +72 | 86% | 0.2105 | 0.1912 |
| Vol x0.5, stop loss 25c | 1866 | 65% | -416.11 | -2.3% | -2.2 | -2.34 | -734 | +318 | 93% | 0.3042 | 0.233 |
| Vol x0.75 | 859 | 73% | -474.59 | -5.6% | -2.09 | -2.39 | -333 | -142 | 86% | 0.1725 | 0.1541 |
| Heavy-volume move: follow | 1297 | 63% | -687.77 | -5.3% | -2.09 | -1.48 | -617 | -71 | – | – | 0.1815 |
| Vol x0.5, take profit 10c | 1866 | 81% | -696.05 | -3.8% | -3.51 | -3.11 | -663 | -33 | 93% | 0.1647 | 0.1542 |
| Fat-tail (actual past moves) | 723 | 61% | -780.38 | -10.8% | -2.69 | -2.41 | -605 | -176 | 75% | 0.1997 | 0.1779 |
| Heavy-volume move (10c, 5x): follow | 762 | 61% | -835.40 | -11.0% | -3.75 | -2.78 | -515 | -320 | – | – | 0.1806 |
| Combined: 5+ strategies agree | 2379 | 71% | -999.29 | -4.3% | -2.32 | -3.2 | -1028 | +29 | 85% | 0.1765 | 0.1568 |
| Vol x0.5, stop loss 10c | 1866 | 47% | -1047.18 | -5.7% | -6.73 | -6.72 | -1086 | +39 | 93% | 0.4569 | 0.3228 |
| Options vol x0.85, 5c gap | 879 | 57% | -1089.22 | -12.4% | -2.62 | -2.44 | -891 | -198 | 67% | 0.1239 | 0.1133 |
| Vol x0.5, take profit 15c / stop 15c | 1866 | 58% | -1111.53 | -6.1% | -7.34 | -7.48 | -1115 | +4 | 93% | 0.3691 | 0.2733 |
| v1 + 50% market blend | 317 | 35% | -1131.11 | -34.9% | -4.09 | -3.84 | -659 | -472 | 46% | 0.1198 | 0.108 |
| v1 (what we ran live) | 490 | 41% | -1395.77 | -28.0% | -3.93 | -3.56 | -942 | -453 | 56% | 0.1306 | 0.1033 |
| Options vol, 8c gap | 441 | 25% | -1407.37 | -30.8% | -3.31 | -2.64 | -1161 | -246 | 41% | 0.1173 | 0.0899 |
| Heavy-volume move (10c, 5x): fade | 809 | 36% | -1460.10 | -17.6% | -3.61 | -3.55 | -621 | -839 | – | – | 0.1715 |
| Options vol, NO only | 638 | 34% | -1681.89 | -25.7% | -3.52 | -3.17 | -1196 | -486 | 47% | 0.1244 | 0.105 |
| Vol x0.5, limit order | 1004 | 60% | -1830.88 | -18.9% | -8.95 | -9.32 | -1186 | -645 | 93% | 0.3443 | 0.254 |
| Vol x0.5, limit order (strict fill) | 966 | 58% | -1954.12 | -20.9% | -9.68 | -9.84 | -1239 | -715 | 92% | 0.3576 | 0.2615 |
| Vol x0.5 5c edge, limit order | 1100 | 60% | -2062.35 | -19.4% | -9.61 | -9.97 | -1295 | -768 | 92% | 0.3351 | 0.2496 |
| Options vol, 5c gap | 732 | 34% | -2123.62 | -28.2% | -4.41 | -4.35 | -1335 | -789 | 47% | 0.1144 | 0.0948 |
| Heavy-volume move: fade | 1350 | 35% | -2477.55 | -17.9% | -4.6 | -4.6 | -958 | -1519 | – | – | 0.1745 |
| Combined: 3+ strategies agree | 3517 | 66% | -2680.79 | -7.7% | -4.61 | -5.03 | -1984 | -697 | 83% | 0.1741 | 0.155 |
| Kalshi price-spike fade (no model) | 1310 | 30% | -3342.97 | -24.7% | -6.14 | -5.59 | -1593 | -1750 | – | – | 0.1513 |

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
| 0.4 | 2071 | +76.21 | +0.4% |
| 0.5 | 1866 | +121.81 | +0.7% |
| 0.6 | 1488 | -203.29 | -1.4% |
| 0.75 | 859 | -474.59 | -5.6% |
| 1.0 | 490 | -1395.77 | -28.0% |
| 1.25 | 582 | -2460.84 | -40.5% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1683 | -162.74 | -1.0% |
| 0.7 | 1366 | -698.64 | -5.2% |
| 0.8 | 1019 | -786.69 | -7.8% |
| 0.9 | 805 | -1511.97 | -18.6% |
| 1.0 | 732 | -2123.62 | -28.2% |
| 1.1 | 801 | -3006.54 | -36.1% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2059 | +102.06 | +0.5% |
| 0.5 | 1634 | +329.41 | +2.1% |
| 0.6 | 1114 | +318.96 | +2.9% |
| 0.75 | 488 | -6.81 | -0.1% |
| 1.0 | 357 | -1007.40 | -27.5% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2163 | -2.80 | -0.0% |
| 0.5 | 1965 | -17.42 | -0.1% |
| 0.6 | 1720 | +41.92 | +0.2% |
| 0.75 | 1275 | -143.51 | -1.1% |
| 0.9 | 888 | -569.60 | -6.5% |
| 1.0 | 723 | -780.38 | -10.8% |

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
| 2026-Q4 | 140 | 1.367 |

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
| Quarter | 2026-Q4 | 89 | +79 | 54% |
| Price paid | 0.00-0.10 | 66 | -424 | 3% |
| Price paid | 0.10-0.30 | 197 | -1006 | 8% |
| Price paid | 0.30-0.50 | 3 | -9 | 33% |
| Price paid | 0.50-0.70 | 16 | +8 | 69% |
| Price paid | 0.70-0.90 | 207 | +34 | 82% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 23 | +180 | 56% |
| Model vs market gap | 0.10-0.20 | 425 | -1305 | 41% |
| Model vs market gap | 0.20-0.35 | 42 | -270 | 29% |
| Side | no | 321 | -826 | 41% |
| Side | yes | 169 | -569 | 40% |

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
| Quarter | 2026-Q4 | 221 | +128 | 80% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 3 | -32 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 236 | +139 | 72% |
| Price paid | 0.70-0.90 | 1614 | +37 | 79% |
| Price paid | 0.90-1.01 | 9 | -2 | 89% |
| Model vs market gap | 0.05-0.10 | 15 | -12 | 80% |
| Model vs market gap | 0.10-0.20 | 1274 | +63 | 80% |
| Model vs market gap | 0.20-0.35 | 576 | +66 | 74% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 1061 | +107 | 78% |
| Side | yes | 805 | +15 | 78% |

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
| Quarter | 2026-Q4 | 38 | +54 | 87% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 3 | -32 | 0% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 33 | +89 | 85% |
| Price paid | 0.70-0.90 | 211 | +164 | 87% |
| Price paid | 0.90-1.01 | 6 | -5 | 83% |
| Model vs market gap | 0.05-0.10 | 5 | -17 | 60% |
| Model vs market gap | 0.10-0.20 | 196 | +145 | 86% |
| Model vs market gap | 0.20-0.35 | 54 | +54 | 80% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 160 | +199 | 88% |
| Side | yes | 96 | -13 | 79% |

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
| Quarter | 2026-Q4 | 166 | -337 | 32% |
| Price paid | 0.10-0.30 | 731 | -3143 | 12% |
| Price paid | 0.30-0.50 | 305 | -474 | 34% |
| Price paid | 0.50-0.70 | 190 | +135 | 65% |
| Price paid | 0.70-0.90 | 84 | +139 | 89% |
| Model vs market gap | no model | 1310 | -3343 | 30% |
| Side | no | 633 | -1289 | 43% |
| Side | yes | 677 | -2054 | 18% |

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
| Quarter | 2026-Q4 | 62 | +38 | 82% |
| Price paid | 0.10-0.30 | 1 | -11 | 0% |
| Price paid | 0.50-0.70 | 43 | +38 | 74% |
| Price paid | 0.70-0.90 | 479 | +188 | 83% |
| Price paid | 0.90-1.01 | 5 | -17 | 60% |
| Model vs market gap | 0.05-0.10 | 12 | -4 | 83% |
| Model vs market gap | 0.10-0.20 | 436 | +170 | 83% |
| Model vs market gap | 0.20-0.35 | 80 | +32 | 78% |
| Side | no | 298 | +162 | 84% |
| Side | yes | 230 | +36 | 80% |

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
| Quarter | 2026-Q4 | 244 | +92 | 80% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 157 | +99 | 72% |
| Price paid | 0.70-0.90 | 1465 | +264 | 81% |
| Price paid | 0.90-1.01 | 8 | -14 | 75% |
| Model vs market gap | 0.05-0.10 | 22 | -1 | 86% |
| Model vs market gap | 0.10-0.20 | 1292 | +254 | 81% |
| Model vs market gap | 0.20-0.35 | 317 | +93 | 75% |
| Model vs market gap | 0.35-1.01 | 3 | -16 | 33% |
| Side | no | 950 | +298 | 80% |
| Side | yes | 684 | +31 | 79% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 93 | -18 | 91% |
| Quarter | 2025-Q3 | 21 | -41 | 71% |
| Quarter | 2025-Q4 | 4 | +2 | 75% |
| Quarter | 2026-Q1 | 7 | +10 | 100% |
| Quarter | 2026-Q2 | 140 | +32 | 91% |
| Quarter | 2026-Q3 | 238 | +115 | 94% |
| Quarter | 2026-Q4 | 230 | +65 | 92% |
| Price paid | 0.50-0.70 | 4 | +27 | 100% |
| Price paid | 0.70-0.90 | 209 | +114 | 89% |
| Price paid | 0.90-1.01 | 520 | +24 | 93% |
| Model vs market gap | 0.00-0.05 | 482 | +111 | 94% |
| Model vs market gap | 0.05-0.10 | 233 | +39 | 88% |
| Model vs market gap | 0.10-0.20 | 18 | +16 | 94% |
| Side | no | 314 | +116 | 95% |
| Side | yes | 419 | +49 | 90% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 139 | -79 | 74% |
| Quarter | 2026-Q1 | 52 | +90 | 90% |
| Quarter | 2026-Q2 | 48 | +70 | 90% |
| Quarter | 2026-Q3 | 77 | +58 | 86% |
| Quarter | 2026-Q4 | 62 | +38 | 82% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 50 | +73 | 78% |
| Price paid | 0.70-0.90 | 325 | +123 | 83% |
| Price paid | 0.90-1.01 | 2 | -9 | 50% |
| Model vs market gap | 0.05-0.10 | 12 | -3 | 83% |
| Model vs market gap | 0.10-0.20 | 280 | +181 | 85% |
| Model vs market gap | 0.20-0.35 | 85 | -5 | 73% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 216 | +195 | 85% |
| Side | yes | 162 | -18 | 78% |

## Weather: daily highs: late entries

2757 events, 2025-03-21 to 2026-12-09.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Late long-shot fade 1-4c (+32 on 996 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Late long-shot fade 1-4c | 996 | 99% | +32.03 | +0.3% | 1.03 | 1.52 | -4 | +37 | – | – | 0.0101 |
| Bayes price-level, 99% sure | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Late long-shot fade | 763 | 96% | -2.92 | -0.0% | -0.04 | -0.21 | -40 | +37 | – | – | 0.0427 |
| Combined: 3+ strategies agree | 698 | 80% | -16.55 | -0.2% | -0.13 | -0.08 | +23 | -40 | 92% | 0.1538 | 0.1518 |
| Late favorite 90-97c | 850 | 95% | -18.73 | -0.2% | -0.27 | -0.27 | +4 | -23 | – | – | 0.0514 |
| Bayes price-level, 95% sure | 69 | 83% | -51.03 | -7.5% | -1.46 | -1.01 | -7 | -44 | 93% | 0.1515 | 0.1409 |
| Combined: rolling best (past 6 months) | 575 | 97% | -56.22 | -1.0% | -1.35 | -1.21 | -64 | +8 | – | – | 0.0299 |
| Late favorite 80-90c | 449 | 85% | -88.87 | -2.0% | -1.03 | -1.03 | +7 | -96 | – | – | 0.1278 |
| Combined: 5+ strategies agree | 449 | 85% | -88.87 | -2.0% | -1.03 | -1.03 | +7 | -96 | – | – | 0.1278 |
| Late fav 80-90c, stop loss 25c | 449 | 82% | -118.65 | -2.7% | -1.44 | -1.44 | -24 | -95 | – | – | 0.1508 |
| Late fav 80-90c, stop loss 10c | 449 | 78% | -129.92 | -3.0% | -1.64 | -1.64 | -24 | -106 | – | – | 0.1769 |
| Late fav 80-90c, take profit 15c / stop 15c | 449 | 80% | -149.65 | -3.4% | -1.86 | -1.86 | -44 | -106 | – | – | 0.1631 |
| Late fav 80-90c, take profit 10c | 449 | 85% | -161.67 | -3.7% | -1.93 | -1.93 | -24 | -138 | – | – | 0.1267 |
| Late favorite 50-80c | 557 | 67% | -173.50 | -3.2% | -1.06 | -1.06 | -90 | -83 | – | – | 0.2139 |
| Heavy-volume move (10c, 5x): follow | 861 | 72% | -465.90 | -5.5% | -2.35 | -2.1 | -345 | -120 | – | – | 0.1651 |
| Heavy-volume move: follow | 1338 | 69% | -522.67 | -4.0% | -1.69 | -0.98 | -493 | -29 | – | – | 0.1697 |
| Heavy-volume move (10c, 5x): fade | 1026 | 25% | -2332.58 | -21.9% | -4.22 | -4.07 | -841 | -1492 | – | – | 0.1486 |
| Heavy-volume move: fade | 1616 | 26% | -3580.28 | -21.4% | -5.2 | -5.08 | -1995 | -1586 | – | – | 0.1508 |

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
| Quarter | 2026-Q4 | 55 | -41 | 80% |
| Price paid | 0.70-0.90 | 393 | -92 | 84% |
| Price paid | 0.90-1.01 | 56 | +3 | 91% |
| Model vs market gap | no model | 449 | -89 | 85% |
| Side | yes | 449 | -89 | 85% |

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
| Quarter | 2026-Q4 | 102 | -7 | 98% |
| Price paid | 0.90-1.01 | 575 | -56 | 97% |
| Model vs market gap | no model | 575 | -56 | 97% |
| Side | no | 575 | -56 | 97% |

## Weather: daily lows: late entries

1963 events, 2025-12-13 to 2026-12-09.

**Verdict:** Heavy-volume move (10c, 5x): fade: +194 on 345 trades (+5.4% per $ staked, t=0.49), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy-volume move: fade | 785 | 36% | +494.87 | +6.1% | 0.88 | 0.81 | +524 | -29 | – | – | 0.1662 |
| Heavy-volume move (10c, 5x): fade | 345 | 31% | +193.52 | +5.4% | 0.49 | -0.09 | +137 | +56 | – | – | 0.1624 |
| Combined: rolling best (past 6 months) | 366 | 34% | +64.24 | +1.7% | 0.18 | -0.01 | -236 | +300 | – | – | 0.1629 |
| Bayes price-level, 99% sure | 10 | 60% | +41.84 | +40.6% | 1.07 | 1.07 | +22 | +20 | 58% | 0.2435 | 0.2878 |
| Bayes price-level, 95% sure | 40 | 48% | +2.64 | +0.7% | 0.04 | 0.07 | -31 | +33 | 61% | 0.2919 | 0.2886 |
| Late favorite 90-97c | 920 | 94% | -63.72 | -0.7% | -0.92 | -0.92 | -46 | -17 | – | – | 0.0528 |
| Late long-shot fade 1-4c | 2032 | 98% | -193.15 | -1.0% | -2.88 | -2.7 | -204 | +11 | – | – | 0.0221 |
| Late favorite 80-90c | 386 | 82% | -209.78 | -5.6% | -2.49 | -2.49 | -110 | -100 | – | – | 0.1449 |
| Combined: 5+ strategies agree | 386 | 82% | -209.78 | -5.6% | -2.49 | -2.49 | -110 | -100 | – | – | 0.1449 |
| Combined: 3+ strategies agree | 441 | 80% | -251.79 | -5.8% | -2.47 | -2.59 | -175 | -77 | 55% | 0.1882 | 0.1586 |
| Late fav 80-90c, take profit 10c | 386 | 83% | -261.30 | -6.9% | -3.18 | -3.18 | -133 | -129 | – | – | 0.1431 |
| Late long-shot fade | 1414 | 93% | -358.25 | -2.6% | -3.81 | -3.53 | -261 | -97 | – | – | 0.0619 |
| Heavy-volume move (10c, 5x): follow | 258 | 63% | -366.69 | -14.3% | -2.79 | -2.28 | -236 | -131 | – | – | 0.1737 |
| Late fav 80-90c, stop loss 25c | 386 | 62% | -413.00 | -10.9% | -5.98 | -5.98 | -268 | -145 | – | – | 0.2823 |
| Late fav 80-90c, take profit 15c / stop 15c | 386 | 49% | -446.14 | -11.8% | -7.84 | -7.84 | -269 | -178 | – | – | 0.3733 |
| Late fav 80-90c, stop loss 10c | 386 | 39% | -449.11 | -11.9% | -8.71 | -8.71 | -268 | -181 | – | – | 0.4376 |
| Late favorite 50-80c | 453 | 57% | -688.86 | -15.4% | -4.35 | -4.35 | -219 | -470 | – | – | 0.2384 |
| Heavy-volume move: follow | 621 | 56% | -1287.13 | -20.8% | -5.78 | -5.97 | -605 | -682 | – | – | 0.1753 |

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
| Quarter | 2026-Q4 | 63 | -13 | 86% |
| Price paid | 0.70-0.90 | 341 | -201 | 82% |
| Price paid | 0.90-1.01 | 45 | -9 | 89% |
| Model vs market gap | no model | 386 | -210 | 82% |
| Side | yes | 386 | -210 | 82% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 6 | -61 | 0% |
| Quarter | 2026-Q3 | 20 | +18 | 50% |
| Quarter | 2026-Q4 | 14 | +46 | 64% |
| Price paid | 0.30-0.50 | 26 | +62 | 54% |
| Price paid | 0.50-0.70 | 11 | -29 | 46% |
| Price paid | 0.70-0.90 | 3 | -30 | 0% |
| Model vs market gap | 0.05-0.10 | 3 | -14 | 33% |
| Model vs market gap | 0.10-0.20 | 29 | +1 | 48% |
| Model vs market gap | 0.20-0.35 | 8 | +15 | 50% |
| Side | no | 37 | +32 | 51% |
| Side | yes | 3 | -30 | 0% |

Why: Heavy-volume move (10c, 5x): fade

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 5 | +68 | 40% |
| Quarter | 2026-Q1 | 79 | -270 | 24% |
| Quarter | 2026-Q2 | 85 | +299 | 38% |
| Quarter | 2026-Q3 | 111 | -186 | 26% |
| Quarter | 2026-Q4 | 65 | +282 | 40% |
| Price paid | 0.10-0.30 | 241 | +182 | 18% |
| Price paid | 0.30-0.50 | 40 | -10 | 38% |
| Price paid | 0.50-0.70 | 25 | +6 | 64% |
| Price paid | 0.70-0.90 | 39 | +16 | 85% |
| Model vs market gap | no model | 345 | +194 | 31% |
| Side | no | 216 | +210 | 37% |
| Side | yes | 129 | -16 | 22% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q3 | 224 | -257 | 31% |
| Quarter | 2026-Q4 | 142 | +321 | 40% |
| Price paid | 0.10-0.30 | 236 | -153 | 16% |
| Price paid | 0.30-0.50 | 54 | +183 | 54% |
| Price paid | 0.50-0.70 | 27 | +35 | 70% |
| Price paid | 0.70-0.90 | 46 | -4 | 80% |
| Price paid | 0.90-1.01 | 3 | +3 | 100% |
| Model vs market gap | no model | 366 | +64 | 34% |
| Side | no | 229 | -68 | 39% |
| Side | yes | 137 | +132 | 27% |

## Bitcoin: last 1-3 hours

628 events, 2025-03-22 to 2026-12-10.

**Verdict:** Late long-shot fade 1-4c: +99 on 957 trades (+1.1% per $ staked, t=6.98), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bayes price-level, 95% sure | 1026 | 92% | +160.52 | +1.6% | 1.69 | 2.28 | +85 | +76 | 94% | 0.0712 | 0.0717 |
| Bayes price-level, 99% sure | 591 | 93% | +118.35 | +2.1% | 1.78 | 1.5 | +111 | +8 | 95% | 0.0602 | 0.0608 |
| Late long-shot fade | 819 | 97% | +112.02 | +1.4% | 2.35 | 1.99 | +37 | +75 | – | – | 0.0293 |
| Late long-shot fade 1-4c | 957 | 100% | +99.25 | +1.1% | 6.98 | 6.52 | +42 | +58 | – | – | 0.0024 |
| Combined: rolling best (past 6 months) | 793 | 96% | +73.20 | +0.9% | 1.22 | 0.79 | +25 | +48 | 94% | 0.0779 | 0.0367 |
| Combined: 3+ strategies agree | 279 | 89% | +67.93 | +2.5% | 1.16 | 1.33 | +1 | +66 | 90% | 0.1067 | 0.0908 |
| Late favorite 50-80c | 33 | 70% | +10.29 | +3.1% | 0.26 | 0.26 | -27 | +37 | – | – | 0.2166 |
| Late favorite 90-97c | 216 | 96% | +8.78 | +0.4% | 0.28 | 0.28 | +32 | -24 | – | – | 0.0403 |
| Late favorite 80-90c | 50 | 88% | +3.81 | +0.8% | 0.17 | 0.17 | +1 | +2 | – | – | 0.1086 |
| Combined: 5+ strategies agree | 50 | 88% | +3.81 | +0.8% | 0.17 | 0.17 | +1 | +2 | – | – | 0.1086 |
| Late fav 80-90c, take profit 10c | 50 | 88% | +2.18 | +0.4% | 0.11 | 0.11 | +1 | +1 | – | – | 0.1086 |
| Late fav 80-90c, stop loss 25c | 50 | 76% | -25.70 | -5.2% | -0.94 | -0.94 | -31 | +6 | – | – | 0.19 |
| Late fav 80-90c, stop loss 10c | 50 | 62% | -43.04 | -8.8% | -1.68 | -1.68 | -47 | +4 | – | – | 0.278 |
| Late fav 80-90c, take profit 15c / stop 15c | 50 | 66% | -44.82 | -9.2% | -1.66 | -1.66 | -46 | +1 | – | – | 0.2548 |
| Heavy-volume move (10c, 5x): follow | 856 | 66% | -720.34 | -8.5% | -3.31 | -2.43 | -424 | -296 | – | – | 0.178 |
| Heavy-volume move: follow | 1413 | 66% | -1091.96 | -7.8% | -3.79 | -3.16 | -675 | -417 | – | – | 0.1726 |
| Heavy-volume move (10c, 5x): fade | 928 | 31% | -1844.30 | -19.3% | -3.95 | -3.84 | -1119 | -726 | – | – | 0.1657 |
| Heavy-volume move: fade | 1500 | 30% | -3536.48 | -22.9% | -6.11 | -5.39 | -2325 | -1211 | – | – | 0.1576 |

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
| Quarter | 2026-Q4 | 4 | +6 | 100% |
| Price paid | 0.70-0.90 | 42 | +7 | 88% |
| Price paid | 0.90-1.01 | 8 | -3 | 88% |
| Model vs market gap | no model | 50 | +4 | 88% |
| Side | yes | 50 | +4 | 88% |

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
| Quarter | 2026-Q4 | 214 | +26 | 100% |
| Price paid | 0.90-1.01 | 957 | +99 | 100% |
| Model vs market gap | no model | 957 | +99 | 100% |
| Side | no | 957 | +99 | 100% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 11 | -3 | 91% |
| Quarter | 2025-Q3 | 58 | +11 | 93% |
| Quarter | 2025-Q4 | 84 | +11 | 92% |
| Quarter | 2026-Q1 | 142 | +37 | 95% |
| Quarter | 2026-Q2 | 260 | +24 | 92% |
| Quarter | 2026-Q3 | 246 | +192 | 96% |
| Quarter | 2026-Q4 | 225 | -112 | 85% |
| Price paid | 0.50-0.70 | 3 | -15 | 33% |
| Price paid | 0.70-0.90 | 413 | +103 | 86% |
| Price paid | 0.90-1.01 | 610 | +72 | 96% |
| Model vs market gap | 0.00-0.05 | 485 | +59 | 96% |
| Model vs market gap | 0.05-0.10 | 470 | +54 | 88% |
| Model vs market gap | 0.10-0.20 | 71 | +48 | 87% |
| Side | no | 167 | +10 | 90% |
| Side | yes | 859 | +151 | 92% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 50 | -0 | 96% |
| Quarter | 2025-Q4 | 31 | +4 | 100% |
| Quarter | 2026-Q1 | 127 | +17 | 100% |
| Quarter | 2026-Q2 | 260 | +14 | 99% |
| Quarter | 2026-Q3 | 172 | +133 | 96% |
| Quarter | 2026-Q4 | 153 | -93 | 85% |
| Price paid | 0.70-0.90 | 130 | -8 | 83% |
| Price paid | 0.90-1.01 | 663 | +82 | 98% |
| Model vs market gap | 0.00-0.05 | 159 | +44 | 98% |
| Model vs market gap | 0.05-0.10 | 155 | -23 | 84% |
| Model vs market gap | 0.10-0.20 | 11 | +19 | 91% |
| Model vs market gap | no model | 468 | +34 | 99% |
| Side | no | 525 | +43 | 98% |
| Side | yes | 268 | +30 | 91% |

## Ethereum

623 events, 2025-03-27 to 2026-12-10.

**Verdict:** Bayes price-level, 95% sure: +75 on 53 trades (+14.2% per $ staked, t=1.78), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5, against trend + skip spikes | 461 | 84% | +157.87 | +3.5% | 1.62 | 1.47 | -49 | +207 | 93% | 0.141 | 0.1352 |
| Time-of-day vol x0.5, skip spikes | 841 | 82% | +143.33 | +1.8% | 1.06 | 0.96 | -52 | +195 | 92% | 0.154 | 0.1438 |
| Time-of-day vol x0.5 | 1321 | 81% | +93.63 | +0.7% | 0.54 | 1.15 | -127 | +221 | 92% | 0.1608 | 0.1478 |
| Vol x0.5, weekends only | 171 | 83% | +83.02 | +5.0% | 1.02 | 1.15 | -1 | +84 | 92% | 0.1342 | 0.1293 |
| Bayes price-level, 95% sure | 53 | 81% | +74.65 | +14.2% | 1.78 | 1.78 | +54 | +21 | 77% | 0.1407 | 0.1512 |
| Market favorite (no model) | 119 | 65% | +72.29 | +6.1% | 0.79 | 0.79 | +93 | -21 | – | – | 0.2058 |
| Vol x0.5, against trend + skip spikes | 532 | 80% | +17.45 | +0.3% | 0.13 | -0.02 | -168 | +185 | 93% | 0.1746 | 0.1579 |
| Vol x0.5, skip spiked markets | 976 | 80% | +16.54 | +0.2% | 0.11 | -0.27 | -216 | +232 | 93% | 0.1754 | 0.1578 |
| Bayes: market prior + full vol | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + fat-tail | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Long-shot fade (no model) | 637 | 96% | -7.67 | -0.1% | -0.1 | 0.01 | -84 | +76 | – | – | 0.0426 |
| Bayes price-level, 99% sure | 3 | 0% | -29.77 | -100.0% | – | – | -10 | -20 | 72% | 0.5155 | 0.3521 |
| Combined: rolling best (past 6 months) | 292 | 79% | -29.86 | -1.1% | -0.33 | -0.47 | -101 | +71 | 93% | 0.1625 | 0.152 |
| Vol x0.5, news days only | 96 | 76% | -35.89 | -3.8% | -0.69 | -0.98 | -27 | -9 | 93% | 0.1959 | 0.1681 |
| Vol x0.5, calm market only | 799 | 79% | -37.05 | -0.5% | -0.23 | 0.12 | -229 | +192 | 92% | 0.1754 | 0.1585 |
| Fat-tail (actual past moves) | 402 | 69% | -37.51 | -0.9% | -0.15 | -0.06 | -210 | +173 | 80% | 0.1856 | 0.1718 |
| Vol x0.5, against the 24h trend | 747 | 79% | -40.41 | -0.5% | -0.26 | -0.36 | -286 | +246 | 93% | 0.1812 | 0.162 |
| Vol x0.75 | 451 | 77% | -53.50 | -1.2% | -0.33 | -0.49 | -154 | +100 | 88% | 0.1618 | 0.1477 |
| Vol x0.5, 5c edge | 1799 | 79% | -79.82 | -0.4% | -0.35 | -0.03 | -378 | +299 | 92% | 0.1762 | 0.1584 |
| Full vol + 50% market blend | 114 | 30% | -92.54 | -7.9% | -0.32 | -0.1 | -330 | +238 | 41% | 0.1475 | 0.135 |
| Vol x0.5, with the 24h trend | 766 | 78% | -154.40 | -2.1% | -1.07 | -1.12 | -140 | -14 | 93% | 0.188 | 0.1636 |
| Regime-scaled vol x0.5 | 1674 | 79% | -154.51 | -0.9% | -0.72 | 0.05 | -364 | +210 | 93% | 0.1806 | 0.1595 |
| Vol x0.5, busy market only | 714 | 78% | -157.76 | -2.3% | -1.12 | -0.95 | -163 | +5 | 93% | 0.1949 | 0.1676 |
| Vol x0.5, skip news days | 1417 | 78% | -158.92 | -1.1% | -0.79 | -0.28 | -391 | +232 | 93% | 0.1839 | 0.1625 |
| Vol x0.5, NO only | 952 | 79% | -160.28 | -1.7% | -1.0 | -0.89 | -221 | +60 | 92% | 0.1801 | 0.1599 |
| Vol x0.5 (Bitcoin's winner) | 1513 | 78% | -194.81 | -1.3% | -0.94 | -0.57 | -401 | +206 | 93% | 0.1846 | 0.1628 |
| Vol x0.5, skip news in window | 1486 | 78% | -200.41 | -1.4% | -0.97 | -0.52 | -412 | +212 | 93% | 0.1855 | 0.1634 |
| Fat-tail, moves x0.75 | 968 | 74% | -201.42 | -2.1% | -1.06 | -1.21 | -210 | +9 | 87% | 0.2035 | 0.185 |
| Options vol, NO only | 239 | 31% | -241.36 | -9.8% | -0.58 | -0.33 | -712 | +470 | 44% | 0.1263 | 0.1049 |
| Vol x0.5, weekdays only | 1342 | 78% | -277.83 | -2.1% | -1.42 | -1.08 | -393 | +115 | 93% | 0.191 | 0.1671 |
| Fat-tail, moves x0.5 | 1811 | 74% | -341.65 | -1.9% | -1.36 | -1.22 | -406 | +65 | 90% | 0.2078 | 0.1812 |
| Options vol x0.85, 5c gap | 477 | 58% | -395.01 | -8.3% | -1.01 | -0.81 | -569 | +174 | 69% | 0.1349 | 0.1214 |
| Heavy-volume move (10c, 5x): follow | 424 | 60% | -548.22 | -13.0% | -3.26 | -3.12 | -274 | -274 | – | – | 0.1823 |
| Options vol, 8c gap | 208 | 19% | -598.09 | -27.7% | -1.55 | -1.23 | -768 | +170 | 38% | 0.1318 | 0.0962 |
| Vol x0.5, take profit 10c | 1513 | 81% | -620.56 | -4.2% | -3.46 | -2.89 | -589 | -32 | 93% | 0.1642 | 0.1521 |
| Combined: 5+ strategies agree | 1799 | 74% | -708.07 | -4.0% | -2.07 | -1.65 | -729 | +21 | 87% | 0.1768 | 0.16 |
| Vol x0.5, stop loss 25c | 1513 | 65% | -723.14 | -4.9% | -4.05 | -3.7 | -764 | +40 | 93% | 0.301 | 0.2344 |
| Full vol (v1 rule) | 241 | 33% | -748.41 | -30.3% | -2.35 | -1.85 | -788 | +40 | 50% | 0.1341 | 0.1026 |
| Heavy-volume move (10c, 5x): fade | 473 | 36% | -826.78 | -17.0% | -2.59 | -2.8 | -191 | -636 | – | – | 0.166 |
| Vol x0.5, take profit 15c / stop 15c | 1513 | 58% | -992.94 | -6.7% | -7.07 | -6.33 | -870 | -123 | 93% | 0.365 | 0.2767 |
| Heavy-volume move: fade | 846 | 38% | -1020.52 | -11.8% | -2.33 | -2.8 | -426 | -595 | – | – | 0.1732 |
| Heavy-volume move: follow | 782 | 57% | -1055.86 | -13.5% | -4.11 | -3.71 | -445 | -611 | – | – | 0.1865 |
| Vol x0.5, stop loss 10c | 1513 | 48% | -1063.45 | -7.2% | -7.15 | -6.59 | -972 | -91 | 93% | 0.4481 | 0.3265 |
| Options vol, 5c gap | 417 | 25% | -1251.93 | -29.0% | -2.59 | -2.01 | -1325 | +73 | 40% | 0.123 | 0.0974 |
| Combined: 3+ strategies agree | 2541 | 66% | -1783.14 | -7.1% | -3.22 | -2.47 | -1377 | -406 | 84% | 0.1721 | 0.1583 |
| Vol x0.5, limit order | 755 | 57% | -1797.61 | -24.6% | -10.23 | -11.53 | -1160 | -637 | 92% | 0.3573 | 0.2666 |
| Vol x0.5, limit order (strict fill) | 733 | 56% | -1850.88 | -26.1% | -10.63 | -11.9 | -1188 | -663 | 92% | 0.3679 | 0.2735 |
| Vol x0.5 5c edge, limit order | 881 | 58% | -2031.77 | -23.9% | -10.69 | -12.17 | -1289 | -743 | 91% | 0.3445 | 0.2616 |
| Kalshi price-spike fade (no model) | 1106 | 31% | -2434.06 | -21.4% | -4.88 | -4.49 | -885 | -1549 | – | – | 0.1703 |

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
| 0.3 | 2119 | -97.93 | -0.5% |
| 0.4 | 1884 | -281.12 | -1.5% |
| 0.5 | 1513 | -194.81 | -1.3% |
| 0.6 | 1032 | -231.25 | -2.3% |
| 0.75 | 451 | -53.50 | -1.2% |
| 1.0 | 241 | -748.41 | -30.3% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 1787 | +8.73 | +0.1% |
| 0.5 | 1321 | +93.63 | +0.7% |
| 0.6 | 754 | -92.75 | -1.3% |
| 0.75 | 264 | -139.02 | -5.3% |
| 1.0 | 265 | -871.24 | -31.6% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2070 | -165.57 | -0.8% |
| 0.5 | 1811 | -341.65 | -1.9% |
| 0.6 | 1474 | -146.77 | -1.0% |
| 0.75 | 968 | -201.42 | -2.1% |
| 0.9 | 578 | -210.55 | -3.7% |
| 1.0 | 402 | -37.51 | -0.9% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1426 | -378.39 | -2.7% |
| 0.7 | 941 | -375.80 | -4.1% |
| 0.8 | 574 | -399.74 | -7.0% |
| 0.9 | 412 | -724.67 | -17.3% |
| 1.0 | 417 | -1251.93 | -29.0% |
| 1.1 | 552 | -2610.68 | -45.2% |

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
| Quarter | 2026-Q4 | 119 | -384 | 29% |
| Price paid | 0.10-0.30 | 550 | -2132 | 13% |
| Price paid | 0.30-0.50 | 314 | -308 | 36% |
| Price paid | 0.50-0.70 | 188 | +7 | 60% |
| Price paid | 0.70-0.90 | 54 | -1 | 76% |
| Model vs market gap | no model | 1106 | -2434 | 31% |
| Side | no | 510 | -1275 | 34% |
| Side | yes | 596 | -1159 | 28% |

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
| Quarter | 2026-Q4 | 63 | +11 | 82% |
| Price paid | 0.50-0.70 | 42 | +39 | 74% |
| Price paid | 0.70-0.90 | 398 | +119 | 84% |
| Price paid | 0.90-1.01 | 21 | -0 | 90% |
| Model vs market gap | 0.05-0.10 | 8 | +9 | 100% |
| Model vs market gap | 0.10-0.20 | 412 | +156 | 84% |
| Model vs market gap | 0.20-0.35 | 40 | -12 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 222 | +149 | 87% |
| Side | yes | 239 | +9 | 81% |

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
| Quarter | 2026-Q4 | 190 | +32 | 80% |
| Price paid | 0.10-0.30 | 4 | -42 | 0% |
| Price paid | 0.50-0.70 | 159 | -21 | 66% |
| Price paid | 0.70-0.90 | 1114 | +133 | 83% |
| Price paid | 0.90-1.01 | 44 | +23 | 96% |
| Model vs market gap | 0.05-0.10 | 18 | -11 | 83% |
| Model vs market gap | 0.10-0.20 | 1158 | +155 | 82% |
| Model vs market gap | 0.20-0.35 | 144 | -55 | 71% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 663 | +34 | 81% |
| Side | yes | 658 | +60 | 81% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 2 | +2 | 100% |
| Quarter | 2025-Q3 | 5 | +5 | 100% |
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q2 | 12 | +24 | 75% |
| Quarter | 2026-Q3 | 17 | +29 | 76% |
| Quarter | 2026-Q4 | 16 | +25 | 88% |
| Price paid | 0.50-0.70 | 35 | +44 | 71% |
| Price paid | 0.70-0.90 | 11 | +24 | 100% |
| Price paid | 0.90-1.01 | 7 | +7 | 100% |
| Model vs market gap | 0.05-0.10 | 31 | +72 | 94% |
| Model vs market gap | 0.10-0.20 | 22 | +2 | 64% |
| Side | no | 2 | -9 | 50% |
| Side | yes | 51 | +83 | 82% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 76 | -4 | 80% |
| Quarter | 2025-Q4 | 81 | -86 | 73% |
| Quarter | 2026-Q2 | 26 | -16 | 62% |
| Quarter | 2026-Q3 | 46 | +64 | 94% |
| Quarter | 2026-Q4 | 63 | +11 | 82% |
| Price paid | 0.30-0.50 | 3 | -5 | 33% |
| Price paid | 0.50-0.70 | 36 | -55 | 56% |
| Price paid | 0.70-0.90 | 238 | +25 | 82% |
| Price paid | 0.90-1.01 | 15 | +4 | 93% |
| Model vs market gap | 0.05-0.10 | 7 | +8 | 100% |
| Model vs market gap | 0.10-0.20 | 234 | +2 | 82% |
| Model vs market gap | 0.20-0.35 | 25 | -24 | 68% |
| Model vs market gap | no model | 26 | -16 | 62% |
| Side | no | 127 | +84 | 87% |
| Side | yes | 165 | -114 | 73% |
