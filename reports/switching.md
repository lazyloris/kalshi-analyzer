# Switching between strategies (2025-04-01 to 2026-12-15, 624 days)

Owner idea 12-20: ride the winning strategy until it loses, then switch while it cools down. Flat $10 per trade, taker prices and fees. Rules and pass bar fixed in code before scoring.

**Verdict (switch, 7-day cooldown vs Crypto upside NO alone): FAIL**

- more profit per $: yes
- worst drop no bigger: no
- first half at least as good: yes
- second half at least as good: no

| Plan | Trades | Losses | Profit | Per $ | Worst drop | 1st half | 2nd half | Trades by strategy |
|---|---|---|---|---|---|---|---|---|
| Stick with Crypto upside NO | 875 | 16 | $313.31 | +3.7% | $44.99 | $18.52 | $294.79 | upside 875 |
| Switch to the winner, 3-day cooldown | 777 | 33 | $306.57 | +4.1% | $59.83 | $45.02 | $261.55 | upside 581, btc_fav 120, btc_model 55, eth_model 21 |
| Switch to the winner, 7-day cooldown | 798 | 26 | $346.97 | +4.5% | $61.52 | $56.27 | $290.70 | upside 638, btc_fav 108, btc_model 43, eth_model 9 |
| Switch to the winner, 14-day cooldown | 779 | 25 | $353.15 | +4.7% | $61.37 | $56.27 | $296.88 | upside 614, btc_fav 107, btc_model 43, eth_model 15 |
| Upside first, others during its 3-day cooldown | 855 | 18 | $319.08 | +3.9% | $51.93 | $12.67 | $306.41 | upside 814, btc_fav 39, btc_model 2 |
| Upside first, others during its 7-day cooldown | 837 | 23 | $296.92 | +3.7% | $59.86 | $3.38 | $293.54 | upside 753, btc_fav 65, btc_model 12, eth_model 7 |
| Upside first, others during its 14-day cooldown | 796 | 22 | $314.74 | +4.1% | $49.92 | $5.75 | $308.99 | upside 686, btc_fav 87, btc_model 14, eth_model 9 |
| All strategies side by side | 3016 | 344 | $944.67 | +3.2% | $144.40 | $-37.03 | $981.70 | btc_model 878, upside 875, btc_fav 698, eth_model 565 |

Each strategy alone over the same days:

| Strategy | Trades | Losses | Profit | Per $ | Worst drop |
|---|---|---|---|---|---|
| upside | 875 | 16 | $313.31 | +3.7% | $44.99 |
| btc_fav | 698 | 50 | $408.67 | +6.1% | $68.18 |
| btc_model | 878 | 168 | $236.73 | +2.8% | $125.30 |
| eth_model | 565 | 110 | $-14.04 | -0.2% | $108.35 |
