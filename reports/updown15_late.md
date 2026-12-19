# 15-minute up/down: late-window favorites x trend (2026-12-19)

Rules: top of kalshi_analyzer/backtest/updown15_late.py.

Search days 2026-06-01 .. before 2026-11-09; held-out test 2026-11-09 .. 2026-12-19.

## Judged cell

Picked on search days: **7 min in (8 left), fav 70-80c, 1h trend against, buy favorite** (search: 2688 trades, +2.3%, t 1.9)

- Held-out: 723 trades, win 73.4%, **-4.6%** per $, t -1.91, halves $-257 / $-77
- **Verdict: FAIL** (bar: 100+ trades, +2%/$, t >= 2.5, both halves up)

## Whole grid (context only; with 96 cells a few will look good by luck)

Win% vs price: a fair price means win% is about equal to the average price paid.

| Minute (left) | Fav band | 1h trend | Buy | Search trades | Search ret | Test trades | Test win | Test ret | Test t |
|---|---|---|---|---|---|---|---|---|---|
| 3 (12) | 60-70c | against | favorite | 4711 | +0.2% | 1182 | 65% | -2.3% | -1.0 |
| 3 (12) | 60-70c | agrees | favorite | 5468 | -2.9% | 1371 | 64% | -3.5% | -1.5 |
| 3 (12) | 70-80c | against | favorite | 2829 | +1.2% | 736 | 74% | -3.1% | -1.2 |
| 3 (12) | 70-80c | agrees | favorite | 3869 | -1.1% | 969 | 75% | -1.7% | -1.3 |
| 3 (12) | 80-90c | against | favorite | 1103 | +1.6% | 287 | 84% | -2.5% | -0.9 |
| 3 (12) | 80-90c | agrees | favorite | 2263 | -1.0% | 605 | 84% | -2.6% | -1.4 |
| 3 (12) | 90-97c | against | favorite | 108 | +0.9% | 38 | 89% | -3.7% | -0.6 |
| 3 (12) | 90-97c | agrees | favorite | 447 | -0.2% | 138 | 90% | -3.7% | -1.2 |
| 5 (10) | 60-70c | against | favorite | 3738 | -1.1% | 996 | 66% | -1.4% | -0.6 |
| 5 (10) | 60-70c | agrees | favorite | 4497 | -3.9% | 1150 | 63% | -5.2% | -2.5 |
| 5 (10) | 70-80c | against | favorite | 2974 | -0.6% | 704 | 76% | -1.3% | -0.5 |
| 5 (10) | 70-80c | agrees | favorite | 4096 | -1.8% | 982 | 75% | -2.8% | -1.6 |
| 5 (10) | 80-90c | against | favorite | 2046 | +1.1% | 478 | 81% | -6.3% | -2.3 |
| 5 (10) | 80-90c | agrees | favorite | 3726 | -0.7% | 888 | 86% | -0.5% | -0.3 |
| 5 (10) | 90-97c | against | favorite | 525 | +2.1% | 137 | 96% | +2.4% | 1.3 |
| 5 (10) | 90-97c | agrees | favorite | 1713 | +0.6% | 450 | 93% | -0.5% | -0.5 |
| 7 (8) | 60-70c | against | favorite | 2887 | -2.9% | 741 | 66% | -1.8% | -0.5 |
| 7 (8) | 60-70c | agrees | favorite | 3521 | -4.5% | 862 | 65% | -1.8% | -0.6 |
| 7 (8) | 70-80c | against | favorite | 2688 | +2.3% | 723 | 73% | -4.6% | -1.9 |
| 7 (8) | 70-80c | agrees | favorite | 3548 | -0.4% | 933 | 74% | -4.1% | -2.1 |
| 7 (8) | 80-90c | against | favorite | 2631 | +0.6% | 611 | 87% | +0.7% | 0.4 |
| 7 (8) | 80-90c | agrees | favorite | 4243 | +0.1% | 1000 | 86% | -0.5% | -0.3 |
| 7 (8) | 90-97c | against | favorite | 1408 | +1.1% | 297 | 94% | -0.1% | -0.1 |
| 7 (8) | 90-97c | agrees | favorite | 3574 | +0.6% | 829 | 94% | -0.2% | -0.2 |
| 10 (5) | 60-70c | against | favorite | 1828 | -3.7% | 481 | 62% | -8.0% | -2.0 |
| 10 (5) | 60-70c | agrees | favorite | 2096 | -2.8% | 553 | 63% | -6.6% | -1.8 |
| 10 (5) | 70-80c | against | favorite | 1900 | -1.3% | 518 | 75% | -2.8% | -0.9 |
| 10 (5) | 70-80c | agrees | favorite | 2409 | -0.6% | 655 | 77% | +0.1% | 0.1 |
| 10 (5) | 80-90c | against | favorite | 2349 | -0.6% | 586 | 85% | -1.9% | -1.1 |
| 10 (5) | 80-90c | agrees | favorite | 3421 | -2.0% | 908 | 83% | -3.9% | -2.3 |
| 10 (5) | 90-97c | against | favorite | 2631 | +0.5% | 497 | 96% | +1.7% | 1.9 |
| 10 (5) | 90-97c | agrees | favorite | 5071 | -0.2% | 1046 | 94% | -0.8% | -0.8 |
| 12 (3) | 60-70c | against | favorite | 1231 | -5.7% | 307 | 64% | -3.4% | -0.7 |
| 12 (3) | 60-70c | agrees | favorite | 1404 | -0.4% | 360 | 62% | -7.1% | -1.6 |
| 12 (3) | 70-80c | against | favorite | 1167 | -5.1% | 332 | 73% | -4.4% | -1.3 |
| 12 (3) | 70-80c | agrees | favorite | 1543 | -4.2% | 426 | 73% | -5.7% | -2.2 |
| 12 (3) | 80-90c | against | favorite | 1694 | -3.7% | 452 | 86% | -1.2% | -0.6 |
| 12 (3) | 80-90c | agrees | favorite | 2284 | -2.5% | 617 | 87% | +0.1% | 0.1 |
| 12 (3) | 90-97c | against | favorite | 2481 | +0.4% | 568 | 95% | +0.4% | 0.4 |
| 12 (3) | 90-97c | agrees | favorite | 3752 | -0.5% | 897 | 95% | +0.2% | 0.3 |
| 13 (2) | 60-70c | against | favorite | 846 | -4.1% | 245 | 68% | +2.6% | 0.6 |
| 13 (2) | 60-70c | agrees | favorite | 893 | -0.4% | 253 | 69% | +2.4% | 0.5 |
| 13 (2) | 70-80c | against | favorite | 920 | -3.5% | 237 | 76% | -1.1% | -0.3 |
| 13 (2) | 70-80c | agrees | favorite | 1081 | -4.0% | 298 | 72% | -6.6% | -1.9 |
| 13 (2) | 80-90c | against | favorite | 1206 | -3.6% | 344 | 84% | -2.7% | -0.9 |
| 13 (2) | 80-90c | agrees | favorite | 1596 | -2.4% | 383 | 83% | -4.4% | -1.8 |
| 13 (2) | 90-97c | against | favorite | 1975 | -2.2% | 484 | 94% | -1.0% | -0.9 |
| 13 (2) | 90-97c | agrees | favorite | 2775 | -0.9% | 704 | 94% | -0.2% | -0.3 |
| 3 (12) | 60-70c | against | underdog | 4711 | -12.8% | 1182 | 35% | -8.1% | -1.9 |
| 3 (12) | 60-70c | agrees | underdog | 5468 | -7.2% | 1371 | 36% | -5.5% | -1.3 |
| 3 (12) | 70-80c | against | underdog | 2829 | -18.0% | 736 | 26% | -6.2% | -0.9 |
| 3 (12) | 70-80c | agrees | underdog | 3869 | -11.5% | 969 | 25% | -12.0% | -2.9 |
| 3 (12) | 80-90c | against | underdog | 1103 | -26.2% | 287 | 16% | -7.3% | -0.5 |
| 3 (12) | 80-90c | agrees | underdog | 2263 | -14.9% | 605 | 16% | -5.1% | -0.5 |
| 3 (12) | 90-97c | against | underdog | 108 | -27.4% | 38 | 11% | +16.4% | 0.2 |
| 3 (12) | 90-97c | agrees | underdog | 447 | -12.0% | 138 | 10% | +44.7% | 1.0 |
| 5 (10) | 60-70c | against | underdog | 3738 | -10.4% | 996 | 34% | -8.7% | -1.9 |
| 5 (10) | 60-70c | agrees | underdog | 4497 | -5.0% | 1150 | 37% | -2.8% | -0.7 |
| 5 (10) | 70-80c | against | underdog | 2974 | -13.3% | 704 | 24% | -11.9% | -1.6 |
| 5 (10) | 70-80c | agrees | underdog | 4096 | -9.7% | 982 | 25% | -6.7% | -1.2 |
| 5 (10) | 80-90c | against | underdog | 2046 | -25.3% | 478 | 19% | +15.7% | 1.1 |
| 5 (10) | 80-90c | agrees | underdog | 3726 | -16.5% | 888 | 14% | -19.1% | -2.1 |
| 5 (10) | 90-97c | against | underdog | 525 | -39.3% | 137 | 4% | -47.3% | -2.0 |
| 5 (10) | 90-97c | agrees | underdog | 1713 | -23.5% | 450 | 7% | -14.4% | -1.1 |
| 7 (8) | 60-70c | against | underdog | 2887 | -7.5% | 741 | 34% | -9.4% | -1.6 |
| 7 (8) | 60-70c | agrees | underdog | 3521 | -4.6% | 862 | 35% | -8.2% | -1.5 |
| 7 (8) | 70-80c | against | underdog | 2688 | -22.0% | 723 | 27% | -2.0% | -0.3 |
| 7 (8) | 70-80c | agrees | underdog | 3548 | -14.1% | 933 | 26% | -3.1% | -0.5 |
| 7 (8) | 80-90c | against | underdog | 2631 | -21.8% | 611 | 13% | -22.3% | -2.0 |
| 7 (8) | 80-90c | agrees | underdog | 4243 | -20.1% | 1000 | 14% | -20.5% | -2.8 |
| 7 (8) | 90-97c | against | underdog | 1408 | -36.2% | 297 | 6% | -20.9% | -1.1 |
| 7 (8) | 90-97c | agrees | underdog | 3574 | -30.5% | 829 | 6% | -14.1% | -1.0 |
| 10 (5) | 60-70c | against | underdog | 1828 | -6.0% | 481 | 38% | +2.7% | 0.4 |
| 10 (5) | 60-70c | agrees | underdog | 2096 | -7.5% | 553 | 37% | -1.7% | -0.3 |
| 10 (5) | 70-80c | against | underdog | 1900 | -11.7% | 518 | 25% | -7.2% | -0.8 |
| 10 (5) | 70-80c | agrees | underdog | 2409 | -13.9% | 655 | 23% | -15.9% | -2.6 |
| 10 (5) | 80-90c | against | underdog | 2349 | -15.3% | 586 | 15% | -5.8% | -0.6 |
| 10 (5) | 80-90c | agrees | underdog | 3421 | -7.7% | 908 | 17% | +1.1% | 0.1 |
| 10 (5) | 90-97c | against | underdog | 2631 | -27.0% | 497 | 4% | -34.9% | -2.3 |
| 10 (5) | 90-97c | agrees | underdog | 5071 | -14.8% | 1046 | 6% | -7.3% | -0.5 |
| 12 (3) | 60-70c | against | underdog | 1231 | -2.3% | 307 | 36% | -6.7% | -0.8 |
| 12 (3) | 60-70c | agrees | underdog | 1404 | -11.3% | 360 | 38% | +1.3% | 0.2 |
| 12 (3) | 70-80c | against | underdog | 1167 | -0.9% | 332 | 27% | -1.3% | -0.1 |
| 12 (3) | 70-80c | agrees | underdog | 1543 | -4.2% | 426 | 27% | +2.5% | 0.3 |
| 12 (3) | 80-90c | against | underdog | 1694 | -0.3% | 452 | 14% | -9.2% | -0.7 |
| 12 (3) | 80-90c | agrees | underdog | 2284 | -6.9% | 617 | 13% | -21.0% | -2.7 |
| 12 (3) | 90-97c | against | underdog | 2481 | -29.9% | 568 | 5% | -14.1% | -0.8 |
| 12 (3) | 90-97c | agrees | underdog | 3752 | -12.6% | 897 | 5% | -15.0% | -1.0 |
| 13 (2) | 60-70c | against | underdog | 846 | -5.7% | 245 | 32% | -15.5% | -2.0 |
| 13 (2) | 60-70c | agrees | underdog | 893 | -12.8% | 253 | 31% | -19.1% | -2.1 |
| 13 (2) | 70-80c | against | underdog | 920 | -5.6% | 237 | 24% | -11.9% | -1.1 |
| 13 (2) | 70-80c | agrees | underdog | 1081 | -4.5% | 298 | 28% | +4.8% | 0.5 |
| 13 (2) | 80-90c | against | underdog | 1206 | -1.2% | 344 | 16% | -1.5% | -0.1 |
| 13 (2) | 80-90c | agrees | underdog | 1596 | -4.8% | 383 | 17% | +6.3% | 0.5 |
| 13 (2) | 90-97c | against | underdog | 1975 | +10.9% | 484 | 6% | -11.4% | -0.7 |
| 13 (2) | 90-97c | agrees | underdog | 2775 | -12.0% | 704 | 6% | -8.2% | -0.5 |

Pooled over all minutes and bands, held-out days:

- 1h trend against, buy favorite: 11981 trades, win 77.1%, -2.0%, t -1.9
- 1h trend against, buy underdog: 11981 trades, win 22.9%, -9.2%, t -2.2
- 1h trend agrees, buy favorite: 17277 trades, win 79.1%, -2.3%, t -3.1
- 1h trend agrees, buy underdog: 17277 trades, win 20.9%, -8.2%, t -2.5
