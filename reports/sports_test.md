# Sports late-game favorites test

Run 2026-12-18T05:46:54+00:00 UTC. Last 150 days of Kalshi markets, 1-minute quotes, $10 bets, taker fee.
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

**FAIL: 4732 bets, win rate 92.0%, -0.1% per $ (-1.1% at 1c worse), t 0.67, halves $-9.20 / $-25.11.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 4217 | 71.2% | 0.73 | -4.0% | -5.3% | $-1679.55 | -2.86 | $1758.17 | 64 |
| in-play 80-90c | 4707 | 82.0% | 0.82 | -1.8% | -2.9% | $-845.34 | -2.37 | $851.93 | 52 |
| in-play 90-96c (JUDGED) | 4732 | 92.0% | 0.92 | -0.1% | -1.1% | $-34.31 | 0.67 | $211.39 | 38 |
| in-play 96-99.5c | 4281 | 96.9% | 0.97 | -0.3% | -1.1% | $-108.49 | -0.91 | $122.44 | 32 |
| early 70-80c | 445 | 73.5% | 0.74 | -2.5% | -3.7% | $-106.71 | -1.05 | $148.73 | 178 |
| early 80-90c | 210 | 86.7% | 0.84 | +2.0% | +0.9% | $+41.21 | 0.4 | $46.67 | 178 |
| early 90-96c | 82 | 93.9% | 0.92 | +1.1% | +0.1% | $+8.12 | 0.51 | $33.74 | 178 |
| early 96-99.5c | 26 | 96.2% | 0.97 | -1.2% | -2.1% | $-3.07 | 1.48 | $8.73 | 174 |
| late 70-80c | 1984 | 72.1% | 0.73 | -2.9% | -4.2% | $-566.15 | -1.63 | $621.75 | 20 |
| late 80-90c | 2785 | 83.3% | 0.83 | -0.6% | -1.8% | $-166.16 | -1.05 | $204.64 | 18 |
| late 90-96c | 3008 | 92.4% | 0.92 | +0.3% | -0.8% | $+76.41 | 1.0 | $106.29 | 14 |
| late 96-99.5c | 3004 | 97.2% | 0.97 | -0.2% | -1.0% | $-61.90 | -0.92 | $93.61 | 14 |

## Soccer: total goals

**FAIL: 4549 bets, win rate 91.1%, -0.6% per $ (-1.6% at 1c worse), t -1.51, halves $-144.96 / $-129.52.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 4594 | 72.1% | 0.72 | -2.0% | -3.4% | $-921.93 | -1.38 | $1008.28 | 98 |
| in-play 80-90c | 4653 | 82.1% | 0.82 | -1.1% | -2.2% | $-506.24 | -2.36 | $596.39 | 99 |
| in-play 90-96c (JUDGED) | 4549 | 91.1% | 0.91 | -0.6% | -1.6% | $-274.48 | -1.51 | $356.72 | 97 |
| in-play 96-99.5c | 4426 | 96.5% | 0.96 | -0.2% | -1.2% | $-98.80 | -0.34 | $235.78 | 89 |
| early 70-80c | 3044 | 76.8% | 0.75 | +0.4% | -0.8% | $+129.64 | 0.52 | $291.79 | 177 |
| early 80-90c | 3970 | 86.6% | 0.85 | +1.2% | +0.1% | $+447.66 | 2.82 | $146.88 | 176 |
| early 90-96c | 3628 | 93.4% | 0.93 | +0.1% | -0.9% | $+28.38 | 0.23 | $127.50 | 175 |
| early 96-99.5c | 2982 | 96.4% | 0.97 | -0.9% | -1.8% | $-274.05 | -0.33 | $277.69 | 175 |
| late 70-80c | 3660 | 79.3% | 0.74 | +5.5% | +4.2% | $+1976.82 | 3.92 | $102.04 | 18 |
| late 80-90c | 3783 | 87.9% | 0.84 | +3.3% | +2.1% | $+1217.34 | 2.32 | $82.27 | 21 |
| late 90-96c | 3753 | 93.3% | 0.92 | +0.7% | -0.2% | $+250.64 | 0.52 | $90.34 | 21 |
| late 96-99.5c | 3815 | 98.2% | 0.98 | +0.5% | -0.2% | $+180.57 | 1.35 | $48.56 | 22 |

## Soccer: goal cushion late (no more goals vs not 2 more)

**FAIL: 2698 bets, win rate 86.6%, -0.1% per $ (-1.1% at 1c worse), t 0.6, halves $-18.70 / $+1.71.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| cushion 1 | 2615 | 57.7% | 0.57 | -1.9% | -3.6% | $-495.84 | -1.6 | $851.14 | 20 |
| cushion 2 (JUDGED) | 2698 | 86.6% | 0.86 | -0.1% | -1.1% | $-16.99 | 0.6 | $187.17 | 20 |
| cushion 3 | 1629 | 96.4% | 0.96 | +0.1% | -0.5% | $+14.76 | -0.77 | $87.35 | 20 |
| cushion 1, 80c+ | 136 | 83.1% | 0.86 | -4.2% | -5.3% | $-55.36 | -0.32 | $79.93 | 20 |
| cushion 2, 80c+ | 2269 | 90.9% | 0.90 | +0.2% | -0.8% | $+38.92 | 0.09 | $79.05 | 20 |
| cushion 3, 80c+ | 1605 | 96.8% | 0.96 | +0.1% | -0.6% | $+10.81 | -0.19 | $85.10 | 20 |

## Soccer: winner when up by 2 late (read from price)

**Context only (Kalshi keeps no scores; 95c+ late stands in for a 2-goal lead).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| up-by-2 93c+ | 813 | 96.8% | 0.97 | -0.4% | -1.1% | $-35.74 | 0.03 | $56.03 | 20 |
| up-by-2 95c+ | 685 | 97.5% | 0.98 | -0.4% | -0.9% | $-23.13 | 0.2 | $44.11 | 20 |
| up-by-2 97c+ | 527 | 97.9% | 0.98 | -0.5% | -1.0% | $-28.20 | -0.46 | $38.89 | 20 |

## Soccer: high- vs low-scoring games

**FAIL: no slice passed the stricter bar (4563 games had a pregame price).**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| Winner, in-play 90-96c: high-scoring (over 2.5 at 60c+) | 657 | 92.5% | 0.92 | +0.6% | -0.5% | $+39.05 | 0.2 | $47.63 | 42 |
| Winner, in-play 90-96c: middle | 802 | 92.3% | 0.92 | +0.2% | -0.9% | $+13.25 | 0.31 | $64.44 | 31 |
| Winner, in-play 90-96c: low-scoring (over 2.5 at 45c or less) | 370 | 90.5% | 0.91 | -1.5% | -2.5% | $-52.06 | -1.0 | $122.79 | 29 |
| Totals, in-play 90-96c: high-scoring (over 2.5 at 60c+) | 1594 | 93.2% | 0.91 | +1.4% | +0.3% | $+214.83 | 0.65 | $39.33 | 95 |
| Totals, in-play 90-96c: middle | 1963 | 90.4% | 0.91 | -1.4% | -2.4% | $-259.34 | -1.97 | $310.02 | 99 |
| Totals, in-play 90-96c: low-scoring (over 2.5 at 45c or less) | 768 | 88.9% | 0.90 | -2.4% | -3.3% | $-177.23 | -1.31 | $178.26 | 93 |
| No more goals (cushion 1): high-scoring (over 2.5 at 60c+) | 960 | 51.8% | 0.52 | -4.0% | -5.8% | $-384.89 | -1.72 | $480.97 | 20 |
| No more goals (cushion 1): middle | 1190 | 61.2% | 0.58 | +2.1% | +0.4% | $+253.77 | -0.16 | $309.19 | 20 |
| No more goals (cushion 1): low-scoring (over 2.5 at 45c or less) | 444 | 61.0% | 0.64 | -7.9% | -9.2% | $-349.23 | -1.03 | $383.47 | 20 |
| Not 2 more goals (cushion 2): high-scoring (over 2.5 at 60c+) | 961 | 82.8% | 0.83 | -1.1% | -2.3% | $-103.89 | -0.9 | $181.53 | 20 |
| Not 2 more goals (cushion 2): middle | 1232 | 88.2% | 0.87 | +0.9% | -0.2% | $+106.93 | 1.83 | $82.47 | 20 |
| Not 2 more goals (cushion 2): low-scoring (over 2.5 at 45c or less) | 483 | 90.3% | 0.90 | -0.0% | -1.0% | $-1.19 | 0.31 | $64.08 | 20 |
| Up by 2 (95c+ late): high-scoring (over 2.5 at 60c+) | 95 | 97.9% | 0.98 | -0.1% | -0.6% | $-0.50 | 1.14 | $9.18 | 20 |
| Up by 2 (95c+ late): middle | 112 | 98.2% | 0.98 | +0.5% | -0.2% | $+5.00 | 0.11 | $18.91 | 20 |
| Up by 2 (95c+ late): low-scoring (over 2.5 at 45c or less) | 45 | 93.3% | 0.98 | -4.7% | -5.2% | $-20.63 | -1.21 | $26.72 | 20 |

## Parlays vs separate bets (judged rule, games within 30 min)

### 2-leg: 4655 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (2 legs) | 4655 | 84.0% | -0.3% | $-305.38 | $440.38 |
| 2-leg parlay, $10, 0% markup | 4655 | 84.0% | -0.5% | $-208.77 | $346.63 |
| 2-leg parlay, $20 (same money), 0% markup | 4655 | 84.0% | -0.4% | $-385.73 | $690.84 |
| 2-leg parlay, $10, 3% markup | 4655 | 84.0% | -3.2% | $-1418.21 | $1453.15 |
| 2-leg parlay, $20 (same money), 3% markup | 4655 | 84.0% | -3.2% | $-2899.11 | $2970.70 |
| 2-leg parlay, $10, 6% markup | 4655 | 84.0% | -5.8% | $-2600.42 | $2608.92 |
| 2-leg parlay, $20 (same money), 6% markup | 4655 | 84.0% | -5.7% | $-5311.10 | $5327.58 |

### 3-leg: 2626 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (3 legs) | 2626 | 76.5% | -0.5% | $-411.76 | $527.08 |
| 3-leg parlay, $10, 0% markup | 2626 | 76.5% | -1.1% | $-279.20 | $451.62 |
| 3-leg parlay, $30 (same money), 0% markup | 2626 | 76.5% | -1.1% | $-852.17 | $1377.36 |
| 3-leg parlay, $10, 3% markup | 2626 | 76.5% | -3.9% | $-989.74 | $1051.27 |
| 3-leg parlay, $30 (same money), 3% markup | 2626 | 76.5% | -3.8% | $-3011.86 | $3202.76 |
| 3-leg parlay, $10, 6% markup | 2626 | 76.5% | -6.4% | $-1632.27 | $1670.29 |
| 3-leg parlay, $30 (same money), 6% markup | 2626 | 76.5% | -6.4% | $-5011.29 | $5130.13 |

## Data used

| Series | Sport | Kind | Markets | With minute data |
|---|---|---|---|---|
| KXUKRPLTOTAL | soccer | totals | 173 | 171 |
| KXSWISSLEAGUEGAME | soccer | winner | 288 | 288 |
| KXEFLTROPHYGAME | soccer | winner | 114 | 114 |
| KXUSLTOTAL | soccer | totals | 1195 | 1193 |
| KXSAPSLGAME | soccer | winner | 102 | 102 |
| KXDAVISCUPMATCH | tennis | winner | 154 | 154 |
| KXTWEEDEDIVTOTAL | soccer | totals | 884 | 882 |
| KXITASUPERCUPTOTAL | soccer | totals | 0 | 0 |
| KXSWPLTOTAL | soccer | totals | 54 | 54 |
| KXKNVBCUPGAME | soccer | winner | 279 | 256 |
| KXISRSCUPGAME | soccer | winner | 6 | 6 |
| KXUELTOTAL | soccer | totals | 1055 | 1054 |
| KXCLUBWCGAME | soccer | winner | 0 | 0 |
| KXUSOPENCUPTOTAL | soccer | totals | 18 | 18 |
| KXASEANGAME | soccer | winner | 72 | 72 |
| KXFACUPTOTAL | soccer | totals | 162 | 136 |
| KXLVAVIRGAME | soccer | winner | 159 | 159 |
| KXEPLTOTAL | soccer | totals | 898 | 898 |
| KXEREDIVISIETOTAL | soccer | totals | 850 | 849 |
| KXTWEEDEDIVGAME | soccer | winner | 441 | 440 |
| KXJ3LEAGUEGAME | soccer | winner | 0 | 0 |
| KXSVNCUPGAME | soccer | winner | 15 | 15 |
| KXJLEAGUECUPTOTAL | soccer | totals | 24 | 16 |
| KXSVK2LGAME | soccer | winner | 336 | 335 |
| KXSOCCERTOTAL | soccer | totals | 0 | 0 |
| KXQSTARSTOTAL | soccer | totals | 252 | 252 |
| KXSRBCUPTOTAL | soccer | totals | 36 | 36 |
| KXARGPREMDIVGAME | soccer | winner | 765 | 765 |
| KXMYSLGAME | soccer | winner | 162 | 161 |
| KXWTAGAME | tennis | winner | 0 | 0 |
| KXETTANTOTAL | soccer | totals | 1344 | 1342 |
| KXSLBGAME | soccer | winner | 128 | 122 |
| KXBRASILEIROGAME | soccer | winner | 594 | 594 |
| KXALLSVENSKANGAME | soccer | winner | 405 | 404 |
| KXSAFFGAME | soccer | winner | 15 | 15 |
| KXUSLCUPTOTAL | soccer | totals | 42 | 42 |
| KXUSLGAME | soccer | winner | 600 | 600 |
| KXJ2LEAGUEGAME | soccer | winner | 603 | 603 |
| KXFIFAWGAME | soccer | winner | 144 | 144 |
| KXPERLEAGUECUPGAME | soccer | winner | 3 | 3 |
| KXLIGAMXGAME | soccer | winner | 474 | 474 |
| KXPSLGAME | soccer | winner | 0 | 0 |
| KXAFCACGAME | soccer | winner | 0 | 0 |
| KXUAEPLGAME | soccer | winner | 213 | 213 |
| KXIDNSLGAME | soccer | winner | 384 | 384 |
| KXENGNLGAME | soccer | winner | 729 | 729 |
| KXARGPREMDIVTOTAL | soccer | totals | 1530 | 1528 |
| KXAFCCL2TOTAL | soccer | totals | 126 | 125 |
| KXSERIECCUPTOTAL | soccer | totals | 336 | 335 |
| KXCZEFLGAME | soccer | winner | 405 | 404 |
| KXHKFACUPTOTAL | soccer | totals | 0 | 0 |
| KXLALIGATOTAL | soccer | totals | 972 | 969 |
| KXLIGAPORTUGAL2TOTAL | soccer | totals | 180 | 180 |
| KXFROCUPGAME | soccer | winner | 3 | 0 |
| KXGRECUPGAME | soccer | winner | 129 | 129 |
| KXEKSTRAKLASAGAME | soccer | winner | 480 | 479 |
| KXEKSTRAKLASATOTAL | soccer | totals | 960 | 958 |
| KXMLSTOTAL | soccer | totals | 1874 | 1874 |
| KXLALIGAGAME | soccer | winner | 486 | 486 |
| KXFRAPLWTOTAL | soccer | totals | 246 | 246 |
| KXSVNPLGAME | soccer | winner | 213 | 213 |
| KXUSOPENCUPGAME | soccer | winner | 9 | 9 |
| KXCANPLTOTAL | soccer | totals | 408 | 406 |
| KXECULPGAME | soccer | winner | 456 | 456 |
| KXFRAPLWGAME | soccer | winner | 123 | 123 |
| KXBRASILEIROBTOTAL | soccer | totals | 1193 | 1193 |
| KXSUPERETTANGAME | soccer | winner | 3 | 3 |
| KXUSLCUPGAME | soccer | winner | 21 | 21 |
| KXLVAVIRTOTAL | soccer | totals | 318 | 318 |
| KXK2LEAGUETOTAL | soccer | totals | 618 | 616 |
| KXLIGAMXWGAME | soccer | winner | 15 | 15 |
| KXUECWGAME | soccer | winner | 3 | 3 |
| KXISRPLCUPGAME | soccer | winner | 24 | 24 |
| KXBULFLGAME | soccer | winner | 60 | 60 |
| KXSLGREECEGAME | soccer | winner | 291 | 291 |
| KXUEFASCTOTAL | soccer | totals | 6 | 6 |
| KXUCLGAME | soccer | winner | 510 | 509 |
| KXCHNL1GAME | soccer | winner | 288 | 288 |
| KXLAVERCUPDOUBLESMATCH | tennis | winner | 6 | 6 |
| KXRUGBYESLMATCH | soccer | winner | 181 | 181 |
| KXWCTEAMSINGAME | soccer | winner | 0 | 0 |
| KXARGCUPTOTAL | soccer | totals | 6 | 6 |
| KXDFBPOKALTOTAL | soccer | totals | 336 | 336 |
| KXSCOCHAMPTOTAL | soccer | totals | 120 | 120 |
| KXWDBBLGAME | soccer | winner | 58 | 58 |
| KXPERLEAGUECUPTOTAL | soccer | totals | 6 | 6 |
| KXCOPPAITALIAGAME | soccer | winner | 99 | 99 |
| KXNOR1DIVGAME | soccer | winner | 0 | 0 |
| KXBUNDESLIGA2GAME | soccer | winner | 405 | 405 |
| KXISRPLCUPTOTAL | soccer | totals | 48 | 37 |
| KXFROPLGAME | soccer | winner | 135 | 135 |
| KXUCLTOTAL | soccer | totals | 997 | 997 |
| KXMLSGAME | soccer | winner | 939 | 938 |
| KXSAUDIPLTOTAL | soccer | totals | 822 | 822 |
| KXCHNSLGAME | soccer | winner | 276 | 275 |
| KXCOUPEDEFRANCEGAME | soccer | winner | 180 | 176 |
| KXBELCHALLTOTAL | soccer | totals | 162 | 162 |
| KXARGCUPGAME | soccer | winner | 3 | 3 |
| KXINDSLTOTAL | soccer | totals | 306 | 306 |
| KXFINCUPGAME | soccer | winner | 3 | 3 |
| KXSRBSLTOTAL | soccer | totals | 606 | 605 |
| KXCOUPEDEFRANCETOTAL | soccer | totals | 360 | 289 |
| KXJ2LEAGUETOTAL | soccer | totals | 1206 | 1205 |
| KXEFLL1TOTAL | soccer | totals | 1314 | 1311 |
| KXITFWMATCH | tennis | winner | 1400 | 1398 |
| KXSERIEAWGAME | soccer | winner | 162 | 162 |
| KXALEAGUEGAME | soccer | winner | 120 | 120 |
| KXALEAGUETOTAL | soccer | totals | 240 | 240 |
| KXAFCONGAME | soccer | winner | 282 | 282 |
| KXSWPLGAME | soccer | winner | 27 | 27 |
| KXHUNNB1GAME | soccer | winner | 147 | 146 |
| KXELITESERIENTOTAL | soccer | totals | 810 | 809 |
| KXCAFCLWGAME | soccer | winner | 0 | 0 |
| KXUECWTOTAL | soccer | totals | 6 | 6 |
| KXFIBACHAMPLEAGUEGAME | soccer | winner | 0 | 0 |
| KXCONCACAFCCUPGAME | soccer | winner | 0 | 0 |
| KXEFLCHAMPIONSHIPGAME | soccer | winner | 756 | 755 |
| KXSERIEATOTAL | soccer | totals | 900 | 900 |
| KXUEFASCGAME | soccer | winner | 3 | 3 |
| KXUECLTOTAL | soccer | totals | 1884 | 1877 |
| KXATPGAME | tennis | winner | 0 | 0 |
| KXUELGAME | soccer | winner | 528 | 528 |
| KXFIFAWTOTAL | soccer | totals | 246 | 246 |
| KXSERIECSCUPTOTAL | soccer | totals | 0 | 0 |
| KXCONMEBOLSUDTOTAL | soccer | totals | 264 | 264 |
| KXCOPADELREYGAME | soccer | winner | 321 | 320 |
| KXCONCACAFCCUPTOTAL | soccer | totals | 0 | 0 |
| KXWPLGAME | soccer | winner | 0 | 0 |
| KXNCAAMSOCCERGAME | soccer | winner | 1092 | 1082 |
| KXURYPDTOTAL | soccer | totals | 815 | 812 |
| KXCLUBFGAME | soccer | winner | 2100 | 2095 |
| KXCHLLDPGAME | soccer | winner | 357 | 357 |
| KXFROCUPTOTAL | soccer | totals | 6 | 1 |
| KXVLEAGUE1TOTAL | soccer | totals | 486 | 485 |
| KXEFLCHAMPIONSHIPTOTAL | soccer | totals | 1512 | 1512 |
| KXMIXEDDOUBLESMATCH | tennis | winner | 42 | 42 |
| KXHUNNB1TOTAL | soccer | totals | 294 | 294 |
| KXATPMATCH | tennis | winner | 1400 | 1400 |
| KXVENFUTVEGAME | soccer | winner | 333 | 333 |
| KXUEFAGAME | soccer | winner | 0 | 0 |
| KXSLGREECETOTAL | soccer | totals | 582 | 300 |
