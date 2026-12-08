# Backtest (2026-12-08)

Flat $10 per trade at the ask plus Kalshi fees, held to settlement. Prices are real hourly Kalshi quotes. Forecasts are archived NWS-blend (NBM) runs 1-2 days old. Bias/sigma learned only from earlier days.

## Live paper books vs backtest

| Book | Settled | Open | Live P&L | Live return/$ | Backtest rule | Backtest return/$ |
|---|---|---|---|---|---|---|
| bitcoin | 58 | 4 | +50.74 | +8.9% | c_vol50 | +0.5% |
| bitcoin_tod | 57 | 4 | +41.78 | +7.5% | s_combo_tod | +2.7% |
| ethereum | 56 | 4 | +27.98 | +5.1% | a_vol50 | -1.6% |
| ethereum_tod | 56 | 4 | +11.74 | +2.1% | s_combo_tod | +1.4% |
| weather_high | 315 | 18 | -7.50 | -0.2% | fade | +0.1% |
| weather_low | 190 | 16 | -34.32 | -1.9% | fade | +0.3% |

Live numbers need ~100 settled trades before they mean much.

## Weather: daily highs

3905 events, 2025-03-21 to 2026-12-06.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Kalshi price-spike fade (no model) (+148 on 501 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 501 | 45% | +147.87 | +2.9% | 0.47 | 0.28 | -157 | +305 | – | – | 0.1959 |
| Long-shot fade (no model) | 5147 | 96% | +57.34 | +0.1% | 0.38 | 0.4 | +74 | -17 | – | – | 0.0431 |
| Bayes: market prior + forecast | 2 | 50% | -4.85 | -24.4% | -0.29 | -0.29 | -10 | +5 | 74% | 0.3459 | 0.3305 |
| Market favorite YES (no model) | 4827 | 51% | -99.02 | -0.2% | -0.15 | -0.15 | -178 | +79 | – | – | 0.2428 |
| Bayes price-level, 99% sure | 1309 | 91% | -182.75 | -1.5% | -1.69 | -1.72 | -46 | -137 | 94% | 0.079 | 0.0777 |
| Combined: rolling best (past 6 months) | 2946 | 93% | -233.38 | -0.8% | -1.42 | -1.6 | +79 | -312 | – | – | 0.0496 |
| Heavy-volume move (10c, 5x): fade | 324 | 48% | -260.13 | -7.9% | -1.09 | -0.81 | -179 | -81 | – | – | 0.1841 |
| Bayes price-level, 95% sure | 2272 | 88% | -350.22 | -1.6% | -2.01 | -1.9 | -180 | -170 | 91% | 0.0961 | 0.0946 |
| Heavy-volume move (10c, 5x): follow | 306 | 50% | -380.15 | -12.3% | -1.99 | -1.89 | -279 | -101 | – | – | 0.1947 |
| Long-shot fade, limit order | 2937 | 92% | -481.73 | -1.7% | -3.28 | -3.3 | -195 | -287 | – | – | 0.0727 |
| Heavy-volume move: fade | 1583 | 48% | -1096.60 | -6.8% | -2.07 | -2.52 | -1047 | -50 | – | – | 0.188 |
| Combined: 5+ strategies agree | 5234 | 50% | -1097.99 | -2.1% | -1.38 | -0.88 | -375 | -723 | 60% | 0.2191 | 0.2357 |
| Heavy-volume move: follow | 1550 | 49% | -1704.73 | -10.9% | -3.81 | -3.6 | -815 | -890 | – | – | 0.1921 |
| Favorite, stop loss 25c | 4827 | 42% | -2500.82 | -5.1% | -3.91 | -3.91 | -2197 | -304 | – | – | 0.2421 |
| Favorite, take profit 10c | 4827 | 70% | -3707.19 | -7.6% | -8.37 | -8.37 | -2375 | -1332 | – | – | 0.2604 |
| Forecast bracket YES | 841 | 10% | -4140.26 | -46.8% | -7.31 | -7.31 | -1904 | -2236 | 33% | 0.1444 | 0.0874 |
| Favorite, stop loss 10c | 4827 | 28% | -4417.86 | -9.0% | -9.0 | -9.0 | -3011 | -1407 | – | – | 0.238 |
| Favorite, take profit 15c / stop 15c | 4827 | 47% | -5605.09 | -11.5% | -15.32 | -15.32 | -3872 | -1733 | – | – | 0.2515 |
| Market favorite, limit order | 3943 | 40% | -6459.07 | -16.6% | -9.82 | -9.82 | -4468 | -1991 | – | – | 0.2369 |
| v2 + disagreement cap | 3535 | 33% | -8995.17 | -24.9% | -8.12 | -7.2 | -4656 | -4339 | 54% | 0.2005 | 0.1573 |
| v1 (what we ran live) | 4914 | 34% | -9993.77 | -19.8% | -7.81 | -7.15 | -5205 | -4789 | 63% | 0.2629 | 0.1663 |
| v2 + 50% market blend | 3991 | 31% | -10068.11 | -24.5% | -8.69 | -7.46 | -5153 | -4915 | 47% | 0.1913 | 0.166 |
| v2 calibrated | 4490 | 32% | -10854.36 | -23.6% | -8.98 | -7.92 | -5784 | -5070 | 58% | 0.2459 | 0.1684 |
| Combined: 3+ strategies agree | 10151 | 46% | -11173.07 | -10.9% | -7.98 | -5.91 | -4523 | -6651 | 62% | 0.2712 | 0.1933 |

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
| 0.6 | 4472 | -10228.98 | -22.4% |
| 0.8 | 4326 | -10603.92 | -23.9% |
| 1.0 | 4490 | -10854.36 | -23.6% |
| 1.25 | 4753 | -9410.47 | -19.4% |
| 1.5 | 4916 | -8544.09 | -17.1% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 5457 | -12352.86 | -22.1% |
| blend 0.0, edge 0.05 | 5115 | -11711.69 | -22.3% |
| blend 0.0, edge 0.08 | 4490 | -10854.36 | -23.6% |
| blend 0.25, edge 0.03 | 5166 | -12144.90 | -22.9% |
| blend 0.25, edge 0.05 | 4637 | -11205.62 | -23.5% |
| blend 0.25, edge 0.08 | 3668 | -9733.19 | -25.8% |
| blend 0.5, edge 0.03 | 4462 | -11027.75 | -24.1% |
| blend 0.5, edge 0.05 | 3484 | -9205.62 | -25.7% |
| blend 0.5, edge 0.08 | 2157 | -5220.10 | -23.5% |
| blend 0.75, edge 0.03 | 2144 | -5841.77 | -26.4% |
| blend 0.75, edge 0.05 | 955 | -2232.74 | -22.6% |
| blend 0.75, edge 0.08 | 252 | -592.41 | -22.6% |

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
| Quarter | 2026-Q4 | 1175 | -2904 | 32% |
| Price paid | 0.00-0.10 | 897 | -3481 | 4% |
| Price paid | 0.10-0.30 | 934 | -4239 | 10% |
| Price paid | 0.30-0.50 | 992 | -1516 | 36% |
| Price paid | 0.50-0.70 | 1327 | -1390 | 54% |
| Price paid | 0.70-0.90 | 339 | -218 | 72% |
| Price paid | 0.90-1.01 | 1 | -10 | 0% |
| Model vs market gap | 0.05-0.10 | 62 | -14 | 16% |
| Model vs market gap | 0.10-0.20 | 2217 | -6113 | 32% |
| Model vs market gap | 0.20-0.35 | 1732 | -3834 | 34% |
| Model vs market gap | 0.35-1.01 | 479 | -893 | 30% |
| Side | no | 2752 | -3407 | 48% |
| Side | yes | 1738 | -7447 | 8% |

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
| Quarter | 2026-Q4 | 51 | -59 | 47% |
| Price paid | 0.10-0.30 | 178 | -55 | 20% |
| Price paid | 0.30-0.50 | 134 | +25 | 42% |
| Price paid | 0.50-0.70 | 147 | +177 | 69% |
| Price paid | 0.70-0.90 | 42 | +0 | 76% |
| Model vs market gap | no model | 501 | +148 | 45% |
| Side | no | 291 | +122 | 58% |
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
| Quarter | 2026-Q4 | 313 | -6 | 87% |
| Price paid | 0.30-0.50 | 21 | -85 | 29% |
| Price paid | 0.50-0.70 | 45 | +14 | 53% |
| Price paid | 0.70-0.90 | 699 | -158 | 82% |
| Price paid | 0.90-1.01 | 1507 | -121 | 93% |
| Model vs market gap | 0.00-0.05 | 2029 | -183 | 90% |
| Model vs market gap | 0.05-0.10 | 222 | -83 | 76% |
| Model vs market gap | 0.10-0.20 | 21 | -85 | 29% |
| Side | no | 2204 | -259 | 90% |
| Side | yes | 68 | -91 | 44% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 544 | +57 | 96% |
| Quarter | 2025-Q4 | 268 | -37 | 94% |
| Quarter | 2026-Q1 | 968 | +74 | 96% |
| Quarter | 2026-Q2 | 1056 | -99 | 94% |
| Quarter | 2026-Q3 | 59 | -169 | 41% |
| Quarter | 2026-Q4 | 51 | -59 | 47% |
| Price paid | 0.10-0.30 | 30 | -267 | 3% |
| Price paid | 0.30-0.50 | 24 | +76 | 54% |
| Price paid | 0.50-0.70 | 42 | -13 | 60% |
| Price paid | 0.70-0.90 | 14 | -24 | 64% |
| Price paid | 0.90-1.01 | 2836 | -6 | 95% |
| Model vs market gap | no model | 2946 | -233 | 93% |
| Side | no | 2905 | -9 | 94% |
| Side | yes | 41 | -224 | 20% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 268 | +1.76 | 3.28 |
| Austin | same day 8am | 270 | +1.50 | 2.9 |
| Chicago | day before 10am | 268 | +1.49 | 3.38 |
| Chicago | same day 8am | 266 | +1.28 | 2.81 |
| Denver | day before 10am | 269 | +1.79 | 3.4 |
| Denver | same day 8am | 265 | +1.67 | 2.94 |
| Los Angeles | day before 10am | 267 | +2.23 | 3.74 |
| Los Angeles | same day 8am | 269 | +2.21 | 3.48 |
| Miami | same day 8am | 269 | +1.95 | 2.59 |
| New York | same day 8am | 266 | -0.12 | 2.48 |
| Philadelphia | same day 8am | 265 | +1.70 | 2.85 |

## Weather: daily lows

2389 events, 2025-12-13 to 2026-12-06.

**Verdict:** Combined: rolling best (past 6 months): +270 on 1648 trades (+1.7% per $ staked, t=0.93), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 155 | 54% | +294.29 | +18.7% | 1.54 | 1.35 | -63 | +357 | – | – | 0.2125 |
| Combined: rolling best (past 6 months) | 1648 | 78% | +270.42 | +1.7% | 0.93 | 0.95 | +156 | +114 | – | – | 0.1233 |
| Long-shot fade (no model) | 3331 | 96% | +94.65 | +0.3% | 0.85 | 0.92 | +89 | +6 | – | – | 0.0369 |
| Heavy-volume move: follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move: fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + forecast | 1 | 0% | -10.25 | -100.0% | – | – | +0 | -10 | 49% | 0.2401 | 0.16 |
| Bayes price-level, 95% sure | 400 | 94% | -17.54 | -0.5% | -0.33 | -0.29 | -41 | +23 | 96% | 0.0572 | 0.0571 |
| Bayes price-level, 99% sure | 230 | 94% | -20.67 | -0.9% | -0.59 | -0.52 | -17 | -4 | 96% | 0.054 | 0.0537 |
| Long-shot fade, limit order | 1751 | 93% | -226.06 | -1.4% | -2.06 | -1.74 | -69 | -157 | – | – | 0.0674 |
| Combined: 5+ strategies agree | 2331 | 46% | -427.40 | -1.8% | -0.79 | -0.9 | +539 | -966 | 55% | 0.2264 | 0.2379 |
| Market favorite YES (no model) | 2259 | 47% | -601.42 | -2.6% | -1.19 | -1.19 | +385 | -986 | – | – | 0.2403 |
| Forecast bracket YES | 600 | 14% | -1907.88 | -30.3% | -3.93 | -3.93 | -1113 | -795 | 34% | 0.1612 | 0.1198 |
| Favorite, take profit 10c | 2259 | 62% | -2917.40 | -12.7% | -8.35 | -8.35 | -1158 | -1760 | – | – | 0.2663 |
| Market favorite, limit order | 1868 | 36% | -3213.81 | -17.3% | -6.55 | -6.55 | -956 | -2258 | – | – | 0.227 |
| v2 + 50% market blend | 2065 | 30% | -4557.25 | -21.4% | -4.86 | -4.53 | -1368 | -3189 | 41% | 0.1578 | 0.1419 |
| Favorite, stop loss 25c | 2259 | 29% | -5626.19 | -24.5% | -13.26 | -13.26 | -2283 | -3343 | – | – | 0.2288 |
| Favorite, stop loss 10c | 2259 | 14% | -6095.69 | -26.6% | -21.27 | -21.27 | -3056 | -3039 | – | – | 0.2168 |
| v2 calibrated | 2841 | 31% | -6549.14 | -22.4% | -6.37 | -5.85 | -2050 | -4499 | 53% | 0.1996 | 0.148 |
| v2 + disagreement cap | 2459 | 32% | -6694.03 | -26.5% | -7.34 | -7.48 | -2360 | -4334 | 50% | 0.1753 | 0.1416 |
| Favorite, take profit 15c / stop 15c | 2259 | 28% | -6855.41 | -29.9% | -28.58 | -28.58 | -3479 | -3377 | – | – | 0.235 |
| Combined: 3+ strategies agree | 4868 | 41% | -6928.23 | -14.0% | -6.52 | -5.59 | -2310 | -4618 | 57% | 0.233 | 0.1845 |
| v1 (what we ran live) | 4129 | 32% | -11627.54 | -27.4% | -10.29 | -9.16 | -4611 | -7017 | 58% | 0.2266 | 0.1476 |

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
| 0.6 | 3621 | -6017.62 | -16.3% |
| 0.8 | 2900 | -5773.25 | -19.4% |
| 1.0 | 2841 | -6549.14 | -22.4% |
| 1.25 | 3290 | -7972.69 | -23.6% |
| 1.5 | 3842 | -9621.96 | -24.4% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 4337 | -10367.61 | -23.3% |
| blend 0.0, edge 0.05 | 3727 | -9273.65 | -24.2% |
| blend 0.0, edge 0.08 | 2841 | -6549.14 | -22.4% |
| blend 0.25, edge 0.03 | 3722 | -9212.81 | -24.1% |
| blend 0.25, edge 0.05 | 2923 | -6651.17 | -22.1% |
| blend 0.25, edge 0.08 | 1913 | -4283.14 | -21.7% |
| blend 0.5, edge 0.03 | 2561 | -5857.89 | -22.2% |
| blend 0.5, edge 0.05 | 1666 | -3733.96 | -21.7% |
| blend 0.5, edge 0.08 | 810 | -959.78 | -11.5% |
| blend 0.75, edge 0.03 | 690 | -1094.84 | -15.3% |
| blend 0.75, edge 0.05 | 275 | -770.91 | -27.0% |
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
| Quarter | 2026-Q4 | 626 | -1423 | 31% |
| Price paid | 0.00-0.10 | 605 | -2514 | 4% |
| Price paid | 0.10-0.30 | 880 | -2855 | 12% |
| Price paid | 0.30-0.50 | 337 | -674 | 35% |
| Price paid | 0.50-0.70 | 697 | -386 | 58% |
| Price paid | 0.70-0.90 | 321 | -121 | 74% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 37 | +39 | 22% |
| Model vs market gap | 0.10-0.20 | 1751 | -5036 | 31% |
| Model vs market gap | 0.20-0.35 | 875 | -858 | 35% |
| Model vs market gap | 0.35-1.01 | 178 | -694 | 24% |
| Side | no | 1339 | -1124 | 56% |
| Side | yes | 1502 | -5425 | 10% |

Why: Kalshi price-spike fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q1 | 34 | -22 | 41% |
| Quarter | 2026-Q2 | 53 | +65 | 53% |
| Quarter | 2026-Q3 | 58 | +211 | 60% |
| Quarter | 2026-Q4 | 9 | +50 | 78% |
| Price paid | 0.10-0.30 | 46 | +145 | 26% |
| Price paid | 0.30-0.50 | 30 | +76 | 50% |
| Price paid | 0.50-0.70 | 54 | +32 | 65% |
| Price paid | 0.70-0.90 | 25 | +41 | 88% |
| Model vs market gap | no model | 155 | +294 | 54% |
| Side | no | 97 | +62 | 65% |
| Side | yes | 58 | +232 | 36% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 98 | -13 | 94% |
| Quarter | 2026-Q3 | 195 | +19 | 95% |
| Quarter | 2026-Q4 | 107 | -24 | 91% |
| Price paid | 0.50-0.70 | 2 | -5 | 50% |
| Price paid | 0.70-0.90 | 16 | +18 | 81% |
| Price paid | 0.90-1.01 | 382 | -30 | 94% |
| Model vs market gap | 0.00-0.05 | 316 | +8 | 96% |
| Model vs market gap | 0.05-0.10 | 66 | -38 | 89% |
| Model vs market gap | 0.10-0.20 | 18 | +13 | 78% |
| Side | no | 382 | -30 | 94% |
| Side | yes | 18 | +13 | 78% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 663 | +232 | 51% |
| Quarter | 2026-Q3 | 976 | -12 | 96% |
| Quarter | 2026-Q4 | 9 | +50 | 78% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 446 | +396 | 48% |
| Price paid | 0.50-0.70 | 208 | -108 | 56% |
| Price paid | 0.70-0.90 | 16 | +16 | 81% |
| Price paid | 0.90-1.01 | 976 | -12 | 96% |
| Model vs market gap | no model | 1648 | +270 | 78% |
| Side | no | 981 | +33 | 96% |
| Side | yes | 667 | +237 | 51% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 268 | -2.77 | 4.29 |
| Austin | day before 8pm | 270 | -2.78 | 4.05 |
| Chicago | day before 10am | 268 | -1.55 | 2.96 |
| Chicago | day before 8pm | 270 | -1.37 | 2.6 |
| Denver | day before 10am | 269 | -4.07 | 5.35 |
| Denver | day before 8pm | 270 | -3.88 | 5.13 |
| Los Angeles | day before 10am | 268 | +0.37 | 1.74 |
| Los Angeles | day before 8pm | 270 | +0.47 | 1.64 |
| Miami | day before 8pm | 268 | -0.93 | 2.33 |
| New York | day before 8pm | 270 | -1.44 | 2.71 |
| Philadelphia | day before 8pm | 270 | +0.44 | 2.21 |

## Crypto: Bitcoin 5pm price

624 events, 2025-03-22 to 2026-12-06.

**Verdict:** Vol x0.5, weekends only: +186 on 256 trades (+7.4% per $ staked, t=2.51), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5 | 1618 | 80% | +305.39 | +1.9% | 1.48 | 1.7 | -87 | +392 | 92% | 0.1745 | 0.1597 |
| Time-of-day vol x0.5, skip spikes | 998 | 81% | +265.73 | +2.7% | 1.71 | 1.62 | -115 | +381 | 92% | 0.1647 | 0.154 |
| Vol x0.5, weekends only | 256 | 84% | +185.60 | +7.4% | 2.51 | 2.38 | +48 | +138 | 91% | 0.1241 | 0.1276 |
| Time-of-day vol x0.5, against trend + skip spikes | 522 | 82% | +178.71 | +3.5% | 1.61 | 1.63 | -104 | +283 | 92% | 0.157 | 0.1485 |
| Regime-scaled vol x0.5 | 2021 | 78% | +165.20 | +0.8% | 0.71 | 0.69 | -227 | +392 | 93% | 0.19 | 0.1678 |
| Bayes price-level, 95% sure | 720 | 92% | +159.89 | +2.3% | 2.0 | 1.25 | +10 | +150 | 93% | 0.0738 | 0.0748 |
| Combined: rolling best (past 6 months) | 372 | 82% | +158.11 | +4.3% | 1.66 | 0.78 | -5 | +163 | 92% | 0.1609 | 0.1502 |
| Vol x0.5, skip spiked markets | 1129 | 79% | +143.04 | +1.3% | 0.81 | 0.99 | -157 | +300 | 93% | 0.1833 | 0.1633 |
| Vol x0.5, calm market only | 1066 | 80% | +126.99 | +1.2% | 0.77 | 0.92 | -99 | +226 | 92% | 0.1762 | 0.1599 |
| Vol x0.5, against the 24h trend | 856 | 79% | +124.70 | +1.5% | 0.8 | 1.05 | -202 | +327 | 93% | 0.1832 | 0.1638 |
| Long-shot fade (no model) | 1356 | 96% | +95.03 | +0.7% | 1.41 | 1.32 | -36 | +131 | – | – | 0.0337 |
| Vol x0.5 | 1850 | 78% | +90.28 | +0.5% | 0.4 | 0.52 | -290 | +380 | 93% | 0.191 | 0.1676 |
| Vol x0.5, against trend + skip spikes | 593 | 80% | +87.38 | +1.5% | 0.69 | 0.79 | -70 | +158 | 93% | 0.1773 | 0.1589 |
| Bayes price-level, 99% sure | 372 | 92% | +85.17 | +2.4% | 1.48 | 1.45 | +55 | +30 | 93% | 0.0747 | 0.0761 |
| Vol x0.5, skip news in window | 1826 | 78% | +70.88 | +0.4% | 0.31 | 0.43 | -319 | +390 | 93% | 0.1914 | 0.1678 |
| Vol x0.5, news days only | 109 | 79% | +48.51 | +4.5% | 0.88 | 0.84 | +6 | +42 | 93% | 0.1798 | 0.1704 |
| Vol x0.5, skip news days | 1741 | 78% | +41.77 | +0.2% | 0.18 | 0.31 | -281 | +323 | 93% | 0.1917 | 0.1674 |
| Bayes: market prior + full vol | 3 | 67% | -6.07 | -20.9% | -0.53 | -0.69 | +2 | -8 | 92% | 0.2927 | 0.2732 |
| Fat-tail, moves x0.5 | 1949 | 73% | -9.30 | -0.1% | -0.04 | -0.16 | -179 | +170 | 90% | 0.2239 | 0.1957 |
| Vol x0.5, with the 24h trend | 994 | 77% | -34.42 | -0.4% | -0.18 | -0.57 | -124 | +90 | 93% | 0.1976 | 0.1709 |
| Vol x0.5, busy market only | 784 | 76% | -36.71 | -0.5% | -0.24 | -0.23 | -192 | +156 | 93% | 0.211 | 0.178 |
| Bayes: market prior + fat-tail | 29 | 52% | -91.66 | -32.1% | -2.58 | -1.98 | -37 | -55 | 83% | 0.3374 | 0.2826 |
| Vol x0.5, weekdays only | 1594 | 77% | -95.32 | -0.6% | -0.45 | -0.44 | -326 | +230 | 93% | 0.2017 | 0.174 |
| Fat-tail, moves x0.75 | 1259 | 73% | -130.85 | -1.1% | -0.56 | -0.5 | -203 | +72 | 86% | 0.2095 | 0.1909 |
| Vol x0.5, stop loss 25c | 1850 | 65% | -435.69 | -2.4% | -2.31 | -2.45 | -752 | +316 | 93% | 0.3054 | 0.2338 |
| Vol x0.75 | 853 | 72% | -487.55 | -5.8% | -2.16 | -2.44 | -328 | -160 | 86% | 0.1736 | 0.1549 |
| Heavy-volume move: follow | 1284 | 62% | -688.38 | -5.4% | -2.11 | -1.47 | -617 | -71 | – | – | 0.1826 |
| Vol x0.5, take profit 10c | 1850 | 81% | -717.12 | -4.0% | -3.62 | -3.22 | -669 | -49 | 93% | 0.1657 | 0.1548 |
| Fat-tail (actual past moves) | 707 | 60% | -778.41 | -11.1% | -2.7 | -2.41 | -580 | -199 | 75% | 0.1992 | 0.1776 |
| Heavy-volume move (10c, 5x): follow | 759 | 61% | -842.47 | -11.2% | -3.79 | -2.83 | -506 | -336 | – | – | 0.1811 |
| Combined: 5+ strategies agree | 2359 | 71% | -1028.50 | -4.4% | -2.39 | -3.27 | -1034 | +5 | 85% | 0.1773 | 0.1573 |
| Vol x0.5, stop loss 10c | 1850 | 47% | -1054.84 | -5.8% | -6.8 | -6.78 | -1088 | +33 | 93% | 0.4586 | 0.3239 |
| Options vol x0.85, 5c gap | 869 | 57% | -1110.75 | -12.8% | -2.68 | -2.49 | -863 | -247 | 66% | 0.1252 | 0.1142 |
| Vol x0.5, take profit 15c / stop 15c | 1850 | 57% | -1120.25 | -6.2% | -7.42 | -7.56 | -1123 | +2 | 93% | 0.3704 | 0.2742 |
| v1 + 50% market blend | 317 | 35% | -1131.11 | -34.9% | -4.09 | -3.84 | -659 | -472 | 46% | 0.1198 | 0.108 |
| v1 (what we ran live) | 490 | 41% | -1395.77 | -28.0% | -3.93 | -3.56 | -942 | -453 | 56% | 0.1306 | 0.1033 |
| Options vol, 8c gap | 440 | 25% | -1409.52 | -30.9% | -3.31 | -2.65 | -1161 | -248 | 41% | 0.1175 | 0.09 |
| Heavy-volume move (10c, 5x): fade | 806 | 36% | -1428.73 | -17.3% | -3.53 | -3.44 | -628 | -801 | – | – | 0.1719 |
| Options vol, NO only | 632 | 34% | -1694.98 | -26.1% | -3.55 | -3.19 | -1197 | -498 | 47% | 0.1254 | 0.1056 |
| Vol x0.5, limit order | 997 | 60% | -1840.80 | -19.1% | -9.03 | -9.39 | -1188 | -653 | 93% | 0.3459 | 0.2549 |
| Vol x0.5, limit order (strict fill) | 960 | 58% | -1960.84 | -21.1% | -9.74 | -9.89 | -1225 | -736 | 92% | 0.359 | 0.2623 |
| Vol x0.5 5c edge, limit order | 1093 | 60% | -2072.27 | -19.6% | -9.68 | -10.05 | -1296 | -776 | 92% | 0.3364 | 0.2504 |
| Options vol, 5c gap | 724 | 33% | -2138.55 | -28.7% | -4.44 | -4.38 | -1521 | -618 | 46% | 0.1155 | 0.0955 |
| Heavy-volume move: fade | 1337 | 35% | -2383.31 | -17.4% | -4.44 | -4.49 | -958 | -1425 | – | – | 0.1755 |
| Combined: 3+ strategies agree | 3482 | 66% | -2694.60 | -7.8% | -4.64 | -5.04 | -1991 | -704 | 83% | 0.1745 | 0.1553 |
| Kalshi price-spike fade (no model) | 1299 | 30% | -3305.50 | -24.7% | -6.1 | -5.63 | -1642 | -1663 | – | – | 0.1514 |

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
| 0.4 | 2055 | +60.69 | +0.3% |
| 0.5 | 1850 | +90.28 | +0.5% |
| 0.6 | 1476 | -224.81 | -1.6% |
| 0.75 | 853 | -487.55 | -5.8% |
| 1.0 | 490 | -1395.77 | -28.0% |
| 1.25 | 581 | -2450.37 | -40.4% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1667 | -195.58 | -1.2% |
| 0.7 | 1351 | -723.77 | -5.5% |
| 0.8 | 1007 | -815.50 | -8.1% |
| 0.9 | 796 | -1529.65 | -19.0% |
| 1.0 | 724 | -2138.55 | -28.7% |
| 1.1 | 797 | -3013.33 | -36.4% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2043 | +84.63 | +0.4% |
| 0.5 | 1618 | +305.39 | +1.9% |
| 0.6 | 1098 | +287.43 | +2.7% |
| 0.75 | 479 | -18.63 | -0.4% |
| 1.0 | 355 | -1011.70 | -27.8% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2147 | -11.52 | -0.1% |
| 0.5 | 1949 | -9.30 | -0.1% |
| 0.6 | 1704 | +36.08 | +0.2% |
| 0.75 | 1259 | -130.85 | -1.1% |
| 0.9 | 872 | -567.63 | -6.6% |
| 1.0 | 707 | -778.41 | -11.1% |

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
| 2026-Q4 | 132 | 1.4 |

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
| Quarter | 2026-Q4 | 205 | +97 | 79% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 3 | -32 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 236 | +139 | 72% |
| Price paid | 0.70-0.90 | 1598 | +5 | 79% |
| Price paid | 0.90-1.01 | 9 | -2 | 89% |
| Model vs market gap | 0.05-0.10 | 15 | -12 | 80% |
| Model vs market gap | 0.10-0.20 | 1260 | +38 | 80% |
| Model vs market gap | 0.20-0.35 | 574 | +60 | 74% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 1050 | +76 | 78% |
| Side | yes | 800 | +15 | 78% |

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
| Quarter | 2026-Q4 | 155 | -300 | 33% |
| Price paid | 0.10-0.30 | 724 | -3116 | 12% |
| Price paid | 0.30-0.50 | 304 | -464 | 34% |
| Price paid | 0.50-0.70 | 188 | +140 | 65% |
| Price paid | 0.70-0.90 | 83 | +135 | 89% |
| Model vs market gap | no model | 1299 | -3306 | 30% |
| Side | no | 626 | -1294 | 43% |
| Side | yes | 673 | -2012 | 18% |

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
| Quarter | 2026-Q4 | 56 | +18 | 80% |
| Price paid | 0.10-0.30 | 1 | -11 | 0% |
| Price paid | 0.50-0.70 | 42 | +34 | 74% |
| Price paid | 0.70-0.90 | 474 | +172 | 83% |
| Price paid | 0.90-1.01 | 5 | -17 | 60% |
| Model vs market gap | 0.05-0.10 | 12 | -4 | 83% |
| Model vs market gap | 0.10-0.20 | 432 | +158 | 83% |
| Model vs market gap | 0.20-0.35 | 78 | +25 | 77% |
| Side | no | 293 | +146 | 83% |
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
| Quarter | 2026-Q4 | 228 | +68 | 79% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 155 | +91 | 72% |
| Price paid | 0.70-0.90 | 1451 | +248 | 81% |
| Price paid | 0.90-1.01 | 8 | -14 | 75% |
| Model vs market gap | 0.05-0.10 | 22 | -1 | 86% |
| Model vs market gap | 0.10-0.20 | 1283 | +242 | 81% |
| Model vs market gap | 0.20-0.35 | 310 | +81 | 75% |
| Model vs market gap | 0.35-1.01 | 3 | -16 | 33% |
| Side | no | 939 | +278 | 80% |
| Side | yes | 679 | +27 | 79% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 93 | -18 | 91% |
| Quarter | 2025-Q3 | 21 | -41 | 71% |
| Quarter | 2025-Q4 | 4 | +2 | 75% |
| Quarter | 2026-Q1 | 7 | +10 | 100% |
| Quarter | 2026-Q2 | 140 | +32 | 91% |
| Quarter | 2026-Q3 | 238 | +115 | 94% |
| Quarter | 2026-Q4 | 217 | +59 | 92% |
| Price paid | 0.50-0.70 | 4 | +27 | 100% |
| Price paid | 0.70-0.90 | 201 | +112 | 89% |
| Price paid | 0.90-1.01 | 515 | +21 | 93% |
| Model vs market gap | 0.00-0.05 | 474 | +102 | 94% |
| Model vs market gap | 0.05-0.10 | 228 | +42 | 89% |
| Model vs market gap | 0.10-0.20 | 18 | +16 | 94% |
| Side | no | 309 | +111 | 94% |
| Side | yes | 411 | +49 | 90% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 139 | -79 | 74% |
| Quarter | 2026-Q1 | 52 | +90 | 90% |
| Quarter | 2026-Q2 | 48 | +70 | 90% |
| Quarter | 2026-Q3 | 77 | +58 | 86% |
| Quarter | 2026-Q4 | 56 | +18 | 80% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 49 | +69 | 78% |
| Price paid | 0.70-0.90 | 320 | +108 | 83% |
| Price paid | 0.90-1.01 | 2 | -9 | 50% |
| Model vs market gap | 0.05-0.10 | 12 | -3 | 83% |
| Model vs market gap | 0.10-0.20 | 276 | +168 | 84% |
| Model vs market gap | 0.20-0.35 | 83 | -12 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 211 | +179 | 84% |
| Side | yes | 161 | -21 | 78% |

## Weather: daily highs: late entries

2750 events, 2025-03-21 to 2026-12-06.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Late long-shot fade 1-4c (+32 on 994 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Late long-shot fade 1-4c | 994 | 99% | +31.85 | +0.3% | 1.02 | 1.51 | -5 | +36 | – | – | 0.0101 |
| Bayes price-level, 99% sure | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Late long-shot fade | 762 | 96% | -3.19 | -0.0% | -0.05 | -0.22 | -40 | +37 | – | – | 0.0427 |
| Combined: 3+ strategies agree | 696 | 81% | -10.43 | -0.1% | -0.09 | -0.04 | +33 | -43 | 92% | 0.1538 | 0.1513 |
| Late favorite 90-97c | 850 | 95% | -18.73 | -0.2% | -0.27 | -0.27 | +4 | -23 | – | – | 0.0514 |
| Bayes price-level, 95% sure | 69 | 83% | -51.03 | -7.5% | -1.46 | -1.01 | -7 | -44 | 93% | 0.1515 | 0.1409 |
| Combined: rolling best (past 6 months) | 573 | 97% | -56.40 | -1.0% | -1.35 | -1.21 | -64 | +8 | – | – | 0.03 |
| Late favorite 80-90c | 448 | 85% | -78.90 | -1.8% | -0.92 | -0.92 | +7 | -86 | – | – | 0.1268 |
| Combined: 5+ strategies agree | 448 | 85% | -78.90 | -1.8% | -0.92 | -0.92 | +7 | -86 | – | – | 0.1268 |
| Late fav 80-90c, stop loss 25c | 448 | 82% | -108.68 | -2.5% | -1.33 | -1.33 | -24 | -85 | – | – | 0.1498 |
| Late fav 80-90c, stop loss 10c | 448 | 78% | -119.95 | -2.7% | -1.53 | -1.53 | -24 | -96 | – | – | 0.176 |
| Late fav 80-90c, take profit 15c / stop 15c | 448 | 80% | -139.68 | -3.2% | -1.75 | -1.75 | -44 | -96 | – | – | 0.1621 |
| Late fav 80-90c, take profit 10c | 448 | 85% | -151.70 | -3.5% | -1.83 | -1.83 | -24 | -128 | – | – | 0.1257 |
| Late favorite 50-80c | 556 | 67% | -177.35 | -3.2% | -1.09 | -1.09 | -90 | -87 | – | – | 0.2141 |
| Heavy-volume move (10c, 5x): follow | 859 | 72% | -474.01 | -5.6% | -2.4 | -2.13 | -347 | -127 | – | – | 0.1652 |
| Heavy-volume move: follow | 1336 | 69% | -530.78 | -4.0% | -1.72 | -0.99 | -497 | -34 | – | – | 0.1698 |
| Heavy-volume move (10c, 5x): fade | 1024 | 25% | -2311.82 | -21.8% | -4.18 | -4.05 | -831 | -1481 | – | – | 0.1487 |
| Heavy-volume move: fade | 1614 | 26% | -3559.52 | -21.3% | -5.17 | -5.07 | -1984 | -1575 | – | – | 0.1509 |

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
| Quarter | 2026-Q4 | 54 | -31 | 82% |
| Price paid | 0.70-0.90 | 392 | -82 | 84% |
| Price paid | 0.90-1.01 | 56 | +3 | 91% |
| Model vs market gap | no model | 448 | -79 | 85% |
| Side | yes | 448 | -79 | 85% |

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
| Quarter | 2026-Q4 | 100 | -7 | 98% |
| Price paid | 0.90-1.01 | 573 | -56 | 97% |
| Model vs market gap | no model | 573 | -56 | 97% |
| Side | no | 573 | -56 | 97% |

## Weather: daily lows: late entries

1950 events, 2025-12-13 to 2026-12-06.

**Verdict:** Heavy-volume move (10c, 5x): fade: +153 on 343 trades (+4.3% per $ staked, t=0.39), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy-volume move: fade | 773 | 35% | +377.17 | +4.7% | 0.68 | 0.64 | +459 | -82 | – | – | 0.1655 |
| Heavy-volume move (10c, 5x): fade | 343 | 31% | +152.85 | +4.3% | 0.39 | -0.2 | +148 | +5 | – | – | 0.1612 |
| Bayes price-level, 99% sure | 10 | 60% | +41.84 | +40.6% | 1.07 | 1.07 | +22 | +20 | 58% | 0.2435 | 0.2878 |
| Bayes price-level, 95% sure | 39 | 46% | -9.30 | -2.4% | -0.14 | -0.11 | -20 | +11 | 61% | 0.2948 | 0.2866 |
| Combined: rolling best (past 6 months) | 354 | 33% | -53.46 | -1.5% | -0.14 | -0.28 | -241 | +187 | – | – | 0.1614 |
| Late favorite 90-97c | 916 | 94% | -66.52 | -0.8% | -0.96 | -0.96 | -37 | -29 | – | – | 0.053 |
| Late long-shot fade 1-4c | 2018 | 98% | -194.68 | -1.0% | -2.91 | -2.72 | -205 | +10 | – | – | 0.0222 |
| Late favorite 80-90c | 384 | 83% | -201.04 | -5.4% | -2.4 | -2.4 | -112 | -89 | – | – | 0.1438 |
| Combined: 5+ strategies agree | 384 | 83% | -201.04 | -5.4% | -2.4 | -2.4 | -112 | -89 | – | – | 0.1438 |
| Combined: 3+ strategies agree | 439 | 80% | -243.05 | -5.7% | -2.4 | -2.51 | -176 | -67 | 55% | 0.1882 | 0.1577 |
| Late fav 80-90c, take profit 10c | 384 | 83% | -252.56 | -6.7% | -3.09 | -3.09 | -135 | -118 | – | – | 0.1419 |
| Heavy-volume move (10c, 5x): follow | 256 | 64% | -346.47 | -13.6% | -2.65 | -2.13 | -225 | -121 | – | – | 0.1722 |
| Late long-shot fade | 1405 | 93% | -361.94 | -2.7% | -3.85 | -3.57 | -264 | -98 | – | – | 0.0622 |
| Late fav 80-90c, stop loss 25c | 384 | 62% | -409.56 | -10.9% | -5.94 | -5.94 | -261 | -149 | – | – | 0.2819 |
| Late fav 80-90c, take profit 15c / stop 15c | 384 | 49% | -444.82 | -11.9% | -7.82 | -7.82 | -266 | -178 | – | – | 0.3734 |
| Late fav 80-90c, stop loss 10c | 384 | 39% | -447.79 | -11.9% | -8.69 | -8.69 | -265 | -182 | – | – | 0.4381 |
| Late favorite 50-80c | 448 | 58% | -657.33 | -14.8% | -4.19 | -4.19 | -225 | -432 | – | – | 0.237 |
| Heavy-volume move: follow | 612 | 56% | -1207.42 | -19.8% | -5.46 | -5.61 | -619 | -588 | – | – | 0.1752 |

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
| Quarter | 2026-Q4 | 61 | -4 | 87% |
| Price paid | 0.70-0.90 | 340 | -191 | 82% |
| Price paid | 0.90-1.01 | 44 | -10 | 89% |
| Model vs market gap | no model | 384 | -201 | 83% |
| Side | yes | 384 | -201 | 83% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 6 | -61 | 0% |
| Quarter | 2026-Q3 | 20 | +18 | 50% |
| Quarter | 2026-Q4 | 13 | +34 | 62% |
| Price paid | 0.30-0.50 | 25 | +50 | 52% |
| Price paid | 0.50-0.70 | 11 | -29 | 46% |
| Price paid | 0.70-0.90 | 3 | -30 | 0% |
| Model vs market gap | 0.05-0.10 | 3 | -14 | 33% |
| Model vs market gap | 0.10-0.20 | 28 | -11 | 46% |
| Model vs market gap | 0.20-0.35 | 8 | +15 | 50% |
| Side | no | 36 | +20 | 50% |
| Side | yes | 3 | -30 | 0% |

Why: Heavy-volume move (10c, 5x): fade

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 5 | +68 | 40% |
| Quarter | 2026-Q1 | 79 | -270 | 24% |
| Quarter | 2026-Q2 | 85 | +299 | 38% |
| Quarter | 2026-Q3 | 111 | -186 | 26% |
| Quarter | 2026-Q4 | 63 | +241 | 38% |
| Price paid | 0.10-0.30 | 240 | +143 | 18% |
| Price paid | 0.30-0.50 | 40 | -10 | 38% |
| Price paid | 0.50-0.70 | 25 | +6 | 64% |
| Price paid | 0.70-0.90 | 38 | +15 | 84% |
| Model vs market gap | no model | 343 | +153 | 31% |
| Side | no | 214 | +169 | 36% |
| Side | yes | 129 | -16 | 22% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q3 | 224 | -257 | 31% |
| Quarter | 2026-Q4 | 130 | +203 | 37% |
| Price paid | 0.10-0.30 | 231 | -233 | 16% |
| Price paid | 0.30-0.50 | 53 | +162 | 53% |
| Price paid | 0.50-0.70 | 25 | +26 | 68% |
| Price paid | 0.70-0.90 | 42 | -11 | 79% |
| Price paid | 0.90-1.01 | 3 | +3 | 100% |
| Model vs market gap | no model | 354 | -53 | 33% |
| Side | no | 219 | -123 | 37% |
| Side | yes | 135 | +70 | 27% |

## Bitcoin: last 1-3 hours

624 events, 2025-03-22 to 2026-12-06.

**Verdict:** Late long-shot fade 1-4c: +98 on 950 trades (+1.1% per $ staked, t=6.91), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bayes price-level, 95% sure | 1011 | 92% | +162.73 | +1.7% | 1.72 | 2.31 | +100 | +63 | 94% | 0.0707 | 0.0712 |
| Bayes price-level, 99% sure | 580 | 93% | +114.91 | +2.1% | 1.75 | 1.53 | +104 | +11 | 96% | 0.06 | 0.0606 |
| Late long-shot fade | 811 | 97% | +108.03 | +1.4% | 2.27 | 1.92 | +35 | +73 | – | – | 0.0295 |
| Late long-shot fade 1-4c | 950 | 100% | +98.35 | +1.1% | 6.91 | 6.46 | +41 | +57 | – | – | 0.0024 |
| Combined: rolling best (past 6 months) | 782 | 96% | +69.76 | +0.9% | 1.18 | 0.81 | +24 | +45 | 94% | 0.0782 | 0.0362 |
| Combined: 3+ strategies agree | 275 | 89% | +62.11 | +2.3% | 1.06 | 1.22 | -1 | +63 | 90% | 0.1085 | 0.0918 |
| Late favorite 50-80c | 33 | 70% | +10.29 | +3.1% | 0.26 | 0.26 | -27 | +37 | – | – | 0.2166 |
| Late favorite 90-97c | 214 | 96% | +7.76 | +0.4% | 0.25 | 0.25 | +32 | -24 | – | – | 0.0407 |
| Late favorite 80-90c | 50 | 88% | +3.81 | +0.8% | 0.17 | 0.17 | +1 | +2 | – | – | 0.1086 |
| Combined: 5+ strategies agree | 50 | 88% | +3.81 | +0.8% | 0.17 | 0.17 | +1 | +2 | – | – | 0.1086 |
| Late fav 80-90c, take profit 10c | 50 | 88% | +2.18 | +0.4% | 0.11 | 0.11 | +1 | +1 | – | – | 0.1086 |
| Late fav 80-90c, stop loss 25c | 50 | 76% | -25.70 | -5.2% | -0.94 | -0.94 | -31 | +6 | – | – | 0.19 |
| Late fav 80-90c, stop loss 10c | 50 | 62% | -43.04 | -8.8% | -1.68 | -1.68 | -47 | +4 | – | – | 0.278 |
| Late fav 80-90c, take profit 15c / stop 15c | 50 | 66% | -44.82 | -9.2% | -1.66 | -1.66 | -46 | +1 | – | – | 0.2548 |
| Heavy-volume move (10c, 5x): follow | 845 | 65% | -723.61 | -8.7% | -3.34 | -2.45 | -427 | -297 | – | – | 0.1793 |
| Heavy-volume move: follow | 1398 | 66% | -1078.09 | -7.8% | -3.76 | -3.14 | -684 | -395 | – | – | 0.1733 |
| Heavy-volume move (10c, 5x): fade | 917 | 31% | -1763.67 | -18.6% | -3.79 | -3.72 | -1242 | -522 | – | – | 0.1667 |
| Heavy-volume move: fade | 1485 | 30% | -3464.55 | -22.6% | -6.0 | -5.3 | -2284 | -1181 | – | – | 0.1581 |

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
| Quarter | 2026-Q4 | 207 | +25 | 100% |
| Price paid | 0.90-1.01 | 950 | +98 | 100% |
| Model vs market gap | no model | 950 | +98 | 100% |
| Side | no | 950 | +98 | 100% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 11 | -3 | 91% |
| Quarter | 2025-Q3 | 58 | +11 | 93% |
| Quarter | 2025-Q4 | 84 | +11 | 92% |
| Quarter | 2026-Q1 | 142 | +37 | 95% |
| Quarter | 2026-Q2 | 260 | +24 | 92% |
| Quarter | 2026-Q3 | 246 | +192 | 96% |
| Quarter | 2026-Q4 | 210 | -110 | 85% |
| Price paid | 0.50-0.70 | 3 | -15 | 33% |
| Price paid | 0.70-0.90 | 403 | +108 | 86% |
| Price paid | 0.90-1.01 | 605 | +70 | 96% |
| Model vs market gap | 0.00-0.05 | 479 | +56 | 96% |
| Model vs market gap | 0.05-0.10 | 461 | +59 | 88% |
| Model vs market gap | 0.10-0.20 | 71 | +48 | 87% |
| Side | no | 165 | +9 | 90% |
| Side | yes | 846 | +154 | 92% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 50 | -0 | 96% |
| Quarter | 2025-Q4 | 31 | +4 | 100% |
| Quarter | 2026-Q1 | 127 | +17 | 100% |
| Quarter | 2026-Q2 | 260 | +14 | 99% |
| Quarter | 2026-Q3 | 172 | +133 | 96% |
| Quarter | 2026-Q4 | 142 | -97 | 84% |
| Price paid | 0.70-0.90 | 123 | -10 | 83% |
| Price paid | 0.90-1.01 | 659 | +80 | 98% |
| Model vs market gap | 0.00-0.05 | 155 | +42 | 97% |
| Model vs market gap | 0.05-0.10 | 148 | -25 | 84% |
| Model vs market gap | 0.10-0.20 | 11 | +19 | 91% |
| Model vs market gap | no model | 468 | +34 | 99% |
| Side | no | 524 | +42 | 98% |
| Side | yes | 258 | +27 | 91% |

## Ethereum

619 events, 2025-03-27 to 2026-12-06.

**Verdict:** Bayes price-level, 95% sure: +72 on 52 trades (+14.1% per $ staked, t=1.73), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5, against trend + skip spikes | 456 | 84% | +148.72 | +3.4% | 1.52 | 1.37 | -43 | +192 | 93% | 0.1426 | 0.1363 |
| Time-of-day vol x0.5, skip spikes | 830 | 82% | +116.09 | +1.4% | 0.86 | 0.79 | -29 | +145 | 92% | 0.1559 | 0.145 |
| Vol x0.5, weekends only | 171 | 83% | +83.02 | +5.0% | 1.02 | 1.15 | -1 | +84 | 92% | 0.1342 | 0.1293 |
| Bayes price-level, 95% sure | 52 | 81% | +72.50 | +14.1% | 1.73 | 1.73 | +54 | +19 | 77% | 0.143 | 0.1534 |
| Market favorite (no model) | 119 | 65% | +72.29 | +6.1% | 0.79 | 0.79 | +93 | -21 | – | – | 0.2058 |
| Time-of-day vol x0.5 | 1307 | 81% | +55.76 | +0.4% | 0.33 | 0.98 | -94 | +150 | 92% | 0.1624 | 0.1487 |
| Vol x0.5, against trend + skip spikes | 527 | 80% | +8.30 | +0.2% | 0.06 | -0.1 | -174 | +182 | 93% | 0.1763 | 0.1591 |
| Bayes: market prior + full vol | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + fat-tail | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Vol x0.5, skip spiked markets | 966 | 79% | -5.69 | -0.1% | -0.02 | -0.41 | -217 | +211 | 93% | 0.1771 | 0.159 |
| Long-shot fade (no model) | 631 | 96% | -11.10 | -0.2% | -0.17 | -0.06 | -85 | +74 | – | – | 0.0429 |
| Bayes price-level, 99% sure | 3 | 0% | -29.77 | -100.0% | – | – | -10 | -20 | 72% | 0.5155 | 0.3521 |
| Combined: rolling best (past 6 months) | 287 | 79% | -39.01 | -1.4% | -0.44 | -0.58 | -95 | +56 | 93% | 0.1655 | 0.1541 |
| Vol x0.5, news days only | 88 | 74% | -54.72 | -6.4% | -1.05 | -1.27 | -21 | -34 | 92% | 0.2132 | 0.1792 |
| Vol x0.5, against the 24h trend | 740 | 78% | -57.81 | -0.8% | -0.38 | -0.48 | -270 | +212 | 93% | 0.1828 | 0.1631 |
| Vol x0.75 | 446 | 77% | -63.86 | -1.5% | -0.4 | -0.54 | -158 | +94 | 88% | 0.1635 | 0.149 |
| Vol x0.5, calm market only | 789 | 79% | -66.39 | -0.9% | -0.43 | -0.11 | -229 | +162 | 92% | 0.1775 | 0.1597 |
| Fat-tail (actual past moves) | 390 | 68% | -80.57 | -2.1% | -0.33 | -0.19 | -221 | +140 | 80% | 0.1907 | 0.1745 |
| Full vol + 50% market blend | 114 | 30% | -92.54 | -7.9% | -0.32 | -0.1 | -330 | +238 | 41% | 0.1475 | 0.135 |
| Vol x0.5, 5c edge | 1785 | 79% | -117.69 | -0.7% | -0.52 | -0.18 | -383 | +265 | 92% | 0.1775 | 0.1592 |
| Vol x0.5, busy market only | 711 | 77% | -161.28 | -2.3% | -1.15 | -0.93 | -157 | -5 | 93% | 0.1958 | 0.1683 |
| Vol x0.5, with the 24h trend | 760 | 78% | -169.86 | -2.3% | -1.18 | -1.23 | -121 | -48 | 92% | 0.1894 | 0.1645 |
| Vol x0.5, skip news days | 1412 | 78% | -172.95 | -1.2% | -0.86 | -0.36 | -400 | +227 | 93% | 0.1845 | 0.1628 |
| Vol x0.5, NO only | 945 | 78% | -178.10 | -1.9% | -1.11 | -1.0 | -230 | +52 | 92% | 0.1813 | 0.1607 |
| Regime-scaled vol x0.5 | 1660 | 79% | -192.38 | -1.2% | -0.9 | -0.1 | -357 | +165 | 93% | 0.1821 | 0.1604 |
| Vol x0.5, skip news in window | 1477 | 78% | -222.83 | -1.5% | -1.08 | -0.63 | -399 | +176 | 93% | 0.1865 | 0.1641 |
| Vol x0.5 (Bitcoin's winner) | 1500 | 78% | -227.67 | -1.6% | -1.1 | -0.73 | -405 | +177 | 93% | 0.1861 | 0.1638 |
| Options vol, NO only | 236 | 30% | -233.92 | -9.6% | -0.56 | -0.31 | -701 | +467 | 44% | 0.1278 | 0.106 |
| Fat-tail, moves x0.75 | 955 | 73% | -246.86 | -2.6% | -1.31 | -1.41 | -222 | -25 | 87% | 0.2061 | 0.1864 |
| Vol x0.5, weekdays only | 1329 | 78% | -310.69 | -2.4% | -1.59 | -1.25 | -387 | +76 | 93% | 0.1928 | 0.1682 |
| Fat-tail, moves x0.5 | 1797 | 74% | -380.50 | -2.2% | -1.52 | -1.38 | -418 | +38 | 90% | 0.2091 | 0.1818 |
| Options vol x0.85, 5c gap | 469 | 58% | -411.74 | -8.8% | -1.06 | -0.84 | -552 | +141 | 68% | 0.137 | 0.1229 |
| Heavy-volume move (10c, 5x): follow | 424 | 60% | -548.22 | -13.0% | -3.26 | -3.12 | -274 | -274 | – | – | 0.1823 |
| Options vol, 8c gap | 208 | 19% | -598.09 | -27.7% | -1.55 | -1.23 | -768 | +170 | 38% | 0.1318 | 0.0962 |
| Vol x0.5, take profit 10c | 1500 | 81% | -638.36 | -4.4% | -3.56 | -2.99 | -589 | -50 | 93% | 0.1656 | 0.153 |
| Vol x0.5, stop loss 25c | 1500 | 65% | -743.22 | -5.1% | -4.18 | -3.79 | -771 | +28 | 93% | 0.3024 | 0.2352 |
| Combined: 5+ strategies agree | 1784 | 74% | -747.17 | -4.3% | -2.19 | -1.72 | -721 | -26 | 87% | 0.1782 | 0.1609 |
| Full vol (v1 rule) | 241 | 33% | -748.41 | -30.3% | -2.35 | -1.85 | -788 | +40 | 50% | 0.1341 | 0.1026 |
| Heavy-volume move (10c, 5x): fade | 473 | 36% | -826.78 | -17.0% | -2.59 | -2.8 | -191 | -636 | – | – | 0.166 |
| Vol x0.5, take profit 15c / stop 15c | 1500 | 58% | -1004.82 | -6.9% | -7.17 | -6.4 | -873 | -132 | 93% | 0.367 | 0.2778 |
| Heavy-volume move: fade | 845 | 39% | -1010.00 | -11.7% | -2.31 | -2.77 | -428 | -582 | – | – | 0.1734 |
| Heavy-volume move: follow | 781 | 57% | -1056.89 | -13.6% | -4.12 | -3.72 | -446 | -611 | – | – | 0.1867 |
| Vol x0.5, stop loss 10c | 1500 | 48% | -1073.75 | -7.3% | -7.24 | -6.65 | -974 | -100 | 93% | 0.4496 | 0.3274 |
| Options vol, 5c gap | 413 | 24% | -1246.04 | -29.1% | -2.58 | -2.0 | -1304 | +57 | 40% | 0.1241 | 0.0982 |
| Vol x0.5, limit order | 749 | 57% | -1815.20 | -25.1% | -10.36 | -11.67 | -1143 | -672 | 92% | 0.3601 | 0.2683 |
| Combined: 3+ strategies agree | 2524 | 66% | -1833.52 | -7.3% | -3.31 | -2.53 | -1378 | -455 | 84% | 0.1732 | 0.1589 |
| Vol x0.5, limit order (strict fill) | 728 | 56% | -1867.28 | -26.6% | -10.75 | -12.03 | -1180 | -687 | 92% | 0.3703 | 0.2749 |
| Vol x0.5 5c edge, limit order | 875 | 57% | -2049.36 | -24.2% | -10.81 | -12.29 | -1272 | -777 | 91% | 0.3468 | 0.263 |
| Kalshi price-spike fade (no model) | 1099 | 31% | -2377.10 | -21.0% | -4.77 | -4.39 | -912 | -1465 | – | – | 0.1706 |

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
| 0.3 | 2104 | -149.55 | -0.7% |
| 0.4 | 1869 | -332.74 | -1.8% |
| 0.5 | 1500 | -227.67 | -1.6% |
| 0.6 | 1023 | -257.19 | -2.6% |
| 0.75 | 446 | -63.86 | -1.5% |
| 1.0 | 241 | -748.41 | -30.3% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 1772 | -42.89 | -0.2% |
| 0.5 | 1307 | +55.76 | +0.4% |
| 0.6 | 742 | -123.23 | -1.7% |
| 0.75 | 257 | -156.71 | -6.2% |
| 1.0 | 265 | -871.24 | -31.6% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2055 | -205.45 | -1.0% |
| 0.5 | 1797 | -380.50 | -2.2% |
| 0.6 | 1460 | -185.62 | -1.3% |
| 0.75 | 955 | -246.86 | -2.6% |
| 0.9 | 565 | -255.99 | -4.6% |
| 1.0 | 390 | -80.57 | -2.1% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1412 | -416.26 | -3.0% |
| 0.7 | 930 | -400.41 | -4.4% |
| 0.8 | 565 | -420.94 | -7.5% |
| 0.9 | 406 | -735.03 | -17.8% |
| 1.0 | 413 | -1246.04 | -29.1% |
| 1.1 | 550 | -2589.50 | -45.0% |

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
| Quarter | 2026-Q4 | 112 | -327 | 30% |
| Price paid | 0.10-0.30 | 548 | -2110 | 13% |
| Price paid | 0.30-0.50 | 311 | -277 | 37% |
| Price paid | 0.50-0.70 | 186 | +11 | 60% |
| Price paid | 0.70-0.90 | 54 | -1 | 76% |
| Model vs market gap | no model | 1099 | -2377 | 31% |
| Side | no | 507 | -1245 | 34% |
| Side | yes | 592 | -1133 | 28% |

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
| Quarter | 2026-Q4 | 58 | +2 | 81% |
| Price paid | 0.50-0.70 | 42 | +39 | 74% |
| Price paid | 0.70-0.90 | 394 | +111 | 84% |
| Price paid | 0.90-1.01 | 20 | -1 | 90% |
| Model vs market gap | 0.05-0.10 | 8 | +9 | 100% |
| Model vs market gap | 0.10-0.20 | 407 | +147 | 84% |
| Model vs market gap | 0.20-0.35 | 40 | -12 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 220 | +145 | 87% |
| Side | yes | 236 | +4 | 80% |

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
| Quarter | 2026-Q4 | 176 | -6 | 79% |
| Price paid | 0.10-0.30 | 4 | -42 | 0% |
| Price paid | 0.50-0.70 | 156 | -34 | 65% |
| Price paid | 0.70-0.90 | 1104 | +109 | 82% |
| Price paid | 0.90-1.01 | 43 | +22 | 95% |
| Model vs market gap | 0.05-0.10 | 18 | -11 | 83% |
| Model vs market gap | 0.10-0.20 | 1146 | +126 | 82% |
| Model vs market gap | 0.20-0.35 | 142 | -63 | 70% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 656 | +12 | 80% |
| Side | yes | 651 | +43 | 81% |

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
| Quarter | 2026-Q4 | 58 | +2 | 81% |
| Price paid | 0.30-0.50 | 3 | -5 | 33% |
| Price paid | 0.50-0.70 | 36 | -55 | 56% |
| Price paid | 0.70-0.90 | 234 | +17 | 82% |
| Price paid | 0.90-1.01 | 14 | +3 | 93% |
| Model vs market gap | 0.05-0.10 | 7 | +8 | 100% |
| Model vs market gap | 0.10-0.20 | 229 | -7 | 81% |
| Model vs market gap | 0.20-0.35 | 25 | -24 | 68% |
| Model vs market gap | no model | 26 | -16 | 62% |
| Side | no | 125 | +81 | 87% |
| Side | yes | 162 | -120 | 72% |
