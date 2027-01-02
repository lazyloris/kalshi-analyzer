# Be the house on combos (paper)

3425 combos with every leg priced; 481 won. Rules and pass bar are in `kalshi_analyzer/backtest/combo_house.py`. Fees left out.

## All combos

| Markup | Trades we'd win | Premium | Paid out | Seller per $ at risk | t (by day) | 1st half | 2nd half | Pass? |
|---|---|---|---|---|---|---|---|---|
| 0% | 2236 | $79,838 | $64,211 | +0.9% | -0.7 | +0.1% | +1.6% | FAIL |
| 2% | 1741 | $49,290 | $40,205 | +0.6% | -0.9 | -0.1% | +1.1% | FAIL |
| 5% | 1283 | $32,817 | $26,418 | +0.5% | -1.4 | -0.4% | +1.2% | FAIL |
| 10% | 1006 | $20,870 | $13,958 | +0.6% | -1.5 | -0.2% | +1.2% | FAIL |

## Legs in different games

| Markup | Trades we'd win | Premium | Paid out | Seller per $ at risk | t (by day) | 1st half | 2nd half | Pass? |
|---|---|---|---|---|---|---|---|---|
| 0% | 1212 | $47,752 | $38,234 | +0.8% | 1.2 | +0.4% | +1.1% | FAIL |
| 2% | 793 | $23,360 | $20,602 | +0.3% | 0.9 | -0.0% | +0.4% | FAIL |
| 5% | 444 | $9,324 | $8,216 | +0.1% | 0.3 | -0.4% | +0.5% | FAIL |
| 10% | 266 | $3,307 | $3,671 | -0.1% | 1.5 | -0.6% | +0.3% | FAIL |

## One game

| Markup | Trades we'd win | Premium | Paid out | Seller per $ at risk | t (by day) | 1st half | 2nd half | Pass? |
|---|---|---|---|---|---|---|---|---|
| 0% | 675 | $22,429 | $15,096 | +2.5% | -2.2 | +1.1% | +3.3% | FAIL |
| 2% | 624 | $16,511 | $8,757 | +2.7% | -1.6 | +1.1% | +3.5% | FAIL |
| 5% | 564 | $14,854 | $7,919 | +2.4% | -1.6 | +0.1% | +3.7% | FAIL |
| 10% | 510 | $14,133 | $7,127 | +2.5% | -2.2 | +0.1% | +3.8% | FAIL |

