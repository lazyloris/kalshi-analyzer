# January 2027 paper restart

Owner, 2027-01-02: restart all paper trades for the new month, keep the old results for comparison, and run one full
month on paper the way it would run live. At the end of January the owner picks what (if anything) goes live.
Any mid-month $1 real-money test is separate from this.

## What changed

- Every active paper book starts a fresh $1,000 record with markets dated 2027-01-01 or later.
  Older settled trades moved once to `data/<book>/archive/trades-2026.csv` (automatic, on the first run after merge).
  The dashboard shows them as a "Before the Jan 1 restart" tile on each book. They don't count in the new bankroll.
- Retired books (weather highs/lows) keep their old record untouched.
- Crypto upside NO v1 (`crypto_upside`) is retired: its kill rule stopped it on 2026-12-22 and it would otherwise
  have restarted by itself on 01-16. Its 122-trade record stays as it was.
- New book `crypto_upside_safe` (crypto-upside-v2): the same entry rule, run the way live would run it:
  one entry round a day per coin, and $30 per coin per day in total, split evenly across that coin's qualifying strikes.
  The daily news check and the order-book depth log now follow this book.
- Sports paper ideas (`data/sports_paper/`) have their own judging date (Feb 15) and are handled in the sports thread.
- Live betting is unchanged: liveKalshi stays halted and the public dry run still reads the retired v1 book,
  so it makes no picks.

## End-of-January check (written before the first January trade)

January gives roughly 20 to 100 bets per book, so it can show that something is broken but can't prove an edge
(proof for upside NO needs a few hundred bets). Picking the best of ~10 books after one month mostly picks luck, so
a book is a go-live candidate only if ALL of these hold:

1. January paper is profitable after fees, and still profitable if every fill were 1c worse.
2. January's loss rate is no worse than its backtest says (upside NO: about 2-3% of bets).
3. January plus its pre-restart record is profitable.
4. It has at least 20 settled January bets.

A candidate goes live at $1 a bet, and the size rises only if real money keeps matching paper.
If no book passes, nothing goes live and paper keeps running.
