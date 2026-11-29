#!/usr/bin/env bash
# Push an already-made local commit to origin/main, rebasing onto concurrent pushes.
# Research/shadow artefacts are write-once before post: when a concurrent run (e.g. the race-day
# loop freezing runtime/jra_multi_primary) already pushed the same file, the upstream copy wins
# (it was frozen first) instead of the whole commit being lost to an add/add conflict.
# Only paths under the allowed prefixes are auto-resolved; anything else aborts as before.
# Usage: git_persist_keep_upstream.sh <prefix> [<prefix> ...]
set -uo pipefail
prefixes=("$@")
allowed() { local f="$1" p; for p in "${prefixes[@]}"; do case "$f" in "$p"*) return 0;; esac; done; return 1; }
resolve_or_fail() {
  local guard=0
  while [ -d "$(git rev-parse --git-path rebase-merge)" ] || [ -d "$(git rev-parse --git-path rebase-apply)" ]; do
    guard=$((guard + 1)); [ "$guard" -gt 50 ] && return 1
    mapfile -t conflicted < <(git diff --name-only --diff-filter=U)
    if [ "${#conflicted[@]}" -gt 0 ]; then
      for f in "${conflicted[@]}"; do allowed "$f" || { echo "UNRESOLVABLE_CONFLICT $f"; return 1; }; done
      for f in "${conflicted[@]}"; do
        # During a rebase "--ours" is the upstream (already pushed) side.
        if git cat-file -e ":2:$f" 2>/dev/null; then git checkout --ours -- "$f" && git add -- "$f"; else git rm -q --cached -- "$f" 2>/dev/null; rm -f -- "$f"; fi
        echo "KEPT_UPSTREAM $f"
      done
    fi
    GIT_EDITOR=true git rebase --continue >/dev/null 2>&1 || { git diff --cached --quiet && GIT_EDITOR=true git rebase --skip >/dev/null 2>&1; } || true
    if [ -n "$(git diff --name-only --diff-filter=U)" ]; then continue; fi
  done
  return 0
}
for attempt in 1 2 3 4 5; do
  if git pull --rebase origin main; then :; else resolve_or_fail || { git rebase --abort 2>/dev/null || true; sleep $((attempt * ${PERSIST_SLEEP_UNIT:-3})); continue; }; fi
  if git push origin HEAD:main; then exit 0; fi
  sleep $((attempt * ${PERSIST_SLEEP_UNIT:-3}))
done
exit 1
