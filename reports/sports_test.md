# Sports late-game favorites test

Run 2026-12-18T16:05:24+00:00 UTC. Last 150 days of Kalshi markets, 1-minute quotes, $10 bets, taker fee.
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

## Soccer: half totals

**FAIL: 1058 bets, win rate 91.5%, +0.2% per $ (-0.9% at 1c worse), t 1.0, halves $-52.88 / $+76.40.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 1111 | 75.2% | 0.72 | +2.7% | +1.3% | $+293.70 | 0.51 | $115.49 | 47 |
| in-play 80-90c | 1077 | 83.4% | 0.81 | +1.3% | +0.2% | $+139.77 | -0.59 | $92.13 | 43 |
| in-play 90-96c (JUDGED) | 1058 | 91.5% | 0.91 | +0.2% | -0.9% | $+23.52 | 1.0 | $127.11 | 39 |
| in-play 96-99.5c | 1010 | 96.7% | 0.97 | -0.1% | -1.0% | $-7.83 | 0.57 | $65.52 | 31 |
| early 70-80c | 1143 | 70.4% | 0.75 | -7.4% | -8.5% | $-824.21 | -2.62 | $843.22 | 174 |
| early 80-90c | 922 | 85.2% | 0.85 | -0.4% | -1.5% | $-37.03 | -0.09 | $139.94 | 174 |
| early 90-96c | 312 | 89.4% | 0.92 | -3.0% | -4.0% | $-88.57 | -0.92 | $93.50 | 172 |
| early 96-99.5c | 67 | 100.0% | 0.97 | +2.4% | +1.6% | $+15.89 | 10.31 | $0.00 | 174 |
| late 70-80c | 975 | 74.1% | 0.72 | +0.2% | -1.1% | $+20.16 | -0.97 | $197.99 | 16 |
| late 80-90c | 998 | 87.0% | 0.84 | +2.3% | +1.1% | $+222.03 | 1.51 | $120.34 | 20 |
| late 90-96c | 995 | 93.0% | 0.92 | +1.0% | -0.1% | $+93.60 | 2.39 | $64.04 | 20 |
| late 96-99.5c | 912 | 98.0% | 0.97 | +0.6% | -0.2% | $+50.90 | 2.33 | $26.66 | 19 |

## Soccer: half totals - overs only

**NOT ENOUGH DATA: 102 bets (need 200).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 307 | 72.3% | 0.74 | -4.0% | -5.3% | $-120.47 | -0.2 | $186.95 | 52 |
| in-play 80-90c | 176 | 81.2% | 0.82 | -1.7% | -2.7% | $-28.54 | 0.71 | $46.57 | 65 |
| in-play 90-96c (JUDGED) | 102 | 91.2% | 0.93 | -2.9% | -3.7% | $-27.59 | -0.41 | $36.88 | 31 |
| in-play 96-99.5c | 209 | 99.5% | 0.98 | +1.3% | +0.8% | $+26.88 | 3.99 | $9.64 | 31 |
| early 70-80c | 749 | 72.0% | 0.75 | -5.5% | -6.6% | $-404.15 | -1.27 | $425.92 | 174 |
| early 80-90c | 285 | 80.7% | 0.82 | -3.1% | -4.2% | $-86.40 | -0.29 | $142.59 | 175 |
| early 90-96c | 11 | 90.9% | 0.91 | -1.6% | -2.0% | $-1.67 | 0.56 | $9.13 | 177 |
| early 96-99.5c | 3 | 100.0% | 0.99 | +0.9% | +0.9% | $+0.27 | – | $0.00 | 170 |
| late 70-80c | 10 | 90.0% | 0.74 | +20.0% | +18.3% | $+19.69 | 2.87 | $6.35 | 20 |
| late 80-90c | 13 | 100.0% | 0.84 | +17.2% | +15.9% | $+21.91 | 13.61 | $0.00 | 13 |
| late 90-96c | 52 | 94.2% | 0.94 | +0.1% | -0.9% | $+0.34 | -0.3 | $18.80 | 15 |
| late 96-99.5c | 100 | 100.0% | 0.98 | +1.7% | +1.2% | $+16.64 | 14.82 | $0.00 | 15 |

## Soccer: team totals

**FAIL: 791 bets, win rate 90.4%, -1.7% per $ (-2.8% at 1c worse), t -1.16, halves $-95.46 / $-36.38.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 921 | 73.0% | 0.73 | -1.6% | -2.9% | $-144.22 | 1.11 | $251.78 | 86 |
| in-play 80-90c | 932 | 80.0% | 0.82 | -4.1% | -5.1% | $-369.23 | -1.51 | $392.21 | 82 |
| in-play 90-96c (JUDGED) | 791 | 90.4% | 0.91 | -1.7% | -2.8% | $-131.84 | -1.16 | $181.57 | 66 |
| in-play 96-99.5c | 825 | 96.2% | 0.97 | -1.2% | -2.0% | $-95.98 | -0.97 | $118.27 | 51 |
| early 70-80c | 1148 | 74.5% | 0.75 | -2.1% | -3.4% | $-240.17 | -0.93 | $344.82 | 176 |
| early 80-90c | 997 | 86.2% | 0.85 | +0.6% | -0.4% | $+60.28 | 0.82 | $157.48 | 175 |
| early 90-96c | 510 | 91.2% | 0.92 | -1.7% | -2.8% | $-81.29 | -0.17 | $118.60 | 175 |
| early 96-99.5c | 161 | 97.5% | 0.97 | +0.1% | -0.7% | $+1.80 | -0.1 | $16.01 | 176 |
| late 70-80c | 599 | 75.0% | 0.74 | -0.7% | -2.0% | $-42.75 | 0.35 | $167.10 | 20 |
| late 80-90c | 720 | 82.9% | 0.84 | -2.1% | -3.3% | $-149.28 | -0.72 | $226.95 | 17 |
| late 90-96c | 654 | 92.5% | 0.92 | -0.4% | -1.4% | $-25.11 | 0.14 | $112.90 | 16 |
| late 96-99.5c | 745 | 98.3% | 0.98 | +0.4% | -0.3% | $+28.95 | 3.32 | $47.92 | 18 |

## Soccer: team totals - overs only

**NOT ENOUGH DATA: 155 bets (need 200).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 401 | 74.8% | 0.74 | -0.8% | -2.1% | $-32.84 | -0.47 | $134.11 | 90 |
| in-play 80-90c | 289 | 84.8% | 0.83 | +1.0% | -0.1% | $+27.78 | -0.04 | $80.04 | 97 |
| in-play 90-96c (JUDGED) | 155 | 91.6% | 0.92 | -0.5% | -1.6% | $-8.28 | 0.89 | $67.29 | 87 |
| in-play 96-99.5c | 298 | 98.3% | 0.98 | +0.2% | -0.4% | $+5.38 | -0.06 | $23.57 | 50 |
| early 70-80c | 762 | 74.4% | 0.75 | -2.4% | -3.5% | $-174.27 | -0.97 | $225.08 | 176 |
| early 80-90c | 749 | 84.5% | 0.84 | -1.0% | -2.1% | $-73.59 | -1.27 | $205.16 | 175 |
| early 90-96c | 285 | 89.5% | 0.92 | -3.5% | -4.5% | $-95.02 | -0.46 | $134.52 | 173 |
| early 96-99.5c | 66 | 97.0% | 0.97 | -0.4% | -1.2% | $-2.54 | 0.01 | $19.45 | 175 |
| late 70-80c | 65 | 100.0% | 0.76 | +30.4% | +28.7% | $+191.89 | 43.34 | $0.00 | 22 |
| late 80-90c | 86 | 100.0% | 0.85 | +16.9% | +15.6% | $+141.40 | 34.59 | $0.00 | 21 |
| late 90-96c | 65 | 100.0% | 0.93 | +6.9% | +5.8% | $+42.63 | 29.27 | $0.00 | 19 |
| late 96-99.5c | 152 | 100.0% | 0.98 | +1.7% | +1.2% | $+25.34 | 19.46 | $0.00 | 14 |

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
| up-by-2 93c+ | 1577 | 96.8% | 0.97 | -0.5% | -1.1% | $-70.55 | -0.35 | $91.16 | 20 |
| up-by-2 95c+ | 1321 | 97.7% | 0.98 | -0.2% | -0.8% | $-23.67 | -0.23 | $47.96 | 20 |
| up-by-2 97c+ | 1014 | 97.8% | 0.98 | -0.6% | -1.1% | $-60.80 | -1.06 | $75.11 | 20 |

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
| Up by 2 (95c+ late): high-scoring (over 2.5 at 60c+) | 382 | 97.6% | 0.98 | -0.2% | -0.8% | $-7.40 | 0.46 | $24.15 | 20 |
| Up by 2 (95c+ late): middle | 477 | 97.7% | 0.98 | -0.1% | -0.7% | $-5.83 | 1.48 | $32.51 | 20 |
| Up by 2 (95c+ late): low-scoring (over 2.5 at 45c or less) | 164 | 96.3% | 0.98 | -1.6% | -2.2% | $-25.29 | -1.04 | $32.15 | 20 |

## Parlays vs separate bets (judged rule, games within 30 min)

### 2-leg: 14340 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (2 legs) | 14340 | 83.4% | -0.8% | $-2113.06 | $2243.61 |
| 2-leg parlay, $10, 0% markup | 14340 | 83.4% | -1.5% | $-2054.82 | $2175.55 |
| 2-leg parlay, $20 (same money), 0% markup | 14340 | 83.4% | -1.4% | $-4063.60 | $4306.81 |
| 2-leg parlay, $10, 3% markup | 14340 | 83.4% | -4.2% | $-5708.61 | $5735.89 |
| 2-leg parlay, $20 (same money), 3% markup | 14340 | 83.4% | -4.2% | $-11709.66 | $11767.26 |
| 2-leg parlay, $10, 6% markup | 14340 | 83.4% | -6.7% | $-9356.80 | $9377.39 |
| 2-leg parlay, $20 (same money), 6% markup | 14340 | 83.4% | -6.7% | $-19078.90 | $19122.00 |

### 3-leg: 8212 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (3 legs) | 8212 | 75.9% | -0.8% | $-1999.17 | $2062.86 |
| 3-leg parlay, $10, 0% markup | 8212 | 75.9% | -2.2% | $-1768.73 | $1830.33 |
| 3-leg parlay, $30 (same money), 0% markup | 8212 | 75.9% | -2.2% | $-5429.19 | $5615.30 |
| 3-leg parlay, $10, 3% markup | 8212 | 75.9% | -4.9% | $-3974.03 | $4007.96 |
| 3-leg parlay, $30 (same money), 3% markup | 8212 | 75.9% | -4.9% | $-12084.54 | $12189.67 |
| 3-leg parlay, $10, 6% markup | 8212 | 75.9% | -7.5% | $-5930.03 | $5944.32 |
| 3-leg parlay, $30 (same money), 6% markup | 8212 | 75.9% | -7.4% | $-18263.53 | $18308.50 |

## Data used

| Series | Sport | Kind | Markets | With minute data |
|---|---|---|---|---|
| KXCOPADELREYTOTAL | soccer | totals | 642 | 641 |
| KXINTLFRIENDLYTEAMTOTAL | soccer | team totals | 0 | 0 |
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
| KXVLEAGUE1TOTAL | soccer | totals | 486 | 485 |
| KXLIGUE1GAME | soccer | winner | 378 | 378 |
| KXINDSLGAME | soccer | winner | 153 | 153 |
| KXECULPTOTAL | soccer | totals | 912 | 912 |
| KXLEAGUESCUPGAME | soccer | winner | 186 | 185 |
| KXCAFCLWTOTAL | soccer | totals | 0 | 0 |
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
| KXTFF1LIGGAME | soccer | winner | 507 | 507 |
| KXSCOCUPTOTAL | soccer | totals | 282 | 282 |
| KXENGCSGAME | soccer | winner | 3 | 3 |
| KXKLEAGUETEAMTOTAL | soccer | team totals | 0 | 0 |
| KXK2LEAGUETOTAL | soccer | totals | 618 | 616 |
| KXFRASUPERCUPTEAMTOTAL | soccer | team totals | 6 | 6 |
| KXSERIECSCUPGAME | soccer | winner | 0 | 0 |
| KXLIGAPROMATCH | tennis | winner | 1400 | 1397 |
| KXMYSLTOTAL | soccer | totals | 328 | 325 |
| KXWCTOTAL | soccer | totals | 0 | 0 |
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
| KXARGCUPTOTAL | soccer | totals | 6 | 6 |
| KXUSLCUPGAME | soccer | winner | 21 | 21 |
| KXUCLTEAMTOTAL | soccer | team totals | 648 | 647 |
| KXCONCACAFCCUPGAME | soccer | winner | 0 | 0 |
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
| KXBRASILEIROBTOTAL | soccer | totals | 1193 | 1193 |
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
| KXNWSLGAME | soccer | winner | 384 | 384 |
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
| KXEREDIVISIETEAMTOTAL | soccer | team totals | 0 | 0 |
| KXLIGAPORTUGAL2TOTAL | soccer | totals | 180 | 180 |
| KXAFCCLGAME | soccer | winner | 297 | 296 |
| KXCONMEBOLSUDTOTAL | soccer | totals | 264 | 264 |
| KXWTAGAME | tennis | winner | 0 | 0 |
| KXENGCS2HTOTAL | soccer | half totals | 0 | 0 |
| KXCOPPAITALIATEAMTOTAL | soccer | team totals | 198 | 198 |
| KXGRECUPGAME | soccer | winner | 129 | 129 |
| KXSVK1LTOTAL | soccer | totals | 180 | 180 |
| KXSUPERLIGTOTAL | soccer | totals | 810 | 810 |
| KXCHNL1GAME | soccer | winner | 288 | 288 |
| KXBUNDESLIGA1HTOTAL | soccer | half totals | 369 | 369 |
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
| KXFRASUPERCUPTOTAL | soccer | totals | 6 | 6 |
| KXSCOCHAMPGAME | soccer | winner | 60 | 60 |
| KXHKFACUPTOTAL | soccer | totals | 0 | 0 |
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
| KXPERLEAGUECUPTOTAL | soccer | totals | 6 | 6 |
| KXUSOPENCUPGAME | soccer | winner | 9 | 9 |
| KXFROCUPTOTAL | soccer | totals | 6 | 1 |
| KXUEFAGAME | soccer | winner | 0 | 0 |
| KXLIGAMXWGAME | soccer | winner | 15 | 15 |
| KXCOUPEDEFRANCETOTAL | soccer | totals | 360 | 289 |
| KXSAFFGAME | soccer | winner | 15 | 15 |
| KXRUGBYESLMATCH | soccer | winner | 181 | 181 |
| KXLALIGAGAME | soccer | winner | 486 | 486 |
| KXLIGUE1TEAMTOTAL | soccer | team totals | 756 | 751 |
| KXLALIGATOTAL | soccer | totals | 972 | 969 |
| KXCHLLDPGAME | soccer | winner | 357 | 357 |
| KXSVK2LGAME | soccer | winner | 336 | 335 |
| KXSERIECCUPTOTAL | soccer | totals | 336 | 335 |
| KXBUNDESLIGA2GAME | soccer | winner | 405 | 405 |
| KXLVAVIRGAME | soccer | winner | 159 | 159 |
| KXSCOCHAMPTOTAL | soccer | totals | 120 | 120 |
| KXURYPDTOTAL | soccer | totals | 815 | 812 |
| KXWCTEAMTOTAL | soccer | team totals | 0 | 0 |
| KXARGPREMDIVGAME | soccer | winner | 765 | 765 |
| KXARGPREMDIVTOTAL | soccer | totals | 1530 | 1528 |
| KXPERLEAGUECUPGAME | soccer | winner | 3 | 3 |
| KXUSLGAME | soccer | winner | 600 | 600 |
| KXUSLTOTAL | soccer | totals | 1195 | 1193 |
| KXBRASILEIROGAME | soccer | winner | 594 | 594 |
| KXJLEAGUE1HTOTAL | soccer | half totals | 589 | 589 |
| KXJ2LEAGUETOTAL | soccer | totals | 1206 | 1205 |
| KXITASUPERCUPTOTAL | soccer | totals | 0 | 0 |
| KXISRPLCUPGAME | soccer | winner | 24 | 24 |
| KXITFWMATCH | tennis | winner | 1400 | 1398 |
| KXPSLGAME | soccer | winner | 0 | 0 |
| KXUELTOTAL | soccer | totals | 1055 | 1054 |
