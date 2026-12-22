# Gold 5pm ladder backtest (KXGOLDD)

Generated 2026-12-21T23:59+00:00. Days ['2026-03-24', '2026-12-17'], 474 decision points. PAXG basis median 1.0016574113626655. Flat $10 at the ask + fee.
Older = first half (before 2026-08-05), newer = second half.

## Current paper settings (vol x0.5, 8c edge, both sides, any lead)

- older 418 tr, +16.7%, t +3.6 | newer 472 tr, +4.5%, t +1.0 | all $+905, dd -327

## Grid: 2250 settings, 1210 with 60+ trades in each half, 821 positive in both

### Best 10 picked on OLDER days (then newer = the honest check)

- vol x1.0 +basis, 5c, yes+no, 0.05-0.9, 4h before: older 68 tr, +44.4%, t +1.8 | newer 126 tr, -23.5%, t -1.5 | all $-2, dd -375
- vol x0.75 +basis, 5c, yes+no, 0.05-0.75, 4h before: older 69 tr, +36.4%, t +2.7 | newer 106 tr, -6.1%, t -0.8 | all $+185, dd -253
- vol x1.0, 16c, yes+no, 0.05-0.75, all: older 75 tr, +32.4%, t +2.1 | newer 112 tr, -1.1%, t +0.1 | all $+235, dd -164
- vol x1.0, 16c, no, 0.05-0.75, all: older 75 tr, +32.4%, t +2.1 | newer 99 tr, -5.7%, t -0.1 | all $+189, dd -193
- vol x1.0, 16c, yes+no, 0.05-0.9, all: older 76 tr, +32.3%, t +2.2 | newer 113 tr, -1.9%, t +0.0 | all $+228, dd -164
- vol x1.0, 16c, no, 0.05-0.9, all: older 76 tr, +32.3%, t +2.2 | newer 99 tr, -5.7%, t -0.1 | all $+191, dd -193
- vol x1.0, 8c, yes+no, 0.05-0.75, 8h before: older 98 tr, +32.3%, t +2.8 | newer 96 tr, +8.3%, t +0.6 | all $+397, dd -100
- vol x0.75 +basis, 12c, no, 0.05-0.75, all: older 65 tr, +31.8%, t +3.8 | newer 132 tr, +4.2%, t +0.4 | all $+261, dd -135
- vol x1.0 +basis, 5c, no, 0.05-0.75, all: older 115 tr, +30.9%, t +2.0 | newer 219 tr, +5.7%, t +0.3 | all $+487, dd -218
- vol x1.0, 8c, no, 0.05-0.75, 8h before: older 97 tr, +30.9%, t +2.6 | newer 78 tr, +6.4%, t +0.6 | all $+351, dd -99

### Best 10 on the worse half (positive in both)

- vol x1.0, 3c, yes+no, 0.05-0.75, 24h before: older 105 tr, +30.2%, t +1.8 | newer 113 tr, +39.0%, t +1.7 | all $+773, dd -123
- vol x1.0, 3c, yes+no, 0.05-0.9, 24h before: older 112 tr, +29.1%, t +1.8 | newer 117 tr, +39.5%, t +1.8 | all $+801, dd -123
- vol x1.0, 3c, no, 0.05-0.75, 24h before: older 101 tr, +28.3%, t +1.5 | newer 87 tr, +32.1%, t +1.3 | all $+574, dd -123
- vol x1.0, 5c, yes+no, 0.05-0.75, 24h before: older 88 tr, +27.7%, t +1.6 | newer 85 tr, +40.0%, t +1.4 | all $+594, dd -123
- vol x1.0, 5c, no, 0.05-0.75, 24h before: older 86 tr, +27.5%, t +1.5 | newer 69 tr, +29.5%, t +1.2 | all $+447, dd -123
- vol x1.0, 5c, yes+no, 0.05-0.9, 24h before: older 93 tr, +25.7%, t +1.6 | newer 87 tr, +41.1%, t +1.6 | all $+608, dd -123
- vol x1.0, 3c, no, 0.05-0.9, 24h before: older 108 tr, +25.6%, t +1.4 | newer 91 tr, +29.4%, t +1.3 | all $+551, dd -123
- vol x1.0, 5c, no, 0.05-0.9, 24h before: older 90 tr, +24.5%, t +1.4 | newer 70 tr, +26.6%, t +1.2 | all $+411, dd -123
- vol x1.0 +basis, 8c, yes+no, 0.05-0.9, all: older 121 tr, +22.0%, t +2.3 | newer 226 tr, +15.7%, t +1.4 | all $+624, dd -165
- vol x0.75 +basis, 8c, no, 0.05-0.75, all: older 145 tr, +17.8%, t +3.0 | newer 205 tr, +15.6%, t +2.1 | all $+575, dd -157

### Side split at current settings by lead

- no, all: older 416 tr, +16.2%, t +3.5 | newer 405 tr, +6.4%, t +1.2 | all $+924, dd -288
- no, 36h before: older 33 tr, +26.9%, t +1.8 | newer 34 tr, -2.1%, t -0.1 | all $+80, dd -59
- no, 24h before: older 124 tr, +1.7%, t +0.3 | newer 123 tr, +4.0%, t +0.5 | all $+70, dd -103
- no, 8h before: older 129 tr, +17.5%, t +2.3 | newer 143 tr, +10.9%, t +1.3 | all $+379, dd -107
- no, 4h before: older 130 tr, +25.8%, t +2.8 | newer 105 tr, +5.7%, t +0.6 | all $+395, dd -73
- yes, all: older 235 tr, +0.1%, t -0.4 | newer 267 tr, -2.9%, t -0.7 | all $-73, dd -247
- yes, 36h before: older 17 tr, +15.8%, t +0.9 | newer 17 tr, +10.7%, t +0.8 | all $+44, dd -19
- yes, 24h before: older 87 tr, -6.9%, t -1.2 | newer 86 tr, -5.9%, t -0.7 | all $-108, dd -145
- yes, 8h before: older 90 tr, +2.8%, t +0.3 | newer 108 tr, -5.9%, t -0.9 | all $-38, dd -90
- yes, 4h before: older 41 tr, +2.9%, t +0.1 | newer 56 tr, +3.2%, t +0.3 | all $+29, dd -83

## No-model price bands (buy the side priced in the band, spread <= 5c)

- no 0.6-0.75 4h before: older 54 tr, +16.3%, t +2.0 | newer 53 tr, +4.2%, t +0.9 | all $+109, dd -41
- no 0.8-0.9 36h before: older 26 tr, +11.1%, t +2.4 | newer 32 tr, +3.8%, t +0.5 | all $+40, dd -29
- no 0.88-0.93 36h before: older 18 tr, +8.8%, t +25.5 | newer 26 tr, +5.1%, t +0.3 | all $+27, dd -9
- no 0.6-0.75 8h before: older 95 tr, +14.0%, t +1.8 | newer 109 tr, -1.1%, t +0.3 | all $+120, dd -95
- no 0.75-0.88 36h before: older 25 tr, +13.5%, t +2.9 | newer 32 tr, -1.5%, t -0.1 | all $+28, dd -39
- no 0.93-0.96 36h before: older 18 tr, +4.3%, t +28.5 | newer 24 tr, +4.7%, t +30.6 | all $+18, dd 0
- no 0.6-0.75 36h before: older 24 tr, +23.2%, t +2.1 | newer 30 tr, -10.4%, t -0.4 | all $+23, dd -51
- no 0.8-0.9 8h before: older 102 tr, +5.8%, t +1.1 | newer 107 tr, +1.7%, t +0.5 | all $+75, dd -72
- yes 0.88-0.93 4h before: older 55 tr, +5.1%, t +2.6 | newer 56 tr, +1.8%, t +0.3 | all $+36, dd -21
- no 0.75-0.88 8h before: older 106 tr, +6.2%, t +1.2 | newer 110 tr, +0.6%, t +0.3 | all $+70, dd -96
- no 0.88-0.93 8h before: older 78 tr, +5.5%, t +1.6 | newer 95 tr, +0.3%, t +0.4 | all $+44, dd -33
- no 0.96-0.99 36h before: older 28 tr, +1.6%, t +7.9 | newer 29 tr, +1.5%, t +9.4 | all $+9, dd 0

## Current settings by month and by side/strike type (trades, $, per $)

- month 2026-03: 9 tr, $+1, +1.6%
- month 2026-04: 78 tr, $+189, +24.4%
- month 2026-05: 84 tr, $-36, -4.4%
- month 2026-06: 118 tr, $+425, +36.3%
- month 2026-07: 116 tr, $+90, +7.8%
- month 2026-08: 106 tr, $-108, -10.3%
- month 2026-09: 102 tr, $-47, -4.6%
- month 2026-10: 109 tr, $+199, +18.6%
- month 2026-11: 98 tr, $+173, +17.7%
- month 2026-12: 70 tr, $+17, +2.3%
- no on greater: 732 tr, $+908, +12.5%
- yes on greater: 158 tr, $-3, -0.2%
