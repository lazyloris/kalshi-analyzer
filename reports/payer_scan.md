# Edge scan: "why would the market pay us?"

Rules, reasons and pass bars were fixed in `payer_scan.py` before scoring. $30 bets, taker price, fee included, same-day bets counted as one result.

| Idea | Bets | Older 70%: per $ | t | At 1c worse | Verdict |
|---|---|---|---|---|---|
| Player overs (NFL, NBA, NHL): buy NO | 7265 | -1.8% | -1.3 | -3.3% | FAIL on the older 70% (-1.8%/$, t -1.3); newest 30% left unseen. |
| Game totals: bet under | 403 | -9.1% | -1.97 | -10.8% | FAIL on the older 70% (-9.1%/$, t -1.97); newest 30% left unseen. |
| Bet against famous teams | 64 | – | – | – | NOT ENOUGH DATA: 64 bets (need 100). |
| Movies, songs, videos: buy NO | 11 | – | – | – | NOT ENOUGH DATA: 11 bets (need 100). |

## Crypto upside NO: does the reason hold?

- KXBTCD: 635 days, average 1pm-5pm move +0.023%
- KXETHD: 634 days, average 1pm-5pm move +0.045%

| Group | Bets | Losses | Avg price | No-trend win chance | Per $ (happened) | t | Per $ (no-trend) |
|---|---|---|---|---|---|---|---|
| Upside NO, all | 878 | 17 | 0.942 | 0.963 | +3.7% | 5.84 | +1.9% |
| Mirror: against downside long shots | 908 | 30 | 0.941 | 0.960 | +2.3% | 2.66 | +1.6% |
| Upside, coin up last 24h | 402 | 2 | 0.943 | 0.960 | +5.1% | 12.97 | +1.4% |
| Upside, coin down last 24h | 476 | 15 | 0.941 | 0.966 | +2.5% | 2.25 | +2.2% |
| Upside, weekend | 174 | 5 | 0.943 | 0.943 | +2.6% | 1.29 | -0.4% |
| Upside, weekday | 704 | 12 | 0.942 | 0.968 | +4.0% | 6.48 | +2.4% |
| Upside, busier contracts | 438 | 9 | 0.939 | 0.960 | +3.9% | 3.85 | +1.8% |
| Upside, quieter contracts | 440 | 8 | 0.945 | 0.967 | +3.5% | 4.61 | +1.9% |

## Same Crypto upside NO bets at different sizes

| Bet | Per $ | Fee share |
|---|---|---|
| $1 | +3.0% | 1.05% |
| $5 | +3.6% | 0.52% |
| $10 | +3.6% | 0.46% |
| $30 | +3.7% | 0.43% |
| $100 | +3.7% | 0.41% |
| $300 | +3.7% | 0.40% |
