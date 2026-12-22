# Research round 4: backtests

Run 2026-12-16 08:34 UTC. Rules and pass bars were fixed before scoring: `kalshi_analyzer/backtest/round4.py`.

## Round 4: crypto range brackets

**Verdict:** FAIL: 1207 trades, +0.4% per $, t 1.32, halves +$33.28 / +$16.18.

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|
| Range brackets: buy NO at YES bid 3-12c, 4h before 5pm (judged) | 1207 | 95% | +$49.46 | +0.4% | 1.32 | +$33.28 | +$16.18 |
| Range brackets: Bitcoin | 944 | 94% | −$8.53 | -0.1% | 0.31 | −$1.04 | −$7.49 |
| Range brackets: Ethereum | 172 | 97% | +$40.19 | +2.4% | 2.47 | +$15.14 | +$25.05 |
| Range brackets: Solana | 16 | 94% | −$2.80 | -1.8% | -0.31 | +$3.99 | −$6.79 |
| Range brackets: XRP | 75 | 99% | +$20.60 | +2.9% | 1.82 | +$15.63 | +$4.97 |

## Round 4: crypto one-touch long shots

**Verdict:** NOT ENOUGH DATA: 72 trades (need 100).

| Strategy | Trades | Won | P&L | Return per $ | t | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|
| One-touch long shots: buy NO at YES 3-15c, 3 days before close (judged) | 72 | 93% | −$18.75 | -2.7% | -0.55 | −$7.31 | −$11.44 |
| Context: 1 day before | 20 | 90% | −$10.86 | -5.6% | -0.18 | −$16.52 | +$5.66 |
| Context: 7 days before | 124 | 99% | +$51.14 | +4.3% | 2.21 | +$20.59 | +$30.55 |
| 3 days before: KXBTCMAXM | 2 | 100% | +$0.83 | +4.3% | None | +$0.56 | +$0.27 |
| 3 days before: KXBTCMAXMON | 5 | 100% | +$2.69 | +5.7% | 4.42 | +$1.11 | +$1.58 |
| 3 days before: KXBTCMINMON | 15 | 73% | −$32.92 | -22.9% | -1.19 | −$6.77 | −$26.15 |
| 3 days before: KXETHMAXMON | 3 | 100% | +$1.00 | +3.5% | 5.07 | +$0.27 | +$0.73 |
| 3 days before: KXETHMINMON | 6 | 83% | −$7.79 | -13.2% | -0.82 | −$9.18 | +$1.39 |
| 3 days before: KXSOLMAXMON | 11 | 100% | +$5.19 | +4.9% | 4.12 | +$1.38 | +$3.81 |
| 3 days before: KXSOLMINMON | 8 | 100% | +$3.13 | +4.1% | 5.88 | +$1.95 | +$1.18 |
| 3 days before: KXXRPMAXMON | 14 | 100% | +$5.14 | +3.8% | 15.17 | +$2.57 | +$2.57 |
| 3 days before: KXXRPMINMON | 8 | 100% | +$3.98 | +5.2% | 4.93 | +$2.04 | +$1.94 |

## R3: Robinhood crypto trend (50-day average, 1% per side)

**Verdict:** FAIL: 50-day trend (2022+, BTC-USD, ETH-USD, SOL-USD equal weight): CAGR +9.1%, Sharpe 0.42, max drop +49.2%; buy-and-hold: CAGR -9.5%, Sharpe 0.18, max drop +80.4%; halves +62.1% / -4.9%.

## R4: Robinhood stocks, overnight drift (buy close, sell next open)

- SPY: 2513 days, 2016-12-15 to 2026-12-15
- QQQ: 2513 days, 2016-12-15 to 2026-12-15

**Verdict:** FAIL: SPY+QQQ overnight 2021+, 1495 nights, mean +1.4 bp/night net, t 0.74, halves -12.4% / +33.9%; overnight CAGR +3.0%, Sharpe 0.31, max drop +28.7%; buy-and-hold CAGR +11.7%, Sharpe 0.66, max drop +30.3%.

## R5: Robinhood stocks, turn of month on SPY

**Verdict:** FAIL: SPY 2021+, window days +7.9 bp vs other days +3.3 bp (t 0.77); strategy CAGR +5.2%, Sharpe 0.63, max drop +15.4%; buy-and-hold CAGR +10.8%, Sharpe 0.69, max drop +25.4%.

