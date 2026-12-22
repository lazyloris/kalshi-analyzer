# Hedging ideas for Crypto upside NO

Rules and pass bar fixed in `hedge.py` before scoring. $30 taker bets, fees included.

| Plan | Bets | Profit | Per $ | Worst drop | Worst day | Profit / worst drop | 1st half | 2nd half | Result |
|---|---|---|---|---|---|---|---|---|---|
| Every bet at $30 (now) | 878 | +$955.07 | +3.7% | +$138.33 | −$88.62 | 6.9 | +$297.66 | +$657.41 | now |
| $30 per coin per day, shared | 878 | +$653.65 | +4.1% | +$62.65 | −$29.91 | 10.4 | +$269.38 | +$384.27 | PASS |
| Buy a little YES as insurance | 878 | +$590.50 | +2.2% | +$112.06 | −$69.44 | 5.3 | +$201.78 | +$388.72 | FAIL |
| Half at 4h, half at 2h | 878 | +$673.02 | +3.5% | +$151.72 | −$88.20 | 4.4 | +$171.03 | +$501.99 | FAIL |
| Cash out at 99c with 2h left | 878 | +$955.07 | +3.7% | +$138.33 | −$88.62 | 6.9 | +$297.66 | +$657.41 | can't test |
| Skip Fed decision days | 847 | +$902.90 | +3.6% | +$138.33 | −$88.62 | 6.5 | +$270.23 | +$632.67 | FAIL |
| Skip a coin after a big day | 633 | +$788.15 | +4.2% | +$63.67 | −$59.16 | 12.4 | +$343.66 | +$444.49 | PASS |

Fed days: 31 bets, 0 losses. Big-day skips: 245 bets, 8 losses.

The 99c cash-out never triggered: the price history has no usable quote once YES has no bidders, so it can't be tested here.
