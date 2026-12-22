# Sports late-game favorites test

Run 2026-12-18T21:59:06+00:00 UTC. Last 150 days of Kalshi markets, 1-minute quotes, $10 bets, taker fee.
Rules and pass bars are fixed in `kalshi_analyzer/backtest/sports.py`. Separate from the crypto books.

## Tennis: match winner

**FAIL: 3482 bets, win rate 90.8%, -1.1% per $ (-2.1% at 1c worse), t -1.45, halves $-338.22 / $-11.33.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 2612 | 72.3% | 0.72 | -1.8% | -3.0% | $-458.34 | -1.43 | $626.44 | 89 |
| in-play 80-90c | 3135 | 81.8% | 0.82 | -1.3% | -2.4% | $-386.78 | -1.14 | $574.42 | 74 |
| in-play 90-96c (JUDGED) | 3482 | 90.8% | 0.91 | -1.1% | -2.1% | $-349.55 | -1.45 | $398.91 | 50 |
| in-play 96-99.5c | 3536 | 96.6% | 0.97 | -0.4% | -1.3% | $-123.04 | -0.63 | $158.38 | 34 |
| early 70-80c | 755 | 75.1% | 0.74 | -0.9% | -2.2% | $-66.54 | -0.55 | $227.43 | 296 |
| early 80-90c | 599 | 82.5% | 0.84 | -3.0% | -4.0% | $-172.59 | -1.6 | $196.95 | 296 |
| early 90-96c | 340 | 93.5% | 0.93 | +0.4% | -0.6% | $+13.21 | 0.47 | $48.61 | 296 |
| early 96-99.5c | 109 | 100.0% | 0.97 | +2.8% | +1.9% | $+30.04 | 25.85 | $0.00 | 294 |
| late 70-80c | 3822 | 81.5% | 0.74 | +7.6% | +6.3% | $+2849.99 | 8.1 | $87.29 | 33 |
| late 80-90c | 4514 | 90.3% | 0.84 | +6.5% | +5.3% | $+2870.32 | 11.63 | $63.43 | 30 |
| late 90-96c | 4532 | 95.9% | 0.92 | +3.8% | +2.7% | $+1619.52 | 11.03 | $30.36 | 26 |
| late 96-99.5c | 4210 | 98.9% | 0.97 | +1.8% | +0.9% | $+738.04 | 9.59 | $21.31 | 21 |

## Soccer: game winner (incl. tie)

**FAIL: 9024 bets, win rate 91.9%, -0.2% per $ (-1.2% at 1c worse), t 0.11, halves $+104.97 / $-275.57.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 7946 | 71.9% | 0.73 | -3.1% | -4.3% | $-2398.09 | -2.79 | $2461.65 | 64 |
| in-play 80-90c | 8929 | 82.6% | 0.82 | -1.1% | -2.2% | $-958.73 | -2.17 | $990.44 | 53 |
| in-play 90-96c (JUDGED) | 9024 | 91.9% | 0.92 | -0.2% | -1.2% | $-170.60 | 0.11 | $495.73 | 39 |
| in-play 96-99.5c | 8227 | 96.7% | 0.97 | -0.4% | -1.2% | $-280.46 | -1.68 | $313.37 | 32 |
| early 70-80c | 923 | 75.1% | 0.74 | -0.3% | -1.5% | $-26.58 | -1.19 | $117.42 | 178 |
| early 80-90c | 469 | 85.3% | 0.84 | +0.7% | -0.5% | $+30.33 | 0.63 | $54.57 | 178 |
| early 90-96c | 150 | 89.3% | 0.92 | -4.0% | -4.6% | $-56.12 | -0.89 | $70.63 | 178 |
| early 96-99.5c | 51 | 96.1% | 0.97 | -1.4% | -2.2% | $-6.88 | 0.46 | $14.42 | 175 |
| late 70-80c | 3758 | 72.9% | 0.73 | -1.8% | -3.2% | $-684.76 | -1.7 | $745.55 | 19 |
| late 80-90c | 5308 | 83.7% | 0.83 | -0.2% | -1.3% | $-99.95 | -0.95 | $290.28 | 18 |
| late 90-96c | 5764 | 91.8% | 0.92 | -0.4% | -1.5% | $-223.57 | 0.06 | $373.47 | 14 |
| late 96-99.5c | 5832 | 97.2% | 0.97 | -0.2% | -1.0% | $-95.55 | -1.5 | $169.49 | 14 |

## Soccer: total goals

**FAIL: 10926 bets, win rate 90.8%, -1.0% per $ (-2.0% at 1c worse), t -2.07, halves $-567.00 / $-482.09.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 10972 | 71.8% | 0.72 | -2.5% | -3.8% | $-2730.54 | -2.68 | $2894.56 | 98 |
| in-play 80-90c | 11128 | 81.9% | 0.82 | -1.4% | -2.5% | $-1497.81 | -1.88 | $1624.22 | 99 |
| in-play 90-96c (JUDGED) | 10926 | 90.8% | 0.91 | -1.0% | -2.0% | $-1049.09 | -2.07 | $1139.72 | 97 |
| in-play 96-99.5c | 10677 | 96.2% | 0.96 | -0.5% | -1.5% | $-570.43 | -1.65 | $611.91 | 89 |
| early 70-80c | 7118 | 76.7% | 0.75 | +0.3% | -1.0% | $+208.19 | 1.62 | $525.77 | 177 |
| early 80-90c | 9398 | 85.7% | 0.85 | +0.1% | -1.0% | $+53.26 | -0.21 | $256.90 | 176 |
| early 90-96c | 8684 | 93.3% | 0.93 | -0.0% | -1.1% | $-32.71 | 0.76 | $169.24 | 175 |
| early 96-99.5c | 6868 | 96.6% | 0.97 | -0.8% | -1.6% | $-500.38 | -2.4 | $508.94 | 174 |
| late 70-80c | 8751 | 79.5% | 0.74 | +5.7% | +4.4% | $+4925.57 | 7.95 | $85.10 | 18 |
| late 80-90c | 8930 | 88.0% | 0.84 | +3.5% | +2.4% | $+3052.84 | 5.81 | $56.35 | 21 |
| late 90-96c | 8959 | 93.6% | 0.92 | +1.0% | +0.0% | $+878.55 | 1.45 | $63.75 | 21 |
| late 96-99.5c | 9107 | 98.1% | 0.98 | +0.3% | -0.3% | $+304.42 | 0.99 | $71.94 | 22 |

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

**FAIL: 5580 bets, win rate 91.6%, -1.7% per $ (-2.6% at 1c worse), t -2.83, halves $-492.83 / $-392.23.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 6582 | 75.2% | 0.75 | -1.8% | -3.0% | $-1131.49 | -2.98 | $1162.73 | 81 |
| in-play 80-90c | 6594 | 84.9% | 0.85 | -1.1% | -2.1% | $-683.44 | -2.36 | $720.37 | 81 |
| in-play 90-96c (JUDGED) | 5580 | 91.6% | 0.93 | -1.7% | -2.6% | $-885.06 | -2.83 | $907.93 | 77 |
| in-play 96-99.5c | 5442 | 96.6% | 0.97 | -0.9% | -1.6% | $-468.51 | -1.8 | $469.83 | 65 |
| early 70-80c | 4916 | 72.8% | 0.75 | -4.4% | -5.6% | $-2119.19 | -2.88 | $2196.17 | 176 |
| early 80-90c | 5486 | 82.6% | 0.84 | -2.9% | -4.0% | $-1561.91 | -3.83 | $1566.11 | 175 |
| early 90-96c | 5660 | 91.9% | 0.93 | -1.9% | -2.9% | $-1017.27 | -3.22 | $1018.01 | 174 |
| early 96-99.5c | 3769 | 96.2% | 0.97 | -1.1% | -1.9% | $-401.52 | -2.12 | $423.32 | 174 |
| late 70-80c | 2377 | 96.5% | 0.76 | +24.7% | +23.2% | $+5713.15 | 32.3 | $8.30 | 21 |
| late 80-90c | 2498 | 99.0% | 0.85 | +14.9% | +13.7% | $+3640.06 | 28.33 | $8.12 | 22 |
| late 90-96c | 2325 | 99.2% | 0.93 | +5.8% | +4.8% | $+1281.11 | 21.86 | $10.16 | 21 |
| late 96-99.5c | 2889 | 99.7% | 0.98 | +1.8% | +1.2% | $+514.93 | 8.58 | $14.34 | 17 |

## Soccer: goal cushion late (no more goals vs not 2 more)

**FAIL: 6404 bets, win rate 86.4%, +0.4% per $ (-0.8% at 1c worse), t 0.4, halves $-74.23 / $+298.18.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| cushion 1 | 6068 | 57.2% | 0.56 | -1.7% | -3.5% | $-1058.62 | -1.03 | $1346.39 | 20 |
| cushion 2 (JUDGED) | 6404 | 86.4% | 0.85 | +0.4% | -0.8% | $+223.95 | 0.4 | $376.74 | 20 |
| cushion 3 | 3956 | 96.4% | 0.96 | +0.1% | -0.5% | $+58.68 | 0.16 | $87.38 | 20 |
| cushion 1, 80c+ | 298 | 84.2% | 0.86 | -3.2% | -4.3% | $-93.25 | -0.09 | $130.30 | 20 |
| cushion 2, 80c+ | 5307 | 90.8% | 0.90 | +0.2% | -0.8% | $+99.57 | -0.03 | $153.83 | 20 |
| cushion 3, 80c+ | 3899 | 96.9% | 0.96 | +0.2% | -0.4% | $+78.80 | 0.05 | $87.92 | 20 |

## Soccer: winner when up by 2 late (read from price)

**Context only (Kalshi keeps no scores; 95c+ late stands in for a 2-goal lead).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| up-by-2 93c+ | 1624 | 96.9% | 0.97 | -0.4% | -1.1% | $-62.20 | -0.32 | $83.17 | 20 |
| up-by-2 95c+ | 1368 | 97.7% | 0.98 | -0.1% | -0.7% | $-15.32 | -0.2 | $44.22 | 20 |
| up-by-2 97c+ | 1054 | 97.9% | 0.98 | -0.5% | -1.0% | $-55.22 | -1.03 | $70.26 | 20 |

## Soccer: high- vs low-scoring games

**FAIL: no slice passed the stricter bar (10825 games had a pregame price).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| Winner, in-play 90-96c: high-scoring (over 2.5 at 60c+) | 2219 | 91.9% | 0.92 | -0.2% | -1.3% | $-41.68 | -0.3 | $113.12 | 48 |
| Winner, in-play 90-96c: middle | 3185 | 92.1% | 0.92 | +0.0% | -1.0% | $+4.57 | 1.66 | $136.15 | 33 |
| Winner, in-play 90-96c: low-scoring (over 2.5 at 45c or less) | 1337 | 91.7% | 0.91 | -0.3% | -1.3% | $-36.21 | -0.77 | $188.79 | 31 |
| Totals, in-play 90-96c: high-scoring (over 2.5 at 60c+) | 3445 | 92.7% | 0.91 | +0.8% | -0.3% | $+252.00 | -0.16 | $64.26 | 95 |
| Totals, in-play 90-96c: middle | 4892 | 90.0% | 0.91 | -1.8% | -2.8% | $-854.52 | -2.54 | $895.39 | 99 |
| Totals, in-play 90-96c: low-scoring (over 2.5 at 45c or less) | 1948 | 89.6% | 0.90 | -1.6% | -2.6% | $-306.71 | -1.39 | $333.04 | 96 |
| No more goals (cushion 1): high-scoring (over 2.5 at 60c+) | 1981 | 52.9% | 0.51 | +0.3% | -1.8% | $+64.98 | -0.64 | $414.80 | 20 |
| No more goals (cushion 1): middle | 2905 | 57.9% | 0.57 | -2.4% | -4.0% | $-700.77 | -1.28 | $946.12 | 20 |
| No more goals (cushion 1): low-scoring (over 2.5 at 45c or less) | 1086 | 63.0% | 0.63 | -2.9% | -4.4% | $-317.64 | -0.6 | $436.51 | 20 |
| Not 2 more goals (cushion 2): high-scoring (over 2.5 at 60c+) | 2014 | 83.5% | 0.82 | +0.2% | -1.0% | $+41.76 | 0.26 | $140.91 | 20 |
| Not 2 more goals (cushion 2): middle | 3084 | 87.1% | 0.86 | +0.5% | -0.6% | $+142.16 | 0.42 | $219.32 | 20 |
| Not 2 more goals (cushion 2): low-scoring (over 2.5 at 45c or less) | 1208 | 89.5% | 0.89 | +0.2% | -0.8% | $+28.39 | -0.04 | $118.83 | 20 |
| Up by 2 (95c+ late): high-scoring (over 2.5 at 60c+) | 403 | 97.8% | 0.98 | -0.1% | -0.7% | $-3.40 | 0.51 | $22.78 | 20 |
| Up by 2 (95c+ late): middle | 492 | 97.8% | 0.98 | -0.1% | -0.7% | $-3.11 | 1.67 | $31.33 | 20 |
| Up by 2 (95c+ late): low-scoring (over 2.5 at 45c or less) | 166 | 96.4% | 0.98 | -1.5% | -2.1% | $-25.02 | -1.03 | $32.06 | 20 |

## Parlays vs separate bets (judged rule, games within 30 min)

### 2-leg: 15122 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (2 legs) | 15122 | 83.5% | -0.7% | $-2087.40 | $2261.47 |
| 2-leg parlay, $10, 0% markup | 15122 | 83.5% | -1.3% | $-1965.59 | $2112.84 |
| 2-leg parlay, $20 (same money), 0% markup | 15122 | 83.5% | -1.3% | $-3866.81 | $4175.53 |
| 2-leg parlay, $10, 3% markup | 15122 | 83.5% | -4.0% | $-5825.08 | $5853.68 |
| 2-leg parlay, $20 (same money), 3% markup | 15122 | 83.5% | -4.0% | $-11947.69 | $12007.94 |
| 2-leg parlay, $10, 6% markup | 15122 | 83.5% | -6.6% | $-9663.92 | $9685.57 |
| 2-leg parlay, $20 (same money), 6% markup | 15122 | 83.5% | -6.6% | $-19711.92 | $19757.13 |

### 3-leg: 8749 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (3 legs) | 8749 | 76.5% | -0.7% | $-1752.86 | $1833.26 |
| 3-leg parlay, $10, 0% markup | 8749 | 76.5% | -1.4% | $-1229.07 | $1298.33 |
| 3-leg parlay, $30 (same money), 0% markup | 8749 | 76.5% | -1.4% | $-3747.38 | $3958.68 |
| 3-leg parlay, $10, 3% markup | 8749 | 76.5% | -4.2% | $-3576.08 | $3615.95 |
| 3-leg parlay, $30 (same money), 3% markup | 8749 | 76.5% | -4.2% | $-10898.42 | $11021.20 |
| 3-leg parlay, $10, 6% markup | 8749 | 76.5% | -6.8% | $-5703.57 | $5719.58 |
| 3-leg parlay, $30 (same money), 6% markup | 8749 | 76.5% | -6.7% | $-17542.96 | $17593.41 |

## Data used

| Series | Sport | Kind | Markets | With minute data |
|---|---|---|---|---|
| KXCOPADELREYTOTAL | soccer | totals | 642 | 641 |
| KXINTLFRIENDLYTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXALEAGUEWBTTS | soccer | btts | 14 | 14 |
| KXCONCACAFNLTOTAL | soccer | totals | 636 | 633 |
| KXTFF1LIGTOTAL | soccer | totals | 1015 | 1015 |
| KXTWEEDEDIVGAME | soccer | winner | 441 | 440 |
| KXFIFATOTAL | soccer | totals | 0 | 0 |
| KXLIGAPORTUGAL1HTOTAL | soccer | half totals | 393 | 392 |
| KXEFLCHAMPIONSHIPGAME | soccer | winner | 756 | 755 |
| KXCONCACAFCCUP1HTOTAL | soccer | half totals | 0 | 0 |
| KXLIGAEXPTOTAL | soccer | totals | 804 | 801 |
| KXLIGUE1TOTAL | soccer | totals | 756 | 756 |
| KXARGNACBTOTAL | soccer | totals | 1802 | 1783 |
| KXKLEAGUEBTTS | soccer | btts | 120 | 120 |
| KXVLEAGUE1TOTAL | soccer | totals | 486 | 485 |
| KXLIGUE1GAME | soccer | winner | 378 | 378 |
| KXINDSLGAME | soccer | winner | 153 | 153 |
| KXECULPTOTAL | soccer | totals | 912 | 912 |
| KXLEAGUESCUPGAME | soccer | winner | 186 | 185 |
| KXCAFCLWTOTAL | soccer | totals | 0 | 0 |
| KXVLEAGUE1SPREAD | soccer | spread | 357 | 357 |
| KXLIGAMXTEAMTOTAL | soccer | team totals | 948 | 944 |
| KXAFCCL2GAME | soccer | winner | 63 | 63 |
| KXWTAMATCH | tennis | winner | 1400 | 1399 |
| KXCLUBWCTOTAL | soccer | totals | 0 | 0 |
| KXHUNNB1GAME | soccer | winner | 147 | 146 |
| KXGRECUPTOTAL | soccer | totals | 258 | 258 |
| KXLIGAPORTUGALGAME | soccer | winner | 375 | 375 |
| KXENGWLEAGUECUPTOTAL | soccer | totals | 108 | 108 |
| KXUSOPENCUPTOTAL | soccer | totals | 18 | 18 |
| KXSRBCUPTOTAL | soccer | totals | 36 | 36 |
| KXEREDIVISIE1HBTTS | soccer | btts | 142 | 142 |
| KXWNBATOTAL | basketball | totals | 978 | 0 |
| KXTFF1LIGGAME | soccer | winner | 507 | 507 |
| KXSCOCUPTOTAL | soccer | totals | 282 | 282 |
| KXNHLGAME | hockey | winner | 800 | 0 |
| KXENGCSGAME | soccer | winner | 3 | 3 |
| KXKLEAGUETEAMTOTAL | soccer | team totals | 0 | 0 |
| KXUAEPLSPREAD | soccer | spread | 343 | 343 |
| KXK2LEAGUETOTAL | soccer | totals | 618 | 616 |
| KXFRASUPERCUPTEAMTOTAL | soccer | team totals | 6 | 6 |
| KXSERIECSCUPGAME | soccer | winner | 0 | 0 |
| KXLIGAPROMATCH | tennis | winner | 1400 | 1397 |
| KXMYSLTOTAL | soccer | totals | 328 | 325 |
| KXWCTOTAL | soccer | totals | 0 | 0 |
| KXMLSASTSPREAD | soccer | spread | 6 | 6 |
| KXPRYCUPGAME | soccer | winner | 6 | 6 |
| KXETTANTOTAL | soccer | totals | 1344 | 1342 |
| KXHUNNB1TOTAL | soccer | totals | 294 | 294 |
| KXGERSCGAME | soccer | winner | 3 | 3 |
| KXUSOPENCUP1HTOTAL | soccer | half totals | 9 | 9 |
| KXAFCONGAME | soccer | winner | 282 | 282 |
| KXKLEAGUE1HTOTAL | soccer | half totals | 366 | 366 |
| KXEFLTROPHYGAME | soccer | winner | 114 | 114 |
| KXISRNLTOTAL | soccer | totals | 768 | 762 |
| KXCOPADOBRASILWGAME | soccer | winner | 0 | 0 |
| KXSRBCUPGAME | soccer | winner | 18 | 18 |
| KXINDSLTOTAL | soccer | totals | 306 | 306 |
| KXSWISSLEAGUEGAME | soccer | winner | 288 | 288 |
| KXFINYLGAME | soccer | winner | 135 | 135 |
| KXFINALISSIMATOTAL | soccer | totals | 0 | 0 |
| KXUSLSLWTOTAL | soccer | totals | 78 | 78 |
| KXCOPADELREYGAME | soccer | winner | 321 | 320 |
| KXFACUPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXCOPPAITALIATOTAL | soccer | totals | 198 | 197 |
| KXAFCAC1HTOTAL | soccer | half totals | 0 | 0 |
| KXTHAIL1TOTAL | soccer | totals | 546 | 546 |
| KXALEAGUETOTAL | soccer | totals | 240 | 240 |
| KXPRYLIGA1GAME | soccer | winner | 0 | 0 |
| KXMLBSERIESGAMETOTAL | baseball | totals | 0 | 0 |
| KXARGCUPTOTAL | soccer | totals | 6 | 6 |
| KXUSLCUPGAME | soccer | winner | 21 | 21 |
| KXUCLTEAMTOTAL | soccer | team totals | 648 | 647 |
| KXCONCACAFCCUPGAME | soccer | winner | 0 | 0 |
| KXDBBFGAME | basketball | winner | 30 | 0 |
| KXLIGAMX1HSPREAD | soccer | spread | 316 | 316 |
| KXTHAIL1GAME | soccer | winner | 273 | 273 |
| KXSERIEBGAME | soccer | winner | 510 | 510 |
| KXUEFANLTOTAL | soccer | totals | 936 | 934 |
| KXCOPPAITALIAGAME | soccer | winner | 99 | 99 |
| KXROML1TOTAL | soccer | totals | 378 | 378 |
| KXEWSLGAME | soccer | winner | 252 | 252 |
| KXVENFUTVEGAME | soccer | winner | 333 | 333 |
| KXUCLTOTAL | soccer | totals | 997 | 997 |
| KXCLUBFTOTAL | soccer | totals | 4200 | 4178 |
| KXUAEPLTOTAL | soccer | totals | 426 | 426 |
| KXKXECULPGAME | soccer | winner | 0 | 0 |
| KXJLEAGUECUPGAME | soccer | winner | 12 | 12 |
| KXEFLL2GAME | soccer | winner | 189 | 189 |
| KXARGSUPERCUPGAME | soccer | winner | 3 | 3 |
| KXENGNLGAME | soccer | winner | 729 | 729 |
| KXSCOTTISHPREM1HTOTAL | soccer | half totals | 331 | 329 |
| KXUECWGAME | soccer | winner | 3 | 3 |
| KXAFCACGAME | soccer | winner | 0 | 0 |
| KXETTANGAME | soccer | winner | 672 | 672 |
| KXEERSTEDIVGAME | soccer | winner | 537 | 536 |
| KXCLUBFGAME | soccer | winner | 2100 | 2095 |
| KXEFLCUPGAME | soccer | winner | 264 | 263 |
| KXDIMAYORTOTAL | soccer | totals | 1290 | 1290 |
| KXQSTARSGAME | soccer | winner | 126 | 126 |
| KXALEAGUEGAME | soccer | winner | 120 | 120 |
| KXUEFASC1HTOTAL | soccer | half totals | 3 | 3 |
| KXDFBPOKALTOTAL | soccer | totals | 336 | 336 |
| KXDANISHSUPERLIGAGAME | soccer | winner | 0 | 0 |
| KXFACUPSPREAD | soccer | spread | 130 | 102 |
| KXBRASILEIROBTOTAL | soccer | totals | 1193 | 1193 |
| KXENGCS1HBTTS | soccer | btts | 1 | 1 |
| KXHNLGAME | soccer | winner | 249 | 249 |
| KXWDBBLGAME | basketball | winner | 58 | 58 |
| KXUCL2HTOTAL | soccer | half totals | 324 | 324 |
| KXBUNDESLIGATEAMTOTAL | soccer | team totals | 702 | 702 |
| KXESPSUPERCUPTOTAL | soccer | totals | 0 | 0 |
| KXCOPADELREYTEAMTOTAL | soccer | team totals | 60 | 48 |
| KXAPFDDHGAME | soccer | winner | 381 | 380 |
| KXEERSTEDIVTOTAL | soccer | totals | 1074 | 1074 |
| KXLAVERCUPDOUBLESMATCH | tennis | winner | 6 | 6 |
| KXLIGAPORTUGAL2GAME | soccer | winner | 90 | 90 |
| KXBUNDESLIGAGAME | soccer | winner | 351 | 351 |
| KXEREDIVISIETOTAL | soccer | totals | 850 | 849 |
| KXEPLGAME | soccer | winner | 450 | 450 |
| KXFACUPGAME | soccer | winner | 96 | 72 |
| KXBELGIANPLTOTAL | soccer | totals | 756 | 756 |
| KXUCLGAME | soccer | winner | 510 | 509 |
| KXSVK2LTOTAL | soccer | totals | 672 | 672 |
| KXCHNSLGAME | soccer | winner | 276 | 275 |
| KXDFBPOKALGAME | soccer | winner | 168 | 168 |
| KXEFLL1TOTAL | soccer | totals | 1314 | 1311 |
| KXITASUPERCUPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXGERSCTOTAL | soccer | totals | 6 | 6 |
| KXURYPDBTTS | soccer | btts | 136 | 136 |
| KXNWSLGAME | soccer | winner | 384 | 384 |
| KXKMLGAME | basketball | winner | 0 | 0 |
| KXTACAPORTGAME | soccer | winner | 402 | 401 |
| KXUEFANLTEAMTOTAL | soccer | team totals | 936 | 936 |
| KXFIFAWTOTAL | soccer | totals | 246 | 246 |
| KXSVK1LGAME | soccer | winner | 90 | 90 |
| KXSOCCERTOTAL | soccer | totals | 0 | 0 |
| KXENGNLTOTAL | soccer | totals | 1459 | 1456 |
| KXWCGOALEVERYGAME | soccer | winner | 0 | 0 |
| KXWTAEXACTMATCH | tennis | winner | 952 | 951 |
| KXEKSTRAKLASATOTAL | soccer | totals | 960 | 958 |
| KXSRBSLTOTAL | soccer | totals | 606 | 605 |
| KXGER3LTOTAL | soccer | totals | 960 | 959 |
| KXEREDIVISIEWGAME | soccer | winner | 165 | 165 |
| KXCONMEBOLSUDGAME | soccer | winner | 132 | 132 |
| KXBOTOLATOTAL | soccer | totals | 48 | 42 |
| KXISRSUPCUPGAME | soccer | winner | 0 | 0 |
| KXENGWLEAGUECUPGAME | soccer | winner | 54 | 54 |
| KXWCTEAMSINGAME | soccer | winner | 0 | 0 |
| KXCANPLTOTAL | soccer | totals | 408 | 406 |
| KXSVNPLTOTAL | soccer | totals | 426 | 426 |
| KXMLSTEAMTOTAL | soccer | team totals | 1878 | 1875 |
| KXUELGAME | soccer | winner | 528 | 528 |
| KXQSTARSTOTAL | soccer | totals | 252 | 252 |
| KXSAUDIPLTOTAL | soccer | totals | 822 | 822 |
| KXNWSLTOTAL | soccer | totals | 768 | 768 |
| KXFIFAWGAME | soccer | winner | 144 | 144 |
| KXUSLL1GAME | soccer | winner | 3 | 3 |
| KXCONCACAFNLBTTS | soccer | btts | 106 | 106 |
| KXFINALISSIMAGAME | soccer | winner | 0 | 0 |
| KXTACAPORTTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXALEAGUEWGAME | soccer | winner | 42 | 42 |
| KXEFLL1TEAMTOTAL | soccer | team totals | 0 | 0 |
| KXISRSCUPGAME | soccer | winner | 6 | 6 |
| KXLIGAEXPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXSERIEAGAME | soccer | winner | 450 | 450 |
| KXMLSTOTAL | soccer | totals | 1874 | 1874 |
| KXSLBGAME | basketball | winner | 128 | 122 |
| KXCZEFLGAME | soccer | winner | 405 | 404 |
| KXTTSTARMATCH | tennis | winner | 1400 | 1398 |
| KXHNLTOTAL | soccer | totals | 498 | 498 |
| KXMIXEDDOUBLESMATCH | tennis | winner | 42 | 42 |
| KXVENFUTVETOTAL | soccer | totals | 666 | 654 |
| KXCOPADOBRASILWTOTAL | soccer | totals | 0 | 0 |
| KXUAEPLGAME | soccer | winner | 213 | 213 |
| KXMYSLGAME | soccer | winner | 162 | 161 |
| KXTTMATCH | tennis | winner | 466 | 457 |
| KXCONMEBOLLIBTOTAL | soccer | totals | 168 | 168 |
| KXCAFCLWGAME | soccer | winner | 0 | 0 |
| KXSVKCUPGAME | soccer | winner | 339 | 333 |
| KXSUPERLIGGAME | soccer | winner | 405 | 404 |
| KXCONCACAFCCUPTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXCOPADOBRASILGAME | soccer | winner | 87 | 87 |
| KXLPLMATCH | soccer | winner | 26 | 26 |
| KXBELCHALLGAME | tennis | winner | 81 | 81 |
| KXJLEAGUECUPTOTAL | soccer | totals | 24 | 16 |
| KXEFLL1SPREAD | soccer | spread | 1011 | 1011 |
| KXNCAAMSOCCERGAME | soccer | winner | 1092 | 1082 |
| KXEFLCUPTOTAL | soccer | totals | 528 | 528 |
| KXARGCUPGAME | soccer | winner | 3 | 3 |
| KXSERIEATOTAL | soccer | totals | 900 | 900 |
| KXENGCS1HTOTAL | soccer | half totals | 3 | 3 |
| KXSERIEA1HTOTAL | soccer | half totals | 470 | 470 |
| KXEPLTOTAL | soccer | totals | 898 | 898 |
| KXUSLCUPTOTAL | soccer | totals | 42 | 42 |
| KXLIGAFGAME | soccer | winner | 192 | 192 |
| KXCZEFNLTOTAL | soccer | totals | 594 | 594 |
| KXFINCUPTOTAL | soccer | totals | 6 | 6 |
| KXIDNSLGAME | soccer | winner | 384 | 384 |
| KXUKRPLGAME | soccer | winner | 87 | 87 |
| KXAFCONTEAMTOTAL | soccer | team totals | 540 | 536 |
| KXLIGAMXWTOTAL | soccer | totals | 30 | 30 |
| KXSVNCUPGAME | soccer | winner | 15 | 15 |
| KXURYPDGAME | soccer | winner | 411 | 411 |
| KXEKSTRAKLASAGAME | soccer | winner | 480 | 479 |
| KXBBSERIEAGAME | basketball | winner | 176 | 175 |
| KXLIGAMXTOTAL | soccer | totals | 940 | 940 |
| KXSWPLGAME | soccer | winner | 27 | 27 |
| KXKLEAGUEGAME | soccer | winner | 360 | 360 |
| KXSLGREECEGAME | soccer | winner | 291 | 291 |
| KXWTACHALLENGERMATCH | tennis | winner | 1400 | 1399 |
| KXFROPLGAME | soccer | winner | 135 | 135 |
| KXISRSUPCUPTOTAL | soccer | totals | 0 | 0 |
| KXUEFASC2HTOTAL | soccer | half totals | 3 | 3 |
| KXATPGAME | tennis | winner | 0 | 0 |
| KXISLTOTAL | basketball | totals | 246 | 0 |
| KXEREDIVISIETEAMTOTAL | soccer | team totals | 0 | 0 |
| KXLIGAPORTUGAL2TOTAL | soccer | totals | 180 | 180 |
| KXAFCCLGAME | soccer | winner | 297 | 296 |
| KXCONMEBOLSUDTOTAL | soccer | totals | 264 | 264 |
| KXMLSSPREAD | soccer | spread | 1467 | 1467 |
| KXWTAGAME | tennis | winner | 0 | 0 |
| KXENGCS2HTOTAL | soccer | half totals | 0 | 0 |
| KXCOPPAITALIATEAMTOTAL | soccer | team totals | 198 | 198 |
| KXGRECUPGAME | soccer | winner | 129 | 129 |
| KXSVK1LTOTAL | soccer | totals | 180 | 180 |
| KXSUPERLIGTOTAL | soccer | totals | 810 | 810 |
| KXCHNL1GAME | soccer | winner | 288 | 288 |
| KXBUNDESLIGA1HTOTAL | soccer | half totals | 369 | 369 |
| KXNHLTOTAL | hockey | totals | 2400 | 0 |
| KXUCLWGAME | soccer | winner | 348 | 339 |
| KXSERIEBTOTAL | soccer | totals | 1020 | 1019 |
| KXCONCACAFCCUPTOTAL | soccer | totals | 0 | 0 |
| KXBOTOLAGAME | soccer | winner | 24 | 22 |
| KXCLUBWCGAME | soccer | winner | 0 | 0 |
| KXHKPLTOTAL | soccer | totals | 0 | 0 |
| KXLIGAMXGAME | soccer | winner | 474 | 474 |
| KXNOR1DIVTOTAL | soccer | totals | 0 | 0 |
| KXATPMATCH | tennis | winner | 1400 | 1400 |
| KXAFCCLTOTAL | soccer | totals | 594 | 594 |
| KXELITESERIENGAME | soccer | winner | 405 | 405 |
| KXELITESERIENTOTAL | soccer | totals | 810 | 809 |
| KXCOLCUPTOTAL | soccer | totals | 6 | 6 |
| KXLAVERCUPMATCH | tennis | winner | 14 | 14 |
| KXWC1HTOTAL | soccer | half totals | 0 | 0 |
| KXITFMATCH | tennis | winner | 1400 | 1398 |
| KXFRASUPERCUPGAME | soccer | winner | 3 | 3 |
| KXDAVISCUPMATCH | tennis | winner | 154 | 154 |
| KXLIGUE1BTTS | soccer | btts | 126 | 126 |
| KXSAFFBTTS | soccer | btts | 5 | 5 |
| KXJ3LEAGUEGAME | soccer | winner | 0 | 0 |
| KXLIGUE2TOTAL | soccer | totals | 756 | 756 |
| KXKNVBCUPGAME | soccer | winner | 279 | 256 |
| KXSUPERETTANGAME | soccer | winner | 3 | 3 |
| KXAFCCL2TOTAL | soccer | totals | 126 | 125 |
| KXCHLLDPTOTAL | soccer | totals | 715 | 714 |
| KXBRASILEIROTEAMTOTAL | soccer | team totals | 1188 | 1185 |
| KXISRPLGAME | soccer | winner | 297 | 297 |
| KXDIMAYORGAME | soccer | winner | 645 | 645 |
| KXBRASILEIROBGAME | soccer | winner | 612 | 612 |
| KXCOUPEDEFRANCEGAME | soccer | winner | 180 | 176 |
| KXFACUP1HTOTAL | soccer | half totals | 15 | 15 |
| KXDFBPOKAL1HTOTAL | soccer | half totals | 170 | 170 |
| KXCEBLGAME | basketball | winner | 36 | 0 |
| KXUSL1HTOTAL | soccer | half totals | 600 | 600 |
| KXTACAPORTTOTAL | soccer | totals | 804 | 767 |
| KXJ3LEAGUETOTAL | soccer | totals | 0 | 0 |
| KXSERIECSCUPTOTAL | soccer | totals | 0 | 0 |
| KXEFLCHAMPIONSHIPTOTAL | soccer | totals | 1512 | 1512 |
| KXFINALISSIMA1HTOTAL | soccer | half totals | 0 | 0 |
| KXASEANGAME | soccer | winner | 72 | 72 |
| KXCLUBWC1HTOTAL | soccer | half totals | 0 | 0 |
| KXWPLGAME | soccer | winner | 0 | 0 |
| KXMLS1HTOTAL | soccer | half totals | 948 | 948 |
| KXCHLLDPBTTS | soccer | btts | 119 | 119 |
| KXFRASUPERCUPTOTAL | soccer | totals | 6 | 6 |
| KXSCOCHAMPGAME | soccer | winner | 60 | 60 |
| KXHKFACUPTOTAL | soccer | totals | 0 | 0 |
| KXBUNDESLIGA2SPREAD | soccer | spread | 633 | 633 |
| KXSVNCUPBTTS | soccer | btts | 5 | 5 |
| KXFRAPLWGAME | soccer | winner | 123 | 123 |
| KXJ2LEAGUEGAME | soccer | winner | 603 | 603 |
| KXCONMEBOLLIBGAME | soccer | winner | 84 | 84 |
| KXBULFLTOTAL | soccer | totals | 120 | 119 |
| KXPERLIGA1GAME | soccer | winner | 444 | 444 |
| KXSERIECCUPGAME | soccer | winner | 168 | 168 |
| KXFROCUPGAME | soccer | winner | 3 | 0 |
| KXISRNLCUPGAME | soccer | winner | 3 | 3 |
| KXCHNSLTOTAL | soccer | totals | 552 | 552 |
| KXCHALLENGERMATCH | tennis | winner | 0 | 0 |
| KXBUNDESLIGA1HSPREAD | soccer | spread | 234 | 234 |
| KXEGYPLGAME | soccer | winner | 330 | 329 |
| KXAFCONTOTAL | soccer | totals | 552 | 551 |
| KXENGCSTOTAL | soccer | totals | 6 | 6 |
| KXLALIGA2TOTAL | soccer | totals | 1188 | 1187 |
| KXBOLPDIVGAME | soccer | winner | 471 | 471 |
| KXDENSUPERLIGATOTAL | soccer | totals | 600 | 600 |
| KXATPCHALLENGERMATCH | tennis | winner | 1400 | 1400 |
| KXECULPGAME | soccer | winner | 456 | 456 |
| KXEGYPLTOTAL | soccer | totals | 660 | 655 |
| KXASEANTOTAL | soccer | totals | 84 | 84 |
| KXLVAVIRTOTAL | soccer | totals | 318 | 318 |
| KXFROPLTOTAL | soccer | totals | 270 | 270 |
| KXSCOTTISHPREMTOTAL | soccer | totals | 630 | 630 |
| KXMLSGAME | soccer | winner | 939 | 938 |
| KXCANPLGAME | soccer | winner | 204 | 204 |
| KXUECLTOTAL | soccer | totals | 1884 | 1877 |
| KXBELCHALLTOTAL | soccer | totals | 162 | 162 |
| KXBRASILEIROTOTAL | soccer | totals | 1186 | 1185 |
| KXBUNDESLIGAWTOTAL | soccer | totals | 252 | 251 |
| KXCONCACAFNLGAME | soccer | winner | 318 | 317 |
| KXEFLL2TOTAL | soccer | totals | 378 | 377 |
| KXJLEAGUETOTAL | soccer | totals | 1134 | 1133 |
| KXEPL2HTOTAL | soccer | half totals | 441 | 441 |
| KXUSLCUP1HTOTAL | soccer | half totals | 21 | 21 |
| KXISRPLTOTAL | soccer | totals | 594 | 594 |
| KXSLGREECETOTAL | soccer | totals | 582 | 581 |
| KXCPLMATCH | soccer | winner | 76 | 76 |
| KXKLEAGUETOTAL | soccer | totals | 720 | 720 |
| KXSWISSLEAGUETOTAL | soccer | totals | 576 | 576 |
| KXBUNDESLIGATOTAL | soccer | totals | 702 | 701 |
| KXFIBACHAMPLEAGUEGAME | basketball | winner | 0 | 0 |
| KXINTLFRIENDLYTOTAL | soccer | totals | 624 | 623 |
| KXBULFLGAME | soccer | winner | 60 | 60 |
| KXLIGAEXPGAME | soccer | winner | 402 | 402 |
| KXSUPERETTANTOTAL | soccer | totals | 6 | 6 |
| KXUEFASCGAME | soccer | winner | 3 | 3 |
| KXUEFANLGAME | soccer | winner | 468 | 468 |
| KXALLSVENSKANTOTAL | soccer | totals | 810 | 300 |
| KXUELTEAMTOTAL | soccer | team totals | 1056 | 1055 |
| KXALLSVENSKANGAME | soccer | winner | 405 | 404 |
| KXFINCUPGAME | soccer | winner | 3 | 3 |
| KXUKRPLTOTAL | soccer | totals | 173 | 171 |
| KXUECWTOTAL | soccer | totals | 6 | 6 |
| KXLALIGA1HTOTAL | soccer | half totals | 506 | 506 |
| KXTWEEDEDIVBTTS | soccer | btts | 147 | 147 |
| KXSVNPLGAME | soccer | winner | 213 | 213 |
| KXFRAPLWTOTAL | soccer | totals | 246 | 246 |
| KXSAPSLGAME | soccer | winner | 102 | 102 |
| KXNOR1DIVGAME | soccer | winner | 0 | 0 |
| KXSERIEAWGAME | soccer | winner | 162 | 162 |
| KXSWPLTOTAL | soccer | totals | 54 | 54 |
| KXISRPLCUPTOTAL | soccer | totals | 48 | 37 |
| KXCONMEBOLLIBTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXFACUPTOTAL | soccer | totals | 162 | 136 |
| KXTWEEDEDIVTOTAL | soccer | totals | 884 | 882 |
| KXUEFASCTOTAL | soccer | totals | 6 | 6 |
| KXFACUP2HTOTAL | soccer | half totals | 0 | 0 |
| KXENGWLEAGUECUPBTTS | soccer | btts | 18 | 18 |
| KXPERLEAGUECUPTOTAL | soccer | totals | 6 | 6 |
| KXUSOPENCUPGAME | soccer | winner | 9 | 9 |
| KXFROCUPTOTAL | soccer | totals | 6 | 1 |
| KXUEFAGAME | soccer | winner | 0 | 0 |
| KXLIGAMXWGAME | soccer | winner | 15 | 15 |
| KXCOUPEDEFRANCETOTAL | soccer | totals | 360 | 289 |
| KXSAFFGAME | soccer | winner | 15 | 15 |
| KXRUGBYESLMATCH | soccer | winner | 181 | 181 |
| KXLALIGAGAME | soccer | winner | 486 | 486 |
| KXITASUPERCUP1HSPREAD | soccer | spread | 0 | 0 |
| KXLIGUE1TEAMTOTAL | soccer | team totals | 756 | 751 |
| KXLALIGATOTAL | soccer | totals | 972 | 969 |
| KXCHLLDPGAME | soccer | winner | 357 | 357 |
| KXSVK2LGAME | soccer | winner | 336 | 335 |
| KXSERIECCUPTOTAL | soccer | totals | 336 | 335 |
| KXBRASILEIROBTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXCOPADELREY1HBTTS | soccer | btts | 10 | 6 |
| KXBUNDESLIGA2GAME | soccer | winner | 405 | 405 |
| KXLVAVIRGAME | soccer | winner | 159 | 159 |
| KXSCOCHAMPTOTAL | soccer | totals | 120 | 120 |
| KXURYPDTOTAL | soccer | totals | 815 | 812 |
| KXINTLFRIENDLY1HTOTAL | soccer | half totals | 311 | 310 |
| KXWCTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXARGPREMDIVGAME | soccer | winner | 765 | 765 |
| KXARGPREMDIVTOTAL | soccer | totals | 1530 | 1528 |
| KXMLBASGAME | baseball | winner | 0 | 0 |
| KXPERLEAGUECUPGAME | soccer | winner | 3 | 3 |
| KXUSLGAME | soccer | winner | 600 | 600 |
| KXUSLTOTAL | soccer | totals | 1195 | 1193 |
| KXBRASILEIROGAME | soccer | winner | 594 | 594 |
| KXJLEAGUE1HTOTAL | soccer | half totals | 589 | 589 |
| KXLIDOMSPREAD | baseball | spread | 12 | 12 |
| KXJ2LEAGUETOTAL | soccer | totals | 1206 | 1205 |
| KXITASUPERCUPTOTAL | soccer | totals | 0 | 0 |
| KXISRPLCUPGAME | soccer | winner | 24 | 24 |
| KXITFWMATCH | tennis | winner | 1400 | 1398 |
| KXPSLGAME | soccer | winner | 0 | 0 |
| KXUELTOTAL | soccer | totals | 1055 | 1054 |
