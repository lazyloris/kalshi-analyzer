# 15-minute up/down: neural network (2026-12-19)

Rules: top of kalshi_analyzer/backtest/updown15_nn.py.

Train 22597 windows (to 2026-09-30), pick 7558 (to 2026-11-09), held-out test 7588 (to 2026-12-19).

## Step 1: pick on the middle 20%

| Model | Brier | Edge | Trades | Return per $ | t |
|---|---|---|---|---|---|
| Kalshi mid only | 0.2338 | 2c | 0 | +0.0% | 0.0 |
| Kalshi mid only | 0.2338 | 4c | 0 | +0.0% | 0.0 |
| Kalshi mid only | 0.2338 | 6c | 0 | +0.0% | 0.0 |
| Kalshi mid only | 0.2338 | 8c | 0 | +0.0% | 0.0 |
| Neural net (charts + Kalshi price) | 0.3128 | 2c | 6923 | -6.1% | -4.0 |
| Neural net (charts + Kalshi price) | 0.3128 | 4c | 6618 | -6.0% | -3.9 |
| Neural net (charts + Kalshi price) | 0.3128 | 6c | 6344 | -5.8% | -3.5 |
| Neural net (charts + Kalshi price) | 0.3128 | 8c | 6035 | -6.5% | -3.8 |
| Neural net (charts only) | 0.2483 | 2c | 5507 | -3.9% | -2.6 |
| Neural net (charts only) | 0.2483 | 4c | 4606 | -4.1% | -2.7 |
| Neural net (charts only) | 0.2483 | 6c | 3757 | -3.5% | -2.1 |
| Neural net (charts only) | 0.2483 | 8c | 3021 | -3.1% | -1.6 |

Picked: **Neural net (charts only)**, edge 8c.

## Step 2: held-out test (scored once)

- Trades: 2986, win 51.0%, **-3.7%** per $, P&L $-1096.28, t -1.98
- Halves: $-253.26 / $-843.02
- Brier: net 0.2450 vs Kalshi 0.2319
- **Verdict: FAIL**

## Context: all on the held-out test

| Model | Brier | Edge | Trades | Win | Return per $ | t |
|---|---|---|---|---|---|---|
| Kalshi mid only | 0.2319 | 2c | 0 | 0% | +0.0% | 0.0 |
| Kalshi mid only | 0.2319 | 4c | 0 | 0% | +0.0% | 0.0 |
| Kalshi mid only | 0.2319 | 6c | 0 | 0% | +0.0% | 0.0 |
| Kalshi mid only | 0.2319 | 8c | 0 | 0% | +0.0% | 0.0 |
| Neural net (charts + Kalshi price) | 0.3049 | 2c | 6954 | 53% | -4.5% | -3.1 |
| Neural net (charts + Kalshi price) | 0.3049 | 4c | 6659 | 53% | -4.3% | -2.9 |
| Neural net (charts + Kalshi price) | 0.3049 | 6c | 6338 | 53% | -4.4% | -2.9 |
| Neural net (charts + Kalshi price) | 0.3049 | 8c | 6021 | 53% | -4.4% | -3.0 |
| Neural net (charts only) | 0.2450 | 2c | 5588 | 52% | -3.0% | -2.2 |
| Neural net (charts only) | 0.2450 | 4c | 4658 | 52% | -3.3% | -2.2 |
| Neural net (charts only) | 0.2450 | 6c | 3768 | 51% | -4.3% | -2.6 |
| Neural net (charts only) | 0.2450 | 8c | 2986 | 51% | -3.7% | -2.0 |

Entry 5 min after open, held-out: Kalshi mid only: Brier 0.1902, 4c edge +0.0% (0 tr); Neural net (charts + Kalshi price): Brier 0.2003, 4c edge -5.3% (3941 tr); Neural net (charts only): Brier 0.1996, 4c edge -6.6% (3888 tr)

Entry 10 min after open, held-out: Kalshi mid only: Brier 0.1237, 4c edge +0.0% (0 tr); Neural net (charts + Kalshi price): Brier 0.1314, 4c edge -10.6% (2949 tr); Neural net (charts only): Brier 0.1358, 4c edge -11.8% (3176 tr)
