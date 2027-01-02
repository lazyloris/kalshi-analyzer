# NBA player points: bet a little under a star's recent low

Owner idea, 2027-01-02. Rules fixed in `player_floor.py` before any data was downloaded. Run 2027-01-02 06:40 UTC.
ESPN box scores 2023-10-20 to today: 4482 games, 871 players.

## Part A: how often does a main player (18+ a game) clear his recent low? (no prices)

| Low over last | Bet line | Games | Hit rate | Fair price | Fair US odds |
|---|---|---|---|---|---|
| 5 games | low | 15122 | 79.8% | 80c | -395 |
| 5 games | low - 2 | 15122 | 86.0% | 86c | -616 |
| 5 games | low - 4 | 15122 | 90.6% | 91c | -967 |
| 10 games | low | 14542 | 90.0% | 90c | -895 |
| 10 games | low - 2 | 14542 | 93.7% | 94c | -1488 |
| 10 games | low - 4 | 14542 | 96.3% | 96c | -2623 |

### The Wemby case: after X+ points in 5+ straight games, how often X-2 or more next game?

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
| low of last 5 | 1268 | 962 | 79c | $-731 | -5.9% | -7.1% | -4.1 | FAIL (older -6.4%, newer -5.7%) |
| low of last 5 minus 3 | 633 | 514 | 84c | $-242 | -4.0% | -5.0% | -2.02 | FAIL (older -0.9%, newer -5.6%) |
| low of last 10 | 597 | 509 | 85c | $-110 | -1.9% | -3.0% | -1.16 | FAIL (older -3.7%, newer -0.9%) |
| low of last 10 minus 3 | 192 | 176 | 88c | $66 | +3.6% | +2.4% | 1.27 | FAIL (older +5.3%, newer +1.9%) |

### Baseline: every main-player YES by price (is 'likely yes' fairly priced?)

| Price band | Bets | Win rate | Per $ |
|---|---|---|---|
| 70-80c | 1005 | 73.4% | -3.6% |
| 80-88c | 863 | 83.0% | -1.6% |
| 88-93c | 547 | 87.8% | -3.1% |
| 93-97c | 215 | 94.4% | +0.0% |

Kalshi data covers 2026-01-03 to 2027-01-01.

### Losses, rule 'low of last 10' (who busted)

| Day | Market | Price | Low | Avg |
|---|---|---|---|---|
| 2026-10-26 | Jaren Jackson Jr.: 15+ points | 67c | 15 | 21.5 |
| 2026-10-25 | Scottie Barnes: 15+ points | 75c | 17 | 23.8 |
| 2026-10-23 | Kawhi Leonard: 20+ points | 76c | 20 | 24.3 |
| 2026-10-23 | Collin Sexton: 10+ points | 52c | 12 | 19.6 |
| 2026-10-23 | Desmond Bane: 10+ points | 92c | 12 | 19.2 |
| 2026-10-21 | Jeremiah Fears: 10+ points | 62c | 10 | 23.6 |
| 2026-10-21 | Saddiq Bey: 15+ points | 27c | 15 | 20.3 |
| 2026-05-26 | De'Aaron Fox: 10+ points | 81c | 10 | 18.2 |
| 2026-05-18 | Chet Holmgren: 10+ points | 86c | 10 | 19.4 |
| 2026-05-13 | Tobias Harris: 15+ points | 77c | 16 | 21.2 |
| 2026-05-11 | Cade Cunningham: 20+ points | 85c | 23 | 30.2 |
| 2026-05-08 | Karl-Anthony Towns: 10+ points | 97c | 12 | 18.7 |
| 2026-05-07 | James Harden: 15+ points | 80c | 16 | 20.7 |
| 2026-05-06 | Julius Randle: 15+ points | 73c | 15 | 20.2 |
| 2026-05-04 | Tyrese Maxey: 20+ points | 77c | 21 | 27.2 |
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
