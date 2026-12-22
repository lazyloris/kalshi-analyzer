# Crypto upside NO: one bet per coin per day

2025-04-01 to 2026-12-16, $10 taker bets. Rules fixed in `one_per_coin.py` before scoring.

**Verdict (one per coin, highest strike vs every strike): PASS**

- profit / worst drop higher: yes
- worst single day smaller: yes
- profit per $ within 0.5 points: yes

| Plan | Trades | Losses | Days with 2+ losses | Profit | Per $ | Worst drop | Worst day | Profit / worst drop | 1st half | 2nd half |
|---|---|---|---|---|---|---|---|---|---|---|
| Every qualifying strike (paper test) | 878 | 17 | 3 | +$304.70 | +3.6% | +$44.99 | −$29.23 | 6.77 | +$94.16 | +$210.54 |
| One per coin per day, highest strike | 549 | 5 | 0 | +$200.48 | +3.8% | +$15.07 | −$9.97 | 13.3 | +$88.93 | +$111.55 |
| One per coin per day, lowest strike | 549 | 13 | 0 | +$224.35 | +4.3% | +$28.82 | −$9.97 | 7.78 | +$82.89 | +$141.46 |
| Max 3 a day, nearest first (live cap) | 805 | 17 | 3 | +$281.38 | +3.6% | +$44.99 | −$29.23 | 6.25 | +$90.87 | +$190.51 |
