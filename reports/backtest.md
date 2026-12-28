# Backtest (2026-12-28)

Flat $10 per trade at the ask plus Kalshi fees, held to settlement. Prices are real hourly Kalshi quotes. Forecasts are archived NWS-blend (NBM) runs 1-2 days old. Bias/sigma learned only from earlier days.

## Live paper books vs backtest

| Book | Settled | Open | Live P&L | Live return/$ | Backtest rule | Backtest return/$ |
|---|---|---|---|---|---|---|
| bitcoin | 86 | 2 | +28.87 | +3.4% | c_vol50 | +0.6% |
| bitcoin_tod | 86 | 4 | +45.25 | +5.4% | s_combo_tod | +3.3% |
| ethereum | 87 | 4 | +37.24 | +4.4% | a_vol50 | -1.0% |
| ethereum_tod | 87 | 2 | +7.38 | +0.9% | s_combo_tod | +1.7% |
| weather_high | 382 | 0 | -35.56 | -1.0% | fade | +0.1% |
| weather_low | 245 | 0 | -42.95 | -1.8% | fade | +0.2% |

Live numbers need ~100 settled trades before they mean much.

## FAILED: Weather: daily highs (retired 2026-12-11, no new trades)

3954 events, 2025-03-21 to 2026-12-13.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Kalshi price-spike fade (no model) (+96 on 506 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 506 | 44% | +96.24 | +1.9% | 0.31 | 0.14 | -137 | +234 | – | – | 0.1949 |
| Long-shot fade (no model) | 5193 | 96% | +47.72 | +0.1% | 0.31 | 0.38 | +75 | -27 | – | – | 0.0432 |
| Bayes: market prior + forecast | 2 | 50% | -4.85 | -24.4% | -0.29 | -0.29 | -10 | +5 | 74% | 0.3459 | 0.3305 |
| Market favorite YES (no model) | 4900 | 51% | -75.73 | -0.1% | -0.12 | -0.12 | -208 | +133 | – | – | 0.2426 |
| Bayes price-level, 99% sure | 1321 | 91% | -171.68 | -1.4% | -1.59 | -1.61 | -52 | -120 | 94% | 0.0783 | 0.0771 |
| Heavy-volume move (10c, 5x): fade | 329 | 48% | -251.87 | -7.5% | -1.04 | -0.77 | -181 | -71 | – | – | 0.1846 |
| Combined: rolling best (past 6 months) | 2951 | 93% | -285.01 | -1.0% | -1.72 | -1.89 | +80 | -365 | – | – | 0.0496 |
| Bayes price-level, 95% sure | 2296 | 88% | -348.54 | -1.6% | -1.99 | -1.86 | -212 | -137 | 91% | 0.0956 | 0.0942 |
| Heavy-volume move (10c, 5x): follow | 311 | 50% | -397.12 | -12.7% | -2.07 | -1.97 | -287 | -110 | – | – | 0.195 |
| Long-shot fade, limit order | 2963 | 92% | -497.17 | -1.8% | -3.36 | -3.39 | -196 | -301 | – | – | 0.073 |
| Combined: 5+ strategies agree | 5318 | 50% | -965.11 | -1.8% | -1.2 | -0.75 | -289 | -676 | 60% | 0.2193 | 0.2357 |
| Heavy-volume move: fade | 1603 | 48% | -1164.78 | -7.2% | -2.2 | -2.58 | -945 | -220 | – | – | 0.1884 |
| Heavy-volume move: follow | 1570 | 50% | -1661.42 | -10.5% | -3.69 | -3.52 | -837 | -824 | – | – | 0.1924 |
| Favorite, stop loss 25c | 4900 | 42% | -2476.80 | -5.0% | -3.86 | -3.86 | -2199 | -278 | – | – | 0.242 |
| Favorite, take profit 10c | 4900 | 70% | -3769.68 | -7.6% | -8.47 | -8.47 | -2386 | -1383 | – | – | 0.26 |
| Forecast bracket YES | 866 | 10% | -4216.73 | -46.2% | -7.31 | -7.31 | -2040 | -2176 | 33% | 0.1448 | 0.0878 |
| Favorite, stop loss 10c | 4900 | 28% | -4464.12 | -9.0% | -9.05 | -9.05 | -3003 | -1462 | – | – | 0.2384 |
| Favorite, take profit 15c / stop 15c | 4900 | 47% | -5657.64 | -11.4% | -15.37 | -15.37 | -3873 | -1785 | – | – | 0.2515 |
| Market favorite, limit order | 4000 | 40% | -6511.12 | -16.5% | -9.85 | -9.85 | -4415 | -2096 | – | – | 0.237 |
| v2 + disagreement cap | 3616 | 34% | -9114.15 | -24.6% | -8.16 | -7.29 | -4854 | -4260 | 54% | 0.2001 | 0.1573 |
| v1 (what we ran live) | 5043 | 34% | -10260.21 | -19.8% | -7.97 | -7.29 | -5478 | -4782 | 63% | 0.2637 | 0.1667 |
| v2 + 50% market blend | 4105 | 31% | -10333.13 | -24.5% | -8.84 | -7.65 | -5435 | -4898 | 47% | 0.1919 | 0.1663 |
| v2 calibrated | 4614 | 32% | -11134.88 | -23.5% | -9.13 | -8.09 | -5896 | -5239 | 58% | 0.2465 | 0.1686 |
| Combined: 3+ strategies agree | 10354 | 46% | -11447.53 | -10.9% | -8.11 | -6.0 | -4601 | -6847 | 62% | 0.2718 | 0.1932 |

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
| 0.6 | 4590 | -10511.12 | -22.4% |
| 0.8 | 4447 | -10856.81 | -23.8% |
| 1.0 | 4614 | -11134.88 | -23.5% |
| 1.25 | 4880 | -9677.89 | -19.4% |
| 1.5 | 5050 | -8747.79 | -17.0% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 5601 | -12732.53 | -22.2% |
| blend 0.0, edge 0.05 | 5256 | -12087.84 | -22.4% |
| blend 0.0, edge 0.08 | 4614 | -11134.88 | -23.5% |
| blend 0.25, edge 0.03 | 5308 | -12516.04 | -23.0% |
| blend 0.25, edge 0.05 | 4764 | -11498.35 | -23.5% |
| blend 0.25, edge 0.08 | 3778 | -9973.18 | -25.7% |
| blend 0.5, edge 0.03 | 4585 | -11328.39 | -24.1% |
| blend 0.5, edge 0.05 | 3587 | -9449.50 | -25.6% |
| blend 0.5, edge 0.08 | 2233 | -5432.67 | -23.7% |
| blend 0.75, edge 0.03 | 2224 | -6022.01 | -26.2% |
| blend 0.75, edge 0.05 | 996 | -2428.94 | -23.6% |
| blend 0.75, edge 0.08 | 257 | -643.88 | -24.1% |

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
| Quarter | 2026-Q4 | 1299 | -3185 | 33% |
| Price paid | 0.00-0.10 | 918 | -3705 | 4% |
| Price paid | 0.10-0.30 | 951 | -4168 | 11% |
| Price paid | 0.30-0.50 | 1038 | -1622 | 36% |
| Price paid | 0.50-0.70 | 1360 | -1431 | 54% |
| Price paid | 0.70-0.90 | 346 | -198 | 72% |
| Price paid | 0.90-1.01 | 1 | -10 | 0% |
| Model vs market gap | 0.05-0.10 | 64 | -23 | 17% |
| Model vs market gap | 0.10-0.20 | 2261 | -6135 | 32% |
| Model vs market gap | 0.20-0.35 | 1795 | -3971 | 35% |
| Model vs market gap | 0.35-1.01 | 494 | -1007 | 30% |
| Side | no | 2840 | -3513 | 48% |
| Side | yes | 1774 | -7622 | 8% |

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
| Quarter | 2026-Q4 | 56 | -111 | 43% |
| Price paid | 0.10-0.30 | 180 | -76 | 19% |
| Price paid | 0.30-0.50 | 137 | -6 | 41% |
| Price paid | 0.50-0.70 | 147 | +177 | 69% |
| Price paid | 0.70-0.90 | 42 | +0 | 76% |
| Model vs market gap | no model | 506 | +96 | 44% |
| Side | no | 293 | +102 | 58% |
| Side | yes | 213 | -6 | 26% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 37 | -76 | 60% |
| Quarter | 2025-Q3 | 211 | +7 | 95% |
| Quarter | 2025-Q4 | 159 | -19 | 91% |
| Quarter | 2026-Q1 | 484 | -129 | 87% |
| Quarter | 2026-Q2 | 530 | -94 | 88% |
| Quarter | 2026-Q3 | 538 | -33 | 89% |
| Quarter | 2026-Q4 | 337 | -4 | 87% |
| Price paid | 0.30-0.50 | 21 | -85 | 29% |
| Price paid | 0.50-0.70 | 46 | +4 | 52% |
| Price paid | 0.70-0.90 | 706 | -158 | 82% |
| Price paid | 0.90-1.01 | 1523 | -109 | 93% |
| Model vs market gap | 0.00-0.05 | 2049 | -175 | 90% |
| Model vs market gap | 0.05-0.10 | 226 | -89 | 76% |
| Model vs market gap | 0.10-0.20 | 21 | -85 | 29% |
| Side | no | 2227 | -247 | 90% |
| Side | yes | 69 | -101 | 44% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 544 | +57 | 96% |
| Quarter | 2025-Q4 | 268 | -37 | 94% |
| Quarter | 2026-Q1 | 968 | +74 | 96% |
| Quarter | 2026-Q2 | 1056 | -99 | 94% |
| Quarter | 2026-Q3 | 59 | -169 | 41% |
| Quarter | 2026-Q4 | 56 | -111 | 43% |
| Price paid | 0.10-0.30 | 32 | -288 | 3% |
| Price paid | 0.30-0.50 | 27 | +45 | 48% |
| Price paid | 0.50-0.70 | 42 | -13 | 60% |
| Price paid | 0.70-0.90 | 14 | -24 | 64% |
| Price paid | 0.90-1.01 | 2836 | -6 | 95% |
| Model vs market gap | no model | 2951 | -285 | 93% |
| Side | no | 2907 | -29 | 94% |
| Side | yes | 44 | -256 | 18% |

Forecast error (actual minus NBM forecast)

| City | Entry | n | Bias | RMSE |
|---|---|---|---|---|
| Austin | day before 10am | 275 | +1.73 | 3.27 |
| Austin | same day 8am | 277 | +1.47 | 2.89 |
| Chicago | day before 10am | 275 | +1.47 | 3.36 |
| Chicago | same day 8am | 273 | +1.27 | 2.8 |
| Denver | day before 10am | 276 | +1.87 | 3.46 |
| Denver | same day 8am | 272 | +1.72 | 2.97 |
| Los Angeles | day before 10am | 274 | +2.21 | 3.73 |
| Los Angeles | same day 8am | 276 | +2.19 | 3.46 |
| Miami | same day 8am | 276 | +1.94 | 2.57 |
| New York | same day 8am | 273 | -0.09 | 2.46 |
| Philadelphia | same day 8am | 272 | +1.68 | 2.83 |

## FAILED: Weather: daily lows (retired 2026-12-11, no new trades)

2437 events, 2025-12-13 to 2026-12-13.

**Verdict:** Combined: rolling best (past 6 months): +278 on 1650 trades (+1.7% per $ staked, t=0.95), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 157 | 54% | +302.09 | +19.0% | 1.57 | 1.39 | -59 | +361 | – | – | 0.214 |
| Combined: rolling best (past 6 months) | 1650 | 78% | +278.22 | +1.7% | 0.95 | 0.97 | +157 | +122 | – | – | 0.1235 |
| Long-shot fade (no model) | 3361 | 96% | +77.91 | +0.2% | 0.69 | 0.74 | +96 | -18 | – | – | 0.0374 |
| Heavy-volume move: follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move: fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + forecast | 1 | 0% | -10.25 | -100.0% | – | – | +0 | -10 | 49% | 0.2401 | 0.16 |
| Bayes price-level, 95% sure | 404 | 94% | -25.70 | -0.7% | -0.49 | -0.45 | -37 | +11 | 96% | 0.0589 | 0.0587 |
| Bayes price-level, 99% sure | 234 | 94% | -28.83 | -1.3% | -0.79 | -0.75 | -16 | -13 | 96% | 0.057 | 0.0565 |
| Long-shot fade, limit order | 1771 | 93% | -242.67 | -1.5% | -2.19 | -1.9 | -62 | -181 | – | – | 0.0681 |
| Combined: 5+ strategies agree | 2375 | 46% | -498.75 | -2.1% | -0.92 | -1.02 | +484 | -983 | 55% | 0.2271 | 0.2379 |
| Market favorite YES (no model) | 2302 | 47% | -662.10 | -2.8% | -1.3 | -1.3 | +411 | -1073 | – | – | 0.2403 |
| Forecast bracket YES | 609 | 15% | -1879.67 | -29.4% | -3.83 | -3.83 | -1155 | -725 | 35% | 0.1623 | 0.1212 |
| Favorite, take profit 10c | 2302 | 62% | -2977.43 | -12.7% | -8.41 | -8.41 | -1204 | -1774 | – | – | 0.266 |
| Market favorite, limit order | 1906 | 36% | -3293.29 | -17.4% | -6.64 | -6.64 | -922 | -2371 | – | – | 0.2271 |
| v2 + 50% market blend | 2106 | 30% | -4525.71 | -20.8% | -4.75 | -4.27 | -1327 | -3198 | 41% | 0.1582 | 0.1423 |
| Favorite, stop loss 25c | 2302 | 28% | -5839.21 | -25.0% | -13.66 | -13.66 | -2321 | -3518 | – | – | 0.229 |
| Favorite, stop loss 10c | 2302 | 14% | -6275.32 | -26.9% | -21.74 | -21.74 | -3108 | -3168 | – | – | 0.2169 |
| v2 calibrated | 2901 | 31% | -6541.89 | -21.9% | -6.26 | -5.71 | -2045 | -4497 | 52% | 0.2 | 0.1484 |
| v2 + disagreement cap | 2516 | 32% | -6631.01 | -25.7% | -7.12 | -7.24 | -2440 | -4191 | 50% | 0.1753 | 0.1421 |
| Favorite, take profit 15c / stop 15c | 2302 | 28% | -7021.20 | -30.0% | -28.96 | -28.96 | -3552 | -3469 | – | – | 0.2351 |
| Combined: 3+ strategies agree | 4963 | 41% | -7037.63 | -13.9% | -6.53 | -5.63 | -2429 | -4609 | 57% | 0.2333 | 0.1847 |
| v1 (what we ran live) | 4214 | 32% | -11826.23 | -27.3% | -10.37 | -9.14 | -4624 | -7203 | 58% | 0.227 | 0.148 |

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
| 0.6 | 3702 | -5886.05 | -15.6% |
| 0.8 | 2961 | -5569.55 | -18.4% |
| 1.0 | 2901 | -6541.89 | -21.9% |
| 1.25 | 3357 | -7943.07 | -23.0% |
| 1.5 | 3923 | -9786.92 | -24.4% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 4433 | -10247.94 | -22.5% |
| blend 0.0, edge 0.05 | 3810 | -9156.30 | -23.4% |
| blend 0.0, edge 0.08 | 2901 | -6541.89 | -21.9% |
| blend 0.25, edge 0.03 | 3803 | -9129.17 | -23.4% |
| blend 0.25, edge 0.05 | 2988 | -6651.07 | -21.6% |
| blend 0.25, edge 0.08 | 1952 | -4355.49 | -21.6% |
| blend 0.5, edge 0.03 | 2617 | -5837.37 | -21.6% |
| blend 0.5, edge 0.05 | 1698 | -3829.58 | -21.8% |
| blend 0.5, edge 0.08 | 827 | -1099.65 | -12.9% |
| blend 0.75, edge 0.03 | 705 | -1235.06 | -16.9% |
| blend 0.75, edge 0.05 | 278 | -801.87 | -27.7% |
| blend 0.75, edge 0.08 | 60 | -426.92 | -68.2% |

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
| Quarter | 2026-Q4 | 686 | -1415 | 31% |
| Price paid | 0.00-0.10 | 619 | -2413 | 5% |
| Price paid | 0.10-0.30 | 897 | -2944 | 12% |
| Price paid | 0.30-0.50 | 349 | -676 | 35% |
| Price paid | 0.50-0.70 | 709 | -392 | 58% |
| Price paid | 0.70-0.90 | 326 | -119 | 74% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 37 | +39 | 22% |
| Model vs market gap | 0.10-0.20 | 1790 | -4882 | 31% |
| Model vs market gap | 0.20-0.35 | 894 | -984 | 34% |
| Model vs market gap | 0.35-1.01 | 180 | -715 | 23% |
| Side | no | 1364 | -1144 | 56% |
| Side | yes | 1537 | -5398 | 10% |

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
| Quarter | 2026-Q4 | 111 | -32 | 90% |
| Price paid | 0.50-0.70 | 2 | -5 | 50% |
| Price paid | 0.70-0.90 | 16 | +18 | 81% |
| Price paid | 0.90-1.01 | 386 | -39 | 94% |
| Model vs market gap | 0.00-0.05 | 319 | -1 | 95% |
| Model vs market gap | 0.05-0.10 | 67 | -38 | 90% |
| Model vs market gap | 0.10-0.20 | 18 | +13 | 78% |
| Side | no | 386 | -39 | 94% |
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
| Austin | day before 10am | 275 | -2.86 | 4.36 |
| Austin | day before 8pm | 277 | -2.86 | 4.14 |
| Chicago | day before 10am | 275 | -1.53 | 2.93 |
| Chicago | day before 8pm | 277 | -1.35 | 2.58 |
| Denver | day before 10am | 275 | -4.03 | 5.31 |
| Denver | day before 8pm | 276 | -3.84 | 5.09 |
| Los Angeles | day before 10am | 275 | +0.36 | 1.75 |
| Los Angeles | day before 8pm | 277 | +0.45 | 1.65 |
| Miami | day before 8pm | 275 | -0.91 | 2.3 |
| New York | day before 8pm | 277 | -1.40 | 2.69 |
| Philadelphia | day before 8pm | 277 | +0.42 | 2.19 |

## Crypto: Bitcoin 5pm price

645 events, 2025-03-22 to 2026-12-27.

**Verdict:** Vol x0.5, weekends only: +186 on 259 trades (+7.3% per $ staked, t=2.4), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5 | 1667 | 80% | +401.01 | +2.5% | 1.91 | 2.09 | -84 | +485 | 92% | 0.1722 | 0.1585 |
| Time-of-day vol x0.5, skip spikes | 1034 | 82% | +328.16 | +3.3% | 2.08 | 1.99 | -67 | +395 | 92% | 0.1617 | 0.1521 |
| Regime-scaled vol x0.5 | 2065 | 78% | +233.08 | +1.2% | 0.98 | 0.97 | -224 | +457 | 93% | 0.1887 | 0.1671 |
| Time-of-day vol x0.5, against trend + skip spikes | 538 | 82% | +219.15 | +4.2% | 1.97 | 1.91 | -94 | +313 | 93% | 0.1525 | 0.1456 |
| Combined: rolling best (past 6 months) | 388 | 82% | +198.55 | +5.2% | 2.07 | 1.13 | +18 | +181 | 92% | 0.1545 | 0.1461 |
| Bayes price-level, 95% sure | 790 | 92% | +197.26 | +2.6% | 2.35 | 1.64 | +32 | +165 | 93% | 0.0732 | 0.0745 |
| Vol x0.5, weekends only | 259 | 84% | +186.03 | +7.3% | 2.4 | 2.21 | +50 | +136 | 90% | 0.124 | 0.1281 |
| Vol x0.5, skip spiked markets | 1151 | 79% | +165.08 | +1.5% | 0.93 | 1.07 | -177 | +342 | 93% | 0.1814 | 0.1621 |
| Vol x0.5, against the 24h trend | 867 | 79% | +153.82 | +1.8% | 0.99 | 1.22 | -186 | +339 | 93% | 0.181 | 0.1623 |
| Fat-tail, moves x0.5 | 2032 | 73% | +149.50 | +0.8% | 0.52 | 0.37 | -192 | +342 | 90% | 0.2215 | 0.1946 |
| Vol x0.5, calm market only | 1087 | 80% | +136.46 | +1.3% | 0.81 | 0.9 | -108 | +245 | 92% | 0.1755 | 0.1595 |
| Vol x0.5 | 1881 | 78% | +118.31 | +0.6% | 0.51 | 0.59 | -287 | +405 | 93% | 0.1898 | 0.167 |
| Vol x0.5, against trend + skip spikes | 601 | 80% | +107.53 | +1.8% | 0.85 | 0.91 | -60 | +168 | 93% | 0.175 | 0.1575 |
| Bayes price-level, 99% sure | 428 | 92% | +107.02 | +2.6% | 1.75 | 1.65 | +84 | +23 | 93% | 0.0733 | 0.0748 |
| Vol x0.5, skip news in window | 1853 | 78% | +98.71 | +0.5% | 0.43 | 0.51 | -303 | +402 | 93% | 0.1903 | 0.1671 |
| Long-shot fade (no model) | 1409 | 96% | +72.52 | +0.5% | 1.02 | 1.12 | -26 | +98 | – | – | 0.0357 |
| Vol x0.5, skip news days | 1764 | 78% | +60.10 | +0.4% | 0.26 | 0.34 | -311 | +372 | 93% | 0.1908 | 0.167 |
| Vol x0.5, news days only | 117 | 80% | +58.21 | +5.1% | 1.02 | 0.99 | +6 | +52 | 93% | 0.1748 | 0.1665 |
| Bayes: market prior + full vol | 3 | 67% | -6.07 | -20.9% | -0.53 | -0.69 | +2 | -8 | 92% | 0.2927 | 0.2732 |
| Vol x0.5, busy market only | 794 | 76% | -18.15 | -0.2% | -0.12 | -0.12 | -203 | +185 | 93% | 0.2094 | 0.1772 |
| Vol x0.5, with the 24h trend | 1014 | 77% | -35.51 | -0.4% | -0.19 | -0.63 | -147 | +112 | 93% | 0.1974 | 0.171 |
| Fat-tail, moves x0.75 | 1327 | 73% | -42.21 | -0.3% | -0.16 | -0.19 | -241 | +199 | 86% | 0.2086 | 0.1906 |
| Vol x0.5, weekdays only | 1622 | 77% | -67.72 | -0.4% | -0.32 | -0.31 | -318 | +250 | 93% | 0.2004 | 0.1732 |
| Bayes: market prior + fat-tail | 33 | 55% | -73.02 | -22.4% | -1.68 | -0.79 | -45 | -28 | 81% | 0.3291 | 0.2824 |
| Vol x0.5, stop loss 25c | 1881 | 65% | -408.05 | -2.2% | -2.13 | -2.32 | -739 | +331 | 93% | 0.3033 | 0.2326 |
| Vol x0.75 | 881 | 71% | -624.38 | -7.2% | -2.65 | -2.87 | -311 | -313 | 84% | 0.1705 | 0.1519 |
| Fat-tail (actual past moves) | 761 | 62% | -704.67 | -9.3% | -2.39 | -2.14 | -747 | +42 | 76% | 0.1975 | 0.1776 |
| Vol x0.5, take profit 10c | 1881 | 81% | -710.95 | -3.9% | -3.54 | -3.19 | -685 | -26 | 93% | 0.165 | 0.1544 |
| Heavy-volume move: follow | 1332 | 62% | -781.48 | -5.9% | -2.37 | -1.66 | -630 | -152 | – | – | 0.1827 |
| Heavy-volume move (10c, 5x): follow | 780 | 60% | -918.97 | -11.8% | -4.1 | -3.03 | -496 | -423 | – | – | 0.1832 |
| Vol x0.5, stop loss 10c | 1881 | 47% | -1039.45 | -5.7% | -6.57 | -6.63 | -1088 | +48 | 93% | 0.4553 | 0.322 |
| Combined: 5+ strategies agree | 2423 | 71% | -1042.05 | -4.4% | -2.39 | -3.37 | -1034 | -8 | 84% | 0.1759 | 0.1566 |
| Vol x0.5, take profit 15c / stop 15c | 1881 | 58% | -1106.01 | -6.0% | -7.18 | -7.4 | -1125 | +19 | 93% | 0.3677 | 0.2726 |
| Options vol x0.85, 5c gap | 903 | 57% | -1142.17 | -12.6% | -2.73 | -2.53 | -907 | -235 | 67% | 0.1227 | 0.1124 |
| v1 + 50% market blend | 354 | 32% | -1268.53 | -34.9% | -3.99 | -3.89 | -745 | -523 | 43% | 0.1161 | 0.104 |
| Heavy-volume move (10c, 5x): fade | 828 | 37% | -1279.88 | -15.1% | -3.05 | -3.01 | -614 | -666 | – | – | 0.1739 |
| Options vol, 8c gap | 452 | 25% | -1491.19 | -31.8% | -3.49 | -2.81 | -997 | -495 | 41% | 0.1167 | 0.0891 |
| v1 (what we ran live) | 535 | 38% | -1692.38 | -31.0% | -4.58 | -4.19 | -829 | -863 | 54% | 0.1288 | 0.0999 |
| Vol x0.5, limit order | 1011 | 60% | -1854.63 | -19.0% | -8.98 | -9.39 | -1174 | -681 | 92% | 0.3447 | 0.2544 |
| Options vol, NO only | 665 | 33% | -1897.32 | -27.8% | -3.94 | -3.5 | -1244 | -654 | 47% | 0.1249 | 0.1049 |
| Vol x0.5, limit order (strict fill) | 972 | 58% | -2000.84 | -21.3% | -9.87 | -10.01 | -1239 | -761 | 92% | 0.3581 | 0.2617 |
| Vol x0.5 5c edge, limit order | 1111 | 60% | -2102.72 | -19.6% | -9.69 | -10.07 | -1330 | -773 | 91% | 0.3344 | 0.2493 |
| Heavy-volume move: fade | 1385 | 36% | -2330.09 | -16.4% | -4.22 | -4.34 | -996 | -1334 | – | – | 0.1758 |
| Options vol, 5c gap | 763 | 33% | -2348.99 | -29.9% | -4.84 | -4.75 | -1268 | -1081 | 46% | 0.1152 | 0.0952 |
| Combined: 3+ strategies agree | 3639 | 66% | -2721.19 | -7.5% | -4.56 | -5.06 | -2057 | -664 | 82% | 0.1726 | 0.1541 |
| Kalshi price-spike fade (no model) | 1349 | 30% | -3072.80 | -22.1% | -5.44 | -5.02 | -1737 | -1336 | – | – | 0.1539 |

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
| 0.4 | 2104 | +150.58 | +0.7% |
| 0.5 | 1881 | +118.31 | +0.6% |
| 0.6 | 1500 | -251.24 | -1.7% |
| 0.75 | 881 | -624.38 | -7.2% |
| 1.0 | 535 | -1692.38 | -31.0% |
| 1.25 | 642 | -2655.20 | -39.6% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1723 | -126.38 | -0.8% |
| 0.7 | 1397 | -731.63 | -5.3% |
| 0.8 | 1049 | -829.42 | -8.0% |
| 0.9 | 831 | -1613.56 | -19.2% |
| 1.0 | 763 | -2348.99 | -29.9% |
| 1.1 | 840 | -3268.57 | -37.4% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2113 | +182.66 | +0.9% |
| 0.5 | 1667 | +401.01 | +2.5% |
| 0.6 | 1132 | +331.95 | +3.0% |
| 0.75 | 500 | -71.55 | -1.5% |
| 1.0 | 380 | -1217.46 | -31.2% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2231 | +157.14 | +0.7% |
| 0.5 | 2032 | +149.50 | +0.8% |
| 0.6 | 1784 | +196.20 | +1.1% |
| 0.75 | 1327 | -42.21 | -0.3% |
| 0.9 | 932 | -499.84 | -5.4% |
| 1.0 | 761 | -704.67 | -9.3% |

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
| 2026-Q4 | 174 | 1.278 |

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
| Quarter | 2026-Q4 | 134 | -217 | 38% |
| Price paid | 0.00-0.10 | 78 | -552 | 3% |
| Price paid | 0.10-0.30 | 230 | -1175 | 8% |
| Price paid | 0.30-0.50 | 3 | -9 | 33% |
| Price paid | 0.50-0.70 | 16 | +8 | 69% |
| Price paid | 0.70-0.90 | 207 | +34 | 82% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 27 | +137 | 48% |
| Model vs market gap | 0.10-0.20 | 459 | -1486 | 39% |
| Model vs market gap | 0.20-0.35 | 49 | -344 | 24% |
| Side | no | 348 | -999 | 39% |
| Side | yes | 187 | -694 | 36% |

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
| Quarter | 2026-Q4 | 236 | +125 | 79% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 5 | -53 | 0% |
| Price paid | 0.30-0.50 | 3 | +23 | 67% |
| Price paid | 0.50-0.70 | 238 | +135 | 71% |
| Price paid | 0.70-0.90 | 1624 | +36 | 79% |
| Price paid | 0.90-1.01 | 9 | -2 | 89% |
| Model vs market gap | 0.05-0.10 | 16 | -22 | 75% |
| Model vs market gap | 0.10-0.20 | 1286 | +59 | 80% |
| Model vs market gap | 0.20-0.35 | 578 | +77 | 74% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 1071 | +99 | 78% |
| Side | yes | 810 | +19 | 78% |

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
| Quarter | 2026-Q4 | 41 | +54 | 83% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 5 | -53 | 0% |
| Price paid | 0.30-0.50 | 2 | +12 | 50% |
| Price paid | 0.50-0.70 | 33 | +89 | 85% |
| Price paid | 0.70-0.90 | 211 | +164 | 87% |
| Price paid | 0.90-1.01 | 6 | -5 | 83% |
| Model vs market gap | 0.05-0.10 | 6 | -28 | 50% |
| Model vs market gap | 0.10-0.20 | 196 | +145 | 86% |
| Model vs market gap | 0.20-0.35 | 56 | +65 | 79% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 160 | +199 | 88% |
| Side | yes | 99 | -13 | 78% |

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
| Quarter | 2026-Q4 | 205 | -67 | 37% |
| Price paid | 0.10-0.30 | 751 | -3002 | 13% |
| Price paid | 0.30-0.50 | 317 | -389 | 35% |
| Price paid | 0.50-0.70 | 196 | +176 | 66% |
| Price paid | 0.70-0.90 | 85 | +142 | 89% |
| Model vs market gap | no model | 1349 | -3073 | 30% |
| Side | no | 653 | -1248 | 43% |
| Side | yes | 696 | -1825 | 18% |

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
| Quarter | 2026-Q4 | 72 | +59 | 85% |
| Price paid | 0.10-0.30 | 1 | -11 | 0% |
| Price paid | 0.50-0.70 | 43 | +38 | 74% |
| Price paid | 0.70-0.90 | 489 | +209 | 84% |
| Price paid | 0.90-1.01 | 5 | -17 | 60% |
| Model vs market gap | 0.05-0.10 | 13 | -3 | 85% |
| Model vs market gap | 0.10-0.20 | 445 | +190 | 83% |
| Model vs market gap | 0.20-0.35 | 80 | +32 | 78% |
| Side | no | 302 | +171 | 84% |
| Side | yes | 236 | +48 | 81% |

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
| Quarter | 2026-Q4 | 277 | +164 | 81% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 3 | +23 | 67% |
| Price paid | 0.50-0.70 | 161 | +108 | 72% |
| Price paid | 0.70-0.90 | 1493 | +306 | 81% |
| Price paid | 0.90-1.01 | 8 | -14 | 75% |
| Model vs market gap | 0.05-0.10 | 25 | +5 | 88% |
| Model vs market gap | 0.10-0.20 | 1320 | +291 | 81% |
| Model vs market gap | 0.20-0.35 | 318 | +100 | 76% |
| Model vs market gap | 0.35-1.01 | 4 | +6 | 50% |
| Side | no | 971 | +320 | 81% |
| Side | yes | 696 | +81 | 80% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 93 | -18 | 91% |
| Quarter | 2025-Q3 | 21 | -41 | 71% |
| Quarter | 2025-Q4 | 4 | +2 | 75% |
| Quarter | 2026-Q1 | 7 | +10 | 100% |
| Quarter | 2026-Q2 | 140 | +32 | 91% |
| Quarter | 2026-Q3 | 238 | +115 | 94% |
| Quarter | 2026-Q4 | 287 | +97 | 92% |
| Price paid | 0.50-0.70 | 6 | +39 | 100% |
| Price paid | 0.70-0.90 | 228 | +117 | 89% |
| Price paid | 0.90-1.01 | 556 | +42 | 94% |
| Model vs market gap | 0.00-0.05 | 522 | +115 | 94% |
| Model vs market gap | 0.05-0.10 | 250 | +66 | 89% |
| Model vs market gap | 0.10-0.20 | 18 | +16 | 94% |
| Side | no | 348 | +135 | 94% |
| Side | yes | 442 | +63 | 90% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 139 | -79 | 74% |
| Quarter | 2026-Q1 | 52 | +90 | 90% |
| Quarter | 2026-Q2 | 48 | +70 | 90% |
| Quarter | 2026-Q3 | 77 | +58 | 86% |
| Quarter | 2026-Q4 | 72 | +59 | 85% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 50 | +73 | 78% |
| Price paid | 0.70-0.90 | 335 | +144 | 84% |
| Price paid | 0.90-1.01 | 2 | -9 | 50% |
| Model vs market gap | 0.05-0.10 | 13 | -2 | 85% |
| Model vs market gap | 0.10-0.20 | 289 | +200 | 85% |
| Model vs market gap | 0.20-0.35 | 85 | -5 | 73% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 220 | +204 | 85% |
| Side | yes | 168 | -6 | 79% |

## FAILED: Weather: daily highs (retired 2026-12-11, no new trades): late entries

2763 events, 2025-03-21 to 2026-12-13.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Late long-shot fade 1-4c (+32 on 996 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Late long-shot fade 1-4c | 996 | 99% | +32.03 | +0.3% | 1.03 | 1.52 | -4 | +37 | – | – | 0.0101 |
| Bayes price-level, 99% sure | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Late long-shot fade | 765 | 96% | -2.18 | -0.0% | -0.03 | -0.2 | -40 | +37 | – | – | 0.0425 |
| Combined: 3+ strategies agree | 698 | 80% | -16.55 | -0.2% | -0.13 | -0.08 | +23 | -40 | 92% | 0.1538 | 0.1518 |
| Late favorite 90-97c | 852 | 95% | -18.09 | -0.2% | -0.26 | -0.26 | +4 | -22 | – | – | 0.0513 |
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

## FAILED: Weather: daily lows (retired 2026-12-11, no new trades): late entries

1981 events, 2025-12-13 to 2026-12-13.

**Verdict:** Heavy-volume move: fade: +582 on 792 trades (+7.1% per $ staked, t=1.03), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy-volume move: fade | 792 | 36% | +581.83 | +7.1% | 1.03 | 0.87 | +522 | +60 | – | – | 0.1682 |
| Heavy-volume move (10c, 5x): fade | 348 | 32% | +294.13 | +8.2% | 0.74 | 0.11 | +133 | +161 | – | – | 0.1665 |
| Combined: rolling best (past 6 months) | 373 | 35% | +151.20 | +3.9% | 0.4 | 0.1 | -222 | +373 | – | – | 0.1674 |
| Bayes price-level, 99% sure | 10 | 60% | +41.84 | +40.6% | 1.07 | 1.07 | +22 | +20 | 58% | 0.2435 | 0.2878 |
| Bayes price-level, 95% sure | 42 | 50% | +14.90 | +3.5% | 0.22 | 0.25 | -41 | +56 | 61% | 0.2828 | 0.2834 |
| Late favorite 90-97c | 926 | 94% | -70.87 | -0.8% | -1.01 | -1.01 | -55 | -16 | – | – | 0.0535 |
| Late long-shot fade 1-4c | 2054 | 98% | -190.36 | -0.9% | -2.84 | -2.66 | -202 | +12 | – | – | 0.0218 |
| Late favorite 80-90c | 386 | 82% | -209.78 | -5.6% | -2.49 | -2.49 | -110 | -100 | – | – | 0.1449 |
| Combined: 5+ strategies agree | 386 | 82% | -209.78 | -5.6% | -2.49 | -2.49 | -110 | -100 | – | – | 0.1449 |
| Late fav 80-90c, take profit 10c | 386 | 83% | -261.30 | -6.9% | -3.18 | -3.18 | -133 | -129 | – | – | 0.1431 |
| Combined: 3+ strategies agree | 442 | 79% | -261.30 | -6.0% | -2.56 | -2.68 | -174 | -87 | 55% | 0.1882 | 0.1595 |
| Late long-shot fade | 1423 | 93% | -364.85 | -2.7% | -3.86 | -3.58 | -269 | -96 | – | – | 0.0621 |
| Heavy-volume move (10c, 5x): follow | 261 | 62% | -395.32 | -15.3% | -3.0 | -2.42 | -233 | -163 | – | – | 0.1791 |
| Late fav 80-90c, stop loss 25c | 386 | 62% | -413.00 | -10.9% | -5.98 | -5.98 | -268 | -145 | – | – | 0.2823 |
| Late fav 80-90c, take profit 15c / stop 15c | 386 | 49% | -446.14 | -11.8% | -7.84 | -7.84 | -269 | -178 | – | – | 0.3733 |
| Late fav 80-90c, stop loss 10c | 386 | 39% | -449.11 | -11.9% | -8.71 | -8.71 | -268 | -181 | – | – | 0.4376 |
| Late favorite 50-80c | 455 | 57% | -708.72 | -15.8% | -4.47 | -4.47 | -229 | -480 | – | – | 0.2391 |
| Heavy-volume move: follow | 629 | 56% | -1315.08 | -21.0% | -5.84 | -5.93 | -620 | -695 | – | – | 0.1776 |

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
| Quarter | 2026-Q4 | 16 | +58 | 69% |
| Price paid | 0.30-0.50 | 26 | +62 | 54% |
| Price paid | 0.50-0.70 | 13 | -17 | 54% |
| Price paid | 0.70-0.90 | 3 | -30 | 0% |
| Model vs market gap | 0.05-0.10 | 4 | -8 | 50% |
| Model vs market gap | 0.10-0.20 | 30 | +7 | 50% |
| Model vs market gap | 0.20-0.35 | 8 | +15 | 50% |
| Side | no | 39 | +45 | 54% |
| Side | yes | 3 | -30 | 0% |

Why: Heavy-volume move: fade

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 6 | +58 | 33% |
| Quarter | 2026-Q1 | 194 | -156 | 34% |
| Quarter | 2026-Q2 | 219 | +529 | 40% |
| Quarter | 2026-Q3 | 224 | -257 | 31% |
| Quarter | 2026-Q4 | 149 | +408 | 42% |
| Price paid | 0.10-0.30 | 492 | +286 | 18% |
| Price paid | 0.30-0.50 | 117 | +246 | 47% |
| Price paid | 0.50-0.70 | 61 | +3 | 62% |
| Price paid | 0.70-0.90 | 118 | +43 | 84% |
| Price paid | 0.90-1.01 | 4 | +4 | 100% |
| Model vs market gap | no model | 792 | +582 | 36% |
| Side | no | 457 | +392 | 43% |
| Side | yes | 335 | +190 | 27% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q3 | 224 | -257 | 31% |
| Quarter | 2026-Q4 | 149 | +408 | 42% |
| Price paid | 0.10-0.30 | 239 | -52 | 17% |
| Price paid | 0.30-0.50 | 55 | +173 | 53% |
| Price paid | 0.50-0.70 | 27 | +35 | 70% |
| Price paid | 0.70-0.90 | 49 | -8 | 80% |
| Price paid | 0.90-1.01 | 3 | +3 | 100% |
| Model vs market gap | no model | 373 | +151 | 35% |
| Side | no | 233 | -44 | 40% |
| Side | yes | 140 | +196 | 28% |

## Bitcoin: last 1-3 hours

645 events, 2025-03-22 to 2026-12-27.

**Verdict:** Late long-shot fade 1-4c: +95 on 996 trades (+1.0% per $ staked, t=5.46), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bayes price-level, 95% sure | 1071 | 92% | +174.89 | +1.7% | 1.79 | 2.46 | +67 | +108 | 94% | 0.0716 | 0.072 |
| Bayes price-level, 99% sure | 616 | 93% | +121.81 | +2.1% | 1.76 | 1.52 | +128 | -6 | 95% | 0.062 | 0.0624 |
| Late long-shot fade | 853 | 97% | +108.70 | +1.3% | 2.19 | 2.03 | +35 | +74 | – | – | 0.0303 |
| Late long-shot fade 1-4c | 996 | 100% | +94.83 | +1.0% | 5.46 | 4.2 | +44 | +50 | – | – | 0.0033 |
| Combined: rolling best (past 6 months) | 818 | 96% | +76.66 | +1.0% | 1.21 | 0.85 | +26 | +50 | 94% | 0.0797 | 0.0387 |
| Combined: 3+ strategies agree | 293 | 89% | +70.35 | +2.5% | 1.15 | 1.28 | +13 | +58 | 90% | 0.106 | 0.0925 |
| Late favorite 50-80c | 33 | 70% | +10.29 | +3.1% | 0.26 | 0.26 | -27 | +37 | – | – | 0.2166 |
| Late favorite 90-97c | 218 | 96% | +9.61 | +0.5% | 0.31 | 0.31 | +33 | -23 | – | – | 0.04 |
| Late favorite 80-90c | 50 | 88% | +3.81 | +0.8% | 0.17 | 0.17 | +1 | +2 | – | – | 0.1086 |
| Combined: 5+ strategies agree | 50 | 88% | +3.81 | +0.8% | 0.17 | 0.17 | +1 | +2 | – | – | 0.1086 |
| Late fav 80-90c, take profit 10c | 50 | 88% | +2.18 | +0.4% | 0.11 | 0.11 | +1 | +1 | – | – | 0.1086 |
| Late fav 80-90c, stop loss 25c | 50 | 76% | -25.70 | -5.2% | -0.94 | -0.94 | -31 | +6 | – | – | 0.19 |
| Late fav 80-90c, stop loss 10c | 50 | 62% | -43.04 | -8.8% | -1.68 | -1.68 | -47 | +4 | – | – | 0.278 |
| Late fav 80-90c, take profit 15c / stop 15c | 50 | 66% | -44.82 | -9.2% | -1.66 | -1.66 | -46 | +1 | – | – | 0.2548 |
| Heavy-volume move (10c, 5x): follow | 883 | 66% | -772.82 | -8.8% | -3.5 | -2.68 | -391 | -381 | – | – | 0.1789 |
| Heavy-volume move: follow | 1459 | 66% | -1191.80 | -8.2% | -4.07 | -3.49 | -678 | -514 | – | – | 0.1737 |
| Heavy-volume move (10c, 5x): fade | 955 | 31% | -1771.11 | -18.0% | -3.69 | -3.57 | -1091 | -680 | – | – | 0.1668 |
| Heavy-volume move: fade | 1547 | 31% | -3450.66 | -21.6% | -5.82 | -5.06 | -2258 | -1193 | – | – | 0.1589 |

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
| Quarter | 2026-Q4 | 253 | +22 | 100% |
| Price paid | 0.90-1.01 | 996 | +95 | 100% |
| Model vs market gap | no model | 996 | +95 | 100% |
| Side | no | 996 | +95 | 100% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 11 | -3 | 91% |
| Quarter | 2025-Q3 | 58 | +11 | 93% |
| Quarter | 2025-Q4 | 84 | +11 | 92% |
| Quarter | 2026-Q1 | 142 | +37 | 95% |
| Quarter | 2026-Q2 | 260 | +24 | 92% |
| Quarter | 2026-Q3 | 246 | +192 | 96% |
| Quarter | 2026-Q4 | 270 | -98 | 86% |
| Price paid | 0.50-0.70 | 3 | -15 | 33% |
| Price paid | 0.70-0.90 | 435 | +114 | 86% |
| Price paid | 0.90-1.01 | 633 | +76 | 96% |
| Model vs market gap | 0.00-0.05 | 509 | +65 | 96% |
| Model vs market gap | 0.05-0.10 | 491 | +62 | 88% |
| Model vs market gap | 0.10-0.20 | 71 | +48 | 87% |
| Side | no | 179 | +14 | 90% |
| Side | yes | 892 | +161 | 92% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 50 | -0 | 96% |
| Quarter | 2025-Q4 | 31 | +4 | 100% |
| Quarter | 2026-Q1 | 127 | +17 | 100% |
| Quarter | 2026-Q2 | 260 | +14 | 99% |
| Quarter | 2026-Q3 | 172 | +133 | 96% |
| Quarter | 2026-Q4 | 178 | -90 | 85% |
| Price paid | 0.70-0.90 | 142 | -5 | 83% |
| Price paid | 0.90-1.01 | 676 | +81 | 98% |
| Model vs market gap | 0.00-0.05 | 170 | +41 | 97% |
| Model vs market gap | 0.05-0.10 | 169 | -18 | 85% |
| Model vs market gap | 0.10-0.20 | 11 | +19 | 91% |
| Model vs market gap | no model | 468 | +34 | 99% |
| Side | no | 532 | +39 | 98% |
| Side | yes | 286 | +38 | 91% |

## Ethereum

640 events, 2025-03-27 to 2026-12-27.

**Verdict:** Bayes price-level, 95% sure: +75 on 57 trades (+13.3% per $ staked, t=1.73), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5, against trend + skip spikes | 476 | 84% | +159.04 | +3.4% | 1.61 | 1.46 | -27 | +186 | 93% | 0.1416 | 0.1356 |
| Time-of-day vol x0.5 | 1355 | 81% | +155.23 | +1.2% | 0.84 | 1.51 | -116 | +271 | 92% | 0.1607 | 0.1481 |
| Time-of-day vol x0.5, skip spikes | 867 | 82% | +147.20 | +1.7% | 1.08 | 0.95 | -46 | +193 | 92% | 0.1541 | 0.1438 |
| Vol x0.5, weekends only | 172 | 83% | +134.51 | +8.0% | 1.4 | 1.52 | +0 | +134 | 92% | 0.1347 | 0.1327 |
| Bayes price-level, 95% sure | 57 | 81% | +75.11 | +13.3% | 1.73 | 1.73 | +50 | +25 | 77% | 0.1416 | 0.1516 |
| Market favorite (no model) | 123 | 64% | +61.33 | +5.0% | 0.67 | 0.67 | +88 | -27 | – | – | 0.2055 |
| Vol x0.5, calm market only | 807 | 79% | +20.72 | +0.3% | 0.12 | 0.66 | -243 | +264 | 92% | 0.1749 | 0.1589 |
| Fat-tail (actual past moves) | 420 | 69% | +7.83 | +0.2% | 0.04 | 0.08 | -220 | +228 | 80% | 0.188 | 0.1748 |
| Bayes: market prior + full vol | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + fat-tail | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Vol x0.5, skip spiked markets | 989 | 80% | -0.60 | -0.0% | 0.01 | -0.45 | -224 | +224 | 93% | 0.1761 | 0.1583 |
| Vol x0.5, against trend + skip spikes | 539 | 80% | -3.62 | -0.1% | -0.03 | -0.18 | -174 | +170 | 93% | 0.1763 | 0.159 |
| Vol x0.5, 5c edge | 1830 | 79% | -15.76 | -0.1% | -0.07 | 0.39 | -388 | +373 | 91% | 0.1756 | 0.1583 |
| Bayes price-level, 99% sure | 5 | 40% | -25.25 | -51.3% | -1.68 | -1.68 | -20 | -5 | 78% | 0.3167 | 0.2281 |
| Combined: rolling best (past 6 months) | 307 | 79% | -28.69 | -1.0% | -0.3 | -0.44 | -85 | +57 | 93% | 0.1623 | 0.1517 |
| Vol x0.5, news days only | 96 | 76% | -35.89 | -3.8% | -0.69 | -0.98 | -27 | -9 | 93% | 0.1959 | 0.1681 |
| Long-shot fade (no model) | 654 | 95% | -38.33 | -0.6% | -0.65 | -0.57 | -80 | +42 | – | – | 0.0469 |
| Vol x0.75 | 457 | 76% | -54.79 | -1.2% | -0.32 | -0.38 | -159 | +104 | 88% | 0.1609 | 0.1475 |
| Vol x0.5, against the 24h trend | 755 | 78% | -60.45 | -0.8% | -0.39 | -0.48 | -286 | +226 | 93% | 0.1821 | 0.1626 |
| Vol x0.5, with the 24h trend | 775 | 78% | -92.36 | -1.2% | -0.63 | -0.67 | -126 | +34 | 92% | 0.1873 | 0.1639 |
| Fat-tail, moves x0.75 | 1003 | 74% | -101.60 | -1.0% | -0.5 | -0.48 | -215 | +114 | 87% | 0.202 | 0.1849 |
| Regime-scaled vol x0.5 | 1703 | 79% | -101.76 | -0.6% | -0.47 | 0.39 | -374 | +272 | 93% | 0.1801 | 0.1595 |
| Full vol + 50% market blend | 132 | 27% | -109.32 | -8.0% | -0.35 | -0.01 | -144 | +34 | 38% | 0.1413 | 0.1306 |
| Vol x0.5, skip news days | 1434 | 78% | -116.92 | -0.8% | -0.57 | -0.0 | -384 | +267 | 92% | 0.184 | 0.1629 |
| Vol x0.5 (Bitcoin's winner) | 1530 | 78% | -152.81 | -1.0% | -0.72 | -0.28 | -399 | +246 | 92% | 0.1847 | 0.1632 |
| Vol x0.5, skip news in window | 1503 | 78% | -158.41 | -1.1% | -0.75 | -0.23 | -414 | +256 | 92% | 0.1855 | 0.1638 |
| Vol x0.5, NO only | 962 | 78% | -169.81 | -1.8% | -1.05 | -0.95 | -245 | +76 | 92% | 0.1806 | 0.1604 |
| Vol x0.5, busy market only | 723 | 77% | -173.53 | -2.5% | -1.22 | -1.21 | -165 | -9 | 93% | 0.1956 | 0.1681 |
| Fat-tail, moves x0.5 | 1865 | 75% | -229.05 | -1.2% | -0.89 | -0.53 | -396 | +167 | 90% | 0.2058 | 0.1803 |
| Vol x0.5, weekdays only | 1358 | 78% | -287.32 | -2.2% | -1.46 | -1.23 | -405 | +118 | 93% | 0.191 | 0.1671 |
| Options vol, NO only | 246 | 30% | -315.17 | -12.4% | -0.75 | -0.5 | -718 | +403 | 44% | 0.1244 | 0.1025 |
| Options vol x0.85, 5c gap | 488 | 58% | -408.75 | -8.4% | -1.04 | -0.81 | -584 | +176 | 68% | 0.1359 | 0.1228 |
| Heavy-volume move (10c, 5x): follow | 440 | 60% | -557.93 | -12.7% | -3.29 | -3.15 | -320 | -238 | – | – | 0.1802 |
| Vol x0.5, take profit 10c | 1530 | 81% | -588.87 | -3.9% | -3.16 | -2.36 | -596 | +7 | 92% | 0.1645 | 0.1526 |
| Options vol, 8c gap | 215 | 19% | -609.82 | -27.3% | -1.56 | -1.21 | -800 | +190 | 38% | 0.1306 | 0.0969 |
| Vol x0.5, stop loss 25c | 1530 | 65% | -674.00 | -4.5% | -3.64 | -2.97 | -751 | +77 | 92% | 0.3003 | 0.2344 |
| Combined: 5+ strategies agree | 1843 | 74% | -745.08 | -4.1% | -2.13 | -1.69 | -779 | +34 | 87% | 0.1762 | 0.1596 |
| Full vol (v1 rule) | 263 | 31% | -749.11 | -27.7% | -2.18 | -1.64 | -857 | +107 | 48% | 0.134 | 0.1043 |
| Heavy-volume move (10c, 5x): fade | 489 | 35% | -880.22 | -17.5% | -2.7 | -2.88 | -231 | -650 | – | – | 0.1646 |
| Vol x0.5, take profit 15c / stop 15c | 1530 | 58% | -959.01 | -6.4% | -6.44 | -5.15 | -865 | -94 | 92% | 0.3647 | 0.277 |
| Heavy-volume move: fade | 872 | 38% | -1058.69 | -11.8% | -2.38 | -2.78 | -486 | -573 | – | – | 0.1723 |
| Vol x0.5, stop loss 10c | 1530 | 48% | -1081.18 | -7.2% | -7.21 | -6.77 | -964 | -117 | 92% | 0.4469 | 0.3258 |
| Heavy-volume move: follow | 808 | 57% | -1102.08 | -13.7% | -4.26 | -3.9 | -462 | -640 | – | – | 0.1851 |
| Options vol, 5c gap | 433 | 24% | -1247.41 | -27.8% | -2.51 | -1.85 | -1381 | +134 | 40% | 0.1228 | 0.0982 |
| Combined: 3+ strategies agree | 2610 | 66% | -1727.81 | -6.7% | -3.02 | -2.16 | -1393 | -335 | 84% | 0.1714 | 0.1579 |
| Vol x0.5, limit order | 765 | 57% | -1767.71 | -23.9% | -9.54 | -10.61 | -1155 | -613 | 92% | 0.3567 | 0.2671 |
| Vol x0.5, limit order (strict fill) | 743 | 56% | -1820.98 | -25.4% | -9.91 | -10.94 | -1182 | -639 | 92% | 0.3671 | 0.2738 |
| Vol x0.5 5c edge, limit order | 895 | 58% | -2005.45 | -23.2% | -10.07 | -11.32 | -1291 | -714 | 91% | 0.3435 | 0.2616 |
| Kalshi price-spike fade (no model) | 1125 | 31% | -2409.00 | -20.8% | -4.76 | -4.34 | -909 | -1500 | – | – | 0.1705 |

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
| 0.3 | 2173 | -0.07 | -0.0% |
| 0.4 | 1920 | -216.67 | -1.1% |
| 0.5 | 1530 | -152.81 | -1.0% |
| 0.6 | 1037 | -221.06 | -2.2% |
| 0.75 | 457 | -54.79 | -1.2% |
| 1.0 | 263 | -749.11 | -27.7% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 1835 | +102.45 | +0.6% |
| 0.5 | 1355 | +155.23 | +1.2% |
| 0.6 | 767 | -64.90 | -0.9% |
| 0.75 | 269 | -129.79 | -4.9% |
| 1.0 | 277 | -824.72 | -28.6% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2128 | -43.23 | -0.2% |
| 0.5 | 1865 | -229.05 | -1.2% |
| 0.6 | 1522 | -42.19 | -0.3% |
| 0.75 | 1003 | -101.60 | -1.0% |
| 0.9 | 601 | -145.76 | -2.5% |
| 1.0 | 420 | +7.83 | +0.2% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1463 | -323.43 | -2.3% |
| 0.7 | 967 | -368.87 | -3.9% |
| 0.8 | 588 | -415.85 | -7.1% |
| 0.9 | 424 | -665.57 | -15.5% |
| 1.0 | 433 | -1247.41 | -27.8% |
| 1.1 | 577 | -2642.39 | -43.8% |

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
| Quarter | 2026-Q4 | 138 | -359 | 30% |
| Price paid | 0.10-0.30 | 559 | -2106 | 13% |
| Price paid | 0.30-0.50 | 321 | -326 | 36% |
| Price paid | 0.50-0.70 | 190 | +21 | 60% |
| Price paid | 0.70-0.90 | 55 | +2 | 76% |
| Model vs market gap | no model | 1125 | -2409 | 31% |
| Side | no | 520 | -1249 | 34% |
| Side | yes | 605 | -1160 | 28% |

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
| Quarter | 2026-Q4 | 78 | +12 | 82% |
| Price paid | 0.50-0.70 | 44 | +47 | 75% |
| Price paid | 0.70-0.90 | 411 | +112 | 84% |
| Price paid | 0.90-1.01 | 21 | -0 | 90% |
| Model vs market gap | 0.05-0.10 | 8 | +9 | 100% |
| Model vs market gap | 0.10-0.20 | 427 | +158 | 84% |
| Model vs market gap | 0.20-0.35 | 40 | -12 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 228 | +137 | 86% |
| Side | yes | 248 | +22 | 81% |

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
| Quarter | 2026-Q4 | 224 | +93 | 81% |
| Price paid | 0.10-0.30 | 5 | +10 | 20% |
| Price paid | 0.50-0.70 | 164 | +2 | 67% |
| Price paid | 0.70-0.90 | 1141 | +119 | 83% |
| Price paid | 0.90-1.01 | 45 | +24 | 96% |
| Model vs market gap | 0.05-0.10 | 19 | -9 | 84% |
| Model vs market gap | 0.10-0.20 | 1190 | +164 | 82% |
| Model vs market gap | 0.20-0.35 | 144 | -55 | 71% |
| Model vs market gap | 0.35-1.01 | 2 | +56 | 100% |
| Side | no | 679 | +24 | 81% |
| Side | yes | 676 | +131 | 81% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 2 | +2 | 100% |
| Quarter | 2025-Q3 | 5 | +5 | 100% |
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q2 | 12 | +24 | 75% |
| Quarter | 2026-Q3 | 17 | +29 | 76% |
| Quarter | 2026-Q4 | 20 | +25 | 85% |
| Price paid | 0.50-0.70 | 37 | +40 | 70% |
| Price paid | 0.70-0.90 | 13 | +29 | 100% |
| Price paid | 0.90-1.01 | 7 | +7 | 100% |
| Model vs market gap | 0.05-0.10 | 35 | +73 | 91% |
| Model vs market gap | 0.10-0.20 | 22 | +2 | 64% |
| Side | no | 2 | -9 | 50% |
| Side | yes | 55 | +84 | 82% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 76 | -4 | 80% |
| Quarter | 2025-Q4 | 81 | -86 | 73% |
| Quarter | 2026-Q2 | 26 | -16 | 62% |
| Quarter | 2026-Q3 | 46 | +64 | 94% |
| Quarter | 2026-Q4 | 78 | +12 | 82% |
| Price paid | 0.30-0.50 | 3 | -5 | 33% |
| Price paid | 0.50-0.70 | 38 | -46 | 58% |
| Price paid | 0.70-0.90 | 251 | +18 | 82% |
| Price paid | 0.90-1.01 | 15 | +4 | 93% |
| Model vs market gap | 0.05-0.10 | 7 | +8 | 100% |
| Model vs market gap | 0.10-0.20 | 249 | +3 | 82% |
| Model vs market gap | 0.20-0.35 | 25 | -24 | 68% |
| Model vs market gap | no model | 26 | -16 | 62% |
| Side | no | 133 | +73 | 86% |
| Side | yes | 174 | -101 | 74% |
