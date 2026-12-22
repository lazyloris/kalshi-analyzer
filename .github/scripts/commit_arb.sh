#!/usr/bin/env bash
# Commit scanner output to the current branch, retrying on push races.
# data/arb/*.jsonl is append-only and uses merge=union (.gitattributes),
# so two writers' lines are combined instead of conflicting.
branch="${GITHUB_REF_NAME:-main}"
git config user.name "kalshi-paper-bot"
git config user.email "kalshi-paper-bot@users.noreply.github.com"
# Recover if an earlier save left a rebase half done.
git rebase --abort 2>/dev/null
git checkout -q -B "$branch"
git add data/arb data/arb_us 2>/dev/null || git add data/arb
git diff --cached --quiet && exit 0
git commit -qm "arb scan data $(date -u +%Y-%m-%dT%H:%MZ)"
for i in 1 2 3 4; do
  if git pull -q --rebase origin "$branch"; then
    git push -q origin "HEAD:$branch" && exit 0
  else
    git rebase --abort 2>/dev/null
  fi
  sleep $((i * 5))
done
exit 1
