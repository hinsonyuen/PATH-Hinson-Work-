#!/bin/bash
# Copy the Russia arms-trade work from the project folder into the GitHub repo and push.
# Pushes to branch claude/project-thread-mhzzj2 (merge into main with a pull request).
# Usage: bash sync_repo.sh "commit message"
set -e
P=/mnt/project-files/russia
R=$HOME/path-hinson-work-
B=claude/project-thread-mhzzj2
[ -d "$R/.git" ] || git clone -q https://github.com/hinsonyuen/path-hinson-work- "$R"
cd "$R"
for attempt in 1 2 3; do
  git fetch -q origin "$B" 2>/dev/null && git checkout -q -B "$B" FETCH_HEAD || git checkout -q -B "$B" origin/main
  mkdir -p russia/workbooks russia/extraction/staging russia/sources
  cp "$P"/workbooks/Russia_Arms_*.xlsx russia/workbooks/
  cp "$P"/extraction/EXTRACTION_RULES.md "$P"/extraction/build_workbooks.py "$P"/extraction/find_hits.py \
     "$P"/extraction/sync_repo.sh "$P"/extraction/worklist.json russia/extraction/
  [ -f "$P"/extraction/progress.log ] && cp "$P"/extraction/progress.log russia/extraction/
  cp "$P"/extraction/staging/*.json russia/extraction/staging/ 2>/dev/null || true
  cp /mnt/project-files/sources/russia-arms-trade-sources-1815-1914.md russia/sources/ 2>/dev/null || true
  git add -A russia
  if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
  git commit -q -m "${1:-Russia: update arms trade data}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016XgqMFB7UPcoDeSWFb1SqR"
  if git push -q -u origin "$B"; then echo pushed; exit 0; fi
  sleep $((attempt * 5))
done
echo "PUSH FAILED"; exit 1
