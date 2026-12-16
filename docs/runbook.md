# Runbook: Kalshi bot

For the owner, from a phone. Nothing here needs Claude.

## Where to look
- **Live plan status + settings:** https://kalshi-analyzer-dashboard.vercel.app/settings
- **Paper books:** https://kalshi-analyzer-dashboard.vercel.app/
- **Alerts:** GitHub emails you when the bot opens an issue labeled `bot-alert`.

## Change a setting (bet size, caps, pauses, on/off)
1. Open the Settings page and tap **Edit settings**. This opens `live/settings.json` in GitHub's editor.
2. Change the number, then tap **Commit changes** and commit straight to `main`.
3. The change takes effect on the next hourly run. Every change is kept under **Change history**.

If the file gets broken (a missing comma, a bad value), the bot will **not trade**. The status turns red and says what's wrong. Fix the file or undo the change from Change history.

## Stop everything right now
- Set `"max_bets_per_day": 0` in the settings. No new bets are placed, and open bets still settle.
- Once real money is on: also set `"live_enabled": false`.

## What each alert means
| Alert | Meaning | What to do |
|---|---|---|
| **PAUSED: bankroll down 20%** | Pause rule hit | Review. To resume anyway, set `ignore_pause_until` to a date. |
| **STOPPED: bankroll down 30%** | Stop rule hit | Full review before any restart. |
| **PAUSED: 3 losses in 7 days** | Clustered losses | It resumes on its own after 7 days. |
| **YELLOW: edge check** | 4+ losses in the last 50 paper trades | Watch closely. No action needed yet. |
| **STOPPED: edge check red** | 5+ in 100 or 8+ in 200 | The edge may be gone. Review before restarting. |
| **No successful run for N hours** | The clock or GitHub stalled | Actions tab → **Clock** → **Run workflow** on `main`. |
| **Settings problem** | Bad settings file | Fix or undo the last change. |

Close the issue on GitHub once it's handled. A new one opens if the problem comes back.

## If Claude is unavailable
The bot, the pause rules and the alerts all run on GitHub by themselves. Use this page to pause or stop. Nothing needs Claude to stay safe.

## Current mode
**Dry run.** The live engine follows the Crypto upside NO paper picks and logs what the real-money plan would buy (`data/live_dry/`). It cannot send orders. Real orders come later from a separate private repo with the Kalshi key in its Secrets.
