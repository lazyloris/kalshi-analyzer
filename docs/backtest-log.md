# Backtest log

One entry per backtest run that led to a decision. Raw results for the latest run are in
`reports/backtest.md` and on the dashboard's Backtest page. Git history has every weekly run.

How to read the numbers: flat $10 per trade at the ask plus the Kalshi taker fee, held to
settlement. "Return per $" is P&L divided by money staked. A strategy counts only if it made
money in **both halves** of the period with 30+ trades.

---

## 2026-11-08: first backtest, v1 to v2

- **Data:** Mar 12 to Nov 7, 2026. Highs had 1,677 events, lows 1,685, Bitcoin 239 (5pm ET only, strikes within 4% of the price).
- **Entries tested:** highs at 8am on the day and 10am the day before. Lows at 8pm and 10am the day before. Bitcoin 8h and 4h before the close.
- **Forecasts:** Open-Meteo NBM runs made 1-2 days earlier. These are staler than live NWS forecasts, so the weather results lean pessimistic.

| Book | Best | Worst | Live v1 equivalent |
|---|---|---|---|
| Highs | Market favorite, +$8 / 2,208 trades (0%) | v2 calibrated, -24.8% | v1, -20.7% |
| Lows | Long-shot fade, +$135 / 2,489 (+0.6%, but lost in the 2nd half) | v1, -27.2% | v1, -27.2% |
| Bitcoin | Vol x0.5, +$360 / 711 (+5.2%, both halves, t=2.75) | Blend, -43.5% | v1, -29.8% |

**Findings**
- Weather markets are well calibrated, and our forecast model's accuracy score (Brier) is worse than the market's on every strategy. A sigma sweep (0.6x-1.5x) and a blend sweep (0-75% market weight) were all negative.
- NBM daily max/min from hourly values runs about 1.5-2F cold on highs and warm on lows. The learned bias absorbs this.
- Bitcoin YES long shots are overpriced and favorites are underpriced (a favorite-longshot bias). A lower volatility exploits that.
- Bug fixed during this run: a 1-hour look-ahead in Coinbase prices had inflated Bitcoin to +39%.

**Decision (v2):** weather books switch to the long-shot fade while forecasts keep being logged. Bitcoin and gold use vol x0.5. All books reset.

**Next ideas to test:** a fresher forecast source for weather (live NWS hourly plus same-day observations); Bitcoin vol x0.5 with the fade combined; a gold backtest; trending fade on settled history.

---

## 2026-11-08: market scanner, first run

- **Data:** the 115 most-traded series across 10 categories (Sports 76, Commodities 6, Economics 6, Weather 6, Financials 5, Science 5, Mentions 4, Politics 3, Elections 2, Entertainment 2). Sampled 10 recent events each (about 45 days), giving 27,569 price snapshots at 24h, 6h and 1h before close.
- **Arbitrage:** 0 real opportunities in 351 one-winner events. The first run showed 162, but those were false positives from ladders where several markets can win. Fixed by only using events Kalshi marks mutually exclusive.
- **Sports:** very well calibrated, so it's hard to beat on price alone. The fade was -1.3%, favorites -2.9%, and the price-correction rule -19.5% on the holdout.
- **Commodities (gold, oil):** the same pattern as Bitcoin. Mid-priced YES on price ranges wins less often than priced (25-35c contracts won about 17%), and favorites win more (94c+ won 100%). This points to markets overpricing big moves.
- **Entry timing:** buying favorites 24h out lost 4.8%. In the last hour it made +1.8% (90% range -0..+4). That's borderline and needs care, because the last hour can overlap with games already underway.
- **Price-correction rule (holdout):** failed in Sports. Too few trades elsewhere to judge.

**Decision:** no live change. Next, test the Bitcoin-style model (lognormal with reduced volatility) on other price markets: gold, WTI and Brent oil, Ethereum, and S&P 500 / Nasdaq daily ranges, with full history.

---

## 2026-11-09: other price markets (run 42569514706, main)

- **Data:** Mar 13 to Nov 8, 2026. Bitcoin and weather were re-run on the same history. Ethereum (KXETHD, 5pm events only, Coinbase prices) had 235 events.
- **Yahoo blocked us:** gold, silver, WTI, Brent, natural gas, S&P 500 and Nasdaq all got HTTP 429 (Too Many Requests) from Yahoo on GitHub's servers, so they have no results yet. The options-implied indexes on Yahoo (VIX, OVX, GVZ) are affected too. A data source that allows automated access is needed.
- **Ethereum confirms the Bitcoin pattern:** vol x0.5 with a 5c edge made +$241 on 585 trades (+4.2%/$), and vol x0.5 made +3.7% on 494. Both were profitable in both halves. Full vol (v1) lost 15.8%. The vol sweep is positive from 0.3 to 0.75 and negative at 1.0.
- **Bitcoin (re-run):** vol x0.5 made +$363 on 707 trades (+5.3%), in both halves. Unchanged.
- **Weather:** still no strategy made money in both halves.
- The verdict line picked "Market favorite" (+7.5% on only 50 trades). The more trustworthy result is vol x0.5 with its 10x larger sample.

**Decision:** no live change yet. Next: an Ethereum paper book with vol x0.5 + 5c edge alongside Bitcoin, a replacement price source for commodities and indexes, and the options-implied check (PR #10).

---

## 2026-11-09: options check and extra signals (runs 42591766920 main, 42597467743 branch more-signals)

- **Options-implied volatility (Deribit DVOL) lost.** Bitcoin lost 29%/$ at 1.0x, and the sweep was only positive at 0.6x. Options price bigger moves than Kalshi does. Ethereum x0.85 showed +10.6% on 178 trades, but its neighbouring settings were around zero, so it's treated as noise.
- **Limit orders lost badly** (Bitcoin -11%, Ethereum -15%, weather fade -2%, weather favorite -12 to -19%). Fills only happen when the price moves against us (adverse selection). Keep paying the ask.
- **News days (CPI, jobs, Fed):** skipping them changed almost nothing.
- **Kalshi price-spike fade:** a big loser on crypto (-23%; crypto spikes carry real information), but positive on weather (highs +9.8% on 260 trades, t=1.1; lows +30.5% on 120, t=2.1). Small samples, to watch.
- **Helped on both Bitcoin and Ethereum:**
  - Time-of-day/weekend volatility: BTC +6.2% on 742 trades (t=3.5); its sweep is smooth from 0.5 to 0.75.
  - Skipping markets that just moved 15c+: BTC +7.5%, ETH +6.9%.
  - Trading against the last 24h move (BTC +8.3%, ETH +9.0%). Going with the trend was weak.
- **Combined:**
  - Time-of-day vol x0.5 + skip spikes: BTC +9.2% on 465 trades (t=4.5, last 60 days +4.4%); ETH +7.0% on 301 (t=2.7, last 60 days +8.8%).
  - Adding "against trend": BTC +12.7% on 234 (t=4.9); ETH +11.0% on 163 (t=3.5).
- **Caveat:** about 25 variants were tried on the same data, so part of this gain is selection luck. The only real test is live paper trading.
- The verdict now picks the highest t-stat strategy with 50+ trades that was profitable in both halves.

**Decision (proposed):** paper-trade "time-of-day vol x0.5 + skip spikes" on Bitcoin and Ethereum alongside the current vol x0.5 book, and compare weekly.

## 2026-11-09 — Older-data test (run 42602772002)

**Setup:** Bitcoin and Ethereum history pulled back to 2025-03 (about 600 days; Kalshi KXBTCD/KXETHD history starts around 2025-03-19). We picked strategies on 2026-03-13 onward, then scored them on the year before, which they had never seen.

**Result: the crypto edge did not hold.** On the older data:
- BTC time-of-day vol: -1.8% (775 trades).
- BTC tod + skip spikes: -3.1% (486).
- BTC combo_all: -3.7% (268).
- ETH tod: -1.8% (747).
- ETH combo_tod: -1.2% (469).
- ETH combo_all: -0.3% (259).
- Plain vol x0.5: -2.8% (BTC) and -4.9% (ETH).

Over the full 600 days, BTC tod is +2.1% and combo_all is +4.0%, but the first half lost money and all the profit came from the last 8 months. Weekend-only BTC was +4.1% older (141 trades) and +6.7% overall (230). It's small, and it came out of about 25 variants, so treat it as unproven. The model's Brier score is worse than the market's in every book except BTC weekends.

**Conclusion:** we found no reliable crypto edge. The tod paper books keep running as a free live check, but no live money should follow them. Next research: the weather spike fade (only 8 months of data) and a Polymarket price comparison.

## 2026-11-09 — Older weather test (run 42642594204)

**Setup:** Kalshi weather prices were pulled back about 600 days. Highs go back to 2025-03 (3,731 events). Lows only go back to 2025-12 (2,193 events), because the lows series is newer. Forecasts still only cover 2026-03 onward, so the forecast models have almost no older trades.

**Result: the spike fade did not hold.**
- Daily highs: -6.3% on 224 older trades. The full period is +2.3% on 484, and all of it came from the second half.
- Daily lows: -35% on 32 older trades. That's a tiny sample, but it's negative.
- Long-shot fade: about break-even everywhere (+0.5% older highs, -0.6% older lows).
- Market favorite on older lows: +7.3% on 356 trades, but it's -2.9% over the full period, so that's noise.

**Conclusion:** same story as crypto. Every edge we found on 2026-03 to 2026-11 disappears on the earlier data. Kalshi weather and crypto prices look efficient at hourly resolution after fees.

## 2026-11-09 — Minute-level lag test v2 (run 42697790490, branch minute-lag)

**Setup:** 1-minute Kalshi quotes and 1-minute Coinbase prices over the last 6 hours before 5pm ET, about 400 days, for Bitcoin (KXBTCD) and Ethereum (KXETHD). Strikes within 2% of the price. Signal: the coin moved X% in 5 minutes and Kalshi is below a lognormal fair value by the edge, in the direction of the move. Taker fees are included. Fill delay is 0, 1 or 2 minutes (the order fills at that later quote). There are 72 settings per coin. We report both a per-trade t-stat and a per-day t-stat.

**Result:**
- **BTC: holding to settlement after a 0.2% move, 5c edge, vol x0.5:**
  - No delay: +2.2% on 5,907 trades. t = 3.4 per trade, 2.5 per day.
  - 1-2 minute delay: +1.8%. t = 2.3 per day.
  - Both halves and the older year are positive.
  - Every vol x0.5 row is positive, and every vol x0.75 or x1.0 row loses.
- **ETH:** the same setting is +2.0% on 2,027 trades, but the per-day t is only 0.5, and +1.2% with a 2-minute delay. Positive but not significant.
- **15-minute exit (pure lag capture):** loses in every setting on both coins.

**Conclusion:** this is the first crypto signal that survives the older year and a fill delay, but only on Bitcoin. With 144 settings tried, a per-day t of 2.3 is borderline. It also depends entirely on vol x0.5, which failed at hourly resolution on the older year. Treat it as a candidate for a small paper book, not as proven.

## 2026-11-09 — Swing pairing test v1 (branch minute-lag)

**Setup:** buy the side that dropped D cents in 5 minutes. If it swings back X cents, buy the other side so the pair costs under $1; otherwise hold to settlement. 1-minute quotes over the last 4 hours of trading, sports *GAME series, 90 days.

**Result:** every setting lost, -11.5% to -20%. Locks made +700 to +1,200, but positions that never locked lost more. Coverage was bad: 240 markets, mostly eSoccer (KXESOCCERGAME has 45k markets and filled the download cap). The crypto group had 0 markets because the minute caches weren't restored.

**Fix:** v2 takes major leagues first, caps each series at 400 markets, and restores the crypto minute data.

## 2026-11-09 — Polymarket top-wallet study (wallet-study branch)

**Setup:** Top 30 all-time wallets by P&L, plus swisstony. Read-only public data (Data API v2, CLOB). For each wallet we read the latest 10,000 trades. The copy test buys 150 of their recent resolved buys at the price 1, 10 and 60 minutes later, with a 1c worse fill, held to resolution.

**Findings:**
- **Two kinds of top wallets.** Most of the list are a few huge one-off bets (e.g. Theo4 and Fredi9999 on the 2024 election), which can't be repeated. The rest are high-frequency sports traders: swisstony made 10,000 trades in about two days (2026-08-25 to 08-26), so it's almost certainly a bot.
- **Both-sides buying is real but mixed.** swisstony bought both sides in 43% of its markets. 42% of those pairs cost under $1 (locked profit), but the average pair cost $1.03. RN1 averaged $0.97 with 53% locked.
- **Copying the sports bots loses.** Held to the end, swisstony's own buys were -5%; copying them was -8.7% at 1 or 10 minutes and -14% at 60 minutes. RN1: 0% for them, -15% to -34% for copiers. Their profit comes from pairing sides and trading speed, not from the individual bets.
- **Copying big one-off bettors looks great** (+60% to +140%), but 150 buys there are often 1 to 3 markets, so the real sample is tiny. That's luck or conviction, not a repeatable edge.

**Caveats:** returns are per buy and not weighted by dollars. Position totals from the API were capped and inconsistent, so they were dropped. No fees assumed.

**Next:** the swisstony-style swing pairing (buy one side after a drop, the other side after the opposite swing, aiming for under $1 combined) can be tested on Kalshi 1-minute data for live sports.

## 2026-11-09 — Swing pairing test v2 (run 42716975260, branch minute-lag)

**Setup:** same rules as v1. Major leagues come first, capped at 400 markets per series. That gives 5,220 sports markets: NBA, MLB, NHL, NCAAF, MLS, NCAAMB, NFL and La Liga. It also adds 4,688 Bitcoin and Ethereum daily markets from the minute-lag data.

**Result: it loses everywhere.**
- Sports: -13% to -14.5% in all 9 settings, with t from -14 to -28. 56-72% of trades locked, and the locks made +$18k to +$30k. Trades that never locked lost $31k to $46k.
- Crypto: -11% to -15%. 66-82% locked, with the same pattern.
- Both halves are negative.

**Conclusion:** "buy the dip, lock the other side on the rebound" loses as a taker. The dips that never come back cost more than the locks earn. This is the same adverse selection as before. swisstony-style profits, if real, would need maker fills (earning the spread), which candles can't test. Swing pairing is closed.

## 2026-11-09 — 600-day replay: late entries, Bayesian, fat-tail, exits, volume, combined (run 42689764374)

**Data:** Bitcoin and Ethereum 2025-03 to 2026-11 (about 600 days), weather highs 2025-03 onward, lows 2025-12 onward. The history is now also kept permanently as GitHub release `backtest-data`.

**Results:**
- **Late Bitcoin long-shot fade (NO on 1-4c strikes, 1-3h before close):** +1.0% on 868 trades. It won 867 of them, was positive in every quarter, and was +1.2% on the older year. That's the most consistent result so far, but it's tiny ($87 on about $8,700 staked) and one loss wipes out about 30 wins.
- **Late Bitcoin favorite 90-97c:** +1.7% on 201 (older +2.4%). Small sample.
- **Bayes price-level (95% sure):** BTC +2.6% on 781, profitable in both halves. On the late book it was -2.3% on the older year. Mixed.
- **Fat-tail model:** -0.5% (x0.5) and worse at larger multipliers. No edge.
- **Take-profit / stop-loss exits:** worse than holding in every book (you pay the spread twice).
- **Heavy-volume follow/fade:** noise (weather lows fade -393 in the 2nd half).
- **Combined rolling-best:** BTC +3.0% overall but -0.3% older. Consensus of 3+ strategies: -11% to -14% on weather (the strategies agree when they're all wrong).
- **Volatility check:** BTC's real moves were 1.0-1.4x the 30-day volatility in most quarters. The "calm 2026" theory is wrong.

**Conclusion:** no model-based edge. The one consistent pattern is a structural one: very cheap Bitcoin long shots near the close are slightly overpriced, which is the favorite-longshot bias. It's worth a live paper book at small size.

## 2026-11-10 — Independent review and price-level ladder test (local replay of the `backtest-data` release)

**Setup:** a fresh review session replayed the 600-day Bitcoin/Ethereum/weather history from the GitHub release with no changes to the engine, then ran a new no-model test (`python -m kalshi_analyzer.backtest ladder`, `reports/ladder.md`): for every market, the quote H hours before close goes in a YES-ask bucket, and buying YES or buying NO at that quote is scored per **event** (all strikes of one day count as one bet). Full write-up: `docs/review-2026-11-10.md`.

**Audit results:** no look-ahead found in `quote()`, `crypto_events`, the signals, Bayes, fat-tail, minute or swing code. Fees match Kalshi's published per-order formula; KXBTCD/KXETHD/weather are standard-fee series with no maker fee. Quote staleness is negligible (99.9% of quotes are 0h old). Corrections: the late 1-4c fade lost 2 of 868 trades (both strikes of 2026-05-23), not 1; its per-day t is 3.1, not 6.2, and the event-level confidence interval includes zero. The in-sample crypto winners have per-day t of 2.0-2.8 on Mar-Nov and lost on the older year. With 450+ variants tried, a result needs |t| around 3.5 before it means anything. The hourly cron actually fires every ~6h (10 scheduled runs in 55h).

**New result (candidate, found by scanning ~60 cells per asset, so discount it):** Bitcoin 4h moves are fat-tailed (82% inside 1σ vs 68% for a normal) and the ladder is priced as if normal. Buying YES on favorites 3-4h before the 5pm close: 75-88c made +8.7% on 374 trades (330 days, t_event 4.4, older +5.7%, newer +10.9%, positive 8/8 quarters); 93-96c made +4.4% on 254 (t 5.8, older +4.7%, newer +4.2%, 8/8 quarters). Pooled 75-99c at 4h: +2.7% on 2,114 trades, 4 a day, positive both periods. Mirror: NO on 12-25c at 6h +4.9%. Ethereum shows the same shape weakly (93-96c at 4h +4.4%, t 3.5). 2026-Q4 so far is negative in the pooled cells. Median post-entry volume 10k-58k contracts, so tens of contracts per trade should fill.

**Decision (proposed, no live change in this PR):** stop model work (weather, volatility variants, minute lag, swing); run a pre-registered paper book "BTC favorites 75-88c and 93-96c at 4h and 3h before close" for 60 days with kill criteria written down first; test the maker version from the public trade feed. Engine change: `metrics` now reports `events` and `t_event`, shown in `reports/backtest.md`.

## 2026-11-10: pre-registered paper book "bitcoin_fav" (owner approved)

**Rule (fixed for 60 days, 2026-11-10 to 2027-01-09):** buy YES at the ask on KXBTCD 5pm strikes priced 75-88c or 93-96c, when 3.5-4.5 hours are left, with a spread of 5c or less. $10 a trade, one strike per price band per day (2 at most), held to settlement, taker fee. There's no model.

**Where it comes from:** the 2026-11-10 review's ladder test, which was independently recomputed from the raw history and matched:
- 75-88c at 4h: +8.7% on 374 trades (older year +5.7%, newer +10.9%).
- 93-96c at 4h: +4.4% on 254 trades (older +4.7%, newer +4.2%).
- Pooled 75-96c: +5.8% on 867 trades, day-level t 3.9.

It was found by scanning about 60 cells, so expect it to shrink.

**Kill rules (written before the first trade, checked by code before each new trade):**
- Return per dollar is below 0 once 60 days have passed or 120 trades have settled.
- 3 losing days within any 10 trading days.

**Timing:** a separate workflow (favorites.yml) tries every 15 minutes from 16:00 to 18:59 UTC, because the hourly cron fires only about every 6 hours. It trades only this book.

## 2026-11-10: favorite follow-ups (run 42754016870, branch fav-extra)

**1. Limit order instead of paying the ask** (Kalshi trade feed, 1,142 BTC and 385 ETH entries, all with trade data). Rest a YES bid 1-3c below the ask at the entry time. A fill counts only if a later trade printed below our bid ("through") or a seller hit our price ("touch").
- **BTC 4h, 75-88c:**
  - Taker: +8.7% on 374, +$314.
  - Bid 1-2c lower, through: 80-86% filled, +9.5% to +9.9%, +$286 to +$291.
  - Touch: +10.2% to +10.7%, +$323 to +$333.
- **BTC 4h, 93-96c:**
  - Taker: +4.4%, +$107.
  - Maker: 52-83% filled, +5.5% to +7.6%, +$90 to +$114.
- The filled orders win slightly less often than the ones that miss (adverse selection), but the cheaper price more than pays for it per dollar staked. Total profit is about the same as the taker version. Both years are positive.
- **ETH:** maker is worse than taker (75-88c at 4h: +2-3% vs +4.7%). Adverse selection is stronger there.

**Conclusion:** on Bitcoin a limit order earns more per dollar for about the same total profit, so it's a modest improvement, not a new edge. The pre-registered book stays taker. A maker version can be tested after the 60 days.

**2. Same ladder on other daily price markets** (strikes near the previous settle, so no look-ahead).
- Gold and silver: mostly negative, no pattern.
- WTI oil: mixed, around 0.
- Brent: positive in most cells (+3% to +12% at 3-4h), but small samples: under 100 days, no older year, t up to 2.5.
- Natural gas: mildly positive (+1% to +7%), no cell above t 1.8.
- The S&P (KXINXU) has about 500k markets (hourly events). It used up the time budget, so KXINX, Nasdaq and other coins weren't tested.

**Conclusion:** the favorite pattern is clearly present only in crypto (BTC strongly, ETH at 93-96c). Elsewhere it's weak or missing. This is consistent with the fat-tail explanation for crypto, but it adds no confirmation from other assets.

## 2026-11-11: bitcoin_fav timing fix (no rule change)

The 15-minute schedule fired only once in two days, and that was at 21:37 UTC, after the window. Day 1's trades came from a lucky hourly run at 17:54 UTC. Day 2 (2026-11-11) had no run in the window, so no trades. That's a missed day, not a rule result.
- **Day 1:** both trades won, +$2.59. YES on >$72,500 at 82c and YES on >$72,000 at 94c.
- **Fix:** favorites.yml is now scheduled hourly from 09:07 to 17:07 UTC. The first run that starts waits until 1pm ET, then trades. Later runs exit, or can't double up because of the one-per-band cap.
- **Trading rules and kill rules are unchanged.**

## 2026-11-17 Bitcoin favorite: falling-market filter (run 44005948054)
- Question: after week-1 paper losses on 11/13-14 (BTC fell ~$72k to $63k), does the favorite rule lose when BTC is already falling?
- Test: same 638 trades as the verified finding (75-88c / 93-96c YES, 4h before the 5pm close), split by BTC's 24h change before entry. Main filter, picked before looking: skip when down 3%+.
- Result: NO. Unfiltered +6.2%/$ (93% win, 36 losing days of 380). Filter on: +6.2%, same. Trades on down-3%+ days made +5.8%. No 24h-change bucket loses overall.
- Decision: no filter. Week 1 (7 of 10 won) looks like bad luck against a 93% base rate, not a falling-market flaw. Live test continues unchanged. Report: reports/trend_filter.md.

## 2026-11-17 Bitcoin favorite: kill-rule calibration, official test FAILED (run 44009299445)
- Problem: the pre-registered "3 losing days in 10 trading days" rule was too tight. On 329 sixty-day stretches of history it would have ended the test 31% of the time, even with the real +6% edge.
- Owner chose to replace it with a limit sized from history: a drop from peak worse than the worst 5% of 60-day stretches. That's $28.03 (median $19, max $49).
- Result: the live book is down $28.69 from its peak after week 1 (7 of 10 won, -$21.24). The fair rule trips, so the official test FAILED. Choosing a looser limit after seeing the result would be moving the goalposts.
- Decision (owner, 2026-11-17): keep bitcoin_fav paper trading as an unofficial data log with the kill rules off. If the next ~50 trades look like history again (around 93% wins), start a fresh test with this calibrated rule set from day one.

## 2026-11-17 Bitcoin favorite: stop-loss test (same run family, branch kill-calibrate)
- Question (owner): would cutting losers early, e.g. at about -$5 of a $10 bet, help?
- Test: on the same 638 trades, sell at the bid (with the taker fee) the first hour the bid falls to (1 - x) of our price. Main x = 50%, picked before looking. Hourly candles only.
- Result: NO, every level hurts. 50% stop: +4.5%/$ vs +6.2% with no stop, and more losing days (53 vs 36). 45 trades stopped, and 21 of them would have won if held. Tighter stops are worse (25%: +2.3%).
- Why: favorites often dip and then recover before the close, so a stop sells the dip. Take-profit can't get to "+$10" either: a $10 bet at 82c pays at most about $2.20.

## 2026-11-17 Fable candidates 1 and 2 (run 44020266045, reports/longshots.md)
- Candidate 1, selling temperature long shots with a resting order at 8pm ET the evening before: FAILED. Replayed against Kalshi's real trade feed, last in line, filling after 2,000 contracts traded at our price: 26% filled, -7.4%/$, negative in both years, t -10. After 500: -1.4%. After 5,000: -13.7%. The 24h entry is the same story.
- Why: classic adverse selection. Buyers of these tickets lose 30-46% overall (the mirror number), but the orders that actually reach a resting seller at the back of the queue are the ones when informed buyers pile in, so the hits land on us. The hourly pilot's average fill hid this. Don't retry resting sells on weather long shots.
- Candidate 2, rain market taker rule 24h before close: FAILED the bar. The series only goes back to 2026-07-15 (115 days, under the 120 minimum). +2.3%/$ on 982 trades, t (day) 1.6, max drawdown $103, 22 of 35 cities positive, tight spreads +1.4%. The 30-day pilot's +6.7% shrank on the full history. Per the note, a short history goes to a paper book with the same bars. Its t of 1.6 is far from 3.5, so I'd only paper it if the owner wants it.

## 2026-11-17 Other close times (branch other-hours, runs 44012049780 and 44045426902): CAN'T BE TESTED
- Plan: run the Bitcoin favorite rule and Fable's upside-NO rule, both "4h before close", on the 10am, 1pm and 9pm ET hourly events.
- Finding: those hourly KXBTCD events only trade in their last hour. Across 57k strikes with candles, every market's first hourly candle is at the close. Nothing exists 4h before, so neither rule can trade there (0 trades). Only the 5pm daily event is open all day.
- Decision: drop the other-hours test; don't retry it. The only honest check left for both rules is forward paper trading: bitcoin_fav (unofficial data log) and crypto_upside (pre-registered from 2026-11-17).

## 2026-11-17 Inflation: Cleveland Fed CPI nowcast vs Kalshi CPI markets (branch cpi-test, run 44089928940)

**Setup:** KXCPI (headline) and KXCPICORE (core), month over month, "more than X%" markets, 2021 to 2026.
- Real-time daily nowcast vintages come from clevelandfed.org nowcast_month.json. Only values dated before the entry day are used.
- Error spread is walk-forward: it uses only earlier releases, and the first 12 events are calibration only. That leaves 35 tradable events per series.
- P(YES) = 1 − Φ((K + 0.05 − nowcast) / σ).
- Taker trades, fee 0.07·p·(1−p). Leads: 14d, 7d, 3d, 1d and 3h before the 8:30am ET release. Edges 3/5/10c.
- **Pass bar:** +5%/$, 100+ trades, event t ≥ 3, both halves positive.

**Headline CPI: FAILED.** The market's Brier score is better than the nowcast at every lead (e.g. 0.091 vs 0.097 at 7d). Trades scatter around zero: the best is +15%/$ on 55 trades, t 0.8, with the second half negative. The 1-day lead loses −7% to −17%.

**Core CPI: LEAD, NOT PROVEN.**
- The nowcast beats the market's Brier score at 14d (0.093 vs 0.101), 1d (0.088 vs 0.098) and 3h (0.091 vs 0.103), and ties at 7d and 3d.
- Trades are positive at almost every setting. Examples:
  - 3h before the release, edge 5c: +18.7%/$ on 60 trades over 32 events, both halves positive, t 1.2.
  - 14d before, edge 10c: +50.7%/$ on 31 trades, t 1.9.
- Fails the bar: under 100 trades and t < 2. The best cells were picked from 15, so expect them to shrink. There are only about 12 releases a year, so proving it takes years of paper data.

**Next:** at most, a cheap pre-registered paper book on core CPI (3h before the release, edge 5c). Don't add filters on these 35 events.

## 2026-11-17 Core CPI side test started (paper book core_cpi, owner approved)

Rules are fixed from the PR #29 backtest. 2.5-3.5h before each 8:30am ET core CPI release, model the released value as Normal(latest Cleveland Fed nowcast dated before today, sigma 0.10). Buy YES or NO (taker) when the model's chance minus price and fee is at least 5c. $10 stakes. Workflow cpi_book.yml. No kill rule, since there are about 2 trades a month. Review after 12 releases. The owner knows this is a slow side test.

## 2026-11-17 Fed decisions: Kalshi vs Polymarket (branch fed-test, run 44237565125): FAILED

KXFEDDECISION (hold / cut 25 / cut 50+) was matched to Polymarket's Fed decision markets ($100M-$650M volume per meeting) by meeting month and wording. That gave 24 meetings and 310 quotes, at 14d, 7d, 3d, 1d and 6h before the decision.
- The prices nearly match: the mean gap between the Kalshi mid and the Polymarket price is 0.6-1.0c. Brier scores are equal (e.g. 1d: 0.0084 vs 0.0083).
- Only 2 trades in all 15 cells cleared a 3c edge after fees, and both lost.
- **Conclusion:** Kalshi already tracks Polymarket closely on Fed decisions. There's no lag to trade. Don't retry.

## 2026-12-11: Weather books (highs + lows) FAILED, retired

Live paper results since the v2 reset (11-08): highs 351 trades, 331 won, -$30.14; lows 222 trades, 208 won, -$52.13.
Matches the backtest (long-shot fade about break-even, forecast models lose 17-27%/$). Owner's call: mark FAILED,
stop new trades (config `retired`), let open trades settle, and don't revisit weather temperature markets.

## 2026-12-15: Crypto upside NO bet sizing (Monte Carlo)
875 trades (781 backtest + 94 live), 98.2% won, +3.8% per $. 5,000 runs resampling real days, max 3 bets/day, $1,000 start.
1 year, typical end / 1-in-20 bad luck / chance of a 20%+ dip: flat $10 $1,169 / $1,091 / 0%; 2% $1,398 / $1,201 / 0%;
3% $1,646 / $1,309 / 0.9%; 4% $1,948 / $1,420 / 5%; 5% $2,266 / $1,521 / 14%; quarter Kelly $12,521 / $2,702 / 92%.
Verdict: 2-4% of bankroll; Kelly far too aggressive. Assumes the past win rate holds (best case). Shown on the backtest page.
Follow-up (same day): live plan = flat $25 for 40 trades, then monthly 1/16 Kelly from real win rate, cap 5%. 1 yr from $1,000:
edge holds: typical $1,803, bad-luck $1,115, 20%+ dip 4.8% (plain 4%: $1,904 / $1,409 / 5.0%).
edge gone (win rate at break-even 94.6%): typical $978, bad-luck $897, 20%+ dip 2.7% (plain 4%: $991 / $641 / 58.7%; flat $25: $1,009 / $757 / 24%).

## 2026-12-16: gap research round 3 (backtest/gaps.py, reports/gaps.md)
Six ideas from the round 3 web research, rules and pass bars fixed in the file before any data was fetched.
Taker fills at the hourly quote, Kalshi taker fee, $10 a trade. **Nothing passed.**
- **Crypto upside NO on new coins** (rule unchanged): SOL +3.6%/$ (107 trades), XRP +1.5% (61), pooled +2.8%,
  98% won, both halves positive, but day t 2.56 vs the bar of 3 (Kalshi's SOL/XRP dailies only go back to 2026).
  BTC/ETH control reproduced +3.7% (873 trades). DOGE/SHIB only list range markets. **Near miss** →
  `crypto_upside_alts` WATCHING data book (no kill rule, not an official test).
- **Sell scary macro tails** (5-30c bad-news side, 1 day before): -2.0%/$ on 297 trades, 163 releases.
  Payrolls -19%, GDP -28%; CPI/core CPI/unemployment positive on small samples (14-29 trades). Fail.
- **AAA gas model** (data lag): -41%/$ on 1,019 trades. The market already knows today's pump prices. Fail.
- **TSA weekly model** (known days + last week's pattern): -48%/$ on 576 trades. Fail.
- **Politics/company favorites 60-95c, 3 days before:** -3.9%/$ on 345 trades (204 events). Fail.
- **Mentions, buy NO 10-80c:** 6h before +3.0%/$ (t 1.4) on 5,061 trades; 24h +5.3% (t 3.1) but the second half lost
  and 2026 is +3.2% vs 2025 +16%. The 2025 YES bias is fading, as the articles said. Fail.
- **Bug caught before reporting:** the first scoring dropped markets that closed early. Those mostly settle YES,
  which flattered buying NO (mentions showed +21%). Re-scored with entries timed from each event's scheduled
  close (the latest close in the event); a market already closed at entry is skipped.
- Next: weekly cadence. Untested ideas left: parlay RFQ maker (access unclear), resting orders for crypto upside after 01-16.

## 2026-12-16: scary economic tails, round 2 (CPI + unemployment only)

- Owner asked to keep digging on macro tails. Round 3's CPI/unemployment rows looked good, but picking them after
  seeing them is cherry-picking, so round 2 judged the same rule ONLY on markets round 3 never scored. Rule and
  pass bar fixed in `kalshi_analyzer/backtest/macro_tails.py` before the run (>= 40 trades, >= +3%/$, t >= 2,
  both halves positive). Results: `reports/macro_tails.md`.
- Finding: round 3 already had the full history of the main series (KXCPI, KXCPICORE, KXCPIYOY, KXCPICOREYOY, KXU3
  back to 2021-23); there is no older unseen headline data. The unseen markets are side series (monthly
  unemployment KXUE, CPI sub-indexes, newer "econstat" copies).
- **Unseen: 60 trades on 39 releases, -0.7%/$, t -0.44. FAIL.** 11 of the trades were UK/South Africa markets
  the country filter missed; without them it is 49 trades and about -1.6%/$, still a fail.
- Context only (not judged): the same rule on round 3's own CPI/unemployment markets, +8.8%/$ on 111 trades, t 3.2.
  That is the cherry-picked number; it did not carry over to fresh markets.
- Verdict: stays on the backtest page only (owner rule: failures don't become paper books). The only honest test left
  for headline CPI/unemployment tails would be forward paper trading (~5 trades a month, ~8 months to 40 trades).

## 2026-12-16: SOL/XRP upside NO promoted to an official paper test

Owner asked to start testing the near miss. Same fixed rule as Crypto upside NO, on the main dashboard as TESTING. Pre-registered before live data: kill on a drop from peak over $45 or 7 losses in the first 130 trades; 60 days (ends 2027-02-14); pass = not killed and +1.5%/$ or better. Now also enters at the 1pm ET run like the parent book.

## 2026-12-16: research round 4, batch 1 (new paths: more Kalshi crypto shapes + Robinhood stocks/crypto)

Owner asked for a fresh round with new paths; Robinhood (stocks, other crypto) allowed. Rules and pass bars fixed in
`kalshi_analyzer/backtest/round4.py` before scoring. Results: `reports/round4.md`, "Gap test" tabs. Nothing passed.
- **Crypto range brackets** (upside-NO rule on "between X and Y" brackets, 5pm ET, YES bid 3-12c, 4h before):
  +0.4%/$ on 1,207 trades, t 1.3. Bitcoin -0.1% (944 trades); ETH +2.4%, XRP +2.9% on small samples. Fail. The
  bias lives in the "above" ladder, not the bracket ladder (matches Whelan et al.: weaker bias in mutually
  exclusive numeric markets).
- **Weekly/monthly one-touch long shots** (NO at YES 3-15c, 3 days before): 72 trades, -2.7%/$. Not enough data
  (needs 100). Downside "how low" touches lost (-23% BTC): crash fear is priced fairly. Context only: 7 days before
  +4.3% on 124 trades, t 2.2 (not the pre-set entry, so not counted).
- **Robinhood crypto trend** (hold BTC/ETH/SOL above 50-day average, 1% per side, 2022+): CAGR +9.1% vs
  buy-and-hold -9.5%, max drop 49% vs 80%, Sharpe 0.42 vs 0.18, but the second half lost 4.9% and the drop bar
  (<= 48%) was missed. Fail, narrowly. Robinhood's ~1% each-way spread is the main drag.
- **SPY/QQQ overnight drift** (2021+): +1.4 bp a night after costs, t 0.7; Sharpe 0.31 vs buy-and-hold 0.66. Fail.
- **SPY turn of month** (2021+): window days +7.9 bp vs +3.3 bp, t 0.8. Fail; the effect has faded, as reported.
- Batch 2 (pre-registered before fetching): crypto hourly one-touch long shots (KX*MAXH/MINH). UNTESTABLE: the series are
  new (about 20 settled events each, 0 trades met the rule). Recheck in a few months.

## 2026-12-16: research round 5

Rules fixed in `kalshi_analyzer/backtest/round5.py` before fetching. Results: `reports/round5.md`.
- **Resting orders for Crypto upside NO: PASS.** Same 873 BTC/ETH candidates as the live rule. Rest a NO bid at
  1 - YES ask from 4h to 2h before close, filled only after 500 contracts trade at our price (last in line).
  55% filled; filled orders +5.0%/$ (t 6.8, both halves positive) vs +3.7% for the taker rule. BTC/ETH dailies
  are taker-fee-only ("quadratic"), so resting orders pay no fee. 100-contract queue +5.1%, 2,000 +4.5%.
  Total dollars are lower ($229 vs $312) because 45% never fill; "maker, else taker at 2h" +3.6% (no better).
  Adverse selection is real but smaller than the spread + fee saved. Next: forward shadow test
  (`kalshi_analyzer/maker_shadow.py`, daily, read-only) replays every settled paper trade as a resting order.
  Candidate for the live engine after the pilot's plumbing check, owner's call.
- **Crypto "after economic events" ladders** (KXBTC/ETH/SOLEVENT, unchanged upside-NO rule): 0 trades. The
  markets have no two-sided quotes 1-4h before their short closes. Untestable.
- **Daily breakout / high-of-day long shots** (KXBTCRALLY*, KX*MAXD): no settled markets. Untestable.
- **Polymarket US lock arbitrage** (scanner data/arb_us, 2 days, 48 closes): 5 closes had a true lock after fees,
  ~$19 total if each close's best pair is taken once; mostly 1c Kalshi YES + 98c Polymarket US NO with very thin
  Polymarket US depth. Too small to act on yet; keep collecting and recheck after a few weeks.

## 2026-12-19 15-minute crypto up/down: machine-learning pattern model (PR #58)
Rules fixed in `kalshi_analyzer/backtest/updown15.py` before fetching. Results: `reports/updown15.md`.
- **FAIL.** 37,700 KXBTC15M/KXETH15M windows (2026-06-01 to 12-19), Kalshi 1-min quotes + Coinbase 1-min
  charts. Features: 1/5/15/60/240-min moves, 5m/15m/1h candle shapes, RSI, volatility, volume, range position,
  hour, distance from strike, last 3 results, Kalshi mid. Logistic regression and gradient-boosted trees, trained
  on the first 60% of days, picked on the next 20%, judged once on the last 20% (7,588 windows).
- Picked: trees, 8c edge. Test: 201 trades, +2.0%/$ but t 0.2, halves +$142 / -$102, Brier 0.2336 vs Kalshi
  0.2319. No model beat Kalshi's price at 1, 5 or 10 minutes after open, with or without the price as an input.
- Charts do carry a little direction (follow the last 15m move: right 52.3%), but Kalshi's price already
  includes it; buying every window at the ask loses 2-7% after spread and fee. Don't retry with more features
  or by re-running until something looks good: that is overfitting.
- **Follow-up 1, price x time left x 1h trend** (`updown15_late.py`): 96 cells (minute 3-13, favorite 60-97c,
  trend with/against, buy favorite/underdog). Picked 7 min in, fav 70-80c, trend against: held-out 723 trades
  -4.6%/$. FAIL. Every pooled slice loses (favorites -2%, underdogs -8 to -9%); trend direction changes nothing.
- **Follow-up 2, buy the bounce / sell early at 1.5x-2x** (`updown15_bounce.py`): buying a side that just fell
  10-20c in 2 minutes loses 9-12%/$ on 22-29k trades (the drop is news, not noise; it rarely bounces back).
  Chasing a rise loses 2-6%. Picked rule held-out -2.3%. FAIL.
- **Follow-up 3, neural network** (`updown15_nn.py`, owner asked): same windows and split, MLP 64-32 on all
  features plus the last 60 one-minute moves. Picked charts-only net, 8c edge: held-out 2,986 trades -3.7%/$,
  Brier 0.2450 vs Kalshi 0.2319. The net with Kalshi's price overfit badly (Brier 0.30, worse than a coin flip).
  FAIL at 1, 5 and 10 minutes. 15-minute markets are closed as a research line.

## 2026-12-20: Switching between strategies (owner idea)

- **FAIL.** Owner idea: ride whichever strategy is winning until it loses, then switch while the loser sits
  out a cooldown (`switching.py`, cache only, 2025-04-01 to 2026-12-15, 624 days, $10 taker bets).
  Strategies: Crypto upside NO, Bitcoin favorites, BTC and ETH vol x0.5 models. Active = best trailing-30-day
  profit per $; a losing trade starts its cooldown. Primary test 7-day cooldown, judged vs upside alone.
- Switch 7d: 798 trades, 26 losses, +$347, +4.5%/$ vs upside +$313, +3.7%. But worst drop $62 vs $45 and
  second half $291 vs $295. Fails 2 of 4 checks. 3d/14d cooldowns are similar (worst drop ~$60).
- The extra profit per $ comes from Bitcoin favorites, which look good on this history (+6.1%/$) but failed
  their live test in November. The switch adds that risk without cutting the drawdown.
- "Upside first, others only during its cooldown": +3.7 to +4.1%/$, worst drop $50-60. No better.
- All side by side: +$945 on ~3.4x the money, +3.2%/$, worst drop $144, first half -$37.
- Conclusion: stick with Crypto upside NO alone. A loss is not a sign the next trades will lose (losses are
  rare and scattered), so switching after one mostly swaps a tested rule for weaker ones.

## 2026-12-21 — Loosen the old crypto books (bitcoin, ethereum, *_tod, bitcoin_fav)

- **FAIL (nothing to switch on).** Owner asked whether the old Bitcoin book (and other old books, not crypto
  upside or SOL/XRP) can be loosened. `tune_old.py`, offline on the backtest-data release (2025-03-22 to
  2026-12-20): 630 settings per coin (vol x0.4-0.75, 30-day or hour-by-hour vol, edge 3-16c, YES/NO/both,
  price bands, 4h/8h entry) plus 37 favorite bands. Judged older (before 2026-03-13) vs newer separately.
- Current settings: BTC 30-day vol -2.9% old / +4.9% new; BTC hourly-vol -3.3% / +8.8%; ETH -5.7% / +4.0%.
  Loosening to a 3c edge is worse on both coins. NO-only (the side winning on paper now) loses on older data
  on every model (-2.6 to -5.3%).
- Only family positive on both halves and both coins: hour-by-hour vol, **YES only, 4h before** (BTC +8.6% old
  / +9.7% new, ETH +3.1% / +11.3%; t 1.5-1.7 on older data). But two thirds of its trades are inside the
  bitcoin_fav bands, and it lost every slice since 2026-10-15 (BTC -$14 to -$31), same as bitcoin_fav. It is the
  favorites idea again, picked from 1,260 tries. Don't promote; at most a note for the 01-16 review.
- bitcoin_fav bands: 0.80-0.88 best on both halves (+5.7% / +8.1%); 0.93-0.96 is fading (ETH +0.4% newer).
- Gold not tested: the release has no KXGOLDD history (paper book only, 48 trades, all NO).
- **Follow-up, more filters (offline, 1,080 settings: market blend, max gap, weekday/weekend, vol regime, news
  days).** Lead: **Bitcoin weekends only** (Sat/Sun 5pm, 30-day vol x0.4, 8c, both sides): older +9.5% (182 tr,
  t 2.6), newer +10.1% (167, t 2.6), positive since 10-15; same rule on weekdays loses on older data. Mostly
  Sundays; ETH weekend weak (+3%). 12c minimum edge (owner question): not better on the bitcoin book (backtest
  8-12c bucket was the best newer bucket, +9.7%); keep 8c.

## 2026-12-21 — Gold 5pm ladder (KXGOLDD), first backtest of the gold paper book

- `gold_bt.py` + `gold_bt.yml` (Actions; PAXG-USD from Coinbase as the price; Kalshi gold dailies only start
  2026-03-24, so halves = before/after 2026-08-05). All strikes are "above" ladders.
- Current paper settings (vol x0.5, 8c, both sides): 890 tr, +10.2%/$, t 3.1, but halves +16.7% / +4.5% (t 1.0),
  worst drop $327 at $10 stakes. Edge is all on NO ("gold won't get above X"): +16.2% / +6.4%; YES ~ -1.5%.
- 821 of 1,210 settings positive in both halves. Steadiest: vol x0.75 with PAXG basis correction, 8c, NO only,
  price <= 75c: +17.8% (145 tr, t 3.0) / +15.6% (205 tr, t 2.1). Best-on-first-half picks mostly fell apart in
  the second half (overfit), so treat any single setting with caution. Only 9 months, one regime.
- Months at current settings: Apr +$189, May -$36, Jun +$425, Jul +$90, Aug -$108, Sep -$47, Oct +$199, Nov +$173,
  Dec +$17. Verdict: LEAD, not a pass. Candidate watching book: gold NO-only + basis.

## 2026-12-22: Crypto upside NO, one bet per coin per day

- **PASS** (risk check, not a new edge). Asked after two Bitcoin paper losses on 12-16. `one_per_coin.py`,
  cache only, 2025-04-01 to 2026-12-16, $10 taker bets, same entry rule as the paper test.
- Every strike: 878 trades, 17 losses, +$305, +3.6%/$, worst drop $45, worst day -$29, 3 days with 2+ losses.
- One per coin, highest strike (primary): 549 trades, 5 losses, +$200, +3.8%/$, worst drop $15, worst day -$10,
  no day with 2 losses. Profit/worst drop 13.3 vs 6.8. Both halves positive.
- One per coin, lowest strike: +4.3%/$ but 13 losses, worst drop $29. Live cap (max 3, nearest first): same
  risk as every strike (worst drop $45, -$29 day), +$281.
- Fewer bets means fewer total dollars (about 2/3) at the same stake. Losses on one coin and day come together,
  so extra strikes on that day add risk more than profit. Paper test untouched; live rule is the owner's call.

## 2026-12-21 (night, AZ): payer scan, "why would the market pay us?"

- `payer_scan.py`, cache only, rules committed before scoring. $30 taker bets, same-day bets count as one result,
  pass bar t >= 3.3 (50+ ideas tried so far), 1c-worse stress test, newest 30% of days unseen unless earned.
- **Player overs (fans bet their player goes over), buy NO: FAIL.** Older 70%: -1.8%/$, t -1.3 (7,265 bets in all).
- **Game totals, bet under: FAIL.** -9.1%/$, t -2.0. Newest 30% left unseen for both. Don't flip to overs: that would
  be picking the side after seeing the result.
- **Against famous teams** (64 bets) and **movies/songs/videos** (11 bets): not enough data.
- **Crypto upside NO, does the reason hold? Partly.** It isn't a falling-market effect (average 1pm-5pm move was slightly up).
  With the same moves made symmetric (no trend), NO still beats its price: +1.9%/$, but that is half of the +3.7% that
  happened. That fits about 3.7 losses per 100 (history 1.9, paper 3.4 so far). **Plan on about +2%, not +3.7%.**
  Not only "moon" hope: downside long shots are also overpriced (+2.3%, t 2.7, no-trend +1.6%). Bigger edge after a 24h
  rise (+5.1% vs +2.5%), but the no-trend version doesn't show it; weekends and busy contracts show nothing. No filter added.
- At 1c worse prices upside NO keeps +2.7% (no-trend +0.9%), so fill price matters a lot.
- **Bet size:** fee rounding makes $1 bets cost about 1.05% vs 0.43% at $30, so per $ is +3.0% at $1, +3.6% at $10,
  +3.7% at $30. Order book log (19 picks): $30 filled as well as $1; 15 of 19 at the paper price, the rest 1c worse.
- Looked at afterward, not pre-registered: selling BOTH sides' long shots never lost on the same day (13 upside and
  20 downside loss days, 0 shared), but the downside half is about zero in the newer half at 1c worse. Not a backup yet.

## 2026-12-21 (night, AZ): hedging ideas for Crypto upside NO

- `hedge.py`, six ideas, $30 bets, bar set first (profit / worst drop 1.25x better, per $ within 0.5 points).
- **PASS as smoother money: $30 per coin per day, shared across its strikes.** +4.1%/$, worst drop $63 vs $138,
  worst day -$30 vs -$89, profit $654 vs $955 (less money at risk).
- **PASS, but watch only: skip a coin after a day that moved 1.5x its usual.** +4.2%/$, worst drop $64; six tries on one history.
- FAIL: YES insurance (+2.2%/$), half at 4h and half at 2h, skipping Fed days (31 bets, 0 losses). Can't test: 99c cash-out.

## 2026-12-21 (night, AZ): the price-drop bet (mirror of upside NO)

- `drop_side.py`. Buy YES on "above $X" at 88-97c (the crash ticket costs 3-12c), $30 per coin per day, shared.
- **FAIL for a full paper test, WATCHING only.** 908 bets, 30 losses, +2.4%/$, t 2.7 (need 3.3). Older half +5.2%, newer
  half +0.4%, and -0.6% at 1c worse. No-trend version at 1c worse: zero. Since Sep 15: +0.6%, 13 losses.
- It never lost on the same day as upside NO (20 vs 13 loss days, 0 shared). Both together: worst drop $95 on twice the
  money, profit / worst drop 11.1 vs 10.4 for upside alone, so it adds little protection.
- Owner asked for it on paper: new WATCHING book `crypto_drop`, $10 a bet, locked settings, no kill rule, judged at 200
  settled bets against upside NO over the same days. This history was already seen, so paper is the only honest test left.

## 2026-12-22: sports combos (owner's question after seeing big winning tickets)

- `combo_trades.py`: real combo buys in 90 random 3-minute windows, 4-40 days old. 494,380 scored; 114,602 not found and
  left out, so treat the totals as close, not exact. Before fees.
- **Buyers lose 14.1% per $** ($12.0M in, $10.3M back). 2 legs -5%, 3-5 legs -10 to -12%, 10+ legs -36%.
  One game -18.5%, several games -17.0% (3+ legs).
- **Selling them at 1-20c: FAIL** against the bar set first (needed +3%/$ and t 3.3; got +0.6%, t 1.6).
- `combo_stats.py`: same-game pairs that hit together more often than the two prices multiplied: a player's points + threes
  1.57x, catches + receiving yards 1.53x, QB passing yards + his receiver's yards 1.34x. Small samples (25-85 games).
  Combo prices already allow for links like these, so this is not a bet.
- `ticket_legs.py`: six tickets from one trader. The $186,916 winner (paid 1 in 130) couldn't have been worth more than about
  1 in 480 before the games, so it was almost certainly bought after they started. That one ticket is all of the
  trader's profit; the rest is about -$13,900.
- `combo_odds.py`: 662 random combos with every leg priced just before the buy (588 more left out for a missing leg price).
  Legs in different games: the combo costs about the same as the legs multiplied (typical markup 2%, 5% at 8+ legs).
  One game: 11% dearer, but legs there help each other, so some of that is fair. Too few wins here to judge results;
  the 494k sample above does that. So the visible markup is small, and most of the 14% loss isn't explained by it.
  Likely reason, not tested: buyers stack popular favorites and overs that are each a bit dear, and small gaps multiply.

## 2026-12-22: Crypto upside NO, entering later, and a hole in our price history

- Why: BTC rose 6.5% between 1pm and 5pm ET and all three live bets lost. Owner asked for a later-entry test.
- **Entering 3, 2 or 1 hours before the close: FAIL** (`late_entry.py`, rules set first). Losses per 100 bets: 2.2 at 4h, 3.0 at 3h,
  5.8 at 2h, 5.1 at 1h; break-even is about 5.4. Later entries must bet on strikes closer to the price.
- **Data hole, fixed.** The cached history only had strikes within 4% of the price 8 hours before the close, so some jump-day
  bets were missing. `full_ladder.py` fetched all 5pm strikes up to 8% above (none failed) and added 12-17 to 12-22.
  The rule goes from +3.7%/$ (878 bets, 17 losses) to **+3.4%/$ (968 bets, 21 losses, t 5.1)**, +2.4% at 1c worse.
  Older entries in this log (one per coin, hedging, bet sizing, price-drop) used the old data and are a little flattering.
- **Jump days are the risk.** 14 coin-days rose 3%+ after 1pm ET. The rule bet on 4 of them and lost all 6 bets; on most
  others the buy-sell gap was wider than 3c, so it stayed out. Gaps are tighter now, so don't count on that. With no gap limit: +2.1%/$.
- With $30 per coin per day shared: +3.6%/$, worst drop $63 vs $136, worst day -$59 vs -$89.
- **Paper since 11-17 is about break-even**: 122 bets, 7 losses. Same dates in the backtest: 103 bets, 4 losses, +1.9%/$. The paper
  bot's second pass (about 1:18pm ET) added most of the 36 extra bets, with 3 of the 7 losses and -$6 in total.
- Verdict: the edge is probably real but about +2%/$, too thin to restart real money on. The official paper test stays FAILED.

## 2026-12-30: weekly round, "pick the exact thing" sports markets

- Idea: fans overpay for exact score, first scorer and winning margin, so sell those tickets (buy NO at YES bid 3-20c, 6h before the
  latest close). `lottery.py`, rules set first, cache only.
- **FAIL.** Older 70%: 1,856 bets on 49 days, -1.7%/$, t -4.0, -2.6% at 1c worse. Newest 30% left unseen. All three groups lost.
- Buying them loses too: first touchdown YES at the asking price lost 28% per $ (826 markets, older 70%). The buy-sell gap and
  the fee take both sides' money. Buying YES on margin or method looked positive but was noise (t under 1). Don't retry.
- Small caveat: the cache holds up to 30 outcomes per game, which may slightly favor outcomes that won.

## 2026-12-31: AI stock picks vs SPY (forward paper test, no backtest possible)

Owner said yes to one AI making a few paper stock picks a week, compared with holding SPY. Can't be backtested
fairly (the AI may already know what happened next), so it's forward-only. Rules fixed in
`kalshi_analyzer/stock_picks.py` before the first pick: 3-5 US single stocks a week, bought at Monday's open,
sold at Friday's close, 0.05% per buy and per sell (none when a stock is kept), SPY over the same days as the bar.
26 weeks from 2027-01-04. Stop early if 8+ points behind SPY after week 8. Pass only if it beats SPY after costs
and wins 13+ of 26 weeks; a pass earns a longer paper run, not real money. Picks are logged by a weekly Claude
run to branch `claude/stock-picks-log`; the hourly workflow scores them; dashboard page `/stocks`.

## 2026-12-30/31: "who pays us?" bots, three paper tests (PR #80, owner: "test em all")

New framing after ~50 failed prediction tests: only bots where someone structurally pays. All read-only.
- **Kalshi liquidity rewards: RENEWED, scanner running.** `lip_scan.py`. 7,058 active liquidity programs (~$69k/day
  total) and 1,240 upcoming starting 12-31 to 01-02, so the program continues past its filed 01-01 end. A snapshot only
  counts if BOTH sides meet the target size (usually 1,000), so in thin books we'd have to fill it ourselves. One holiday
  snapshot estimates 2-13%/day on tied-up cash before pick-off losses: too good to trust. Runs every 6h (clock.yml);
  judge after ~1 week, then shadow quoting against the trade feed.
- **Be the house on combos: FAIL.** `backtest/combo_house.py`. Any member may answer combo RFQs. 3,425 sampled combo buys
  with every leg priced (481 won). Quoting at the legs' product, undercutting buyers who paid more: +0.9% per $ at risk
  at 0% markup, +0.5-0.6% at 2-10%, t under 2 everywhere (bar +3%, t 3). One-game combos +2.5%, still t under 3.
  The 14% buyer loss (12-22) isn't capturable by undercutting: it sits in the legs' own prices, which our quote copies.
- **Funding carry (spot + short perp): FAIL.** `funding_carry.py`. Coinbase US funding history needs a login (401), so
  Deribit was used as a proxy, 2023-2026: always-on net ~4.6%/yr BTC, 3.5% ETH on cash used; switching on funding sign
  is worse (-18%/yr from costs). Newer half weaker. Don't retry.
