# NBA player props: bet a little under a player's recent low

Owner idea, 2027-01-02. Rules fixed in `player_floor.py` before any data was downloaded. Run 2027-01-02 07:22 UTC.
ESPN box scores 2023-10-20 to today: 4482 games, 871 players.

# POINTS (KXNBAPTS)

## Part A: how often does a main player (18+ points a game) clear his recent low? (no prices)

| Low over last | Bet line | Games | Hit rate | Fair price | Fair US odds |
|---|---|---|---|---|---|
| 5 games | low | 15122 | 79.8% | 80c | -395 |
| 5 games | low - 2 | 15122 | 86.0% | 86c | -616 |
| 5 games | low - 4 | 15122 | 90.6% | 91c | -967 |
| 10 games | low | 14542 | 90.0% | 90c | -895 |
| 10 games | low - 2 | 14542 | 93.7% | 94c | -1488 |
| 10 games | low - 4 | 14542 | 96.3% | 96c | -2623 |

### Streaks: after X+ points in 5+ straight games, how often X-2 or more next game?

| X | Streak length | Times | Next game X-2+ | Fair US odds |
|---|---|---|---|---|
| 20 | 12+ | 639 | 90.8% | -983 |
| 20 | 5-7 | 1214 | 77.6% | -346 |
| 20 | 8-11 | 599 | 85.8% | -605 |
| 25 | 12+ | 108 | 88.0% | -731 |
| 25 | 5-7 | 376 | 71.5% | -251 |
| 25 | 8-11 | 149 | 83.9% | -521 |
| 30 | 12+ | 13 | 84.6% | -550 |
| 30 | 5-7 | 77 | 70.1% | -235 |
| 30 | 8-11 | 29 | 82.8% | -480 |

## Part B: real Kalshi prices (buy YES at the ask 1h before tip, $10, fee included)

| Rule | Bets | Won | Avg price | Profit | Per $ | At 1c worse | t | Verdict |
|---|---|---|---|---|---|---|---|---|
| low of last 5 | 1267 | 961 | 79c | $-732 | -5.9% | -7.1% | -4.11 | FAIL (older -6.4%, newer -5.7%) |
| low of last 5 minus 3 | 633 | 514 | 84c | $-242 | -4.0% | -5.0% | -2.02 | FAIL (older -0.9%, newer -5.6%) |
| low of last 10 | 596 | 508 | 85c | $-111 | -1.9% | -3.0% | -1.17 | FAIL (older -3.7%, newer -0.9%) |
| low of last 10 minus 3 | 192 | 176 | 88c | $66 | +3.6% | +2.4% | 1.27 | FAIL (older +5.3%, newer +1.9%) |

### Baseline: every main-player YES by price (is 'likely yes' fairly priced?)

| Price band | Bets | Win rate | Per $ |
|---|---|---|---|
| 70-80c | 1005 | 73.4% | -3.6% |
| 80-88c | 863 | 83.0% | -1.6% |
| 88-93c | 546 | 87.7% | -3.2% |
| 93-97c | 215 | 94.4% | +0.0% |

Kalshi data covers 2026-01-03 to 2027-01-01.

### Losses, rule 'low of last 10' (latest 25)

| Day | Market | Price | Low | Avg |
|---|---|---|---|---|
| 2026-05-01 | Jabari Smith Jr.: 15+ points | 67c | 16 | 19.2 |
| 2026-04-30 | Karl-Anthony Towns: 15+ points | 78c | 16 | 20.1 |
| 2026-04-30 | Jaylen Brown: 20+ points | 83c | 20 | 28.2 |
| 2026-04-25 | Devin Booker: 20+ points | 74c | 20 | 27.7 |
| 2026-04-21 | Deni Avdija: 20+ points | 71c | 20 | 28.0 |
| 2026-04-21 | Payton Pritchard: 10+ points | 79c | 12 | 19.5 |
| 2026-04-20 | Nickeil Alexander-Walker: 15+ points | 80c | 17 | 23.4 |
| 2026-03-30 | De'Aaron Fox: 10+ points | 87c | 12 | 18.5 |
| 2026-03-29 | Kawhi Leonard: 25+ points | 68c | 25 | 30.3 |
| 2026-03-26 | Karl-Anthony Towns: 15+ points | 76c | 17 | 22.7 |
| 2026-03-25 | Evan Mobley: 15+ points | 73c | 15 | 21.2 |
| 2026-03-23 | Bam Adebayo: 20+ points | 63c | 20 | 30.0 |
| 2026-03-22 | RJ Barrett: 15+ points | 77c | 16 | 22.8 |
| 2026-03-15 | James Harden: 15+ points | 80c | 16 | 20.1 |
| 2026-03-13 | Trey Murphy III: 15+ points | 78c | 16 | 24.2 |
| 2026-03-10 | Reed Sheppard: 10+ points | 80c | 10 | 18.3 |
| 2026-03-08 | Brandon Miller: 15+ points | 76c | 17 | 22.7 |
| 2026-03-05 | Desmond Bane: 15+ points | 82c | 17 | 25.9 |
| 2026-02-11 | James Harden: 15+ points | 88c | 16 | 23.6 |
| 2026-02-06 | Pascal Siakam: 20+ points | 73c | 20 | 24.9 |
| 2026-02-06 | Zach LaVine: 10+ points | 86c | 10 | 18.6 |
| 2026-02-05 | CJ McCollum: 10+ points | 91c | 11 | 18.7 |
| 2026-01-25 | Scottie Barnes: 15+ points | 68c | 15 | 21.7 |
| 2026-01-15 | Derrick White records 10+ points | 89c | 10 | 19.7 |
| 2026-01-14 | Tyrese Maxey records 20+ points | 84c | 22 | 30.9 |

# REBOUNDS (KXNBAREB)

## Part A: how often does a main player (8+ rebounds a game) clear his recent low? (no prices)

| Low over last | Bet line | Games | Hit rate | Fair price | Fair US odds |
|---|---|---|---|---|---|
| 5 games | low | 8469 | 81.2% | 81c | -433 |
| 5 games | low - 1 | 8469 | 87.7% | 88c | -716 |
| 5 games | low - 2 | 8469 | 92.3% | 92c | -1201 |
| 10 games | low | 7758 | 91.0% | 91c | -1005 |
| 10 games | low - 1 | 7758 | 94.5% | 95c | -1734 |
| 10 games | low - 2 | 7758 | 97.1% | 97c | -3318 |

### Streaks: after X+ rebounds in 5+ straight games, how often X-1 or more next game?

| X | Streak length | Times | Next game X-1+ | Fair US odds |
|---|---|---|---|---|
| 8 | 12+ | 516 | 91.3% | -1047 |
| 8 | 5-7 | 935 | 80.1% | -403 |
| 8 | 8-11 | 486 | 87.7% | -710 |
| 10 | 12+ | 139 | 89.9% | -893 |
| 10 | 5-7 | 369 | 73.7% | -280 |
| 10 | 8-11 | 145 | 82.8% | -480 |
| 12 | 5-7 | 123 | 69.1% | -224 |
| 12 | 8-11 | 15 | 66.7% | -200 |

## Part B: real Kalshi prices (buy YES at the ask 1h before tip, $10, fee included)

| Rule | Bets | Won | Avg price | Profit | Per $ | At 1c worse | t | Verdict |
|---|---|---|---|---|---|---|---|---|
| low of last 5 | 748 | 575 | 78c | $-261 | -3.6% | -4.7% | -1.74 | FAIL (older -12.8%, newer +0.0%) |
| low of last 5 minus 2 | 356 | 307 | 88c | $-121 | -3.5% | -4.7% | -1.56 | FAIL (older -6.4%, newer -2.0%) |
| low of last 10 | 346 | 295 | 86c | $-85 | -2.5% | -3.6% | -1.03 | FAIL (older -7.3%, newer -0.1%) |
| low of last 10 minus 2 | 101 | 91 | 92c | $-33 | -3.4% | -4.5% | -1.32 | FAIL (older -3.9%, newer -3.0%) |

### Baseline: every main-player YES by price (is 'likely yes' fairly priced?)

| Price band | Bets | Win rate | Per $ |
|---|---|---|---|
| 70-80c | 486 | 75.7% | -0.3% |
| 80-88c | 472 | 83.1% | -1.9% |
| 88-93c | 328 | 90.9% | +0.1% |
| 93-97c | 242 | 92.1% | -2.6% |

Kalshi data covers 2025-12-19 to 2027-01-01.

### Losses, rule 'low of last 10' (latest 25)

| Day | Market | Price | Low | Avg |
|---|---|---|---|---|
| 2026-11-16 | Wendell Carter Jr.: 6+ rebounds | 79c | 7 | 9.6 |
| 2026-11-14 | Bam Adebayo: 8+ rebounds | 68c | 8 | 9.3 |
| 2026-11-12 | Joel Embiid: 6+ rebounds | 82c | 6 | 9.3 |
| 2026-11-12 | P.J. Washington: 4+ rebounds | 87c | 4 | 8.0 |
| 2026-11-07 | Onyeka Okongwu: 4+ rebounds | 90c | 4 | 8.6 |
| 2026-10-29 | Derik Queen: 4+ rebounds | 89c | 4 | 9.8 |
| 2026-10-27 | Precious Achiuwa: 4+ rebounds | 90c | 5 | 8.3 |
| 2026-10-27 | Josh Hart: 6+ rebounds | 72c | 6 | 9.6 |
| 2026-05-20 | Chet Holmgren: 6+ rebounds | 89c | 7 | 9.5 |
| 2026-05-07 | Evan Mobley: 6+ rebounds | 85c | 6 | 9.4 |
| 2026-05-04 | Karl-Anthony Towns: 8+ rebounds | 89c | 8 | 11.3 |
| 2026-05-01 | Wendell Carter Jr.: 4+ rebounds | 96c | 4 | 8.2 |
| 2026-04-28 | Joel Embiid: 6+ rebounds | 82c | 6 | 8.7 |
| 2026-04-28 | Donovan Clingan: 6+ rebounds | 72c | 6 | 10.0 |
| 2026-04-19 | Neemias Queta: 4+ rebounds | 96c | 5 | 8.7 |
| 2026-04-05 | Precious Achiuwa: 6+ rebounds | 83c | 6 | 10.2 |
| 2026-04-02 | Deandre Ayton: 4+ rebounds | 92c | 4 | 8.3 |
| 2026-03-31 | Daniel Gafford: 6+ rebounds | 83c | 6 | 9.7 |
| 2026-03-29 | Donovan Clingan: 10+ rebounds | 85c | 11 | 13.7 |
| 2026-03-08 | Jayson Tatum: 8+ rebounds | 47c | 8 | 11.2 |
| 2026-03-03 | Jarrett Allen: 6+ rebounds | 85c | 6 | 10.5 |
| 2026-01-29 | Chet Holmgren: 6+ rebounds | 88c | 7 | 10.4 |
| 2026-01-28 | Pascal Siakam: 4+ rebounds | 93c | 4 | 8.0 |
| 2026-01-03 | Jalen Johnson records 8+ rebounds | 76c | 9 | 10.1 |
| 2025-12-19 | Chet Holmgren records 6+ rebounds | 82c | 7 | 8.2 |

# ASSISTS (KXNBAAST)

## Part A: how often does a main player (6+ assists a game) clear his recent low? (no prices)

| Low over last | Bet line | Games | Hit rate | Fair price | Fair US odds |
|---|---|---|---|---|---|
| 5 games | low | 7366 | 81.9% | 82c | -453 |
| 5 games | low - 1 | 7366 | 89.9% | 90c | -889 |
| 5 games | low - 2 | 7366 | 94.6% | 95c | -1742 |
| 10 games | low | 6646 | 91.2% | 91c | -1030 |
| 10 games | low - 1 | 6646 | 95.8% | 96c | -2299 |
| 10 games | low - 2 | 6646 | 98.1% | 98c | -5303 |

### Streaks: after X+ assists in 5+ straight games, how often X-1 or more next game?

| X | Streak length | Times | Next game X-1+ | Fair US odds |
|---|---|---|---|---|
| 6 | 12+ | 334 | 93.4% | -1418 |
| 6 | 5-7 | 837 | 82.1% | -458 |
| 6 | 8-11 | 409 | 84.6% | -549 |
| 8 | 12+ | 27 | 81.5% | -440 |
| 8 | 5-7 | 212 | 74.1% | -285 |
| 8 | 8-11 | 81 | 82.7% | -479 |
| 10 | 12+ | 1 | 0.0% | - |
| 10 | 5-7 | 40 | 65.0% | -186 |
| 10 | 8-11 | 10 | 90.0% | -900 |

## Part B: real Kalshi prices (buy YES at the ask 1h before tip, $10, fee included)

| Rule | Bets | Won | Avg price | Profit | Per $ | At 1c worse | t | Verdict |
|---|---|---|---|---|---|---|---|---|
| low of last 5 | 672 | 545 | 80c | $9 | +0.1% | -1.0% | 0.07 | FAIL (older +3.3%, newer -1.1%) |
| low of last 5 minus 2 | 273 | 246 | 91c | $-63 | -2.4% | -3.3% | -1.23 | FAIL (older -0.6%, newer -3.3%) |
| low of last 10 | 349 | 315 | 90c | $-13 | -0.4% | -1.3% | -0.21 | FAIL (older -3.3%, newer +0.6%) |
| low of last 10 minus 2 | 59 | 55 | 96c | $-15 | -2.7% | -3.5% | -0.81 | NOT ENOUGH DATA (59 bets, need 100) |

### Baseline: every main-player YES by price (is 'likely yes' fairly priced?)

| Price band | Bets | Win rate | Per $ |
|---|---|---|---|
| 70-80c | 333 | 71.2% | -6.1% |
| 80-88c | 329 | 86.9% | +2.5% |
| 88-93c | 232 | 89.2% | -1.5% |
| 93-97c | 195 | 95.9% | +1.0% |

Kalshi data covers 2025-12-12 to 2027-01-01.

### Losses, rule 'low of last 10' (latest 25)

| Day | Market | Price | Low | Avg |
|---|---|---|---|---|
| 2026-12-04 | Dyson Daniels: 4+ assists | 83c | 4 | 6.1 |
| 2026-12-03 | Tre Jones: 2+ assists | 95c | 3 | 6.2 |
| 2026-12-01 | Jamal Shead: 4+ assists | 71c | 4 | 6.1 |
| 2026-11-27 | Andrew Nembhard: 4+ assists | 92c | 4 | 7.5 |
| 2026-11-23 | Keyonte George: 6+ assists | 71c | 6 | 8.2 |
| 2026-11-23 | Darius Acuff Jr.: 6+ assists | 62c | 6 | 8.0 |
| 2026-11-22 | Davion Mitchell: 6+ assists | 83c | 6 | 9.7 |
| 2026-11-21 | Darius Garland: 4+ assists | 92c | 5 | 6.9 |
| 2026-11-18 | Jayson Tatum: 4+ assists | 89c | 4 | 6.8 |
| 2026-11-16 | Alperen Sengun: 4+ assists | 92c | 5 | 8.0 |
| 2026-11-16 | LaMelo Ball: 2+ assists | 96c | 3 | 6.2 |
| 2026-11-11 | Franz Wagner: 4+ assists | 92c | 5 | 8.6 |
| 2026-10-28 | Austin Reaves: 2+ assists | 99c | 2 | 6.1 |
| 2026-10-25 | Scottie Barnes: 4+ assists | 78c | 5 | 8.2 |
| 2026-10-22 | Jamal Murray: 4+ assists | 81c | 4 | 6.1 |
| 2026-05-11 | LeBron James: 6+ assists | 76c | 6 | 7.6 |
| 2026-05-06 | De'Aaron Fox: 4+ assists | 86c | 4 | 6.6 |
| 2026-04-02 | Stephon Castle: 6+ assists | 75c | 6 | 9.2 |
| 2026-04-02 | Darius Garland: 4+ assists | 95c | 4 | 7.2 |
| 2026-03-31 | James Harden: 6+ assists | 85c | 6 | 8.9 |
| 2026-03-27 | Darius Garland: 6+ assists | 76c | 6 | 7.3 |
| 2026-03-22 | Jalen Brunson: 6+ assists | 70c | 7 | 9.6 |
| 2026-03-18 | LeBron James: 4+ assists | 82c | 4 | 6.0 |
| 2026-02-10 | Amen Thompson: 4+ assists | 81c | 4 | 7.2 |
| 2026-02-03 | Tyrese Maxey: 6+ assists | 68c | 6 | 7.8 |
