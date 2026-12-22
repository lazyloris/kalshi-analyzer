# 15-minute crypto up/down test (2026-12-19)

Pre-registered rules: see the top of kalshi_analyzer/backtest/updown15.py.

Judged entry: 1 min after open. Days 2026-06-01 .. 2026-12-19. Train 22597 windows (to 2026-09-30), pick 7558 (to 2026-11-09), held-out test 7588.

Up rate: train 0.499, test 0.483. Avg spread at entry 1.2c.


## Step 1: pick the model and edge on the middle 20% (not the test)

| Model | Brier (lower=better) | Edge | Trades | Return per $ | t (by day) |
|---|---|---|---|---|---|
| Kalshi mid only | 0.2338 | 2c | 0 | +0.0% | 0.0 |
| Kalshi mid only | 0.2338 | 4c | 0 | +0.0% | 0.0 |
| Kalshi mid only | 0.2338 | 6c | 0 | +0.0% | 0.0 |
| Kalshi mid only | 0.2338 | 8c | 0 | +0.0% | 0.0 |
| Logistic regression | 0.2350 | 2c | 1135 | -7.0% | -2.1 |
| Logistic regression | 0.2350 | 4c | 249 | -8.7% | -1.3 |
| Logistic regression | 0.2350 | 6c | 27 | -15.0% | -0.7 |
| Logistic regression | 0.2350 | 8c | 3 | +10.9% | 0.2 |
| Pattern model (trees) | 0.2348 | 2c | 2185 | -2.1% | -0.8 |
| Pattern model (trees) | 0.2348 | 4c | 982 | -1.3% | -0.3 |
| Pattern model (trees) | 0.2348 | 6c | 386 | -1.8% | -0.3 |
| Pattern model (trees) | 0.2348 | 8c | 153 | +5.8% | 0.5 |
| Pattern model, charts only (no Kalshi price) | 0.2355 | 2c | 2957 | -2.9% | -1.2 |
| Pattern model, charts only (no Kalshi price) | 0.2355 | 4c | 1620 | -2.6% | -0.8 |
| Pattern model, charts only (no Kalshi price) | 0.2355 | 6c | 769 | -1.7% | -0.4 |
| Pattern model, charts only (no Kalshi price) | 0.2355 | 8c | 353 | -5.8% | -0.9 |

Picked: **Pattern model (trees)**, minimum edge 8c.


## Step 2: held-out test (scored once)

- Trades: 201 (159 up / 42 down), win rate 49.8%
- Return per $: **+2.0%** after fees, P&L $+40.48 at $10 a bet, t (by day) 0.21
- Halves: $+142.29 / $-101.81
- Brier: model 0.2336 vs Kalshi mid 0.2319
- **Verdict: FAIL** (bar: 150+ trades, +2%/$, t >= 2.5, both halves up, Brier beats Kalshi)


## Context (not judged)

All models on the held-out test, every edge level:

| Model | Brier | Edge | Trades | Win | Return per $ | t |
|---|---|---|---|---|---|---|
| Kalshi mid only | 0.2319 | 2c | 0 | 0% | +0.0% | 0.0 |
| Kalshi mid only | 0.2319 | 4c | 0 | 0% | +0.0% | 0.0 |
| Kalshi mid only | 0.2319 | 6c | 0 | 0% | +0.0% | 0.0 |
| Kalshi mid only | 0.2319 | 8c | 0 | 0% | +0.0% | 0.0 |
| Logistic regression | 0.2328 | 2c | 1117 | 55% | -0.2% | -0.1 |
| Logistic regression | 0.2328 | 4c | 209 | 57% | +0.7% | 0.1 |
| Logistic regression | 0.2328 | 6c | 14 | 57% | -0.6% | -0.0 |
| Logistic regression | 0.2328 | 8c | 2 | 0% | -103.0% | 0.0 |
| Pattern model (trees) | 0.2336 | 2c | 2283 | 51% | -3.9% | -1.7 |
| Pattern model (trees) | 0.2336 | 4c | 1031 | 52% | +0.0% | 0.0 |
| Pattern model (trees) | 0.2336 | 6c | 466 | 47% | -4.4% | -0.8 |
| Pattern model (trees) | 0.2336 | 8c | 201 | 50% | +2.0% | 0.2 |
| Pattern model, charts only (no Kalshi price) | 0.2338 | 2c | 2868 | 49% | -4.9% | -2.1 |
| Pattern model, charts only (no Kalshi price) | 0.2338 | 4c | 1446 | 49% | -2.2% | -0.8 |
| Pattern model, charts only (no Kalshi price) | 0.2338 | 6c | 637 | 48% | -0.1% | -0.0 |
| Pattern model, charts only (no Kalshi price) | 0.2338 | 8c | 275 | 48% | +5.5% | 0.6 |

Simple chart rules on the held-out test (buy every window at the ask):

| Rule | Called direction right | Trades | Return per $ |
|---|---|---|---|
| Follow the last 15m move | 52.3% | 7588 | -6.7% |
| Follow the last 1h move | 51.5% | 7588 | -4.2% |
| Fade the last 15m move | 47.7% | 7588 | -2.3% |

Entry 5 min after open (trained the same way, test period):

| Model | Brier | Edge 4c trades | Return per $ | t |
|---|---|---|---|---|
| Kalshi mid only | 0.1902 | 0 | +0.0% | 0.0 |
| Logistic regression | 0.1914 | 493 | -7.1% | -2.1 |
| Pattern model (trees) | 0.1917 | 888 | -1.2% | -0.2 |
| Pattern model, charts only (no Kalshi price) | 0.1929 | 1761 | -6.3% | -1.3 |

Entry 10 min after open (trained the same way, test period):

| Model | Brier | Edge 4c trades | Return per $ | t |
|---|---|---|---|---|
| Kalshi mid only | 0.1237 | 0 | +0.0% | 0.0 |
| Logistic regression | 0.1255 | 896 | -3.4% | -0.6 |
| Pattern model (trees) | 0.1245 | 553 | -1.6% | -0.2 |
| Pattern model, charts only (no Kalshi price) | 0.1269 | 1683 | -6.4% | -1.7 |

KXBTC15M alone (picked model, test): 110 trades, +13.8%, t 1.0

KXETH15M alone (picked model, test): 91 trades, -12.2%, t -1.1

What the tree model leaned on (test, Brier gain): kalshi_mid 224.2, dist_strike 10.1, move15 5.8, move240 1.5, 1h_2_body 1.4, hour_sin 1.1, pos4h 0.7, 1h_3_body 0.7
