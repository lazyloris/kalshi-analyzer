"""All settings in one place. Change one thing at a time and bump a book's version when you do."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DASHBOARD_DATA = ROOT / "dashboard" / "data"
REPORTS_DIR = ROOT / "reports" / "weekly"

# Public data, no account or key needed.
KALSHI_API = "https://api.elections.kalshi.com/trade-api/v2"
NWS_API = "https://api.weather.gov"
COINBASE_API = "https://api.exchange.coinbase.com"
USER_AGENT = "kalshi-analyzer paper-trading research (github.com/lazyloris/kalshi-analyzer)"

FEE_RATE = 0.07

# Rough hours from a market's close until Kalshi posts the result (so you know when to check back).
# Weather waits for the NWS daily climate report the next morning; 5pm prices settle within the hour.
# Estimates, refined once we see real settle times.
SETTLE_DELAY_HOURS = {"weather": 8, "crypto": 1, "fade": 12, "macro": 2}  # Kalshi taker fee: ceil(0.07 * contracts * p * (1-p)) to the cent

# Settlement stations (NWS Daily Climate Report). Used to ask NWS for the point forecast.
STATIONS = {
    "NY":   {"city": "New York",     "station": "KNYC", "lat": 40.7789, "lon": -73.9692,  "tz": "America/New_York"},
    "PHIL": {"city": "Philadelphia", "station": "KPHL", "lat": 39.8721, "lon": -75.2407,  "tz": "America/New_York"},
    "MIA":  {"city": "Miami",        "station": "KMIA", "lat": 25.7881, "lon": -80.3169,  "tz": "America/New_York"},
    "CHI":  {"city": "Chicago",      "station": "KMDW", "lat": 41.7861, "lon": -87.7522,  "tz": "America/Chicago"},
    "AUS":  {"city": "Austin",       "station": "KAUS", "lat": 30.1831, "lon": -97.6799,  "tz": "America/Chicago"},
    "DEN":  {"city": "Denver",       "station": "KDEN", "lat": 39.8466, "lon": -104.6562, "tz": "America/Denver"},
    "LAX":  {"city": "Los Angeles",  "station": "KLAX", "lat": 33.9382, "lon": -118.3866, "tz": "America/Los_Angeles"},
}

# Shared trading rules. A book can override any of these in its "rules".
DEFAULT_RULES = {
    "MIN_EDGE": 0.08,             # model chance minus (price + fee per contract) must be >= 8 cents
    "MIN_PRICE": 0.05,            # skip lottery tickets
    "MAX_PRICE": 0.90,            # skip near-certainties
    "MAX_SPREAD": 0.10,           # skip markets with a bid/ask spread wider than 10 cents
    "MIN_LEAD_HOURS": 6,          # stop buying this many hours before the outcome is mostly known
    "MAX_POSITIONS_PER_EVENT": 2,
    "STAKE_DOLLARS": 10.0,        # paper dollars per trade
}

# 2027-01-01 restart (owner 2027-01-02: "restart all paper trades since it's the first", pick a go-live at the end of
# January). Every active book starts a fresh $1,000 record with markets dated on or after this day. Older settled trades
# move to data/<book>/archive/trades-2026.csv once (see __main__.new_record) and stay on the dashboard as a
# "before the restart" tile for comparison. Retired books keep their old record untouched.
RECORD_START = "2027-01-01"
RECORD_ARCHIVE = "trades-2026.csv"

# Estimated tax set-aside on net profit (federal + Arizona 2.5%), shown on the dashboard. An estimate, not tax advice.
TAX_RATE = 0.30

# Each book trades separately with its own $1,000 paper bankroll, ledger, stats and scorecard.
BOOKS = {
    "weather_high": {
        "name": "FAILED: Weather: daily highs (retired 2026-12-11, no new trades)", "short": "Highs", "kind": "weather", "extreme": "high",
        "retired": "2026-12-11",  # owner: FAILED, no new trades; open ones still settle. Don't revisit.
        "version": "weather-fade-v2", "bankroll": 1000.0, "unit": "F",
        # v2 (2026-11-08): the backtest (Mar-Nov 2026, ~1,700 events) found no forecast model that beats
        # the market; every version lost 17-25% per $ staked. Until we find an edge this book trades the
        # long-shot fade (about break-even in the backtest) and keeps logging forecasts to learn from.
        "strategy": "fade", "fade_min_yes": 0.03, "fade_max_yes": 0.10,
        "series": {"KXHIGHNY": "NY", "KXHIGHPHIL": "PHIL", "KXHIGHMIA": "MIA", "KXHIGHCHI": "CHI",
                   "KXHIGHAUS": "AUS", "KXHIGHDEN": "DEN", "KXHIGHLAX": "LAX"},
        # Normal(forecast + bias, sigma). Sigma (deg F) by days ahead: starting guesses, measured weekly.
        # Starting sigma before any measured misses; bias and sigma are then learned per city
        # from this book's own forecast log (analysis.learned_calibration).
        "sigma_by_lead_days": {0: 1.5, 1: 2.0, 2: 2.8},
        "bias": {},          # manual extra bias on top of the learned one
        "peak_hour": 16,     # highs usually happen mid-afternoon local time
        "rules": {"MAX_PRICE": 0.97, "MAX_SPREAD": 0.05},
    },
    "weather_low": {
        "name": "FAILED: Weather: daily lows (retired 2026-12-11, no new trades)", "short": "Lows", "kind": "weather", "extreme": "low",
        "retired": "2026-12-11",  # owner: FAILED, no new trades; open ones still settle. Don't revisit.
        "version": "weather-low-fade-v2", "bankroll": 1000.0, "unit": "F",
        "strategy": "fade", "fade_min_yes": 0.03, "fade_max_yes": 0.10,  # see weather_high
        "series": {"KXLOWTNYC": "NY", "KXLOWTPHIL": "PHIL", "KXLOWTMIA": "MIA", "KXLOWTCHI": "CHI",
                   "KXLOWTAUS": "AUS", "KXLOWTDEN": "DEN", "KXLOWTLAX": "LAX"},
        "sigma_by_lead_days": {0: 1.5, 1: 2.0, 2: 2.8},
        "bias": {},
        "peak_hour": 6,      # lows usually happen around sunrise
        "rules": {"MAX_PRICE": 0.97, "MAX_SPREAD": 0.05},
    },
    "bitcoin": {
        "name": "Crypto: Bitcoin 5pm price", "short": "Bitcoin", "kind": "crypto", "asset": "BTC-USD",
        "version": "crypto-v2", "bankroll": 1000.0, "unit": "$",
        # v2 (2026-11-08): backtest showed 30-day realized vol overstates the chance of big moves by 5pm.
        # Halving it was the only setting profitable in both halves (+5% per $, 711 trades).
        "vol_mult": 0.5,
        "series": {"KXBTCD": "BTC"},
        "event_suffix": "17",          # only the daily 5pm ET contracts, not every hourly one
        "fallback_vol": 0.50,          # yearly volatility if live estimate fails (guess)
        "rules": {"MIN_LEAD_HOURS": 2},
    },
    "gold": {
        "name": "Commodity: gold 5pm price", "short": "Gold", "kind": "crypto", "asset": "PAXG-USD",
        "version": "gold-v2", "bankroll": 1000.0, "unit": "$",
        "vol_mult": 0.5,   # copied from the Bitcoin backtest; NOT backtested on gold yet
        # Price proxy: PAXG on Coinbase is a token backed 1:1 by gold. It can sit slightly above or
        # below spot gold, so watch the forecast-bias stats for a constant gap.
        "series": {"KXGOLDD": "GOLD"},
        "event_suffix": "17",
        "fallback_vol": 0.18,
        "rules": {"MIN_LEAD_HOURS": 2},
    },
    "trending": {
        "name": "Trending: Spotify, Netflix, apps, YouTube, Steam", "short": "Trending", "kind": "fade",
        "hidden": True,  # owner 2026-12-15: off the main dashboard; still trades and logs data
        "version": "fade-v1", "bankroll": 1000.0, "unit": "",
        # No forecast exists for these, so this book tests a different rule: cheap long shots
        # (YES at 3-10c) tend to be overpriced, so buy NO on them.
        # Many chart series only list markets on some days, so cast a wide net (daily + weekly).
        "series": {"KXSPOTIFYARTIST": "Spotify artist #1", "KXSPOTIFYGLOBALD": "Spotify global daily",
                   "KXSPOTIFY2D": "Spotify US #2", "KXSPOTIFY3D": "Spotify US #3", "KXSPOTIFY4D": "Spotify US #4",
                   "KXSPOTIFYUKD": "Spotify UK daily", "KXSPOTIFYW": "Spotify US weekly",
                   "KXNETFLIXRANKING": "Netflix #1", "KXNETFLIXSHOWRANKD": "Netflix daily top",
                   "KXNETFLIXRANK": "Netflix weekly", "KXTOPSHOW": "Top show weekly",
                   "KXAPPRANKFREE2": "Top free app", "KXAPPRANKFREESECOND": "Free app #2",
                   "KXYTDAILYTOPVIDEO": "Top YouTube video", "KXYTVIEWSD": "YouTube daily views",
                   "KXTOPSELLERS": "Steam top seller", "KXHOT100": "Billboard Hot 100 #1",
                   "KXTOPALBUM": "Billboard 200 #1"},
        "fade_min_yes": 0.03, "fade_max_yes": 0.10,
        "rules": {"MAX_PRICE": 0.97, "MIN_LEAD_HOURS": 2, "MAX_SPREAD": 0.05},
    },
    # 2026-11-09 (PR #11 backtest): Ethereum confirmed the Bitcoin pattern, and two signals helped both:
    # volatility by hour of day/weekend, and skipping markets that just moved 15c+. These books test
    # them live next to the plain vol x0.5 books. About 25 variants were tried, so expect some shrinkage.
    "ethereum": {
        "name": "Crypto: Ethereum 5pm price", "short": "Ethereum", "kind": "crypto", "asset": "ETH-USD",
        "version": "eth-v1", "bankroll": 1000.0, "unit": "$",
        "vol_mult": 0.5,  # backtest: +3.7% per $ on 494 trades (+4.2% with a 5c edge)
        "series": {"KXETHD": "ETH"}, "event_suffix": "17", "fallback_vol": 0.65,
        "rules": {"MIN_LEAD_HOURS": 2},
    },
    "bitcoin_tod": {
        "name": "Crypto: Bitcoin 5pm, hour-by-hour vol", "short": "BTC hourly-vol", "kind": "crypto", "asset": "BTC-USD",
        "version": "btc-tod-v1", "bankroll": 1000.0, "unit": "$",
        "vol_mult": 0.5, "vol_model": "tod", "skip_spike": 0.15,  # backtest: +9.2% per $ on 465 trades
        "series": {"KXBTCD": "BTC"}, "event_suffix": "17", "fallback_vol": 0.50,
        "rules": {"MIN_LEAD_HOURS": 2},
    },
    "ethereum_tod": {
        "name": "Crypto: Ethereum 5pm, hour-by-hour vol", "short": "ETH hourly-vol", "kind": "crypto", "asset": "ETH-USD",
        "version": "eth-tod-v1", "bankroll": 1000.0, "unit": "$",
        "vol_mult": 0.5, "vol_model": "tod", "skip_spike": 0.15,  # backtest: +7.0% per $ on 301 trades
        "series": {"KXETHD": "ETH"}, "event_suffix": "17", "fallback_vol": 0.65,
        "rules": {"MIN_LEAD_HOURS": 2},
    },
    # 2026-11-10: PRE-REGISTERED test from the independent review (docs/review-2026-11-10.md, section C).
    # No model. Buy YES on Bitcoin 5pm strikes priced 75-88c or 93-96c about 4 hours before close.
    # Backtest, 600 days (in-sample, found by scanning ~60 price/time cells): 75-88c +8.7%/$ on 374
    # trades, 93-96c +4.4% on 254, both positive before and after 2026-03-13.
    # These rules are FIXED for the 60-day test (2026-11-10 to 2027-01-09). Don't tune them mid-test.
    # Kill rules (checked automatically before every new trade, see strategy.kill_reason):
    #   - return per $ below 0 once 60 days have passed or 120 trades have settled
    #   - 3 losing days within any 10 trading days
    "bitcoin_fav": {
        "name": "WATCHING: Bitcoin 5pm favorites (official test failed 11/17, kept as data)", "short": "★ BTC favorites (watching)",
        "kind": "crypto", "asset": "BTC-USD", "hidden": True,  # owner 2026-12-15: off the main dashboard; still trades and logs data
        "version": "btc-fav-v1", "bankroll": 1000.0, "unit": "$",
        "strategy": "favorite",
        # (low, high, backtest win rate): the win rate is only logged as the "model" chance.
        "fav_bands": ((0.75, 0.88, 0.90), (0.93, 0.96, 0.985)),
        "fav_lead_hours": (3.5, 4.5),          # backtest entry: 4h before close (hourly candles)
        "test_start": "2026-11-10", "test_days": 60,
        # Official test FAILED 2026-11-17 (owner's call): the fair kill rule, a drop from peak worse
        # than the worst 5% of 60-day stretches in history ($28), tripped at -$28.69 after week 1.
        # The book keeps paper trading as an unofficial data log, so the kill rules are off.
        # Old rules: {"min_days": 60, "min_trades": 120, "losing_days": 3, "window_days": 10}.
        "kill": None, "official_test": "failed 2026-11-17",
        "series": {"KXBTCD": "BTC"}, "event_suffix": "17", "fallback_vol": 0.50,
        "rules": {"MAX_SPREAD": 0.05, "MAX_POSITIONS_PER_EVENT": 2, "MAX_PRICE": 0.96, "MIN_PRICE": 0.75},
    },
    # 2026-12-21 WATCHING books (owner asked for both, own dashboard section). Paper only, settings locked.
    # Found in thread "Tune the old Bitcoin strategy" (docs/backtest-log.md 2026-12-21) by scanning ~3,000
    # settings, so these books are the honest test on unseen data. No kill rules; review in weekly check-ins.
    # Bitcoin weekends: the plain Bitcoin model, only Saturday/Sunday 5pm markets, vol x0.4, 4-8h before close.
    # Backtest: older year +9.5%/$ (182 trades, t 2.6), newer months +10.1% (167, t 2.6); weekdays lose.
    "bitcoin_weekend": {
        "name": "WATCHING: Bitcoin 5pm, weekends only (new lead 12/21, paper only)", "short": "BTC weekends (watching)",
        "kind": "crypto", "asset": "BTC-USD", "version": "btc-weekend-v1", "bankroll": 1000.0, "unit": "$",
        "section": "watching", "vol_mult": 0.4, "weekend_only": True,
        "series": {"KXBTCD": "BTC"}, "event_suffix": "17", "fallback_vol": 0.50,
        "rules": {"MIN_LEAD_HOURS": 3.5, "MAX_LEAD_HOURS": 8.5},
    },
    # Gold NO + price fix: the gold model, NO bets only, vol x0.75, price scaled by the PAXG-to-settlement gap
    # (median of the last 15 settled days), NO price <= 75c, 4-36h before close.
    # Backtest (gold dailies only since 2026-03-24): first half +17.8%/$ (145 trades, t 3.0), second +15.6% (205, t 2.1).
    "gold_no": {
        "name": "WATCHING: Gold 5pm, NO bets with PAXG price fix (new lead 12/21, paper only)", "short": "Gold NO (watching)",
        "kind": "crypto", "asset": "PAXG-USD", "version": "gold-no-v1", "bankroll": 1000.0, "unit": "$",
        "section": "watching", "vol_mult": 0.75, "basis": True, "sides": ("no",),
        "series": {"KXGOLDD": "GOLD"}, "event_suffix": "17", "fallback_vol": 0.18,
        "rules": {"MIN_LEAD_HOURS": 3.5, "MAX_LEAD_HOURS": 36.5, "MAX_PRICE": 0.75},
    },
    # 2026-12-21 (owner asked for the "price drop strategy" on paper): the mirror of crypto_upside. People overpay for
    # cheap crash tickets, so buy YES on "above $K" at 88-97c, 4h before the 5pm close. Backtest (drop_side.py): +2.4%/$
    # on 908 bets, t 2.7 (missed the 3.3 bar), older half +5.2%, newer half +0.4%. WATCHING only, settings locked,
    # no kill rule; judge at 200 settled bets against crypto_upside over the same days.
    "crypto_drop": {
        "name": "WATCHING: Crypto 5pm price-drop long shots, buy YES (mirror of upside NO, paper only)", "short": "Crypto price drop (watching)",
        "kind": "crypto", "asset": "BTC-USD", "version": "crypto-drop-v1", "bankroll": 1000.0, "unit": "$",
        "section": "watching", "strategy": "drop_yes", "fav_lead_hours": (3.5, 4.5), "fav_bands": ((0.8801, 0.9701, 0.967),),
        "max_gap": 0.03, "kill": None,
        "series": {"KXBTCD": "BTC", "KXETHD": "ETH"}, "event_suffix": "17", "fallback_vol": 0.50,
        "rules": {"MAX_SPREAD": 0.05, "MAX_POSITIONS_PER_EVENT": 20, "MAX_PRICE": 0.97, "MIN_PRICE": 0.88},
    },
    # Fable's crypto upside rule (docs: project note kalshi/review-2026-11-17.md, section 8), started as a
    # pre-registered paper test on 2026-11-17. Backtest, 600 days: 809 trades, 98.0% won, +3.5%/$ after
    # fees, day-level t 5.1, both years positive, max drawdown $45. Found by scanning (in-sample), so
    # this paper book is the honest test. FIXED rules; don't tune mid-test.
    # Kill rules (Fable's, set before any live data): drop from peak over $45, or 7 losses in the
    # first 130 trades. Test runs 60 days.
    "crypto_upside": {
        "name": "FAILED: Crypto 5pm upside long shots, buy NO (v1, stopped 12/22, replaced 1/1 by the safer version)", "short": "Crypto upside NO v1 (failed)",
        "retired": "2027-01-01",  # kill rule tripped 2026-12-22 (7 losses in 122); replaced by crypto_upside_safe. Record kept as is.
        "kind": "crypto", "asset": "BTC-USD", "version": "crypto-upside-v1", "bankroll": 1000.0, "unit": "$",
        "strategy": "upside_no", "lead_hours": (3.5, 4.5), "yes_bid_band": (0.03, 0.12), "backtest_win_rate": 0.98,
        "test_start": "2026-11-17", "test_days": 60,
        "kill": {"max_drawdown": 45.0, "max_losses": 7, "loss_window_trades": 130},
        "keep_running_after_test": True,   # owner 2026-12-15; moot now: "retired" stops new trades regardless
        "series": {"KXBTCD": "BTC", "KXETHD": "ETH"}, "event_suffix": "17", "fallback_vol": 0.50,
        "rules": {"MAX_SPREAD": 0.03, "MAX_POSITIONS_PER_EVENT": 20, "MAX_PRICE": 0.97, "MIN_PRICE": 0.88},
    },
    # 2027-01-01: the safer Crypto upside NO (coordinator's reading of the owner's "restart all paper trades", research
    # thread's recommendation after the 12-22 loss). SAME entry rule as crypto_upside v1, run the way live would run it:
    #   - one entry round a day: if this book already bet on a coin's 5pm event in an earlier run, skip that coin today
    #     (the second ~1:18pm ET pass added 36 bets and 3 losses in v1);
    #   - $30 per coin per day in total, split evenly across that coin's qualifying strikes (v1 bet $10 on every strike).
    # Backtest at this sizing (complete data incl. 12-22): worst drop about $63 vs $136. Paper only; the live bot and its
    # dry run are NOT pointed at this book. No kill rule: judged at the end-of-January review (docs/january-2027-restart.md).
    "crypto_upside_safe": {
        "name": "TESTING: Crypto 5pm upside long shots, buy NO, safer version (1 round a day, $30 per coin, from 1/1)",
        "short": "★ Crypto upside NO (safer)",
        "kind": "crypto", "asset": "BTC-USD", "version": "crypto-upside-v2", "bankroll": 1000.0, "unit": "$",
        "strategy": "upside_no", "lead_hours": (3.5, 4.5), "yes_bid_band": (0.03, 0.12), "backtest_win_rate": 0.98,
        "coin_day_budget": 30.0, "one_round_per_day": True, "kill": None,
        "series": {"KXBTCD": "BTC", "KXETHD": "ETH"}, "event_suffix": "17", "fallback_vol": 0.50,
        "rules": {"MAX_SPREAD": 0.03, "MAX_POSITIONS_PER_EVENT": 20, "MAX_PRICE": 0.97, "MIN_PRICE": 0.88},
    },
    # 2026-12-16 gap research round 3 (reports/gaps.md): the crypto upside NO rule, UNCHANGED, on coins it
    # never saw. Backtest: SOL +3.6%/$ (107 trades), XRP +1.5% (61), pooled +2.8%, both halves positive,
    # but day t 2.6 missed the pre-set bar of 3 (data only from 2026). DOGE/SHIB only list range markets.
    # Owner 2026-12-16: promote to an official 60-day paper TEST (on the main dashboard), same FIXED rules.
    # Pre-registered before any live data, copied from the parent test: kill on a drop from peak over $45
    # or 7 losses in the first 130 trades. Pass at the end (2027-02-14): not killed and +1.5%/$ or better.
    "crypto_upside_alts": {
        "name": "TESTING: SOL/XRP 5pm upside long shots, buy NO (same rule, pre-registered, from 12/16)",
        "short": "SOL/XRP upside NO (testing)", "kind": "crypto", "asset": "SOL-USD",
        "version": "crypto-upside-alts-v1", "bankroll": 1000.0, "unit": "$",
        "strategy": "upside_no", "lead_hours": (3.5, 4.5), "yes_bid_band": (0.03, 0.12), "backtest_win_rate": 0.98,
        "test_start": "2026-12-16", "test_days": 60,
        "kill": {"max_drawdown": 45.0, "max_losses": 7, "loss_window_trades": 130},
        "keep_running_after_test": True,
        "series": {"KXSOLD": "SOL", "KXXRPD": "XRP"}, "event_suffix": "17", "fallback_vol": 0.70,
        "rules": {"MAX_SPREAD": 0.03, "MAX_POSITIONS_PER_EVENT": 20, "MAX_PRICE": 0.97, "MIN_PRICE": 0.88},
    },
    # 2026-11-17: core CPI vs the Cleveland Fed nowcast (backtest PR #29, docs/backtest-log.md). Walk-forward on
    # 35 releases, 3h before the 8:30am ET release with a 5c edge: +18.7%/$ on 60 trades, both halves positive,
    # but t 1.2, so far from proven. Owner chose to paper-trade it as a slow side test. FIXED rules:
    #   model: released value ~ Normal(latest nowcast dated before today, sigma 0.10), YES on ">K" needs >= K+0.05
    #   buy YES or NO when model chance - (price + fee per contract) >= 5c, 2.5-3.5h before the release, taker.
    # No kill rule: about 2 trades a month. Review after 12 releases.
    "core_cpi": {
        "name": "SIDE TEST: Core inflation vs Cleveland Fed forecast (from 11/17)", "short": "★ Core CPI (side test)",
        "kind": "macro", "version": "core-cpi-v1", "bankroll": 1000.0, "unit": "%",
        "strategy": "nowcast", "nowcast_series": "Core CPI Inflation", "sigma": 0.10, "lead_hours": (2.5, 3.5),
        "test_start": "2026-11-17", "kill": None,
        "series": {"KXCPICORE": "CORE"},
        "rules": {"MIN_EDGE": 0.05, "MIN_PRICE": 0.01, "MAX_PRICE": 0.99, "MAX_SPREAD": 0.10, "MAX_POSITIONS_PER_EVENT": 20},
    },
}
ASSET_NAMES = {"BTC": "Bitcoin", "ETH": "Ethereum", "SOL": "Solana", "XRP": "XRP", "GOLD": "Gold", "CORE": "Core CPI"}


def rules(book_id):
    return {**DEFAULT_RULES, **BOOKS[book_id].get("rules", {})}


def paths(book_id):
    d = DATA_DIR / book_id
    return {
        "dir": d, "trades": d / "trades.csv", "forecasts": d / "forecasts.csv",
        "actuals": d / "actuals.csv", "snapshots": d / "snapshots",
        "dash": DASHBOARD_DATA / book_id, "reports": REPORTS_DIR / book_id,
    }
