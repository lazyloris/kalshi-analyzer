# Scary economic tails, round 2 (CPI + unemployment, unseen data)

Run 2026-12-16 04:33 UTC. Pre-registered rules and pass bar: `kalshi_analyzer/backtest/macro_tails.py`.

**Verdict:** FAIL: unseen 60 trades on 39 releases, -0.7% per $, t -0.44, halves −$37.08 / +$33.02.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half | Worst dip |
|---|---|---|---|---|---|---|---|---|
| UNSEEN markets: bet against CPI/unemployment tails 5-30c, 1 day before (judged) | 60 | 87% | −$4.06 | -0.7% | -0.44 | −$37.08 | +$33.02 | +$40.83 |
| Seen markets (round 3 again, context only) | 111 | 96% | +$93.99 | +8.8% | 3.2 | +$35.25 | +$58.74 | +$27.62 |
| Unseen: US airline fares CPI in [month] (KXAIRFARECPI) | 3 | 100% | +$5.23 | +18.2% | None | +$0.00 | +$5.23 | +$0.00 |
| Unseen: CPI-U index in [month] (KXCPINDEX) | 4 | 100% | +$5.78 | +15.1% | None | +$1.97 | +$3.81 | +$0.00 |
| Unseen: South Africa MoM inflation (KXSAMOMINF) | 8 | 88% | +$0.22 | +0.3% | -0.24 | +$5.90 | −$5.68 | +$9.09 |
| Unseen: US shelter CPI in [month] (KXSHELTERCPI) | 3 | 67% | −$7.09 | -24.4% | None | +$0.00 | −$7.09 | +$9.70 |
| Unseen: Monthly Unemployment (KXUE) | 34 | 82% | −$17.11 | -5.2% | -0.87 | −$40.88 | +$23.77 | +$42.43 |
| Unseen: United Kingdom Inflation Rate YoY (KXUKCPIYOY) | 3 | 100% | +$3.50 | +12.3% | None | +$0.00 | +$3.50 | +$0.00 |
| Unseen: US used cars and trucks CPI in [month] (KXUSEDCARCPI) | 3 | 100% | +$3.03 | +10.5% | 2.32 | +$0.65 | +$2.38 | +$0.00 |
| Unseen: US gasoline CPI in [month] (KXUSGASCPI) | 2 | 100% | +$2.38 | +12.1% | None | +$0.00 | +$2.38 | +$0.00 |

Unseen by year: 2026 −$4.06 (-0.7%, 60 tr)

## Data found

| Series | Title | Category | Settled markets by year | With candles | Source | Unseen with candles |
|---|---|---|---|---|---|---|
| ACPI | US annual inflation | Economics | {} | {} | {} | 0 |
| ACPICORE | Annual core inflation | Economics | {} | {} | {} | 0 |
| ACPICORE- | US annual core inflation | Economics | {} | {} | {} | 0 |
| CPI | CPI | Economics | {} | {} | {} | 0 |
| CPIAPPAREL | CPI on apparel | Economics | {} | {} | {} | 0 |
| CPICORE | CPI core | Economics | {} | {} | {} | 0 |
| CPICOREYOY | Core inflation | Economics | {} | {} | {} | 0 |
| CPIDELAY | CPI data released | Economics | {} | {} | {} | 0 |
| CPIFOOD | CPI on food | Economics | {} | {} | {} | 0 |
| CPIGAS | CPI on gas | Economics | {} | {} | {} | 0 |
| CPISHELTER | CPI on shelter | Economics | {} | {} | {} | 0 |
| CPIUSEDCAR | CPI on used cars | Economics | {} | {} | {} | 0 |
| CPIYOY | Inflation | Economics | {} | {} | {} | 0 |
| KX25U3SEP | september 2025 u3 extension | Economics | {} | {} | {} | 0 |
| KXACPI | US annual inflation | Economics | {'2023': 8, '2024': 11, '2025': 8, '2026': 13} | {'2023': 3, '2025': 2, '2026': 13} | {'historical': 40} | 18 |
| KXACPICORE | Annual core inflation | Economics | {} | {} | {} | 0 |
| KXACPICORE- | US annual core inflation | Economics | {'2024': 8, '2025': 8} | {'2024': 4, '2025': 3} | {'historical': 16} | 7 |
| KXAIRFARECPI | US airline fares CPI in [month] | Economics | {'2026': 125} | {'2026': 118} | {'historical': 81, 'live': 44} | 118 |
| KXCOREUND | Will Core CPI fall below x.x% in 2026? | Economics | {'2026': 1} | {} | {'live': 1} | 0 |
| KXCOWAGE | Colombia wage growth minus inflation | Economics | {} | {} | {} | 0 |
| KXCPI | CPI | Economics | {'2021': 10, '2022': 111, '2023': 125, '2024': 92, '2025': 77, '2026': 128} | {'2021': 10, '2022': 109, '2023': 84, '2024': 80, '2025': 74, '2026': 127} | {'historical': 508, 'live': 35} | 0 |
| KXCPIAPPAREL | CPI on apparel | Economics | {'2023': 13, '2024': 88, '2025': 27} | {'2023': 10, '2024': 63, '2025': 20} | {'historical': 128} | 93 |
| KXCPICOMBO | CPI Combo | Economics | {'2025': 4, '2026': 109} | {'2025': 4, '2026': 87} | {'historical': 53, 'live': 60} | 91 |
| KXCPICORE | CPI core | Economics | {'2022': 53, '2023': 166, '2024': 82, '2025': 65, '2026': 119} | {'2022': 52, '2023': 93, '2024': 70, '2025': 65, '2026': 114} | {'historical': 452, 'live': 33} | 0 |
| KXCPICORE220 | Will the BLS Core CPI YoY print below 2.20%  | Economics | {} | {} | {} | 0 |
| KXCPICOREA | Core CPI annually | Economics | {'2026': 13} | {'2026': 13} | {'historical': 13} | 13 |
| KXCPICOREGOODSMOM | Core goods CPI MoM | Economics | {'2026': 22} | {'2026': 14} | {'live': 22} | 14 |
| KXCPICOREHEAD | Core CPI inflation above headline CPI inflation in [month]? | Economics | {'2026': 4} | {'2026': 4} | {'historical': 3, 'live': 1} | 4 |
| KXCPICOREHEADMOM | MoM core CPI above headline CPI in [month] | Economics | {'2026': 3} | {'2026': 3} | {'live': 3} | 3 |
| KXCPICOREYOY | Core inflation | Economics | {'2023': 289, '2024': 112, '2025': 104, '2026': 167} | {'2023': 68, '2024': 89, '2025': 97, '2026': 166} | {'historical': 641, 'live': 31} | 0 |
| KXCPIDELAY | CPI data released | Economics | {'2023': 2} | {} | {'historical': 2} | 0 |
| KXCPIELECYOY | U.S. electricity inflation YoY | Economics | {'2026': 21} | {'2026': 21} | {'live': 21} | 21 |
| KXCPIFOOD | CPI on food | Economics | {'2023': 13, '2024': 66, '2025': 25} | {'2023': 10, '2024': 52, '2025': 17} | {'historical': 104} | 79 |
| KXCPIGAS | CPI on gas | Economics | {'2024': 125, '2025': 45} | {'2024': 63, '2025': 33} | {'historical': 170} | 96 |
| KXCPINDEX | CPI-U index in [month] | Economics | {'2026': 146} | {'2026': 132} | {'historical': 63, 'live': 83} | 132 |
| KXCPIPARTYCOMBO | 2029 inflation × 2028 winner | Elections | {} | {} | {} | 0 |
| KXCPISHELTER | CPI on shelter | Economics | {'2024': 65, '2025': 25} | {'2024': 49, '2025': 11} | {'historical': 86, 'live': 4} | 60 |
| KXCPIUSEDCAR | CPI on used cars | Economics | {'2023': 16, '2024': 89, '2025': 26} | {'2023': 10, '2024': 56, '2025': 11} | {'historical': 131} | 77 |
| KXCPIYOY | Inflation | Economics | {'2022': 13, '2023': 231, '2024': 122, '2025': 114, '2026': 212} | {'2022': 13, '2023': 101, '2024': 96, '2025': 111, '2026': 212} | {'historical': 650, 'live': 42} | 0 |
| KXCPIYOYBANK | Inflation | Economics | {'2024': 3} | {'2024': 3} | {'historical': 3} | 3 |
| KXECONSTATCORECPIYOY | year over year core inflation | Economics | {'2026': 176} | {'2026': 156} | {'historical': 144, 'live': 32} | 156 |
| KXECONSTATCPI | month over month inflation | Economics | {'2026': 130} | {'2026': 114} | {'historical': 100, 'live': 30} | 114 |
| KXECONSTATCPICORE | month over month core inflation | Economics | {'2026': 116} | {'2026': 90} | {'historical': 92, 'live': 24} | 90 |
| KXECONSTATCPIYOY | year over year inflation | Economics | {'2026': 237} | {'2026': 205} | {'historical': 191, 'live': 46} | 205 |
| KXECONSTATU3 | UNEMPLOYMENT RATE MONTHLY | Economics | {'2026': 276} | {'2026': 256} | {'historical': 230, 'live': 46} | 256 |
| KXGROCERYCPI | Grocery CPI YoY | Economics | {} | {} | {} | 0 |
| KXHIGHINFLATION | Highest Inflation | Economics | {'2026': 12} | {'2026': 12} | {'historical': 12} | 12 |
| KXHKCPIYOY | 	Hong Kong inflation rate YoY | Economics | {} | {} | {} | 0 |
| KXHKUNEMP | Hong Kong unemployment rate | Economics | {} | {} | {} | 0 |
| KXIRANCPI | Iran CPI in month | Economics | {} | {} | {} | 0 |
| KXLCPIMAX | Inflation surge | Economics | {'2022': 1} | {'2022': 1} | {'historical': 1} | 1 |
| KXLCPIMAXYOY | Inflation surge this year | Economics | {'2025': 5, '2026': 6} | {'2025': 5, '2026': 6} | {'historical': 11} | 11 |
| KXLCPIMIN | High inflation ends | Economics | {'2022': 1} | {'2022': 1} | {'historical': 1} | 1 |
| KXLCPIYOY | Inflation surge this year | Economics | {} | {} | {} | 0 |
| KXRELEASECPI | Will the BLS release October CPI data? | Politics | {'2025': 1} | {'2025': 1} | {'historical': 1} | 1 |
| KXSAMOMINF | South Africa MoM inflation | Economics | {'2026': 62} | {'2026': 57} | {'historical': 35, 'live': 27} | 57 |
| KXSHELTERCPI | US shelter CPI in [month] | Economics | {'2026': 91} | {'2026': 87} | {'historical': 50, 'live': 41} | 87 |
| KXSOFTWAREUNEMP | U.S. software developer unemployment in 2027 | Economics | {} | {} | {} | 0 |
| KXTOBACCPI | Tobacco CPI higher in [month]? | Economics | {'2026': 2} | {'2026': 2} | {'historical': 2} | 2 |
| KXU3 | Unemployment | Economics | {'2021': 5, '2022': 91, '2023': 191, '2024': 116, '2025': 84, '2026': 140} | {'2021': 5, '2022': 69, '2023': 76, '2024': 98, '2025': 84, '2026': 138} | {'historical': 599, 'live': 28} | 0 |
| KXU3EOY | U.S. unemployment rate at year-end | Economics | {} | {} | {} | 0 |
| KXU3MAX | Unemployment spike | Economics | {'2023': 1} | {} | {'historical': 1} | 0 |
| KXU3MIN | Unemployment keeps falling | Economics | {'2023': 1} | {'2023': 1} | {'historical': 1} | 1 |
| KXU3PARTYCOMBO | 2029 unemployment × 2028 winner | Elections | {} | {} | {} | 0 |
| KXUE | Monthly Unemployment | Economics | {'2026': 711} | {'2026': 686} | {'historical': 572, 'live': 139} | 686 |
| KXUKCPIYOY | United Kingdom Inflation Rate YoY | Economics | {'2026': 45} | {'2026': 43} | {'historical': 45} | 43 |
| KXUKUNRATE | United Kingdom Unemployment Rate | Economics | {'2026': 15} | {'2026': 15} | {'historical': 15} | 15 |
| KXUSCPIYEAR | U.S. headline inflation at year end | Economics | {} | {} | {} | 0 |
| KXUSEDCAR | US CPI print on used cars | Economics | {'2023': 12} | {'2023': 11} | {'historical': 12} | 11 |
| KXUSEDCARCPI | US used cars and trucks CPI in [month] | Economics | {'2026': 83} | {'2026': 77} | {'historical': 50, 'live': 33} | 77 |
| KXUSGASCPI | US gasoline CPI in [month] | Economics | {'2026': 188} | {'2026': 164} | {'historical': 129, 'live': 59} | 164 |
| KXWAGESBEAT | Wages vs. inflation | Economics | {} | {} | {} | 0 |
| KXWYUNEMPLOW | Wyoming unemployment | Economics | {} | {} | {} | 0 |
| KXYOUTHUN | Youth unemployment below X% in [year]? | Economics | {'2026': 1} | {'2026': 1} | {'live': 1} | 1 |
| LCPIMAX | Inflation surge | Economics | {} | {} | {} | 0 |
| LCPIMAXYOY | Inflation surge this year | Economics | {} | {} | {} | 0 |
| LCPIMIN | High inflation ends | Economics | {} | {} | {} | 0 |
| LCPIYOY | Inflation surge this year | Economics | {} | {} | {} | 0 |
| U3 | Unemployment | Economics | {} | {} | {} | 0 |
| U3MAX | Unemployment spike | Economics | {} | {} | {} | 0 |
| U3MIN | Unemployment keeps falling | Economics | {} | {} | {} | 0 |
| USEDCAR | US CPI print on used cars | Economics | {} | {} | {} | 0 |
