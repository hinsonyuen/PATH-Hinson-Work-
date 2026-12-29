#!/bin/bash
# Copy the Austria-Hungary arms-trade work from the project folder into the GitHub repo and push.
# Pushes to branch claude/project-thread-3rqqmu (merge into main with a pull request).
# Usage: bash sync_repo.sh "commit message"
set -e
P=/mnt/project-files/austria-hungary
R=$HOME/path-hinson-work-
B=claude/project-thread-3rqqmu
[ -d "$R/.git" ] || git clone -q https://github.com/hinsonyuen/path-hinson-work- "$R"
cd "$R"
for attempt in 1 2 3; do
  git fetch -q origin "$B" 2>/dev/null && git checkout -q -B "$B" FETCH_HEAD || git checkout -q -B "$B" origin/main
  D=Austria-Hungary
  mkdir -p $D/workbooks $D/extraction/staging $D/sources
  cp "$P"/workbooks/Austria-Hungary_Arms_*.xlsx $D/workbooks/
  cp "$P"/extraction/EXTRACTION_RULES.md "$P"/extraction/build_workbooks.py "$P"/extraction/find_hits.py \
     "$P"/extraction/render_page.sh "$P"/extraction/sync_repo.sh "$P"/extraction/worklist.json $D/extraction/
  [ -f "$P"/extraction/progress.log ] && cp "$P"/extraction/progress.log $D/extraction/
  cp "$P"/extraction/staging/*.json $D/extraction/staging/ 2>/dev/null || true
  cp "$P"/download_manifest.md $D/sources/ 2>/dev/null || true
  git add -A $D
  if git diff --cached --quiet; then echo "nothing to commit"; exit 0; fi
  git commit -q -m "${1:-Austria-Hungary: update arms trade data}

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_016XgqMDoqGyXeKa4SVu3Wf1"
  if git push -q -u origin "$B"; then echo pushed; exit 0; fi
  sleep $((attempt * 5))
done
echo "PUSH FAILED"; exit 1
