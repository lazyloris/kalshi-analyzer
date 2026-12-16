# Research round 5: backtests

Run 2026-12-16 16:55 UTC. Rules fixed before scoring: `kalshi_analyzer/backtest/round5.py`. Fee types: {'KXBTCD': 'quadratic', 'KXETHD': 'quadratic'}. Maker candidates 873, with trade data 873.

## Round 5: crypto 'after economic events' ladders

**Verdict:** NOT ENOUGH DATA: 0 trades (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|

## Round 5: daily crypto breakout / high-of-day long shots

**Verdict:** NOT ENOUGH DATA: 0 trades (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|

## Round 5: resting orders for Crypto upside NO

**Verdict:** PASS: fill rate 55% (484 of 873), filled +5.0% per $ vs taker +3.7%, t 6.79, halves +$63.41 / +$165.12.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|
| Maker, filled after 500 contracts (judged) | 484 | 97% | +$228.53 | +5.0% | 6.79 | +$63.41 | +$165.12 |
| Taker rule on the same candidates (live rule) | 873 | 98% | +$311.82 | +3.7% | 6.36 | +$103.30 | +$208.52 |
| Maker, filled after 100 contracts | 597 | 97% | +$289.71 | +5.1% | 7.23 | +$92.13 | +$197.58 |
| Maker, filled after 2000 contracts | 308 | 97% | +$131.83 | +4.5% | 4.21 | +$31.07 | +$100.76 |
| Maker, else taker at 2h (context) | 730 | 98% | +$254.36 | +3.6% | 5.76 | +$73.15 | +$181.21 |

