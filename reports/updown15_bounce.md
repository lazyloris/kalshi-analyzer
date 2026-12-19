# 15-minute up/down: buy the bounce, sell early (2026-12-19)

Rules: top of kalshi_analyzer/backtest/updown15_bounce.py.

Search days 2026-06-02 .. before 2026-11-09; held-out test 2026-11-09 .. 2026-12-19.

## Judged rule

Picked on search days: **CHASE: side rose 20c+ in 2 min, sell at 2.0x** (search: 8381 trades, -4.7%, t -3.7)

- Held-out: 2175 trades, win 51.6%, **-2.3%** per $, t -1.05, halves $-395 / $-110
- **Verdict: FAIL** (bar: 100+ trades, +2%/$, t >= 2.5, both halves up)

## All rules (context)

| Rule | Search trades | Search ret | Search t | Test trades | Test win | Test ret | Test t |
|---|---|---|---|---|---|---|---|
| CHASE: side rose 10c+ in 2 min, sell at 1.5x | 18542 | -8.9% | -11.7 | 4880 | 56% | -6.0% | -4.0 |
| CHASE: side rose 10c+ in 2 min, sell at 2.0x | 18542 | -7.3% | -8.1 | 4880 | 49% | -3.9% | -2.1 |
| CHASE: side rose 15c+ in 2 min, sell at 1.5x | 13486 | -7.1% | -7.7 | 3586 | 58% | -4.0% | -2.4 |
| CHASE: side rose 15c+ in 2 min, sell at 2.0x | 13486 | -5.3% | -5.1 | 3586 | 51% | -1.7% | -0.8 |
| CHASE: side rose 20c+ in 2 min, sell at 1.5x | 8381 | -6.1% | -5.6 | 2175 | 58% | -3.7% | -2.1 |
| CHASE: side rose 20c+ in 2 min, sell at 2.0x | 8381 | -4.7% | -3.7 | 2175 | 52% | -2.3% | -1.0 |
| DIP: side fell 10c+ in 2 min, sell at 1.5x | 28796 | -12.4% | -17.6 | 7189 | 52% | -10.2% | -7.5 |
| DIP: side fell 10c+ in 2 min, sell at 2.0x | 28796 | -11.1% | -13.3 | 7189 | 42% | -9.0% | -5.6 |
| DIP: side fell 15c+ in 2 min, sell at 1.5x | 26638 | -12.5% | -16.7 | 6648 | 50% | -10.7% | -6.0 |
| DIP: side fell 15c+ in 2 min, sell at 2.0x | 26638 | -11.0% | -13.0 | 6648 | 40% | -9.8% | -4.6 |
| DIP: side fell 20c+ in 2 min, sell at 1.5x | 22094 | -11.4% | -13.4 | 5552 | 49% | -11.9% | -6.0 |
| DIP: side fell 20c+ in 2 min, sell at 2.0x | 22094 | -10.7% | -11.1 | 5552 | 39% | -10.3% | -4.5 |
