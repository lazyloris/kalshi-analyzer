# Resting-order shadow test (Crypto upside NO)

Each settled paper trade replayed as a resting order at 1 - YES ask (filled after 500 contracts trade at our price before 2h ahead of the close). Read-only: no orders, paper books unchanged. Backtest: +5.0%/$ maker vs +3.7% taker, 55% filled.

## Crypto upside NO v1 (failed)

- Paper trades replayed: 122; resting order would have filled 80 (65.6%)
- Resting orders: $-10.46, -1.4% per $, 7 losses
- Paper (taker) on all trades: $+2.23, +0.2% per $

## ★ Crypto upside NO (safer)

- Paper trades replayed: 0; resting order would have filled 0 (–)
- Resting orders: $+0.00, – per $, 0 losses
- Paper (taker) on all trades: $+0.00, – per $

## SOL/XRP upside NO (testing)

- Paper trades replayed: 28; resting order would have filled 5 (17.9%)
- Resting orders: $+4.24, +8.9% per $, 0 losses
- Paper (taker) on all trades: $+5.66, +2.1% per $

