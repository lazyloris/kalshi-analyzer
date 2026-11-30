# Backtest (2026-11-30)

Flat $10 per trade at the ask plus Kalshi fees, held to settlement. Prices are real hourly Kalshi quotes. Forecasts are archived NWS-blend (NBM) runs 1-2 days old. Bias/sigma learned only from earlier days.

## Live paper books vs backtest

| Book | Settled | Open | Live P&L | Live return/$ | Backtest rule | Backtest return/$ |
|---|---|---|---|---|---|---|
| bitcoin | 44 | 4 | +46.67 | +10.8% | c_vol50 | +0.4% |
| bitcoin_tod | 43 | 4 | +40.55 | +9.6% | s_combo_tod | +2.7% |
| ethereum | 42 | 4 | +27.49 | +6.7% | a_vol50 | -1.4% |
| ethereum_tod | 42 | 4 | +13.28 | +3.2% | s_combo_tod | +2.1% |
| weather_high | 224 | 24 | -12.55 | -0.6% | fade | +0.1% |
| weather_low | 129 | 17 | -20.19 | -1.6% | fade | +0.3% |

Live numbers need ~100 settled trades before they mean much.

## Weather: daily highs

3856 events, 2025-03-21 to 2026-11-29.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Kalshi price-spike fade (no model) (+171 on 497 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 497 | 45% | +171.13 | +3.4% | 0.54 | 0.32 | -149 | +320 | – | – | 0.196 |
| Long-shot fade (no model) | 5092 | 96% | +52.28 | +0.1% | 0.35 | 0.38 | +61 | -9 | – | – | 0.0431 |
| Bayes: market prior + forecast | 2 | 50% | -4.85 | -24.4% | -0.29 | -0.29 | -10 | +5 | 74% | 0.3459 | 0.3305 |
| Market favorite YES (no model) | 4758 | 51% | -153.44 | -0.3% | -0.23 | -0.23 | -270 | +117 | – | – | 0.2428 |
| Bayes price-level, 99% sure | 1288 | 91% | -171.37 | -1.4% | -1.6 | -1.65 | -20 | -151 | 94% | 0.0782 | 0.0769 |
| Combined: rolling best (past 6 months) | 2942 | 94% | -210.12 | -0.8% | -1.29 | -1.51 | +78 | -288 | – | – | 0.0494 |
| Heavy-volume move (10c, 5x): fade | 319 | 48% | -226.45 | -7.0% | -0.94 | -0.71 | -161 | -65 | – | – | 0.1844 |
| Bayes price-level, 95% sure | 2243 | 88% | -338.58 | -1.6% | -1.97 | -1.84 | -180 | -159 | 91% | 0.0954 | 0.094 |
| Heavy-volume move (10c, 5x): follow | 301 | 49% | -394.87 | -13.0% | -2.08 | -1.94 | -283 | -112 | – | – | 0.1951 |
| Long-shot fade, limit order | 2910 | 92% | -478.63 | -1.8% | -3.27 | -3.28 | -193 | -285 | – | – | 0.0728 |
| Heavy-volume move: fade | 1569 | 48% | -1044.98 | -6.6% | -1.98 | -2.48 | -1054 | +9 | – | – | 0.1881 |
| Combined: 5+ strategies agree | 5158 | 50% | -1097.16 | -2.1% | -1.39 | -0.91 | -370 | -727 | 60% | 0.2199 | 0.2358 |
| Heavy-volume move: follow | 1535 | 49% | -1701.29 | -11.0% | -3.82 | -3.56 | -792 | -910 | – | – | 0.1923 |
| Favorite, stop loss 25c | 4758 | 42% | -2493.34 | -5.2% | -3.92 | -3.92 | -2212 | -281 | – | – | 0.2418 |
| Favorite, take profit 10c | 4758 | 70% | -3684.48 | -7.7% | -8.38 | -8.38 | -2394 | -1290 | – | – | 0.2607 |
| Forecast bracket YES | 820 | 10% | -4060.72 | -47.0% | -7.28 | -7.28 | -1838 | -2223 | 33% | 0.1444 | 0.0874 |
| Favorite, stop loss 10c | 4758 | 28% | -4385.73 | -9.1% | -8.98 | -8.98 | -3044 | -1342 | – | – | 0.2377 |
| Favorite, take profit 15c / stop 15c | 4758 | 47% | -5567.97 | -11.6% | -15.32 | -15.32 | -3853 | -1715 | – | – | 0.2514 |
| Market favorite, limit order | 3882 | 40% | -6490.91 | -16.9% | -9.95 | -9.95 | -4394 | -2097 | – | – | 0.2367 |
| v2 + disagreement cap | 3453 | 33% | -8898.61 | -25.2% | -8.12 | -7.15 | -4486 | -4413 | 54% | 0.2013 | 0.1574 |
| v1 (what we ran live) | 4788 | 34% | -9508.32 | -19.4% | -7.48 | -6.82 | -4835 | -4673 | 63% | 0.2636 | 0.1668 |
| v2 + 50% market blend | 3886 | 31% | -9786.26 | -24.5% | -8.53 | -7.39 | -4997 | -4789 | 47% | 0.1911 | 0.1659 |
| v2 calibrated | 4372 | 32% | -10562.93 | -23.5% | -8.82 | -7.77 | -5560 | -5002 | 58% | 0.2455 | 0.1685 |
| Combined: 3+ strategies agree | 9956 | 46% | -10902.43 | -10.8% | -7.86 | -5.78 | -4128 | -6775 | 62% | 0.2718 | 0.1935 |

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
| 0.6 | 4356 | -10086.90 | -22.6% |
| 0.8 | 4210 | -10370.71 | -24.0% |
| 1.0 | 4372 | -10562.93 | -23.5% |
| 1.25 | 4634 | -9289.21 | -19.6% |
| 1.5 | 4792 | -8205.70 | -16.8% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 5315 | -12172.44 | -22.3% |
| blend 0.0, edge 0.05 | 4981 | -11470.00 | -22.4% |
| blend 0.0, edge 0.08 | 4372 | -10562.93 | -23.5% |
| blend 0.25, edge 0.03 | 5032 | -11903.21 | -23.1% |
| blend 0.25, edge 0.05 | 4516 | -10894.90 | -23.5% |
| blend 0.25, edge 0.08 | 3567 | -9465.41 | -25.8% |
| blend 0.5, edge 0.03 | 4348 | -10714.41 | -24.0% |
| blend 0.5, edge 0.05 | 3388 | -8973.31 | -25.8% |
| blend 0.5, edge 0.08 | 2088 | -4982.31 | -23.2% |
| blend 0.75, edge 0.03 | 2075 | -5656.86 | -26.4% |
| blend 0.75, edge 0.05 | 917 | -2059.43 | -21.7% |
| blend 0.75, edge 0.08 | 244 | -533.98 | -21.1% |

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
| Quarter | 2026-Q4 | 1057 | -2613 | 32% |
| Price paid | 0.00-0.10 | 877 | -3379 | 4% |
| Price paid | 0.10-0.30 | 912 | -4098 | 11% |
| Price paid | 0.30-0.50 | 954 | -1458 | 36% |
| Price paid | 0.50-0.70 | 1292 | -1392 | 54% |
| Price paid | 0.70-0.90 | 336 | -226 | 71% |
| Price paid | 0.90-1.01 | 1 | -10 | 0% |
| Model vs market gap | 0.05-0.10 | 62 | -14 | 16% |
| Model vs market gap | 0.10-0.20 | 2168 | -6041 | 32% |
| Model vs market gap | 0.20-0.35 | 1681 | -3668 | 34% |
| Model vs market gap | 0.35-1.01 | 461 | -840 | 30% |
| Side | no | 2669 | -3285 | 48% |
| Side | yes | 1703 | -7278 | 8% |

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
| Quarter | 2026-Q4 | 284 | +5 | 88% |
| Price paid | 0.30-0.50 | 21 | -85 | 29% |
| Price paid | 0.50-0.70 | 39 | +17 | 54% |
| Price paid | 0.70-0.90 | 691 | -170 | 82% |
| Price paid | 0.90-1.01 | 1492 | -100 | 93% |
| Model vs market gap | 0.00-0.05 | 2010 | -168 | 90% |
| Model vs market gap | 0.05-0.10 | 212 | -86 | 76% |
| Model vs market gap | 0.10-0.20 | 21 | -85 | 29% |
| Side | no | 2181 | -250 | 90% |
| Side | yes | 62 | -88 | 44% |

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
| Austin | day before 10am | 261 | +1.75 | 3.3 |
| Austin | same day 8am | 263 | +1.49 | 2.91 |
| Chicago | day before 10am | 261 | +1.51 | 3.4 |
| Chicago | same day 8am | 259 | +1.31 | 2.83 |
| Denver | day before 10am | 262 | +1.79 | 3.42 |
| Denver | same day 8am | 258 | +1.70 | 2.95 |
| Los Angeles | day before 10am | 260 | +2.25 | 3.78 |
| Los Angeles | same day 8am | 262 | +2.24 | 3.51 |
| Miami | same day 8am | 262 | +1.96 | 2.61 |
| New York | same day 8am | 259 | -0.14 | 2.49 |
| Philadelphia | same day 8am | 258 | +1.73 | 2.87 |

## Weather: daily lows

2340 events, 2025-12-13 to 2026-11-29.

**Verdict:** Long-shot fade (no model): +102 on 3302 trades (+0.3% per $ staked, t=0.92), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Kalshi price-spike fade (no model) | 153 | 54% | +265.40 | +17.1% | 1.4 | 1.27 | -53 | +318 | – | – | 0.2107 |
| Combined: rolling best (past 6 months) | 1646 | 78% | +241.53 | +1.5% | 0.83 | 0.9 | +166 | +76 | – | – | 0.123 |
| Long-shot fade (no model) | 3302 | 96% | +102.43 | +0.3% | 0.92 | 0.98 | +93 | +10 | – | – | 0.0367 |
| Heavy-volume move: follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move: fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): follow | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Heavy-volume move (10c, 5x): fade | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + forecast | 1 | 0% | -10.25 | -100.0% | – | – | +0 | -10 | 49% | 0.2401 | 0.16 |
| Bayes price-level, 99% sure | 217 | 94% | -16.65 | -0.8% | -0.5 | -0.4 | -20 | +4 | 96% | 0.0528 | 0.0529 |
| Bayes price-level, 95% sure | 386 | 94% | -17.37 | -0.5% | -0.33 | -0.27 | -44 | +27 | 96% | 0.0567 | 0.0566 |
| Long-shot fade, limit order | 1738 | 93% | -214.07 | -1.3% | -1.96 | -1.61 | -63 | -151 | – | – | 0.0668 |
| Combined: 5+ strategies agree | 2299 | 46% | -448.57 | -1.9% | -0.84 | -0.94 | +509 | -957 | 55% | 0.227 | 0.2379 |
| Market favorite YES (no model) | 2229 | 47% | -626.85 | -2.8% | -1.25 | -1.25 | +391 | -1018 | – | – | 0.2402 |
| Forecast bracket YES | 590 | 15% | -1802.93 | -29.2% | -3.72 | -3.72 | -1060 | -743 | 35% | 0.1619 | 0.1214 |
| Favorite, take profit 10c | 2229 | 62% | -2860.61 | -12.6% | -8.24 | -8.24 | -1145 | -1715 | – | – | 0.2664 |
| Market favorite, limit order | 1850 | 36% | -3121.34 | -17.0% | -6.38 | -6.38 | -938 | -2183 | – | – | 0.2272 |
| v2 + 50% market blend | 2018 | 30% | -4249.53 | -20.4% | -4.55 | -4.26 | -1310 | -2940 | 41% | 0.1578 | 0.1425 |
| Favorite, stop loss 25c | 2229 | 28% | -5619.56 | -24.8% | -13.35 | -13.35 | -2275 | -3345 | – | – | 0.2286 |
| Favorite, stop loss 10c | 2229 | 14% | -6057.29 | -26.8% | -21.33 | -21.33 | -3034 | -3023 | – | – | 0.2164 |
| v2 calibrated | 2779 | 32% | -6129.24 | -21.4% | -5.99 | -5.52 | -1987 | -4142 | 53% | 0.1995 | 0.1489 |
| v2 + disagreement cap | 2406 | 32% | -6367.16 | -25.8% | -7.02 | -7.19 | -2306 | -4061 | 50% | 0.1752 | 0.1421 |
| Combined: 3+ strategies agree | 4772 | 41% | -6574.52 | -13.5% | -6.22 | -5.39 | -2291 | -4284 | 57% | 0.2327 | 0.1853 |
| Favorite, take profit 15c / stop 15c | 2229 | 28% | -6768.38 | -29.9% | -28.37 | -28.37 | -3439 | -3329 | – | – | 0.2347 |
| v1 (what we ran live) | 4054 | 32% | -11350.02 | -27.3% | -10.12 | -9.1 | -4774 | -6576 | 58% | 0.2263 | 0.1476 |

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
| 0.6 | 3552 | -5730.61 | -15.8% |
| 0.8 | 2840 | -5357.19 | -18.4% |
| 1.0 | 2779 | -6129.24 | -21.4% |
| 1.25 | 3226 | -7606.59 | -23.0% |
| 1.5 | 3773 | -9382.29 | -24.3% |

Sweep: blend

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| blend 0.0, edge 0.03 | 4252 | -9901.24 | -22.7% |
| blend 0.0, edge 0.05 | 3651 | -8789.11 | -23.4% |
| blend 0.0, edge 0.08 | 2779 | -6129.24 | -21.4% |
| blend 0.25, edge 0.03 | 3646 | -8741.17 | -23.3% |
| blend 0.25, edge 0.05 | 2865 | -6257.85 | -21.2% |
| blend 0.25, edge 0.08 | 1869 | -4005.86 | -20.8% |
| blend 0.5, edge 0.03 | 2508 | -5488.22 | -21.2% |
| blend 0.5, edge 0.05 | 1627 | -3495.41 | -20.8% |
| blend 0.5, edge 0.08 | 792 | -802.77 | -9.8% |
| blend 0.75, edge 0.03 | 676 | -966.10 | -13.8% |
| blend 0.75, edge 0.05 | 270 | -719.05 | -25.6% |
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
| Quarter | 2026-Q4 | 564 | -1003 | 32% |
| Price paid | 0.00-0.10 | 594 | -2397 | 4% |
| Price paid | 0.10-0.30 | 851 | -2627 | 12% |
| Price paid | 0.30-0.50 | 333 | -633 | 35% |
| Price paid | 0.50-0.70 | 687 | -364 | 58% |
| Price paid | 0.70-0.90 | 313 | -109 | 74% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 37 | +39 | 22% |
| Model vs market gap | 0.10-0.20 | 1717 | -4756 | 31% |
| Model vs market gap | 0.20-0.35 | 849 | -740 | 35% |
| Model vs market gap | 0.35-1.01 | 176 | -673 | 24% |
| Side | no | 1316 | -1039 | 56% |
| Side | yes | 1463 | -5090 | 10% |

Why: Long-shot fade (no model)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q1 | 950 | -40 | 95% |
| Quarter | 2026-Q2 | 1044 | +162 | 97% |
| Quarter | 2026-Q3 | 976 | -12 | 96% |
| Quarter | 2026-Q4 | 332 | -9 | 96% |
| Price paid | 0.90-1.01 | 3302 | +102 | 96% |
| Model vs market gap | no model | 3302 | +102 | 96% |
| Side | no | 3302 | +102 | 96% |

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
| Quarter | 2026-Q4 | 93 | -24 | 90% |
| Price paid | 0.50-0.70 | 2 | -5 | 50% |
| Price paid | 0.70-0.90 | 15 | +14 | 80% |
| Price paid | 0.90-1.01 | 369 | -26 | 95% |
| Model vs market gap | 0.00-0.05 | 307 | +4 | 95% |
| Model vs market gap | 0.05-0.10 | 62 | -30 | 90% |
| Model vs market gap | 0.10-0.20 | 17 | +9 | 76% |
| Side | no | 369 | -26 | 95% |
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
| Austin | day before 10am | 261 | -2.75 | 4.2 |
| Austin | day before 8pm | 263 | -2.77 | 4.01 |
| Chicago | day before 10am | 261 | -1.57 | 2.96 |
| Chicago | day before 8pm | 263 | -1.37 | 2.61 |
| Denver | day before 10am | 262 | -4.06 | 5.34 |
| Denver | day before 8pm | 263 | -3.89 | 5.13 |
| Los Angeles | day before 10am | 261 | +0.36 | 1.71 |
| Los Angeles | day before 8pm | 263 | +0.47 | 1.61 |
| Miami | day before 8pm | 261 | -0.96 | 2.35 |
| New York | day before 8pm | 263 | -1.49 | 2.71 |
| Philadelphia | day before 8pm | 263 | +0.44 | 2.21 |

## Crypto: Bitcoin 5pm price

617 events, 2025-03-22 to 2026-11-29.

**Verdict:** Vol x0.5, weekends only: +200 on 248 trades (+8.2% per $ staked, t=2.79), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5 | 1590 | 80% | +287.52 | +1.8% | 1.41 | 1.63 | -130 | +418 | 92% | 0.1741 | 0.1599 |
| Time-of-day vol x0.5, skip spikes | 986 | 81% | +262.33 | +2.7% | 1.7 | 1.59 | -132 | +394 | 92% | 0.1639 | 0.154 |
| Vol x0.5, weekends only | 248 | 85% | +199.96 | +8.2% | 2.79 | 2.62 | +36 | +164 | 91% | 0.1172 | 0.1252 |
| Time-of-day vol x0.5, against trend + skip spikes | 519 | 82% | +167.29 | +3.3% | 1.51 | 1.51 | -109 | +276 | 92% | 0.1579 | 0.1489 |
| Regime-scaled vol x0.5 | 1992 | 78% | +160.82 | +0.8% | 0.7 | 0.72 | -224 | +385 | 93% | 0.1899 | 0.1677 |
| Combined: rolling best (past 6 months) | 369 | 82% | +146.69 | +4.1% | 1.54 | 0.65 | -9 | +155 | 92% | 0.1622 | 0.1507 |
| Vol x0.5, skip spiked markets | 1116 | 79% | +133.68 | +1.2% | 0.77 | 0.91 | -149 | +283 | 93% | 0.1828 | 0.1632 |
| Bayes price-level, 95% sure | 700 | 92% | +133.41 | +2.0% | 1.68 | 0.97 | +20 | +114 | 93% | 0.0755 | 0.0764 |
| Vol x0.5, against the 24h trend | 845 | 79% | +101.43 | +1.2% | 0.65 | 0.91 | -196 | +297 | 93% | 0.1844 | 0.1645 |
| Long-shot fade (no model) | 1343 | 96% | +88.56 | +0.7% | 1.31 | 1.24 | -39 | +128 | – | – | 0.0339 |
| Vol x0.5, calm market only | 1054 | 79% | +87.14 | +0.9% | 0.53 | 0.69 | -115 | +202 | 92% | 0.1782 | 0.1609 |
| Vol x0.5, against trend + skip spikes | 589 | 80% | +73.01 | +1.3% | 0.58 | 0.67 | -77 | +150 | 93% | 0.1785 | 0.1594 |
| Bayes price-level, 99% sure | 359 | 92% | +71.18 | +2.1% | 1.24 | 1.23 | +46 | +25 | 93% | 0.0772 | 0.0783 |
| Vol x0.5 | 1822 | 78% | +70.91 | +0.4% | 0.32 | 0.44 | -327 | +398 | 93% | 0.1908 | 0.1677 |
| Vol x0.5, skip news in window | 1798 | 78% | +51.51 | +0.3% | 0.23 | 0.36 | -317 | +369 | 93% | 0.1913 | 0.1679 |
| Vol x0.5, skip news days | 1717 | 78% | +40.13 | +0.2% | 0.18 | 0.31 | -278 | +318 | 93% | 0.1911 | 0.1674 |
| Vol x0.5, news days only | 105 | 78% | +30.78 | +3.0% | 0.58 | 0.56 | -1 | +32 | 93% | 0.1865 | 0.1727 |
| Bayes: market prior + full vol | 3 | 67% | -6.07 | -20.9% | -0.53 | -0.69 | +2 | -8 | 92% | 0.2927 | 0.2732 |
| Vol x0.5, busy market only | 768 | 76% | -16.23 | -0.2% | -0.11 | -0.11 | -208 | +192 | 93% | 0.2081 | 0.1771 |
| Fat-tail, moves x0.5 | 1921 | 73% | -25.30 | -0.1% | -0.1 | -0.21 | -192 | +167 | 89% | 0.2234 | 0.1959 |
| Vol x0.5, with the 24h trend | 977 | 77% | -30.52 | -0.3% | -0.16 | -0.58 | -111 | +80 | 93% | 0.1963 | 0.1705 |
| Bayes: market prior + fat-tail | 17 | 53% | -54.40 | -32.5% | -2.02 | -1.46 | -16 | -38 | 85% | 0.3506 | 0.2928 |
| Vol x0.5, weekdays only | 1574 | 77% | -129.05 | -0.8% | -0.61 | -0.6 | -312 | +183 | 93% | 0.2024 | 0.1744 |
| Fat-tail, moves x0.75 | 1231 | 72% | -152.99 | -1.3% | -0.67 | -0.59 | -218 | +65 | 86% | 0.209 | 0.1913 |
| Vol x0.5, stop loss 25c | 1822 | 65% | -437.83 | -2.5% | -2.34 | -2.5 | -752 | +314 | 93% | 0.305 | 0.234 |
| Vol x0.75 | 830 | 72% | -488.35 | -6.0% | -2.18 | -2.48 | -326 | -162 | 86% | 0.1734 | 0.1552 |
| Heavy-volume move: follow | 1267 | 62% | -699.29 | -5.5% | -2.15 | -1.45 | -608 | -91 | – | – | 0.1838 |
| Vol x0.5, take profit 10c | 1822 | 81% | -742.06 | -4.2% | -3.77 | -3.36 | -695 | -47 | 93% | 0.1666 | 0.1553 |
| Fat-tail (actual past moves) | 679 | 60% | -795.59 | -11.8% | -2.78 | -2.47 | -575 | -221 | 74% | 0.1982 | 0.178 |
| Heavy-volume move (10c, 5x): follow | 752 | 60% | -870.18 | -11.6% | -3.93 | -2.94 | -501 | -369 | – | – | 0.1819 |
| Combined: 5+ strategies agree | 2323 | 71% | -957.48 | -4.2% | -2.19 | -2.76 | -1046 | +89 | 84% | 0.1775 | 0.1577 |
| Vol x0.5, stop loss 10c | 1822 | 47% | -1029.45 | -5.8% | -6.71 | -6.72 | -1081 | +52 | 93% | 0.4579 | 0.3241 |
| Vol x0.5, take profit 15c / stop 15c | 1822 | 57% | -1118.24 | -6.3% | -7.46 | -7.59 | -1101 | -17 | 93% | 0.3709 | 0.2746 |
| Options vol x0.85, 5c gap | 849 | 56% | -1137.70 | -13.4% | -2.75 | -2.55 | -794 | -344 | 66% | 0.1262 | 0.1146 |
| v1 + 50% market blend | 305 | 33% | -1140.58 | -36.5% | -4.15 | -3.89 | -608 | -532 | 44% | 0.1196 | 0.1069 |
| v1 (what we ran live) | 479 | 40% | -1315.87 | -27.0% | -3.6 | -3.31 | -1108 | -208 | 55% | 0.1318 | 0.104 |
| Heavy-volume move (10c, 5x): fade | 798 | 37% | -1345.77 | -16.4% | -3.33 | -3.27 | -586 | -759 | – | – | 0.1728 |
| Options vol, 8c gap | 432 | 24% | -1408.90 | -31.4% | -3.32 | -2.65 | -1119 | -290 | 40% | 0.1164 | 0.0884 |
| Options vol, NO only | 618 | 32% | -1704.58 | -26.8% | -3.57 | -3.21 | -1213 | -491 | 46% | 0.1259 | 0.1055 |
| Vol x0.5, limit order | 978 | 60% | -1829.70 | -19.4% | -9.06 | -9.44 | -1154 | -675 | 93% | 0.3468 | 0.2561 |
| Vol x0.5, limit order (strict fill) | 941 | 58% | -1949.74 | -21.4% | -9.79 | -9.95 | -1167 | -782 | 92% | 0.3603 | 0.2637 |
| Vol x0.5 5c edge, limit order | 1074 | 60% | -2061.17 | -19.9% | -9.72 | -10.1 | -1307 | -754 | 92% | 0.3372 | 0.2515 |
| Options vol, 5c gap | 708 | 32% | -2150.85 | -29.5% | -4.48 | -4.41 | -1436 | -714 | 45% | 0.116 | 0.0954 |
| Heavy-volume move: fade | 1320 | 36% | -2261.04 | -16.7% | -4.22 | -4.34 | -941 | -1320 | – | – | 0.1766 |
| Combined: 3+ strategies agree | 3421 | 65% | -2727.98 | -8.1% | -4.72 | -5.09 | -2047 | -681 | 82% | 0.1747 | 0.1558 |
| Kalshi price-spike fade (no model) | 1281 | 30% | -3207.79 | -24.3% | -5.94 | -5.51 | -1614 | -1594 | – | – | 0.152 |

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
| 0.4 | 2027 | +40.35 | +0.2% |
| 0.5 | 1822 | +70.91 | +0.4% |
| 0.6 | 1448 | -236.77 | -1.7% |
| 0.75 | 830 | -488.35 | -6.0% |
| 1.0 | 479 | -1315.87 | -27.0% |
| 1.25 | 570 | -2456.15 | -41.2% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1639 | -215.00 | -1.3% |
| 0.7 | 1323 | -731.20 | -5.6% |
| 0.8 | 985 | -843.95 | -8.6% |
| 0.9 | 778 | -1537.11 | -19.5% |
| 1.0 | 708 | -2150.85 | -29.5% |
| 1.1 | 782 | -2986.41 | -36.7% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2015 | +68.84 | +0.4% |
| 0.5 | 1590 | +287.52 | +1.8% |
| 0.6 | 1073 | +285.59 | +2.7% |
| 0.75 | 458 | -15.32 | -0.3% |
| 1.0 | 343 | -995.73 | -28.2% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2119 | -21.30 | -0.1% |
| 0.5 | 1921 | -25.30 | -0.1% |
| 0.6 | 1676 | +27.65 | +0.2% |
| 0.75 | 1231 | -152.99 | -1.3% |
| 0.9 | 844 | -584.81 | -7.0% |
| 1.0 | 679 | -795.59 | -11.8% |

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
| 2026-Q4 | 118 | 1.38 |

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
| Quarter | 2026-Q4 | 78 | +159 | 50% |
| Price paid | 0.00-0.10 | 66 | -424 | 3% |
| Price paid | 0.10-0.30 | 198 | -917 | 8% |
| Price paid | 0.30-0.50 | 3 | -9 | 33% |
| Price paid | 0.50-0.70 | 15 | +4 | 67% |
| Price paid | 0.70-0.90 | 196 | +29 | 82% |
| Price paid | 0.90-1.01 | 1 | +1 | 100% |
| Model vs market gap | 0.05-0.10 | 24 | +269 | 58% |
| Model vs market gap | 0.10-0.20 | 416 | -1303 | 40% |
| Model vs market gap | 0.20-0.35 | 39 | -282 | 23% |
| Side | no | 314 | -734 | 41% |
| Side | yes | 165 | -582 | 38% |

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
| Quarter | 2026-Q4 | 177 | +77 | 79% |
| Price paid | 0.00-0.10 | 2 | -21 | 0% |
| Price paid | 0.10-0.30 | 3 | -32 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 223 | +151 | 72% |
| Price paid | 0.70-0.90 | 1583 | -26 | 79% |
| Price paid | 0.90-1.01 | 9 | -2 | 89% |
| Model vs market gap | 0.05-0.10 | 15 | -12 | 80% |
| Model vs market gap | 0.10-0.20 | 1251 | +9 | 80% |
| Model vs market gap | 0.20-0.35 | 555 | +69 | 74% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 1029 | +68 | 78% |
| Side | yes | 793 | +3 | 78% |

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
| Quarter | 2026-Q4 | 137 | -202 | 34% |
| Price paid | 0.10-0.30 | 713 | -3001 | 12% |
| Price paid | 0.30-0.50 | 299 | -474 | 34% |
| Price paid | 0.50-0.70 | 188 | +140 | 65% |
| Price paid | 0.70-0.90 | 81 | +128 | 89% |
| Model vs market gap | no model | 1281 | -3208 | 30% |
| Side | no | 620 | -1289 | 43% |
| Side | yes | 661 | -1918 | 18% |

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
| Quarter | 2026-Q4 | 53 | +7 | 79% |
| Price paid | 0.10-0.30 | 1 | -11 | 0% |
| Price paid | 0.50-0.70 | 41 | +29 | 73% |
| Price paid | 0.70-0.90 | 472 | +166 | 83% |
| Price paid | 0.90-1.01 | 5 | -17 | 60% |
| Model vs market gap | 0.05-0.10 | 12 | -4 | 83% |
| Model vs market gap | 0.10-0.20 | 431 | +155 | 83% |
| Model vs market gap | 0.20-0.35 | 76 | +17 | 76% |
| Side | no | 292 | +143 | 83% |
| Side | yes | 227 | +25 | 80% |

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
| Quarter | 2026-Q4 | 200 | +50 | 80% |
| Price paid | 0.10-0.30 | 2 | -21 | 0% |
| Price paid | 0.30-0.50 | 2 | +1 | 50% |
| Price paid | 0.50-0.70 | 142 | +118 | 73% |
| Price paid | 0.70-0.90 | 1436 | +204 | 81% |
| Price paid | 0.90-1.01 | 8 | -14 | 75% |
| Model vs market gap | 0.05-0.10 | 22 | -1 | 86% |
| Model vs market gap | 0.10-0.20 | 1272 | +208 | 81% |
| Model vs market gap | 0.20-0.35 | 295 | +77 | 75% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 917 | +270 | 80% |
| Side | yes | 673 | +18 | 79% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 93 | -18 | 91% |
| Quarter | 2025-Q3 | 21 | -41 | 71% |
| Quarter | 2025-Q4 | 4 | +2 | 75% |
| Quarter | 2026-Q1 | 7 | +10 | 100% |
| Quarter | 2026-Q2 | 140 | +32 | 91% |
| Quarter | 2026-Q3 | 238 | +115 | 94% |
| Quarter | 2026-Q4 | 197 | +33 | 91% |
| Price paid | 0.50-0.70 | 3 | +21 | 100% |
| Price paid | 0.70-0.90 | 195 | +101 | 89% |
| Price paid | 0.90-1.01 | 502 | +12 | 93% |
| Model vs market gap | 0.00-0.05 | 460 | +91 | 94% |
| Model vs market gap | 0.05-0.10 | 222 | +27 | 88% |
| Model vs market gap | 0.10-0.20 | 18 | +16 | 94% |
| Side | no | 297 | +95 | 94% |
| Side | yes | 403 | +38 | 90% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 139 | -79 | 74% |
| Quarter | 2026-Q1 | 52 | +90 | 90% |
| Quarter | 2026-Q2 | 48 | +70 | 90% |
| Quarter | 2026-Q3 | 77 | +58 | 86% |
| Quarter | 2026-Q4 | 53 | +7 | 79% |
| Price paid | 0.30-0.50 | 1 | -10 | 0% |
| Price paid | 0.50-0.70 | 48 | +64 | 77% |
| Price paid | 0.70-0.90 | 318 | +102 | 83% |
| Price paid | 0.90-1.01 | 2 | -9 | 50% |
| Model vs market gap | 0.05-0.10 | 12 | -3 | 83% |
| Model vs market gap | 0.10-0.20 | 275 | +165 | 84% |
| Model vs market gap | 0.20-0.35 | 81 | -20 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 210 | +176 | 84% |
| Side | yes | 159 | -29 | 78% |

## Weather: daily highs: late entries

2733 events, 2025-03-21 to 2026-11-29.

**Verdict:** No strategy made money in both halves with 50+ trades. Least bad: Late long-shot fade 1-4c (+31 on 987 trades).

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Late long-shot fade 1-4c | 987 | 99% | +30.95 | +0.3% | 0.99 | 1.48 | -5 | +36 | – | – | 0.0102 |
| Combined: 3+ strategies agree | 693 | 81% | +7.28 | +0.1% | 0.05 | 0.1 | +30 | -22 | 92% | 0.1538 | 0.1501 |
| Bayes price-level, 99% sure | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Late long-shot fade | 756 | 96% | -5.86 | -0.1% | -0.09 | -0.26 | -42 | +36 | – | – | 0.043 |
| Late favorite 90-97c | 845 | 95% | -21.32 | -0.3% | -0.3 | -0.3 | +2 | -24 | – | – | 0.0517 |
| Bayes price-level, 95% sure | 69 | 83% | -51.03 | -7.5% | -1.46 | -1.01 | -7 | -44 | 93% | 0.1515 | 0.1409 |
| Combined: rolling best (past 6 months) | 566 | 97% | -57.30 | -1.0% | -1.37 | -1.23 | -64 | +7 | – | – | 0.0304 |
| Late favorite 80-90c | 446 | 85% | -71.06 | -1.6% | -0.84 | -0.84 | +5 | -76 | – | – | 0.1257 |
| Combined: 5+ strategies agree | 446 | 85% | -71.06 | -1.6% | -0.84 | -0.84 | +5 | -76 | – | – | 0.1257 |
| Late fav 80-90c, stop loss 25c | 446 | 82% | -100.84 | -2.3% | -1.24 | -1.24 | -26 | -74 | – | – | 0.1487 |
| Late fav 80-90c, stop loss 10c | 446 | 78% | -112.11 | -2.6% | -1.44 | -1.44 | -27 | -85 | – | – | 0.1751 |
| Late fav 80-90c, take profit 15c / stop 15c | 446 | 80% | -131.45 | -3.0% | -1.66 | -1.66 | -46 | -86 | – | – | 0.1611 |
| Late fav 80-90c, take profit 10c | 446 | 85% | -143.22 | -3.3% | -1.74 | -1.74 | -25 | -118 | – | – | 0.1245 |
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
| Quarter | 2026-Q4 | 52 | -23 | 83% |
| Price paid | 0.70-0.90 | 390 | -74 | 84% |
| Price paid | 0.90-1.01 | 56 | +3 | 91% |
| Model vs market gap | no model | 446 | -71 | 85% |
| Side | yes | 446 | -71 | 85% |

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
| Quarter | 2026-Q4 | 93 | -8 | 98% |
| Price paid | 0.90-1.01 | 566 | -57 | 97% |
| Model vs market gap | no model | 566 | -57 | 97% |
| Side | no | 566 | -57 | 97% |

## Weather: daily lows: late entries

1913 events, 2025-12-13 to 2026-11-29.

**Verdict:** Heavy-volume move (10c, 5x): fade: +116 on 338 trades (+3.3% per $ staked, t=0.31), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heavy-volume move: fade | 762 | 35% | +385.07 | +4.9% | 0.71 | 0.63 | +388 | -3 | – | – | 0.165 |
| Heavy-volume move (10c, 5x): fade | 338 | 31% | +115.68 | +3.3% | 0.31 | -0.31 | +98 | +18 | – | – | 0.1595 |
| Bayes price-level, 99% sure | 10 | 60% | +41.84 | +40.6% | 1.07 | 1.07 | +22 | +20 | 58% | 0.2435 | 0.2878 |
| Bayes price-level, 95% sure | 36 | 42% | -34.27 | -9.4% | -0.51 | -0.49 | -10 | -24 | 61% | 0.3087 | 0.2904 |
| Combined: rolling best (past 6 months) | 343 | 33% | -45.56 | -1.3% | -0.11 | -0.32 | -334 | +288 | – | – | 0.1601 |
| Late favorite 90-97c | 908 | 94% | -70.22 | -0.8% | -1.01 | -1.01 | -40 | -30 | – | – | 0.0534 |
| Late favorite 80-90c | 380 | 83% | -196.00 | -5.3% | -2.35 | -2.35 | -114 | -82 | – | – | 0.1432 |
| Combined: 5+ strategies agree | 380 | 83% | -196.00 | -5.3% | -2.35 | -2.35 | -114 | -82 | – | – | 0.1432 |
| Late long-shot fade 1-4c | 1977 | 98% | -199.81 | -1.0% | -2.98 | -2.8 | -188 | -12 | – | – | 0.0227 |
| Combined: 3+ strategies agree | 435 | 80% | -238.01 | -5.6% | -2.36 | -2.47 | -168 | -70 | 55% | 0.1882 | 0.1573 |
| Late fav 80-90c, take profit 10c | 380 | 83% | -247.15 | -6.7% | -3.05 | -3.05 | -137 | -110 | – | – | 0.1413 |
| Heavy-volume move (10c, 5x): follow | 251 | 64% | -350.67 | -14.1% | -2.73 | -2.2 | -223 | -127 | – | – | 0.1701 |
| Late long-shot fade | 1381 | 93% | -360.16 | -2.7% | -3.85 | -3.6 | -270 | -91 | – | – | 0.0627 |
| Late fav 80-90c, stop loss 25c | 380 | 62% | -404.99 | -10.9% | -5.89 | -5.89 | -263 | -142 | – | – | 0.2813 |
| Late fav 80-90c, take profit 15c / stop 15c | 380 | 49% | -440.25 | -11.9% | -7.77 | -7.77 | -269 | -172 | – | – | 0.3737 |
| Late fav 80-90c, stop loss 10c | 380 | 40% | -442.37 | -11.9% | -8.61 | -8.61 | -268 | -175 | – | – | 0.4371 |
| Late favorite 50-80c | 442 | 58% | -635.93 | -14.5% | -4.08 | -4.08 | -224 | -412 | – | – | 0.2377 |
| Heavy-volume move: follow | 599 | 56% | -1204.40 | -20.2% | -5.51 | -5.56 | -584 | -620 | – | – | 0.1753 |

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
| Quarter | 2026-Q4 | 57 | +1 | 88% |
| Price paid | 0.70-0.90 | 336 | -186 | 82% |
| Price paid | 0.90-1.01 | 44 | -10 | 89% |
| Model vs market gap | no model | 380 | -196 | 83% |
| Side | yes | 380 | -196 | 83% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q2 | 6 | -61 | 0% |
| Quarter | 2026-Q3 | 20 | +18 | 50% |
| Quarter | 2026-Q4 | 10 | +9 | 50% |
| Price paid | 0.30-0.50 | 24 | +37 | 50% |
| Price paid | 0.50-0.70 | 9 | -42 | 33% |
| Price paid | 0.70-0.90 | 3 | -30 | 0% |
| Model vs market gap | 0.05-0.10 | 2 | -20 | 0% |
| Model vs market gap | 0.10-0.20 | 26 | -30 | 42% |
| Model vs market gap | 0.20-0.35 | 8 | +15 | 50% |
| Side | no | 33 | -4 | 46% |
| Side | yes | 3 | -30 | 0% |

Why: Heavy-volume move (10c, 5x): fade

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q4 | 5 | +68 | 40% |
| Quarter | 2026-Q1 | 79 | -270 | 24% |
| Quarter | 2026-Q2 | 85 | +299 | 38% |
| Quarter | 2026-Q3 | 111 | -186 | 26% |
| Quarter | 2026-Q4 | 58 | +204 | 38% |
| Price paid | 0.10-0.30 | 237 | +98 | 18% |
| Price paid | 0.30-0.50 | 40 | -10 | 38% |
| Price paid | 0.50-0.70 | 25 | +6 | 64% |
| Price paid | 0.70-0.90 | 36 | +22 | 86% |
| Model vs market gap | no model | 338 | +116 | 31% |
| Side | no | 212 | +177 | 36% |
| Side | yes | 126 | -61 | 22% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2026-Q3 | 224 | -257 | 31% |
| Quarter | 2026-Q4 | 119 | +211 | 38% |
| Price paid | 0.10-0.30 | 225 | -247 | 16% |
| Price paid | 0.30-0.50 | 52 | +172 | 54% |
| Price paid | 0.50-0.70 | 23 | +30 | 70% |
| Price paid | 0.70-0.90 | 40 | -4 | 80% |
| Price paid | 0.90-1.01 | 3 | +3 | 100% |
| Model vs market gap | no model | 343 | -46 | 33% |
| Side | no | 214 | -101 | 37% |
| Side | yes | 129 | +55 | 27% |

## Bitcoin: last 1-3 hours

617 events, 2025-03-22 to 2026-11-29.

**Verdict:** Late long-shot fade 1-4c: +96 on 933 trades (+1.0% per $ staked, t=6.73), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bayes price-level, 95% sure | 990 | 92% | +166.84 | +1.7% | 1.79 | 2.32 | +88 | +79 | 94% | 0.0696 | 0.0702 |
| Late long-shot fade | 795 | 97% | +130.26 | +1.7% | 2.92 | 2.36 | +32 | +98 | – | – | 0.0268 |
| Bayes price-level, 99% sure | 568 | 94% | +123.14 | +2.2% | 1.92 | 1.6 | +98 | +25 | 96% | 0.0582 | 0.059 |
| Late long-shot fade 1-4c | 933 | 100% | +95.74 | +1.0% | 6.73 | 6.3 | +40 | +56 | – | – | 0.0025 |
| Combined: rolling best (past 6 months) | 770 | 96% | +77.99 | +1.0% | 1.35 | 0.89 | +24 | +54 | 94% | 0.0755 | 0.0347 |
| Combined: 3+ strategies agree | 267 | 90% | +74.52 | +2.9% | 1.3 | 1.43 | -4 | +79 | 90% | 0.1006 | 0.0894 |
| Late favorite 50-80c | 33 | 70% | +10.29 | +3.1% | 0.26 | 0.26 | -27 | +37 | – | – | 0.2166 |
| Late favorite 90-97c | 213 | 96% | +7.49 | +0.4% | 0.24 | 0.24 | +32 | -24 | – | – | 0.0409 |
| Late favorite 80-90c | 48 | 88% | +1.34 | +0.3% | 0.07 | 0.07 | +0 | +1 | – | – | 0.1125 |
| Combined: 5+ strategies agree | 48 | 88% | +1.34 | +0.3% | 0.07 | 0.07 | +0 | +1 | – | – | 0.1125 |
| Late fav 80-90c, take profit 10c | 48 | 88% | +0.07 | +0.0% | 0.02 | 0.02 | +0 | -0 | – | – | 0.1125 |
| Late fav 80-90c, stop loss 25c | 48 | 75% | -28.17 | -6.0% | -1.03 | -1.03 | -32 | +4 | – | – | 0.1973 |
| Late fav 80-90c, stop loss 10c | 48 | 60% | -45.51 | -9.7% | -1.79 | -1.79 | -48 | +2 | – | – | 0.2889 |
| Late fav 80-90c, take profit 15c / stop 15c | 48 | 65% | -47.29 | -10.1% | -1.77 | -1.77 | -47 | -0 | – | – | 0.2648 |
| Heavy-volume move (10c, 5x): follow | 835 | 66% | -686.19 | -8.3% | -3.18 | -2.34 | -378 | -309 | – | – | 0.1782 |
| Heavy-volume move: follow | 1374 | 66% | -1014.33 | -7.4% | -3.56 | -2.99 | -676 | -338 | – | – | 0.1715 |
| Heavy-volume move (10c, 5x): fade | 906 | 31% | -1841.12 | -19.7% | -4.01 | -3.91 | -1212 | -629 | – | – | 0.1657 |
| Heavy-volume move: fade | 1461 | 30% | -3606.91 | -23.9% | -6.35 | -5.53 | -2252 | -1355 | – | – | 0.1562 |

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
| Quarter | 2026-Q4 | 2 | +4 | 100% |
| Price paid | 0.70-0.90 | 40 | +4 | 88% |
| Price paid | 0.90-1.01 | 8 | -3 | 88% |
| Model vs market gap | no model | 48 | +1 | 88% |
| Side | yes | 48 | +1 | 88% |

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
| Quarter | 2026-Q4 | 190 | +23 | 100% |
| Price paid | 0.90-1.01 | 933 | +96 | 100% |
| Model vs market gap | no model | 933 | +96 | 100% |
| Side | no | 933 | +96 | 100% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 11 | -3 | 91% |
| Quarter | 2025-Q3 | 58 | +11 | 93% |
| Quarter | 2025-Q4 | 84 | +11 | 92% |
| Quarter | 2026-Q1 | 142 | +37 | 95% |
| Quarter | 2026-Q2 | 260 | +24 | 92% |
| Quarter | 2026-Q3 | 246 | +192 | 96% |
| Quarter | 2026-Q4 | 189 | -106 | 85% |
| Price paid | 0.50-0.70 | 3 | -15 | 33% |
| Price paid | 0.70-0.90 | 393 | +108 | 86% |
| Price paid | 0.90-1.01 | 594 | +74 | 96% |
| Model vs market gap | 0.00-0.05 | 468 | +48 | 96% |
| Model vs market gap | 0.05-0.10 | 451 | +71 | 89% |
| Model vs market gap | 0.10-0.20 | 71 | +48 | 87% |
| Side | no | 156 | +33 | 92% |
| Side | yes | 834 | +134 | 92% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 50 | -0 | 96% |
| Quarter | 2025-Q4 | 31 | +4 | 100% |
| Quarter | 2026-Q1 | 127 | +17 | 100% |
| Quarter | 2026-Q2 | 260 | +14 | 99% |
| Quarter | 2026-Q3 | 172 | +133 | 96% |
| Quarter | 2026-Q4 | 130 | -89 | 85% |
| Price paid | 0.70-0.90 | 120 | -6 | 83% |
| Price paid | 0.90-1.01 | 650 | +84 | 98% |
| Model vs market gap | 0.00-0.05 | 147 | +36 | 97% |
| Model vs market gap | 0.05-0.10 | 144 | -11 | 85% |
| Model vs market gap | 0.10-0.20 | 11 | +19 | 91% |
| Model vs market gap | no model | 468 | +34 | 99% |
| Side | no | 517 | +59 | 99% |
| Side | yes | 253 | +19 | 91% |

## Ethereum

612 events, 2025-03-27 to 2026-11-29.

**Verdict:** Bayes price-level, 95% sure: +66 on 51 trades (+13.2% per $ staked, t=1.59), profitable in both halves.

| Strategy | Trades | Win % | P&L | Return/$ | t | t (event) | 1st half | 2nd half | Claimed win % | Brier model | Brier market |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Time-of-day vol x0.5, skip spikes | 815 | 82% | +166.61 | +2.1% | 1.24 | 1.17 | -48 | +215 | 92% | 0.1522 | 0.1433 |
| Time-of-day vol x0.5, against trend + skip spikes | 448 | 84% | +166.08 | +3.8% | 1.72 | 1.57 | -38 | +204 | 93% | 0.1407 | 0.1354 |
| Time-of-day vol x0.5 | 1282 | 81% | +111.07 | +0.9% | 0.65 | 1.36 | -130 | +241 | 92% | 0.1593 | 0.147 |
| Vol x0.5, weekends only | 163 | 83% | +87.55 | +5.5% | 1.1 | 1.36 | +4 | +84 | 92% | 0.1316 | 0.1284 |
| Market favorite (no model) | 118 | 65% | +82.44 | +7.0% | 0.91 | 0.91 | +93 | -11 | – | – | 0.2035 |
| Bayes price-level, 95% sure | 51 | 80% | +66.37 | +13.2% | 1.59 | 1.59 | +48 | +18 | 77% | 0.1439 | 0.1532 |
| Vol x0.5, skip spiked markets | 951 | 80% | +41.42 | +0.4% | 0.26 | -0.13 | -213 | +254 | 93% | 0.1739 | 0.1576 |
| Vol x0.5, against trend + skip spikes | 518 | 80% | +21.12 | +0.4% | 0.15 | 0.0 | -172 | +193 | 93% | 0.1752 | 0.1586 |
| Bayes: market prior + full vol | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Bayes: market prior + fat-tail | 0 | – | +0.00 | – | – | – | +0 | +0 | – | – | – |
| Long-shot fade (no model) | 623 | 96% | -14.80 | -0.2% | -0.24 | -0.14 | -87 | +72 | – | – | 0.0434 |
| Combined: rolling best (past 6 months) | 279 | 79% | -21.65 | -0.8% | -0.25 | -0.4 | -94 | +73 | 93% | 0.1629 | 0.1531 |
| Bayes price-level, 99% sure | 3 | 0% | -29.77 | -100.0% | – | – | -10 | -20 | 72% | 0.5155 | 0.3521 |
| Vol x0.75 | 429 | 77% | -34.30 | -0.8% | -0.21 | -0.41 | -154 | +119 | 88% | 0.1596 | 0.1468 |
| Vol x0.5, news days only | 83 | 75% | -46.16 | -5.7% | -0.93 | -1.27 | -30 | -17 | 92% | 0.2044 | 0.1751 |
| Vol x0.5, against the 24h trend | 727 | 79% | -47.34 | -0.7% | -0.32 | -0.41 | -275 | +228 | 93% | 0.1818 | 0.1626 |
| Vol x0.5, 5c edge | 1757 | 79% | -49.92 | -0.3% | -0.23 | 0.23 | -376 | +326 | 92% | 0.175 | 0.1578 |
| Vol x0.5, calm market only | 783 | 79% | -57.09 | -0.8% | -0.37 | -0.06 | -233 | +176 | 92% | 0.1767 | 0.1593 |
| Fat-tail (actual past moves) | 368 | 68% | -58.55 | -1.6% | -0.24 | -0.16 | -219 | +160 | 79% | 0.1872 | 0.1733 |
| Regime-scaled vol x0.5 | 1635 | 79% | -122.21 | -0.8% | -0.59 | 0.31 | -344 | +221 | 93% | 0.1796 | 0.1591 |
| Vol x0.5, busy market only | 693 | 78% | -142.96 | -2.1% | -1.04 | -0.86 | -155 | +12 | 93% | 0.1934 | 0.1674 |
| Vol x0.5, with the 24h trend | 749 | 78% | -152.71 | -2.1% | -1.08 | -1.13 | -110 | -42 | 92% | 0.1873 | 0.1636 |
| Vol x0.5, skip news days | 1393 | 78% | -153.89 | -1.1% | -0.78 | -0.27 | -383 | +230 | 93% | 0.1834 | 0.1624 |
| Vol x0.5, NO only | 930 | 79% | -154.17 | -1.7% | -0.98 | -0.96 | -236 | +82 | 92% | 0.1803 | 0.1604 |
| Fat-tail, moves x0.75 | 928 | 74% | -177.30 | -1.9% | -0.96 | -1.07 | -206 | +28 | 87% | 0.2021 | 0.1848 |
| Vol x0.5, skip news in window | 1453 | 78% | -195.21 | -1.4% | -0.96 | -0.54 | -389 | +193 | 93% | 0.1849 | 0.1634 |
| Vol x0.5 (Bitcoin's winner) | 1476 | 78% | -200.05 | -1.4% | -0.98 | -0.63 | -399 | +199 | 93% | 0.1846 | 0.1631 |
| Full vol + 50% market blend | 106 | 26% | -240.37 | -22.0% | -0.94 | -0.74 | -289 | +48 | 39% | 0.1364 | 0.1231 |
| Vol x0.5, weekdays only | 1313 | 78% | -287.60 | -2.2% | -1.49 | -1.21 | -377 | +89 | 93% | 0.1912 | 0.1674 |
| Fat-tail, moves x0.5 | 1769 | 74% | -316.07 | -1.8% | -1.28 | -1.12 | -439 | +123 | 90% | 0.2064 | 0.1808 |
| Options vol, NO only | 228 | 29% | -380.29 | -16.2% | -0.97 | -0.72 | -659 | +279 | 43% | 0.1221 | 0.1002 |
| Options vol x0.85, 5c gap | 455 | 57% | -407.81 | -8.9% | -1.05 | -0.85 | -566 | +158 | 68% | 0.1339 | 0.1201 |
| Heavy-volume move (10c, 5x): follow | 422 | 60% | -544.20 | -12.9% | -3.25 | -3.1 | -277 | -268 | – | – | 0.1816 |
| Options vol, 8c gap | 202 | 17% | -599.65 | -28.5% | -1.55 | -1.23 | -737 | +137 | 36% | 0.1309 | 0.0947 |
| Vol x0.5, take profit 10c | 1476 | 81% | -619.28 | -4.3% | -3.49 | -2.95 | -584 | -36 | 93% | 0.1648 | 0.1526 |
| Combined: 5+ strategies agree | 1753 | 74% | -700.31 | -4.1% | -2.07 | -1.63 | -773 | +73 | 87% | 0.1761 | 0.1593 |
| Vol x0.5, stop loss 25c | 1476 | 65% | -728.55 | -5.1% | -4.14 | -3.8 | -768 | +39 | 93% | 0.3014 | 0.2349 |
| Heavy-volume move (10c, 5x): fade | 471 | 36% | -837.09 | -17.3% | -2.63 | -2.85 | -180 | -657 | – | – | 0.1653 |
| Full vol (v1 rule) | 232 | 32% | -886.37 | -37.2% | -3.2 | -2.8 | -798 | -88 | 49% | 0.1259 | 0.0945 |
| Vol x0.5, take profit 15c / stop 15c | 1476 | 58% | -1010.48 | -7.0% | -7.27 | -6.55 | -868 | -143 | 93% | 0.3681 | 0.2788 |
| Heavy-volume move: follow | 771 | 57% | -1016.95 | -13.2% | -3.98 | -3.62 | -432 | -585 | – | – | 0.1856 |
| Vol x0.5, stop loss 10c | 1476 | 48% | -1089.28 | -7.5% | -7.4 | -6.86 | -968 | -121 | 93% | 0.451 | 0.3286 |
| Heavy-volume move: fade | 835 | 38% | -1103.55 | -12.9% | -2.57 | -3.07 | -376 | -727 | – | – | 0.1722 |
| Options vol, 5c gap | 404 | 23% | -1406.66 | -33.6% | -3.08 | -2.6 | -1297 | -110 | 39% | 0.1226 | 0.0958 |
| Vol x0.5, limit order | 738 | 57% | -1747.57 | -24.5% | -10.06 | -11.35 | -1143 | -605 | 92% | 0.3565 | 0.2671 |
| Vol x0.5, limit order (strict fill) | 717 | 56% | -1799.65 | -26.0% | -10.45 | -11.71 | -1172 | -628 | 92% | 0.3668 | 0.2737 |
| Combined: 3+ strategies agree | 2488 | 66% | -1917.00 | -7.8% | -3.61 | -3.1 | -1369 | -548 | 84% | 0.1711 | 0.1574 |
| Vol x0.5 5c edge, limit order | 860 | 58% | -1942.51 | -23.4% | -10.36 | -11.8 | -1245 | -697 | 91% | 0.3423 | 0.2608 |
| Kalshi price-spike fade (no model) | 1085 | 31% | -2414.90 | -21.6% | -4.92 | -4.58 | -899 | -1516 | – | – | 0.1699 |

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
| 0.3 | 2076 | -98.05 | -0.5% |
| 0.4 | 1841 | -278.32 | -1.6% |
| 0.5 | 1476 | -200.05 | -1.4% |
| 0.6 | 1003 | -222.64 | -2.3% |
| 0.75 | 429 | -34.30 | -0.8% |
| 1.0 | 232 | -886.37 | -37.2% |

Sweep: time-of-day vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 1743 | +2.64 | +0.0% |
| 0.5 | 1282 | +111.07 | +0.9% |
| 0.6 | 727 | -99.61 | -1.4% |
| 0.75 | 246 | -139.85 | -5.8% |
| 1.0 | 254 | -847.38 | -32.0% |

Sweep: fat-tail

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.4 | 2025 | -148.12 | -0.8% |
| 0.5 | 1769 | -316.07 | -1.8% |
| 0.6 | 1433 | -119.54 | -0.9% |
| 0.75 | 928 | -177.30 | -1.9% |
| 0.9 | 541 | -213.67 | -4.0% |
| 1.0 | 368 | -58.55 | -1.6% |

Sweep: options vol

| Setting | Trades | P&L | Return/$ |
|---|---|---|---|
| 0.6 | 1389 | -361.36 | -2.7% |
| 0.7 | 910 | -347.53 | -3.9% |
| 0.8 | 549 | -422.17 | -7.8% |
| 0.9 | 395 | -722.83 | -18.0% |
| 1.0 | 404 | -1406.66 | -33.6% |
| 1.1 | 541 | -2808.42 | -49.6% |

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
| Quarter | 2026-Q4 | 98 | -365 | 30% |
| Price paid | 0.10-0.30 | 542 | -2130 | 13% |
| Price paid | 0.30-0.50 | 305 | -296 | 36% |
| Price paid | 0.50-0.70 | 184 | +13 | 60% |
| Price paid | 0.70-0.90 | 54 | -1 | 76% |
| Model vs market gap | no model | 1085 | -2415 | 31% |
| Side | no | 502 | -1254 | 34% |
| Side | yes | 583 | -1161 | 28% |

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
| Quarter | 2026-Q4 | 50 | +19 | 84% |
| Price paid | 0.50-0.70 | 38 | +65 | 79% |
| Price paid | 0.70-0.90 | 390 | +103 | 84% |
| Price paid | 0.90-1.01 | 20 | -1 | 90% |
| Model vs market gap | 0.05-0.10 | 8 | +9 | 100% |
| Model vs market gap | 0.10-0.20 | 402 | +160 | 85% |
| Model vs market gap | 0.20-0.35 | 37 | -8 | 73% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 217 | +148 | 87% |
| Side | yes | 231 | +18 | 81% |

Why: Time-of-day vol x0.5

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q1 | 6 | +2 | 83% |
| Quarter | 2025-Q2 | 110 | +16 | 82% |
| Quarter | 2025-Q3 | 218 | -58 | 78% |
| Quarter | 2025-Q4 | 247 | -116 | 76% |
| Quarter | 2026-Q1 | 220 | +81 | 84% |
| Quarter | 2026-Q2 | 207 | +39 | 81% |
| Quarter | 2026-Q3 | 122 | +97 | 88% |
| Quarter | 2026-Q4 | 152 | +50 | 82% |
| Price paid | 0.10-0.30 | 4 | -42 | 0% |
| Price paid | 0.50-0.70 | 147 | +9 | 67% |
| Price paid | 0.70-0.90 | 1088 | +121 | 83% |
| Price paid | 0.90-1.01 | 43 | +22 | 95% |
| Model vs market gap | 0.05-0.10 | 18 | -11 | 83% |
| Model vs market gap | 0.10-0.20 | 1132 | +155 | 82% |
| Model vs market gap | 0.20-0.35 | 131 | -38 | 72% |
| Model vs market gap | 0.35-1.01 | 1 | +4 | 100% |
| Side | no | 645 | +30 | 81% |
| Side | yes | 637 | +82 | 81% |

Why: Bayes price-level, 95% sure

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q2 | 2 | +2 | 100% |
| Quarter | 2025-Q3 | 5 | +5 | 100% |
| Quarter | 2025-Q4 | 1 | -10 | 0% |
| Quarter | 2026-Q2 | 12 | +24 | 75% |
| Quarter | 2026-Q3 | 17 | +29 | 76% |
| Quarter | 2026-Q4 | 14 | +17 | 86% |
| Price paid | 0.50-0.70 | 34 | +37 | 71% |
| Price paid | 0.70-0.90 | 10 | +22 | 100% |
| Price paid | 0.90-1.01 | 7 | +7 | 100% |
| Model vs market gap | 0.05-0.10 | 29 | +64 | 93% |
| Model vs market gap | 0.10-0.20 | 22 | +2 | 64% |
| Side | no | 2 | -9 | 50% |
| Side | yes | 49 | +75 | 82% |

Why: Combined: rolling best (past 6 months)

| Split | Group | Trades | P&L | Win % |
|---|---|---|---|---|
| Quarter | 2025-Q3 | 76 | -4 | 80% |
| Quarter | 2025-Q4 | 81 | -86 | 73% |
| Quarter | 2026-Q2 | 26 | -16 | 62% |
| Quarter | 2026-Q3 | 46 | +64 | 94% |
| Quarter | 2026-Q4 | 50 | +19 | 84% |
| Price paid | 0.30-0.50 | 3 | -5 | 33% |
| Price paid | 0.50-0.70 | 32 | -29 | 59% |
| Price paid | 0.70-0.90 | 230 | +9 | 82% |
| Price paid | 0.90-1.01 | 14 | +3 | 93% |
| Model vs market gap | 0.05-0.10 | 7 | +8 | 100% |
| Model vs market gap | 0.10-0.20 | 224 | +6 | 82% |
| Model vs market gap | 0.20-0.35 | 22 | -19 | 68% |
| Model vs market gap | no model | 26 | -16 | 62% |
| Side | no | 122 | +84 | 88% |
| Side | yes | 157 | -105 | 73% |
