# Runbook: Kalshi bot

For the owner, from a phone. Nothing here needs Claude.

## Where to look
- **Real money (private):** the password-protected live dashboard (Cloudflare `kalshi-live-dashboard`), or liveKalshi → `data/REPORT.md`
- **$1,000 plan dry run + settings (paper):** https://kalshi-analyzer-dashboard.vercel.app/settings
- **Paper books:** https://kalshi-analyzer-dashboard.vercel.app/
- **Alerts:** GitHub emails you when the bot opens an issue labeled `bot-alert`.

## Change a setting (bet size, caps, pauses, on/off)
1. Open the Settings page and tap **Edit settings**. This opens `live/settings.json` in GitHub's editor.
2. Change the number, then tap **Commit changes** and commit straight to `main`.
3. The change takes effect on the next hourly run. Every change is kept under **Change history**.

If the file gets broken (a missing comma, a bad value), the bot will **not trade**. The status turns red and says what's wrong. Fix the file or undo the change from Change history.

## Stop everything right now
- **Real money:** in the private repo liveKalshi, edit `live/pilot.json` and set `"halt": true` (or `"mode": "off"`). Takes effect on its next run. Open orders still settle.
- **Paper dry run:** set `"max_bets_per_day": 0` in `live/settings.json`.

## Real-money alerts (liveKalshi issues)
| Alert | Meaning | What to do |
|---|---|---|
| **Live pilot orders ...** | Orders were placed | Nothing. Check the dashboard if curious. |
| **Live pilot RED: ledger does not match Kalshi** | A BTC/ETH position the bot didn't make, or a fill it missed | Look at Kalshi. If it's yours, tell Claude; to override for a day set `mismatch_ok_until` to today's date. |
| **Live pilot RED: error ...** | Login or API problem | Tell Claude. If it says the key is missing, re-add the Secrets. |
| **Live pilot PAUSED: halt is on** | You set `halt: true` | Set it back to `false` to resume. |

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
**$10 live pilot (from 2026-12-17).** This public repo runs the paper books and the $1,000-plan dry run (`data/live_dry/`); it cannot send orders. After each paper run it starts the private **liveKalshi** bot (secret `LIVE_DISPATCH_TOKEN`), which reads today's picks and places $1 limit orders with the Kalshi key from its own Secrets. Full launch decision on Jan 16.
