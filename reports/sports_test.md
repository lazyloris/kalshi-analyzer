# Sports late-game favorites test

Run 2026-12-18T04:50:39+00:00 UTC. Last 150 days of Kalshi markets, 1-minute quotes, $10 bets, taker fee.
Rules and pass bars are fixed in `kalshi_analyzer/backtest/sports.py`. Separate from the crypto books.

## Tennis: match winner

**FAIL: 1113 bets, win rate 91.9%, +0.1% per $ (-0.9% at 1c worse), t 0.52, halves $-84.70 / $+93.54.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 819 | 72.4% | 0.72 | -1.4% | -2.6% | $-112.04 | -0.42 | $261.36 | 92 |
| in-play 80-90c | 966 | 81.4% | 0.82 | -1.7% | -2.8% | $-155.81 | -1.15 | $279.59 | 78 |
| in-play 90-96c (JUDGED) | 1113 | 91.9% | 0.91 | +0.1% | -0.9% | $+8.84 | 0.52 | $138.29 | 53 |
| in-play 96-99.5c | 1143 | 97.4% | 0.97 | +0.5% | -0.4% | $+53.01 | 2.57 | $39.11 | 35 |
| early 70-80c | 264 | 73.9% | 0.74 | -2.4% | -3.5% | $-62.80 | -0.57 | $100.72 | 297 |
| early 80-90c | 238 | 84.0% | 0.84 | -1.1% | -2.0% | $-24.58 | -0.39 | $61.98 | 296 |
| early 90-96c | 152 | 88.2% | 0.93 | -5.5% | -6.4% | $-78.50 | -1.81 | $90.68 | 296 |
| early 96-99.5c | 34 | 88.2% | 0.97 | -9.2% | -10.0% | $-30.33 | -1.54 | $32.53 | 294 |
| late 70-80c | 905 | 83.9% | 0.74 | +10.7% | +9.3% | $+943.79 | 6.11 | $33.42 | 36 |
| late 80-90c | 1141 | 92.1% | 0.84 | +8.5% | +7.3% | $+942.03 | 6.11 | $27.88 | 33 |
| late 90-96c | 1233 | 97.1% | 0.92 | +5.0% | +3.9% | $+580.83 | 11.31 | $13.08 | 28 |
| late 96-99.5c | 1247 | 99.3% | 0.97 | +2.2% | +1.3% | $+265.72 | 15.86 | $7.53 | 23 |

## Soccer: game winner (incl. tie)

**FAIL: 4964 bets, win rate 92.0%, -0.1% per $ (-1.1% at 1c worse), t 0.37, halves $+21.95 / $-71.71.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 4392 | 71.2% | 0.73 | -4.0% | -5.3% | $-1734.91 | -2.82 | $1814.87 | 64 |
| in-play 80-90c | 4935 | 82.0% | 0.82 | -1.8% | -2.9% | $-861.71 | -2.08 | $868.30 | 52 |
| in-play 90-96c (JUDGED) | 4964 | 92.0% | 0.92 | -0.1% | -1.1% | $-49.76 | 0.37 | $243.14 | 38 |
| in-play 96-99.5c | 4504 | 96.7% | 0.97 | -0.4% | -1.3% | $-175.93 | -1.52 | $196.03 | 32 |
| early 70-80c | 681 | 66.7% | 0.74 | -11.6% | -12.8% | $-773.87 | -3.06 | $788.97 | 176 |
| early 80-90c | 498 | 65.5% | 0.84 | -22.8% | -23.8% | $-1103.45 | -4.37 | $1114.51 | 175 |
| early 90-96c | 347 | 62.3% | 0.93 | -33.0% | -33.9% | $-1081.88 | -6.36 | $1096.49 | 172 |
| early 96-99.5c | 271 | 38.4% | 0.98 | -61.1% | -61.2% | $-1632.40 | -11.99 | $1635.05 | 169 |
| late 70-80c | 2379 | 71.9% | 0.73 | -3.3% | -4.7% | $-781.97 | -1.82 | $807.74 | 18 |
| late 80-90c | 3210 | 83.2% | 0.83 | -1.0% | -2.1% | $-300.78 | -1.16 | $338.79 | 17 |
| late 90-96c | 3328 | 92.3% | 0.92 | +0.1% | -1.0% | $+27.59 | 1.06 | $174.35 | 13 |
| late 96-99.5c | 3226 | 97.0% | 0.97 | -0.4% | -1.2% | $-124.54 | -1.36 | $140.03 | 14 |

## Soccer: total goals

**FAIL: 6398 bets, win rate 91.1%, -0.6% per $ (-1.7% at 1c worse), t -2.01, halves $-273.72 / $-109.08.**

| Rule | Bets | Win rate | Avg price | Per $ | Per $ at 1c worse | Profit | t | Max drop | Avg min left |
|---|---|---|---|---|---|---|---|---|---|
| in-play 70-80c | 6626 | 72.8% | 0.72 | -1.2% | -2.5% | $-772.45 | -1.34 | $884.43 | 88 |
| in-play 80-90c | 6662 | 82.0% | 0.82 | -1.1% | -2.2% | $-735.70 | -2.79 | $778.75 | 87 |
| in-play 90-96c (JUDGED) | 6398 | 91.1% | 0.91 | -0.6% | -1.7% | $-382.80 | -2.01 | $445.71 | 84 |
| in-play 96-99.5c | 6261 | 96.5% | 0.97 | -0.3% | -1.2% | $-202.61 | -0.76 | $232.99 | 74 |
| early 70-80c | 5597 | 74.3% | 0.75 | -2.6% | -3.9% | $-1449.54 | -2.46 | $1551.18 | 176 |
| early 80-90c | 6267 | 85.7% | 0.85 | +0.0% | -1.1% | $+10.06 | 2.17 | $238.78 | 176 |
| early 90-96c | 4715 | 92.3% | 0.93 | -0.9% | -1.9% | $-419.70 | -0.58 | $493.04 | 175 |
| early 96-99.5c | 3639 | 95.4% | 0.97 | -2.0% | -2.8% | $-724.62 | -2.52 | $725.90 | 175 |
| late 70-80c | 5234 | 77.9% | 0.73 | +3.8% | +2.5% | $+1954.23 | 3.4 | $255.95 | 18 |
| late 80-90c | 5501 | 87.1% | 0.84 | +2.4% | +1.3% | $+1290.09 | 2.1 | $99.63 | 21 |
| late 90-96c | 5402 | 93.2% | 0.92 | +0.6% | -0.4% | $+319.13 | 1.05 | $148.74 | 20 |
| late 96-99.5c | 5472 | 98.2% | 0.98 | +0.5% | -0.2% | $+260.42 | 2.71 | $54.13 | 21 |

## Parlays vs separate bets (judged rule, games within 30 min)

### 2-leg: 5713 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (2 legs) | 5713 | 83.9% | -0.4% | $-432.88 | $568.47 |
| 2-leg parlay, $10, 0% markup | 5713 | 83.9% | -0.4% | $-252.86 | $420.33 |
| 2-leg parlay, $20 (same money), 0% markup | 5713 | 83.9% | -0.4% | $-475.71 | $822.78 |
| 2-leg parlay, $10, 3% markup | 5713 | 83.9% | -3.2% | $-1743.76 | $1775.38 |
| 2-leg parlay, $20 (same money), 3% markup | 5713 | 83.9% | -3.2% | $-3557.39 | $3626.19 |
| 2-leg parlay, $10, 6% markup | 5713 | 83.9% | -5.8% | $-3195.94 | $3196.60 |
| 2-leg parlay, $20 (same money), 6% markup | 5713 | 83.9% | -5.7% | $-6516.28 | $6518.68 |

### 3-leg: 3342 groups

| Way | Bets | Win rate | Per $ | Profit | Max drop |
|---|---|---|---|---|---|
| Separate bets, $10 each leg (3 legs) | 3342 | 76.3% | -0.5% | $-524.32 | $636.23 |
| 3-leg parlay, $10, 0% markup | 3342 | 76.3% | -1.2% | $-406.38 | $568.06 |
| 3-leg parlay, $30 (same money), 0% markup | 3342 | 76.3% | -1.2% | $-1211.36 | $1704.73 |
| 3-leg parlay, $10, 3% markup | 3342 | 76.3% | -4.0% | $-1295.83 | $1374.07 |
| 3-leg parlay, $30 (same money), 3% markup | 3342 | 76.3% | -3.9% | $-3957.01 | $4201.10 |
| 3-leg parlay, $10, 6% markup | 3342 | 76.3% | -6.6% | $-2112.38 | $2164.77 |
| 3-leg parlay, $30 (same money), 6% markup | 3342 | 76.3% | -6.5% | $-6503.06 | $6666.08 |

## Data used

| Series | Sport | Kind | Markets | With minute data |
|---|---|---|---|---|
| KXUKRPLTOTAL | soccer | totals | 173 | 171 |
| KXUSL1HTOTAL | soccer | totals | 600 | 600 |
| KXSWISSLEAGUEGAME | soccer | winner | 288 | 288 |
| KXSERIEA1HTOTAL | soccer | totals | 470 | 470 |
| KXUEFASC2HTOTAL | soccer | totals | 3 | 3 |
| KXEFLTROPHYGAME | soccer | winner | 114 | 114 |
| KXUSLTOTAL | soccer | totals | 1195 | 1193 |
| KXSAPSLGAME | soccer | winner | 102 | 102 |
| KXDAVISCUPMATCH | tennis | winner | 154 | 154 |
| KXTWEEDEDIVTOTAL | soccer | totals | 884 | 882 |
| KXITASUPERCUPTOTAL | soccer | totals | 0 | 0 |
| KXBBSERIEAGAME | soccer | winner | 176 | 175 |
| KXIPLGAME | soccer | winner | 0 | 0 |
| KXSWPLTOTAL | soccer | totals | 54 | 54 |
| KXKNVBCUPGAME | soccer | winner | 279 | 256 |
| KXISRSCUPGAME | soccer | winner | 6 | 6 |
| KXUELTOTAL | soccer | totals | 1055 | 1054 |
| KXITTFWOMENMATCH | tennis | winner | 0 | 0 |
| KXCLUBWCGAME | soccer | winner | 0 | 0 |
| KXUSOPENCUPTOTAL | soccer | totals | 18 | 18 |
| KXASEANGAME | soccer | winner | 72 | 72 |
| KXFACUPTOTAL | soccer | totals | 162 | 136 |
| KXUEFANLTEAMTOTAL | soccer | totals | 936 | 936 |
| KXFRASUPERCUPTEAMTOTAL | soccer | totals | 6 | 6 |
| KXLVAVIRGAME | soccer | winner | 159 | 159 |
| KXEPLTOTAL | soccer | totals | 898 | 898 |
| KXEREDIVISIETOTAL | soccer | totals | 850 | 849 |
| KXTWEEDEDIVGAME | soccer | winner | 441 | 440 |
| KXJ3LEAGUEGAME | soccer | winner | 0 | 0 |
| KXLIGAEXPTEAMTOTAL | soccer | totals | 0 | 0 |
| KXSVNCUPGAME | soccer | winner | 15 | 15 |
| KXJLEAGUECUPTOTAL | soccer | totals | 24 | 16 |
| KXSVK2LGAME | soccer | winner | 336 | 335 |
| KXCONMEBOLLIBTEAMTOTAL | soccer | totals | 0 | 0 |
| KXSOCCERTOTAL | soccer | totals | 0 | 0 |
| KXBRASILEIROTEAMTOTAL | soccer | totals | 1188 | 1185 |
| KXQSTARSTOTAL | soccer | totals | 252 | 252 |
| KXSRBCUPTOTAL | soccer | totals | 36 | 36 |
| KXKLEAGUE1HTOTAL | soccer | totals | 366 | 366 |
| KXARGPREMDIVGAME | soccer | winner | 765 | 765 |
| KXMYSLGAME | soccer | winner | 162 | 161 |
| KXWTAGAME | tennis | winner | 0 | 0 |
| KXSCOTTISHPREM1HTOTAL | soccer | totals | 331 | 329 |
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
| KXEFLL1TEAMTOTAL | soccer | totals | 0 | 0 |
| KXAFCACGAME | soccer | winner | 0 | 0 |
| KXUAEPLGAME | soccer | winner | 213 | 213 |
| KXBUNDESLIGATEAMTOTAL | soccer | totals | 702 | 702 |
| KXEPL2HTOTAL | soccer | totals | 441 | 441 |
| KXIDNSLGAME | soccer | winner | 384 | 384 |
| KXENGNLGAME | soccer | winner | 729 | 729 |
| KXARGPREMDIVTOTAL | soccer | totals | 1530 | 1528 |
| KXAFCCL2TOTAL | soccer | totals | 126 | 125 |
| KXSERIECCUPTOTAL | soccer | totals | 336 | 335 |
| KXCZEFLGAME | soccer | winner | 405 | 404 |
| KXFACUP2HTOTAL | soccer | totals | 0 | 0 |
| KXHKFACUPTOTAL | soccer | totals | 0 | 0 |
| KXLALIGATOTAL | soccer | totals | 972 | 969 |
| KXLIGAPORTUGAL2TOTAL | soccer | totals | 180 | 180 |
| KXFROCUPGAME | soccer | winner | 3 | 0 |
| KXGRECUPGAME | soccer | winner | 129 | 129 |
| KXEKSTRAKLASAGAME | soccer | winner | 480 | 479 |
| KXEKSTRAKLASATOTAL | soccer | totals | 960 | 958 |
| KXMLSTOTAL | soccer | totals | 1874 | 1874 |
| KXUELTEAMTOTAL | soccer | totals | 1056 | 1055 |
| KXLALIGAGAME | soccer | winner | 486 | 486 |
| KXINTLFRIENDLYTEAMTOTAL | soccer | totals | 0 | 0 |
| KXFACUPTEAMTOTAL | soccer | totals | 0 | 0 |
| KXTACAPORTTEAMTOTAL | soccer | totals | 0 | 0 |
| KXFRAPLWTOTAL | soccer | totals | 246 | 246 |
| KXSVNPLGAME | soccer | winner | 213 | 213 |
| KXESOCCERGAME | soccer | winner | 2100 | 2091 |
| KXUSOPENCUPGAME | soccer | winner | 9 | 9 |
| KXCANPLTOTAL | soccer | totals | 408 | 406 |
| KXECULPGAME | soccer | winner | 456 | 456 |
| KXFRAPLWGAME | soccer | winner | 123 | 123 |
| KXBRASILEIROBTOTAL | soccer | totals | 1193 | 1193 |
| KXSUPERETTANGAME | soccer | winner | 3 | 3 |
| KXUSLCUPGAME | soccer | winner | 21 | 21 |
| KXMLS1HTOTAL | soccer | totals | 948 | 948 |
| KXCONCACAFCCUPTEAMTOTAL | soccer | totals | 0 | 0 |
| KXLVAVIRTOTAL | soccer | totals | 318 | 318 |
| KXK2LEAGUETOTAL | soccer | totals | 618 | 616 |
| KXLIGAMXWGAME | soccer | winner | 15 | 15 |
| KXUECWGAME | soccer | winner | 3 | 3 |
| KXISRPLCUPGAME | soccer | winner | 24 | 24 |
| KXBULFLGAME | soccer | winner | 60 | 60 |
| KXSLGREECEGAME | soccer | winner | 291 | 291 |
| KXTABLETENNISMATCH | tennis | winner | 422 | 234 |
| KXLIGUE1TEAMTOTAL | soccer | totals | 756 | 751 |
| KXUEFASCTOTAL | soccer | totals | 6 | 6 |
| KXUCLGAME | soccer | winner | 510 | 509 |
| KXCONCACAFCCUP1HTOTAL | soccer | totals | 0 | 0 |
| KXMLSTEAMTOTAL | soccer | totals | 1878 | 1875 |
| KXCHNL1GAME | soccer | winner | 288 | 288 |
| KXLIGAPORTUGAL1HTOTAL | soccer | totals | 393 | 392 |
| KXWTTMATCH | tennis | winner | 0 | 0 |
| KXLAVERCUPDOUBLESMATCH | tennis | winner | 6 | 6 |
| KXSIXKINGSSLAMMATCH | tennis | winner | 0 | 0 |
| KXRUGBYESLMATCH | soccer | winner | 181 | 181 |
| KXWCTEAMSINGAME | soccer | winner | 0 | 0 |
| KXARGCUPTOTAL | soccer | totals | 6 | 6 |
| KXFACUP1HTOTAL | soccer | totals | 15 | 15 |
| KXDFBPOKALTOTAL | soccer | totals | 336 | 336 |
| KXSCOCHAMPTOTAL | soccer | totals | 120 | 120 |
| KXCLUBWC1HTOTAL | soccer | totals | 0 | 0 |
| KXWDBBLGAME | soccer | winner | 58 | 58 |
| KXAFCAC1HTOTAL | soccer | totals | 0 | 0 |
| KXPERLEAGUECUPTOTAL | soccer | totals | 6 | 6 |
| KXCOPPAITALIAGAME | soccer | winner | 99 | 99 |
| KXNOR1DIVGAME | soccer | winner | 0 | 0 |
| KXLIGAMXTEAMTOTAL | soccer | totals | 948 | 944 |
| KXBUNDESLIGA2GAME | soccer | winner | 405 | 405 |
| KXISRPLCUPTOTAL | soccer | totals | 48 | 37 |
| KXFROPLGAME | soccer | winner | 135 | 135 |
| KXTTELITEGAME | tennis | winner | 0 | 0 |
| KXUCLTEAMTOTAL | soccer | totals | 648 | 647 |
| KXUCLTOTAL | soccer | totals | 997 | 997 |
| KXMLSGAME | soccer | winner | 939 | 938 |
| KXSAUDIPLTOTAL | soccer | totals | 822 | 822 |
| KXCHNSLGAME | soccer | winner | 276 | 275 |
| KXCOUPEDEFRANCEGAME | soccer | winner | 180 | 176 |
| KXBELCHALLTOTAL | soccer | totals | 162 | 162 |
| KXENGCS1HTOTAL | soccer | totals | 3 | 3 |
| KXARGCUPGAME | soccer | winner | 3 | 3 |
| KXINDSLTOTAL | soccer | totals | 306 | 306 |
| KXWCTEAMTOTAL | soccer | totals | 0 | 0 |
| KXSAUDIPLGAME | soccer | winner | 411 | 411 |
| KXUCL2HTOTAL | soccer | totals | 324 | 324 |
| KXFINCUPGAME | soccer | winner | 3 | 3 |
| KXSRBSLTOTAL | soccer | totals | 606 | 605 |
| KXCOUPEDEFRANCETOTAL | soccer | totals | 360 | 289 |
| KXJ2LEAGUETOTAL | soccer | totals | 1206 | 1205 |
| KXEFLL1TOTAL | soccer | totals | 1314 | 1311 |
| KXITFWMATCH | tennis | winner | 1400 | 1398 |
| KXSERIEAWGAME | soccer | winner | 162 | 162 |
| KXALEAGUEGAME | soccer | winner | 120 | 120 |
| KXENGCS2HTOTAL | soccer | totals | 0 | 0 |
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
| KXEREDIVISIETEAMTOTAL | soccer | totals | 0 | 0 |
| KXCOPADELREYTEAMTOTAL | soccer | totals | 60 | 48 |
| KXATPGAME | tennis | winner | 0 | 0 |
| KXUELGAME | soccer | winner | 528 | 528 |
| KXFIFAWTOTAL | soccer | totals | 246 | 246 |
| KXCOPPAITALIATEAMTOTAL | soccer | totals | 198 | 198 |
| KXSERIECSCUPTOTAL | soccer | totals | 0 | 0 |
| KXCONMEBOLSUDTOTAL | soccer | totals | 264 | 264 |
| KXUEFASC1HTOTAL | soccer | totals | 3 | 3 |
| KXCOPADELREYGAME | soccer | winner | 321 | 320 |
| KXCONCACAFCCUPTOTAL | soccer | totals | 0 | 0 |
| KXWPLGAME | soccer | winner | 0 | 0 |
| KXBUNDESLIGA1HTOTAL | soccer | totals | 369 | 369 |
| KXNCAAMSOCCERGAME | soccer | winner | 1092 | 1082 |
| KXDFBPOKAL1HTOTAL | soccer | totals | 170 | 170 |
| KXURYPDTOTAL | soccer | totals | 815 | 812 |
| KXCLUBFGAME | soccer | winner | 2100 | 2095 |
| KXCHLLDPGAME | soccer | winner | 357 | 357 |
| KXFROCUPTOTAL | soccer | totals | 6 | 1 |
| KXJLEAGUE1HTOTAL | soccer | totals | 589 | 589 |
| KXITASUPERCUPTEAMTOTAL | soccer | totals | 0 | 0 |
| KXVLEAGUE1TOTAL | soccer | totals | 486 | 485 |
| KXUSLCUP1HTOTAL | soccer | totals | 21 | 21 |
| KXFINALISSIMA1HTOTAL | soccer | totals | 0 | 0 |
| KXWC1HTOTAL | soccer | totals | 0 | 0 |
| KXUSOPENCUP1HTOTAL | soccer | totals | 9 | 9 |
| KXEFLCHAMPIONSHIPTOTAL | soccer | totals | 1512 | 1512 |
| KXKLEAGUETEAMTOTAL | soccer | totals | 0 | 0 |
| KXMIXEDDOUBLESMATCH | tennis | winner | 42 | 42 |
| KXHUNNB1TOTAL | soccer | totals | 294 | 294 |
| KXATPMATCH | tennis | winner | 1400 | 1400 |
| KXVENFUTVEGAME | soccer | winner | 333 | 333 |
| KXUEFAGAME | soccer | winner | 0 | 0 |
| KXSLGREECETOTAL | soccer | totals | 582 | 300 |
