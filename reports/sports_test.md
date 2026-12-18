# Sports late-game favorites test

Run 2026-12-18T11:10:09+00:00 UTC. Last 150 days of Kalshi markets, 1-minute quotes, $10 bets, taker fee.
Rules and pass bars are fixed in `kalshi_analyzer/backtest/sports.py`. Separate from the crypto books.

## Tennis: match winner

**FAIL: 1113 bets, win rate 91.9%, +0.1% per $ (-0.9% at 1c worse), t 0.52, halves $-84.70 / $+93.54.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 819 | 72.4% | 0.72 | -1.4% | -2.6% | $-112.04 | -0.42 | $261.36 | 92 |
| in-play 80-90c | 966 | 81.4% | 0.82 | -1.7% | -2.8% | $-155.81 | -1.15 | $279.59 | 78 |
| in-play 90-96c (JUDGED) | 1113 | 91.9% | 0.91 | +0.1% | -0.9% | $+8.84 | 0.52 | $138.29 | 53 |
| in-play 96-99.5c | 1143 | 97.4% | 0.97 | +0.5% | -0.4% | $+53.01 | 2.57 | $39.11 | 35 |
| early 70-80c | 236 | 75.0% | 0.74 | -0.8% | -2.0% | $-18.93 | -0.44 | $82.27 | 297 |
| early 80-90c | 203 | 85.7% | 0.84 | +0.9% | -0.1% | $+17.85 | 0.19 | $48.71 | 297 |
| early 90-96c | 116 | 91.4% | 0.93 | -2.1% | -3.0% | $-23.49 | -0.78 | $34.56 | 296 |
| early 96-99.5c | 27 | 100.0% | 0.97 | +3.1% | +2.1% | $+8.04 | 19.51 | $0.00 | 294 |
| late 70-80c | 905 | 83.9% | 0.74 | +10.7% | +9.3% | $+943.79 | 6.11 | $33.42 | 36 |
| late 80-90c | 1141 | 92.1% | 0.84 | +8.5% | +7.3% | $+942.03 | 6.11 | $27.88 | 33 |
| late 90-96c | 1233 | 97.1% | 0.92 | +5.0% | +3.9% | $+580.83 | 11.31 | $13.08 | 28 |
| late 96-99.5c | 1247 | 99.3% | 0.97 | +2.2% | +1.3% | $+265.72 | 15.86 | $7.53 | 23 |

## Soccer: game winner (incl. tie)

**FAIL: 4879 bets, win rate 91.9%, -0.2% per $ (-1.2% at 1c worse), t 0.36, halves $-32.20 / $-46.78.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 4347 | 71.2% | 0.73 | -4.1% | -5.3% | $-1742.05 | -2.99 | $1831.30 | 64 |
| in-play 80-90c | 4846 | 81.9% | 0.82 | -1.9% | -3.0% | $-919.54 | -2.81 | $926.13 | 52 |
| in-play 90-96c (JUDGED) | 4879 | 91.9% | 0.92 | -0.2% | -1.2% | $-78.98 | 0.36 | $249.79 | 38 |
| in-play 96-99.5c | 4407 | 96.8% | 0.97 | -0.3% | -1.2% | $-139.30 | -1.19 | $154.16 | 32 |
| early 70-80c | 454 | 74.7% | 0.74 | -0.9% | -2.1% | $-39.41 | -0.33 | $92.77 | 178 |
| early 80-90c | 213 | 87.3% | 0.84 | +3.0% | +1.8% | $+61.66 | 0.61 | $44.28 | 178 |
| early 90-96c | 77 | 94.8% | 0.92 | +2.0% | +1.1% | $+14.68 | 1.28 | $26.44 | 178 |
| early 96-99.5c | 26 | 96.2% | 0.97 | -1.2% | -2.1% | $-3.07 | 1.48 | $8.73 | 174 |
| late 70-80c | 2043 | 71.9% | 0.73 | -3.1% | -4.5% | $-631.82 | -1.93 | $694.34 | 20 |
| late 80-90c | 2874 | 83.2% | 0.83 | -0.8% | -1.9% | $-223.11 | -1.38 | $273.55 | 18 |
| late 90-96c | 3103 | 92.2% | 0.92 | +0.0% | -1.0% | $+6.07 | 0.57 | $146.75 | 14 |
| late 96-99.5c | 3090 | 97.2% | 0.97 | -0.2% | -1.0% | $-68.35 | -1.15 | $92.47 | 14 |

## Soccer: total goals

**FAIL: 4943 bets, win rate 91.2%, -0.6% per $ (-1.6% at 1c worse), t -1.3, halves $-157.46 / $-114.54.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 4989 | 72.0% | 0.72 | -2.2% | -3.6% | $-1108.46 | -1.58 | $1194.81 | 99 |
| in-play 80-90c | 5049 | 82.1% | 0.82 | -1.1% | -2.2% | $-552.90 | -2.05 | $614.61 | 99 |
| in-play 90-96c (JUDGED) | 4943 | 91.2% | 0.91 | -0.6% | -1.6% | $-272.00 | -1.3 | $381.84 | 98 |
| in-play 96-99.5c | 4810 | 96.5% | 0.96 | -0.2% | -1.2% | $-111.30 | -0.33 | $243.09 | 90 |
| early 70-80c | 3280 | 76.9% | 0.75 | +0.4% | -0.8% | $+141.71 | 0.74 | $293.13 | 177 |
| early 80-90c | 4338 | 86.7% | 0.85 | +1.3% | +0.2% | $+555.42 | 3.01 | $135.95 | 176 |
| early 90-96c | 3944 | 93.4% | 0.93 | +0.1% | -0.9% | $+27.38 | 0.36 | $165.43 | 175 |
| early 96-99.5c | 3205 | 96.5% | 0.97 | -0.8% | -1.6% | $-245.13 | 0.02 | $258.60 | 175 |
| late 70-80c | 3929 | 78.9% | 0.74 | +4.9% | +3.6% | $+1901.46 | 3.5 | $120.77 | 18 |
| late 80-90c | 4060 | 87.6% | 0.84 | +3.0% | +1.9% | $+1204.81 | 2.29 | $94.87 | 21 |
| late 90-96c | 4045 | 93.2% | 0.92 | +0.5% | -0.4% | $+213.48 | 0.4 | $94.44 | 21 |
| late 96-99.5c | 4102 | 98.2% | 0.98 | +0.4% | -0.3% | $+164.98 | 1.08 | $63.89 | 22 |

## Basketball: winner

**NOT ENOUGH DATA: 2 bets (need 200).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 2 | 50.0% | 0.70 | -30.6% | -34.0% | $-6.16 | – | $10.01 | 89 |
| in-play 80-90c | 0 | – | – | – | – | $+0.00 | – | $0.00 | – |
| in-play 90-96c (JUDGED) | 2 | 100.0% | 0.94 | +5.9% | +4.8% | $+1.12 | – | $0.00 | 61 |
| in-play 96-99.5c | 2 | 100.0% | 0.97 | +2.8% | +1.8% | $+0.54 | – | $0.00 | 54 |
| early 70-80c | 0 | – | – | – | – | $+0.00 | – | $0.00 | – |
| early 80-90c | 1 | 100.0% | 0.86 | +15.1% | +13.9% | $+1.44 | – | $0.00 | 180 |
| early 90-96c | 0 | – | – | – | – | $+0.00 | – | $0.00 | – |
| early 96-99.5c | 0 | – | – | – | – | $+0.00 | – | $0.00 | – |
| late 70-80c | 10 | 90.0% | 0.76 | +15.6% | +13.9% | $+15.13 | 0.81 | $10.01 | 12 |
| late 80-90c | 7 | 100.0% | 0.84 | +17.7% | +16.4% | $+12.19 | 8.36 | $0.00 | 12 |
| late 90-96c | 13 | 92.3% | 0.93 | -1.2% | -2.4% | $-1.53 | 0.79 | $8.33 | 13 |
| late 96-99.5c | 45 | 100.0% | 0.98 | +1.7% | +1.1% | $+7.40 | 10.82 | $0.00 | 12 |

## Soccer: both teams score

**FAIL: 297 bets, win rate 93.6%, +1.7% per $ (+0.6% at 1c worse), t 2.2, halves $+24.76 / $+22.66.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 515 | 70.9% | 0.73 | -4.0% | -5.2% | $-206.24 | -1.98 | $267.99 | 67 |
| in-play 80-90c | 448 | 82.1% | 0.82 | -0.8% | -1.9% | $-35.59 | 0.5 | $110.74 | 45 |
| in-play 90-96c (JUDGED) | 297 | 93.6% | 0.92 | +1.7% | +0.6% | $+47.42 | 2.2 | $23.81 | 26 |
| in-play 96-99.5c | 194 | 98.5% | 0.97 | +1.3% | +0.4% | $+23.85 | 0.96 | $17.53 | 16 |
| early 70-80c | 120 | 70.8% | 0.75 | -6.8% | -7.9% | $-78.75 | -0.74 | $139.49 | 172 |
| early 80-90c | 15 | 80.0% | 0.80 | -2.0% | -3.2% | $-2.88 | -0.08 | $15.88 | 173 |
| early 90-96c | 0 | – | – | – | – | $+0.00 | – | $0.00 | – |
| early 96-99.5c | 0 | – | – | – | – | $+0.00 | – | $0.00 | – |
| late 70-80c | 245 | 74.3% | 0.74 | -1.1% | -2.4% | $-25.19 | -1.29 | $97.81 | 21 |
| late 80-90c | 273 | 83.9% | 0.83 | -0.1% | -1.2% | $-1.32 | 0.15 | $48.51 | 18 |
| late 90-96c | 229 | 94.8% | 0.92 | +2.3% | +1.3% | $+50.13 | 2.57 | $20.83 | 15 |
| late 96-99.5c | 166 | 98.2% | 0.97 | +0.9% | +0.1% | $+14.89 | 0.67 | $17.53 | 12 |

## Soccer: half totals

**FAIL: 1264 bets, win rate 91.7%, +0.5% per $ (-0.7% at 1c worse), t 0.71, halves $-8.09 / $+66.00.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 1302 | 74.8% | 0.72 | +2.2% | +0.8% | $+279.07 | 0.23 | $154.75 | 47 |
| in-play 80-90c | 1279 | 82.8% | 0.81 | +0.7% | -0.4% | $+85.34 | 0.08 | $140.67 | 43 |
| in-play 90-96c (JUDGED) | 1264 | 91.7% | 0.91 | +0.5% | -0.7% | $+57.91 | 0.71 | $117.59 | 39 |
| in-play 96-99.5c | 1226 | 96.5% | 0.97 | -0.3% | -1.2% | $-37.85 | -0.13 | $79.12 | 32 |
| early 70-80c | 1370 | 70.4% | 0.74 | -7.2% | -8.3% | $-962.47 | -2.08 | $998.92 | 174 |
| early 80-90c | 1062 | 85.4% | 0.85 | -0.4% | -1.4% | $-38.03 | -0.71 | $147.99 | 174 |
| early 90-96c | 423 | 89.1% | 0.92 | -3.4% | -4.4% | $-136.39 | -1.01 | $142.16 | 173 |
| early 96-99.5c | 81 | 98.8% | 0.97 | +1.2% | +0.4% | $+9.52 | 1.86 | $8.10 | 175 |
| late 70-80c | 1173 | 74.0% | 0.72 | +0.2% | -1.1% | $+22.63 | -0.19 | $262.71 | 16 |
| late 80-90c | 1197 | 86.6% | 0.84 | +1.9% | +0.8% | $+220.05 | 0.68 | $130.06 | 19 |
| late 90-96c | 1191 | 92.4% | 0.92 | +0.4% | -0.6% | $+50.04 | 0.37 | $68.45 | 20 |
| late 96-99.5c | 1100 | 98.0% | 0.97 | +0.5% | -0.2% | $+54.35 | 0.88 | $24.16 | 19 |

## Soccer: half totals - overs only

**NOT ENOUGH DATA: 126 bets (need 200).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 355 | 73.2% | 0.74 | -2.8% | -4.1% | $-98.00 | -0.2 | $156.13 | 53 |
| in-play 80-90c | 199 | 81.9% | 0.82 | -1.0% | -2.1% | $-18.84 | 0.68 | $50.21 | 64 |
| in-play 90-96c (JUDGED) | 126 | 92.9% | 0.93 | -0.9% | -1.8% | $-10.38 | 0.5 | $33.08 | 34 |
| in-play 96-99.5c | 274 | 98.9% | 0.98 | +0.7% | +0.2% | $+18.74 | 1.91 | $13.33 | 32 |
| early 70-80c | 862 | 71.8% | 0.75 | -5.6% | -6.7% | $-470.12 | -1.07 | $515.67 | 174 |
| early 80-90c | 325 | 81.2% | 0.82 | -2.8% | -3.9% | $-87.67 | -0.19 | $136.98 | 175 |
| early 90-96c | 16 | 81.2% | 0.92 | -12.6% | -12.7% | $-18.94 | -0.95 | $24.99 | 177 |
| early 96-99.5c | 3 | 100.0% | 0.99 | +0.9% | +0.9% | $+0.27 | – | $0.00 | 170 |
| late 70-80c | 15 | 66.7% | 0.75 | -11.6% | -12.3% | $-17.03 | -0.82 | $30.53 | 19 |
| late 80-90c | 14 | 100.0% | 0.85 | +16.9% | +15.6% | $+23.14 | 13.82 | $0.00 | 13 |
| late 90-96c | 59 | 94.9% | 0.94 | +0.9% | -0.1% | $+4.89 | -0.05 | $17.31 | 16 |
| late 96-99.5c | 138 | 100.0% | 0.98 | +1.7% | +1.2% | $+23.05 | 17.43 | $0.00 | 15 |

## Soccer: spread (win by X)

**FAIL: 956 bets, win rate 91.1%, -0.6% per $ (-1.7% at 1c worse), t -0.95, halves $-44.78 / $-14.07.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 415 | 73.7% | 0.72 | -0.0% | -1.3% | $-0.96 | -0.72 | $149.12 | 78 |
| in-play 80-90c | 701 | 82.5% | 0.82 | -0.6% | -1.6% | $-39.41 | -0.76 | $178.24 | 83 |
| in-play 90-96c (JUDGED) | 956 | 91.1% | 0.91 | -0.6% | -1.7% | $-58.85 | -0.95 | $141.35 | 87 |
| in-play 96-99.5c | 1031 | 96.2% | 0.97 | -0.8% | -1.7% | $-81.00 | -0.05 | $107.64 | 88 |
| early 70-80c | 449 | 77.3% | 0.75 | +0.7% | -0.5% | $+31.33 | -0.09 | $180.72 | 178 |
| early 80-90c | 755 | 85.8% | 0.85 | -0.4% | -1.5% | $-27.05 | -0.32 | $121.15 | 177 |
| early 90-96c | 796 | 92.1% | 0.93 | -1.2% | -2.2% | $-90.58 | 0.89 | $110.60 | 177 |
| early 96-99.5c | 651 | 96.9% | 0.97 | -0.7% | -1.5% | $-43.87 | -0.27 | $54.02 | 175 |
| late 70-80c | 341 | 77.7% | 0.74 | +2.9% | +1.6% | $+96.93 | -0.91 | $59.35 | 22 |
| late 80-90c | 573 | 81.2% | 0.83 | -3.6% | -4.7% | $-203.17 | -1.56 | $279.32 | 21 |
| late 90-96c | 634 | 94.5% | 0.92 | +2.0% | +0.9% | $+120.00 | 2.2 | $17.29 | 18 |
| late 96-99.5c | 777 | 97.8% | 0.98 | -0.1% | -0.7% | $-11.52 | -0.35 | $38.03 | 22 |

## Soccer: team totals

**FAIL: 815 bets, win rate 90.4%, -1.7% per $ (-2.8% at 1c worse), t -1.16, halves $-90.61 / $-43.76.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 949 | 73.1% | 0.73 | -1.4% | -2.7% | $-132.99 | 1.14 | $240.55 | 86 |
| in-play 80-90c | 962 | 80.2% | 0.82 | -3.8% | -4.9% | $-360.13 | -1.57 | $383.11 | 82 |
| in-play 90-96c (JUDGED) | 815 | 90.4% | 0.91 | -1.7% | -2.8% | $-134.37 | -1.16 | $184.10 | 66 |
| in-play 96-99.5c | 859 | 96.4% | 0.97 | -1.0% | -1.8% | $-87.27 | -0.99 | $109.56 | 50 |
| early 70-80c | 1177 | 74.3% | 0.75 | -2.4% | -3.7% | $-279.12 | -0.97 | $383.77 | 176 |
| early 80-90c | 1036 | 86.3% | 0.85 | +0.8% | -0.3% | $+76.33 | 0.89 | $153.69 | 175 |
| early 90-96c | 533 | 90.6% | 0.92 | -2.3% | -3.4% | $-116.58 | -0.36 | $153.89 | 175 |
| early 96-99.5c | 174 | 97.1% | 0.97 | -0.3% | -1.1% | $-5.29 | -0.25 | $15.27 | 176 |
| late 70-80c | 608 | 75.2% | 0.74 | -0.5% | -1.7% | $-28.31 | 0.3 | $167.10 | 20 |
| late 80-90c | 729 | 83.0% | 0.84 | -2.1% | -3.2% | $-147.08 | -0.77 | $219.68 | 17 |
| late 90-96c | 669 | 92.5% | 0.92 | -0.4% | -1.4% | $-25.08 | 0.06 | $107.88 | 16 |
| late 96-99.5c | 772 | 98.3% | 0.98 | +0.5% | -0.2% | $+34.52 | 3.31 | $47.92 | 18 |

## Soccer: team totals - overs only

**NOT ENOUGH DATA: 162 bets (need 200).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 413 | 74.3% | 0.74 | -1.5% | -2.8% | $-62.01 | -0.56 | $159.24 | 90 |
| in-play 80-90c | 296 | 85.1% | 0.83 | +1.4% | +0.3% | $+40.67 | 0.06 | $80.04 | 97 |
| in-play 90-96c (JUDGED) | 162 | 91.4% | 0.92 | -0.8% | -1.8% | $-13.06 | 0.62 | $65.23 | 88 |
| in-play 96-99.5c | 314 | 98.4% | 0.98 | +0.3% | -0.3% | $+8.38 | -0.08 | $21.83 | 50 |
| early 70-80c | 775 | 74.3% | 0.75 | -2.4% | -3.6% | $-184.27 | -0.88 | $235.08 | 176 |
| early 80-90c | 776 | 84.4% | 0.84 | -1.1% | -2.2% | $-86.13 | -1.33 | $200.93 | 175 |
| early 90-96c | 290 | 89.3% | 0.92 | -3.7% | -4.7% | $-101.57 | -0.64 | $141.07 | 173 |
| early 96-99.5c | 67 | 97.0% | 0.97 | -0.4% | -1.1% | $-2.27 | 0.03 | $19.45 | 175 |
| late 70-80c | 69 | 100.0% | 0.76 | +30.2% | +28.5% | $+202.67 | 45.26 | $0.00 | 22 |
| late 80-90c | 88 | 100.0% | 0.85 | +16.9% | +15.6% | $+144.66 | 34.85 | $0.00 | 21 |
| late 90-96c | 66 | 100.0% | 0.93 | +6.9% | +5.8% | $+43.09 | 29.16 | $0.00 | 19 |
| late 96-99.5c | 166 | 100.0% | 0.98 | +1.7% | +1.2% | $+27.80 | 20.89 | $0.00 | 14 |

## Soccer: totals - overs only

**FAIL: 2627 bets, win rate 91.7%, -1.5% per $ (-2.5% at 1c worse), t -1.06, halves $-209.27 / $-166.92.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 3013 | 75.3% | 0.75 | -1.6% | -2.8% | $-475.54 | -0.58 | $706.03 | 81 |
| in-play 80-90c | 3016 | 84.7% | 0.85 | -1.1% | -2.2% | $-336.77 | -1.83 | $597.56 | 81 |
| in-play 90-96c (JUDGED) | 2627 | 91.7% | 0.93 | -1.5% | -2.5% | $-376.19 | -1.06 | $391.67 | 77 |
| in-play 96-99.5c | 2538 | 96.9% | 0.97 | -0.7% | -1.4% | $-161.23 | 0.28 | $170.00 | 65 |
| early 70-80c | 2192 | 72.1% | 0.75 | -5.3% | -6.5% | $-1144.25 | -2.12 | $1178.38 | 176 |
| early 80-90c | 2650 | 83.6% | 0.84 | -1.7% | -2.8% | $-448.97 | -1.18 | $448.97 | 176 |
| early 90-96c | 2559 | 91.8% | 0.93 | -2.0% | -3.0% | $-491.25 | -1.69 | $501.09 | 174 |
| early 96-99.5c | 1931 | 96.0% | 0.97 | -1.3% | -2.1% | $-240.89 | -0.93 | $270.26 | 174 |
| late 70-80c | 1092 | 96.1% | 0.76 | +24.1% | +22.6% | $+2561.70 | 30.31 | $4.63 | 21 |
| late 80-90c | 1149 | 99.0% | 0.85 | +14.8% | +13.5% | $+1654.27 | 24.47 | $8.12 | 22 |
| late 90-96c | 1053 | 98.9% | 0.93 | +5.4% | +4.4% | $+542.04 | 14.19 | $15.00 | 21 |
| late 96-99.5c | 1345 | 99.9% | 0.98 | +1.9% | +1.3% | $+257.33 | 25.91 | $6.64 | 18 |

## Soccer: goal cushion late (no more goals vs not 2 more)

**FAIL: 2899 bets, win rate 86.6%, -0.1% per $ (-1.2% at 1c worse), t 0.49, halves $-41.89 / $+23.83.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| cushion 1 | 2803 | 57.5% | 0.57 | -2.1% | -3.8% | $-596.43 | -1.87 | $937.96 | 20 |
| cushion 2 (JUDGED) | 2899 | 86.6% | 0.86 | -0.1% | -1.2% | $-18.06 | 0.49 | $224.53 | 20 |
| cushion 3 | 1750 | 96.3% | 0.96 | -0.0% | -0.6% | $-2.24 | -0.79 | $99.87 | 20 |
| cushion 1, 80c+ | 142 | 83.8% | 0.86 | -3.4% | -4.5% | $-46.57 | 0.01 | $74.17 | 20 |
| cushion 2, 80c+ | 2441 | 90.8% | 0.90 | +0.1% | -0.9% | $+18.92 | 0.06 | $109.25 | 20 |
| cushion 3, 80c+ | 1724 | 96.8% | 0.96 | +0.1% | -0.5% | $+13.58 | -0.15 | $97.62 | 20 |

## Soccer: winner when up by 2 late (read from price)

**Context only (Kalshi keeps no scores; 95c+ late stands in for a 2-goal lead).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| up-by-2 93c+ | 890 | 96.9% | 0.97 | -0.4% | -1.1% | $-38.77 | -0.1 | $59.73 | 20 |
| up-by-2 95c+ | 758 | 97.6% | 0.98 | -0.2% | -0.8% | $-18.67 | 0.11 | $44.65 | 20 |
| up-by-2 97c+ | 585 | 98.0% | 0.98 | -0.5% | -1.0% | $-30.01 | -0.81 | $45.71 | 20 |

## Soccer: high- vs low-scoring games

**FAIL: no slice passed the stricter bar (4942 games had a pregame price).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| Winner, in-play 90-96c: high-scoring (over 2.5 at 60c+) | 745 | 92.6% | 0.92 | +0.7% | -0.5% | $+46.79 | 0.03 | $44.47 | 41 |
| Winner, in-play 90-96c: middle | 897 | 92.4% | 0.92 | +0.3% | -0.7% | $+25.93 | 0.61 | $60.70 | 31 |
| Winner, in-play 90-96c: low-scoring (over 2.5 at 45c or less) | 378 | 90.5% | 0.91 | -1.5% | -2.6% | $-55.52 | -0.99 | $127.84 | 30 |
| Totals, in-play 90-96c: high-scoring (over 2.5 at 60c+) | 1740 | 93.1% | 0.91 | +1.2% | +0.2% | $+208.06 | 0.61 | $37.84 | 96 |
| Totals, in-play 90-96c: middle | 2171 | 90.5% | 0.91 | -1.2% | -2.2% | $-253.61 | -1.71 | $304.28 | 100 |
| Totals, in-play 90-96c: low-scoring (over 2.5 at 45c or less) | 787 | 89.1% | 0.90 | -2.2% | -3.1% | $-170.77 | -1.24 | $171.80 | 94 |
| No more goals (cushion 1): high-scoring (over 2.5 at 60c+) | 1034 | 51.6% | 0.52 | -4.4% | -6.2% | $-455.36 | -1.63 | $564.38 | 20 |
| No more goals (cushion 1): middle | 1295 | 60.9% | 0.58 | +1.8% | +0.1% | $+239.74 | -0.63 | $346.70 | 20 |
| No more goals (cushion 1): low-scoring (over 2.5 at 45c or less) | 451 | 61.0% | 0.64 | -8.0% | -9.3% | $-356.95 | -1.1 | $380.97 | 20 |
| Not 2 more goals (cushion 2): high-scoring (over 2.5 at 60c+) | 1041 | 82.6% | 0.83 | -1.5% | -2.6% | $-147.56 | -0.9 | $227.46 | 20 |
| Not 2 more goals (cushion 2): middle | 1343 | 88.5% | 0.87 | +1.2% | +0.1% | $+155.68 | 2.15 | $79.18 | 20 |
| Not 2 more goals (cushion 2): low-scoring (over 2.5 at 45c or less) | 491 | 90.0% | 0.90 | -0.2% | -1.1% | $-7.89 | 0.27 | $65.60 | 20 |
| Up by 2 (95c+ late): high-scoring (over 2.5 at 60c+) | 133 | 98.5% | 0.98 | +0.5% | +0.0% | $+7.04 | 1.91 | $9.18 | 20 |
| Up by 2 (95c+ late): middle | 139 | 98.6% | 0.98 | +0.7% | +0.1% | $+9.88 | 0.15 | $18.91 | 20 |
| Up by 2 (95c+ late): low-scoring (over 2.5 at 45c or less) | 47 | 93.6% | 0.98 | -4.4% | -5.0% | $-20.27 | -1.19 | $26.72 | 20 |

## Parlays vs separate bets (judged rule, games within 30 min)

### 2-leg: 7649 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (2 legs) | 7649 | 83.9% | -0.4% | $-636.28 | $708.01 |
| 2-leg parlay, $10, 0% markup | 7649 | 83.9% | -0.8% | $-575.97 | $653.61 |
| 2-leg parlay, $20 (same money), 0% markup | 7649 | 83.9% | -0.8% | $-1143.47 | $1301.41 |
| 2-leg parlay, $10, 3% markup | 7649 | 83.9% | -3.5% | $-2585.89 | $2614.57 |
| 2-leg parlay, $20 (same money), 3% markup | 7649 | 83.9% | -3.5% | $-5259.00 | $5319.70 |
| 2-leg parlay, $10, 6% markup | 7649 | 83.9% | -6.1% | $-4524.06 | $4536.64 |
| 2-leg parlay, $20 (same money), 6% markup | 7649 | 83.9% | -6.1% | $-9203.24 | $9229.48 |

### 3-leg: 4241 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (3 legs) | 4241 | 76.6% | -0.5% | $-631.27 | $754.37 |
| 3-leg parlay, $10, 0% markup | 4241 | 76.6% | -1.3% | $-546.55 | $674.60 |
| 3-leg parlay, $30 (same money), 0% markup | 4241 | 76.6% | -1.3% | $-1636.39 | $2027.68 |
| 3-leg parlay, $10, 3% markup | 4241 | 76.6% | -4.0% | $-1676.02 | $1770.39 |
| 3-leg parlay, $30 (same money), 3% markup | 4241 | 76.6% | -4.0% | $-5118.67 | $5407.03 |
| 3-leg parlay, $10, 6% markup | 4241 | 76.6% | -6.6% | $-2708.05 | $2768.26 |
| 3-leg parlay, $30 (same money), 6% markup | 4241 | 76.6% | -6.6% | $-8327.00 | $8516.93 |

## Data used

| Series | Sport | Kind | Markets | With minute data |
|---|---|---|---|---|
| KXBUNDESLIGA1HSPREAD | soccer | spread | 234 | 234 |
| KXMLSSPREAD | soccer | spread | 1467 | 1467 |
| KXTWEEDEDIVBTTS | soccer | btts | 147 | 147 |
| KXISLTOTAL | basketball | totals | 246 | 0 |
| KXFINCUPGAME | soccer | winner | 3 | 3 |
| KXKLEAGUEBTTS | soccer | btts | 120 | 120 |
| KXUEFANLTEAMTOTAL | soccer | team totals | 936 | 936 |
| KXLALIGA1HTOTAL | soccer | half totals | 506 | 506 |
| KXCHLLDPBTTS | soccer | btts | 119 | 119 |
| KXLIGUE1BTTS | soccer | btts | 126 | 126 |
| KXARGSUPERCUPGAME | soccer | winner | 3 | 3 |
| KXEFLL1SPREAD | soccer | spread | 1011 | 1011 |
| KXLIGUE1TOTAL | soccer | totals | 756 | 755 |
| KXLIGAMX1HSPREAD | soccer | spread | 316 | 316 |
| KXFINALISSIMATOTAL | soccer | totals | 0 | 0 |
| KXEREDIVISIE1HBTTS | soccer | btts | 142 | 142 |
| KXFINYLGAME | soccer | winner | 135 | 135 |
| KXMLSASTSPREAD | soccer | spread | 6 | 6 |
| KXFACUPSPREAD | soccer | spread | 130 | 102 |
| KXUAEPLSPREAD | soccer | spread | 343 | 343 |
| KXMLBASGAME | baseball | winner | 0 | 0 |
| KXINTLFRIENDLY1HTOTAL | soccer | half totals | 311 | 310 |
| KXINDSLTOTAL | soccer | totals | 306 | 306 |
| KXDAVISCUPMATCH | tennis | winner | 154 | 154 |
| KXUSLCUP1HTOTAL | soccer | half totals | 21 | 21 |
| KXCONCACAFNLBTTS | soccer | btts | 106 | 106 |
| KXBUNDESLIGA2SPREAD | soccer | spread | 633 | 633 |
| KXCOPADELREY1HBTTS | soccer | btts | 10 | 6 |
| KXCOPPAITALIATOTAL | soccer | totals | 198 | 198 |
| KXVLEAGUE1SPREAD | soccer | spread | 357 | 357 |
| KXENGNLTOTAL | soccer | totals | 1459 | 1458 |
| KXLIDOMSPREAD | baseball | spread | 12 | 12 |
| KXCEBLGAME | basketball | winner | 36 | 0 |
| KXURYPDBTTS | soccer | btts | 136 | 136 |
| KXMLBSERIESGAMETOTAL | baseball | totals | 0 | 0 |
| KXBRASILEIROBTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXKMLGAME | basketball | winner | 0 | 0 |
| KXSUPERLIGGAME | soccer | winner | 405 | 405 |
| KXAFCONTEAMTOTAL | soccer | team totals | 540 | 536 |
| KXCONMEBOLSUDTOTAL | soccer | totals | 264 | 264 |
| KXITASUPERCUP1HSPREAD | soccer | spread | 0 | 0 |
| KXEFLCHAMPIONSHIPGAME | soccer | winner | 756 | 755 |
| KXSAFFBTTS | soccer | btts | 5 | 5 |
| KXENGWLEAGUECUPBTTS | soccer | btts | 18 | 18 |
| KXALEAGUEWBTTS | soccer | btts | 14 | 14 |
| KXENGCS1HBTTS | soccer | btts | 1 | 1 |
| KXDBBFGAME | basketball | winner | 30 | 0 |
| KXSVNCUPBTTS | soccer | btts | 5 | 5 |
| KXNHLTOTAL | hockey | totals | 2400 | 0 |
| KXEREDIVISIETOTAL | soccer | totals | 850 | 849 |
| KXSVK2LGAME | soccer | winner | 336 | 335 |
| KXCOUPEDEFRANCETOTAL | soccer | totals | 360 | 289 |
| KXUSOPENCUPTOTAL | soccer | totals | 18 | 18 |
| KXEREDIVISIETEAMTOTAL | soccer | team totals | 0 | 0 |
| KXSLBGAME | basketball | winner | 128 | 122 |
| KXCLUBFGAME | soccer | winner | 2100 | 2095 |
| KXWC1HTOTAL | soccer | half totals | 0 | 0 |
| KXBRASILEIROTEAMTOTAL | soccer | team totals | 1188 | 1185 |
| KXLALIGAGAME | soccer | winner | 486 | 486 |
| KXFRAPLWGAME | soccer | winner | 123 | 123 |
| KXETTANTOTAL | soccer | totals | 1344 | 1342 |
| KXSERIECSCUPTOTAL | soccer | totals | 0 | 0 |
| KXSERIEAWGAME | soccer | winner | 162 | 162 |
| KXTWEEDEDIVGAME | soccer | winner | 441 | 440 |
| KXSUPERETTANGAME | soccer | winner | 3 | 3 |
| KXCONCACAFCCUP1HTOTAL | soccer | half totals | 0 | 0 |
| KXAFCAC1HTOTAL | soccer | half totals | 0 | 0 |
| KXEKSTRAKLASATOTAL | soccer | totals | 960 | 958 |
| KXAFCONGAME | soccer | winner | 282 | 282 |
| KXVLEAGUE1TOTAL | soccer | totals | 486 | 485 |
| KXSLGREECETOTAL | soccer | totals | 582 | 300 |
| KXFINALISSIMA1HTOTAL | soccer | half totals | 0 | 0 |
| KXALEAGUEGAME | soccer | winner | 120 | 120 |
| KXUEFAGAME | soccer | winner | 0 | 0 |
| KXSVNCUPGAME | soccer | winner | 15 | 15 |
| KXVENFUTVEGAME | soccer | winner | 333 | 333 |
| KXNCAAMSOCCERGAME | soccer | winner | 1092 | 1082 |
| KXAFCCL2TOTAL | soccer | totals | 126 | 125 |
| KXBRASILEIROGAME | soccer | winner | 594 | 594 |
| KXBULFLGAME | soccer | winner | 60 | 60 |
| KXFRAPLWTOTAL | soccer | totals | 246 | 246 |
| KXUSLCUPTOTAL | soccer | totals | 42 | 42 |
| KXLIGAMXTEAMTOTAL | soccer | team totals | 948 | 944 |
| KXDFBPOKALTOTAL | soccer | totals | 336 | 336 |
| KXCLUBWCGAME | soccer | winner | 0 | 0 |
| KXINTLFRIENDLYTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXFROCUPGAME | soccer | winner | 3 | 0 |
| KXCANPLTOTAL | soccer | totals | 408 | 406 |
| KXCONCACAFCCUPGAME | soccer | winner | 0 | 0 |
| KXLVAVIRGAME | soccer | winner | 159 | 159 |
| KXBELCHALLTOTAL | soccer | totals | 162 | 162 |
| KXALLSVENSKANGAME | soccer | winner | 405 | 404 |
| KXLIGAEXPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXARGPREMDIVGAME | soccer | winner | 765 | 765 |
| KXARGCUPTOTAL | soccer | totals | 6 | 6 |
| KXFACUP1HTOTAL | soccer | half totals | 15 | 15 |
| KXMLSTOTAL | soccer | totals | 1874 | 1874 |
| KXJ3LEAGUEGAME | soccer | winner | 0 | 0 |
| KXUSLCUPGAME | soccer | winner | 21 | 21 |
| KXUCLTOTAL | soccer | totals | 997 | 997 |
| KXKLEAGUETEAMTOTAL | soccer | team totals | 0 | 0 |
| KXUCL2HTOTAL | soccer | half totals | 324 | 324 |
| KXEFLL1TEAMTOTAL | soccer | team totals | 0 | 0 |
| KXWTAGAME | tennis | winner | 0 | 0 |
| KXFROCUPTOTAL | soccer | totals | 6 | 1 |
| KXUKRPLTOTAL | soccer | totals | 173 | 171 |
| KXCLUBWC1HTOTAL | soccer | half totals | 0 | 0 |
| KXEFLCHAMPIONSHIPTOTAL | soccer | totals | 1512 | 1512 |
| KXFIBACHAMPLEAGUEGAME | basketball | winner | 0 | 0 |
| KXITFWMATCH | tennis | winner | 1400 | 1398 |
| KXLVAVIRTOTAL | soccer | totals | 318 | 318 |
| KXCAFCLWGAME | soccer | winner | 0 | 0 |
| KXCHNL1GAME | soccer | winner | 288 | 288 |
| KXUCLTEAMTOTAL | soccer | team totals | 648 | 647 |
| KXJ2LEAGUEGAME | soccer | winner | 603 | 603 |
| KXATPGAME | tennis | winner | 0 | 0 |
| KXCZEFLGAME | soccer | winner | 405 | 404 |
| KXASEANGAME | soccer | winner | 72 | 72 |
| KXARGCUPGAME | soccer | winner | 3 | 3 |
| KXSRBSLTOTAL | soccer | totals | 606 | 605 |
| KXPERLEAGUECUPGAME | soccer | winner | 3 | 3 |
| KXTWEEDEDIVTOTAL | soccer | totals | 884 | 882 |
| KXUCLGAME | soccer | winner | 510 | 509 |
| KXBUNDESLIGATEAMTOTAL | soccer | team totals | 702 | 702 |
| KXHUNNB1TOTAL | soccer | totals | 294 | 294 |
| KXCONCACAFCCUPTOTAL | soccer | totals | 0 | 0 |
| KXECULPGAME | soccer | winner | 456 | 456 |
| KXSERIEATOTAL | soccer | totals | 900 | 900 |
| KXFACUP2HTOTAL | soccer | half totals | 0 | 0 |
| KXUEFASCGAME | soccer | winner | 3 | 3 |
| KXIDNSLGAME | soccer | winner | 384 | 384 |
| KXUELTEAMTOTAL | soccer | team totals | 1056 | 1055 |
| KXMLSGAME | soccer | winner | 939 | 938 |
| KXBBSERIEAGAME | basketball | winner | 176 | 175 |
| KXUEFASC1HTOTAL | soccer | half totals | 3 | 3 |
| KXBUNDESLIGA1HTOTAL | soccer | half totals | 369 | 369 |
| KXUECWGAME | soccer | winner | 3 | 3 |
| KXUSL1HTOTAL | soccer | half totals | 600 | 600 |
| KXUAEPLGAME | soccer | winner | 213 | 213 |
| KXBUNDESLIGA2GAME | soccer | winner | 405 | 405 |
| KXDFBPOKAL1HTOTAL | soccer | half totals | 170 | 170 |
| KXMIXEDDOUBLESMATCH | tennis | winner | 42 | 42 |
| KXTACAPORTTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXEFLTROPHYGAME | soccer | winner | 114 | 114 |
| KXSWPLGAME | soccer | winner | 27 | 27 |
| KXSAPSLGAME | soccer | winner | 102 | 102 |
| KXCHLLDPGAME | soccer | winner | 357 | 357 |
| KXSLGREECEGAME | soccer | winner | 291 | 291 |
| KXSAFFGAME | soccer | winner | 15 | 15 |
| KXCOPPAITALIAGAME | soccer | winner | 99 | 99 |
| KXNOR1DIVGAME | soccer | winner | 0 | 0 |
| KXSAUDIPLTOTAL | soccer | totals | 822 | 822 |
| KXLIGUE1TEAMTOTAL | soccer | team totals | 756 | 751 |
| KXUSOPENCUP1HTOTAL | soccer | half totals | 9 | 9 |
| KXCONCACAFCCUPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXUECWTOTAL | soccer | totals | 6 | 6 |
| KXFROPLGAME | soccer | winner | 135 | 135 |
| KXUELGAME | soccer | winner | 528 | 528 |
| KXISRPLCUPTOTAL | soccer | totals | 48 | 37 |
| KXWPLGAME | soccer | winner | 0 | 0 |
| KXSVNPLGAME | soccer | winner | 213 | 213 |
| KXBRASILEIROBTOTAL | soccer | totals | 1193 | 1193 |
| KXURYPDTOTAL | soccer | totals | 815 | 812 |
| KXEPL2HTOTAL | soccer | half totals | 441 | 441 |
| KXPERLEAGUECUPTOTAL | soccer | totals | 6 | 6 |
| KXCONMEBOLLIBTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXUSLTOTAL | soccer | totals | 1195 | 1193 |
| KXCOPADELREYGAME | soccer | winner | 321 | 320 |
| KXUEFASC2HTOTAL | soccer | half totals | 3 | 3 |
| KXELITESERIENTOTAL | soccer | totals | 810 | 809 |
| KXSERIEA1HTOTAL | soccer | half totals | 470 | 470 |
| KXENGCS1HTOTAL | soccer | half totals | 3 | 3 |
| KXQSTARSTOTAL | soccer | totals | 252 | 252 |
| KXAFCACGAME | soccer | winner | 0 | 0 |
| KXMLSTEAMTOTAL | soccer | team totals | 1878 | 1875 |
| KXSRBCUPTOTAL | soccer | totals | 36 | 36 |
| KXEFLL1TOTAL | soccer | totals | 1314 | 1311 |
| KXJLEAGUE1HTOTAL | soccer | half totals | 589 | 589 |
| KXMYSLGAME | soccer | winner | 162 | 161 |
| KXARGPREMDIVTOTAL | soccer | totals | 1530 | 1528 |
| KXSWISSLEAGUEGAME | soccer | winner | 288 | 288 |
| KXLIGAMXGAME | soccer | winner | 474 | 474 |
| KXENGCS2HTOTAL | soccer | half totals | 0 | 0 |
| KXGRECUPGAME | soccer | winner | 129 | 129 |
| KXSWPLTOTAL | soccer | totals | 54 | 54 |
| KXENGNLGAME | soccer | winner | 729 | 729 |
| KXSOCCERTOTAL | soccer | totals | 0 | 0 |
| KXLIGAPORTUGAL2TOTAL | soccer | totals | 180 | 180 |
| KXFIFAWTOTAL | soccer | totals | 246 | 246 |
| KXISRPLCUPGAME | soccer | winner | 24 | 24 |
| KXKLEAGUE1HTOTAL | soccer | half totals | 366 | 366 |
| KXCOPPAITALIATEAMTOTAL | soccer | team totals | 198 | 198 |
| KXJ2LEAGUETOTAL | soccer | totals | 1206 | 1205 |
| KXHKFACUPTOTAL | soccer | totals | 0 | 0 |
| KXPSLGAME | soccer | winner | 0 | 0 |
| KXCOPADELREYTEAMTOTAL | soccer | team totals | 60 | 48 |
| KXLALIGATOTAL | soccer | totals | 972 | 969 |
| KXK2LEAGUETOTAL | soccer | totals | 618 | 616 |
| KXUEFASCTOTAL | soccer | totals | 6 | 6 |
| KXWCTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXCHNSLGAME | soccer | winner | 276 | 275 |
| KXUECLTOTAL | soccer | totals | 1884 | 1877 |
| KXUELTOTAL | soccer | totals | 1055 | 1054 |
| KXUSLGAME | soccer | winner | 600 | 600 |
| KXSCOTTISHPREM1HTOTAL | soccer | half totals | 331 | 329 |
| KXSCOCHAMPTOTAL | soccer | totals | 120 | 120 |
| KXLIGAMXWGAME | soccer | winner | 15 | 15 |
| KXWDBBLGAME | basketball | winner | 58 | 58 |
| KXUSOPENCUPGAME | soccer | winner | 9 | 9 |
| KXALEAGUETOTAL | soccer | totals | 240 | 240 |
| KXFIFAWGAME | soccer | winner | 144 | 144 |
| KXSERIECCUPTOTAL | soccer | totals | 336 | 335 |
| KXLIGAPORTUGAL1HTOTAL | soccer | half totals | 393 | 392 |
| KXJLEAGUECUPTOTAL | soccer | totals | 24 | 16 |
| KXHUNNB1GAME | soccer | winner | 147 | 146 |
| KXEKSTRAKLASAGAME | soccer | winner | 480 | 479 |
| KXISRSCUPGAME | soccer | winner | 6 | 6 |
| KXFACUPTOTAL | soccer | totals | 162 | 136 |
| KXITASUPERCUPTOTAL | soccer | totals | 0 | 0 |
| KXKNVBCUPGAME | soccer | winner | 279 | 256 |
| KXEPLTOTAL | soccer | totals | 898 | 898 |
| KXWCTEAMSINGAME | soccer | winner | 0 | 0 |
| KXFACUPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXITASUPERCUPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXRUGBYESLMATCH | soccer | winner | 181 | 181 |
| KXCOUPEDEFRANCEGAME | soccer | winner | 180 | 176 |
| KXATPMATCH | tennis | winner | 1400 | 1400 |
| KXMLS1HTOTAL | soccer | half totals | 948 | 948 |
| KXFRASUPERCUPTEAMTOTAL | soccer | team totals | 6 | 6 |
| KXLAVERCUPDOUBLESMATCH | tennis | winner | 6 | 6 |
