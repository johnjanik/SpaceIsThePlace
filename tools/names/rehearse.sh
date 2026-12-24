#!/usr/bin/env bash
# rehearse.sh [A09 A10 ...]   write the published batches and the given ones into work/repo, a copy of the repository, and run all checks.
# rehearse.sh --continue      go on after a conflict was settled in work/repo.
# Nothing outside of work/ changes. What was edited by hand after a publication stays: the copy first gets the text of the published
# batches alone, then the text with the new ones, and only the difference of the two is merged into the last commit.
set -euo pipefail
cd "$(dirname "$0")"
copy=$PWD/work/repo; top=$(git rev-parse --show-toplevel); tip=$(git rev-parse HEAD)
at() { git -C "$copy" -c user.name=rehearsal -c user.email=rehearsal@localhost -c commit.gpgsign=false "$@"; }
integrate() { python3 "$1/integrate.py" "$copy" "$2" > "$3" 2>&1 || { tail -n 20 "$3"; exit 1; }; at add -A; at commit -q --allow-empty -m "$4"; }

base=$(python3 -c 'import plan; print(plan.BASE)'); rm -f work/published.txt
if [ "${1:-}" != --continue ]; then
  for b in "$@"; do
    if grep -q "^$b " published.txt; then echo "$b is published. A correction of it needs no argument."; exit 1; fi
    python3 validate.py "$b" --second > work/validate.log || { echo "$b does not pass validate.py --second:"; head -n 20 work/validate.log; exit 1; }
  done
  last=$(git log -1 --format=%H -- published.txt); short=$(git rev-parse --git-path shallow)
  if [ -f "$short" ] && grep -q "$last" "$short"; then      # the history is too short to know the last publication
    git fetch -q --unshallow origin; last=$(git log -1 --format=%H -- published.txt)
  fi
  rm -rf work/old; mkdir work/old; git -C "$top" archive "$last" tools/names | tar -x -f - -C work/old
  old=work/old/tools/names; grep -v '^#' "$old/published.txt" > work/new.txt
  echo "Published on $(git log -1 --format='%as in %h' "$last"): $(cut -d' ' -f1 work/new.txt | tr '\n' ' ')"
  git worktree remove --force "$copy" 2> /dev/null || rm -rf "$copy"
  git worktree prune; git worktree add -q --detach "$copy" "$base"
  integrate "$old" "$old/published.txt" work/old.log 'The published batches'
  # shellcheck disable=SC2046
  hand=$(at diff --numstat -I '^\*\*\[Component crosswalk\]' HEAD "$tip" -- $(at diff --name-only "$base" HEAD) | awk '$1 + $2 { print $3 }' | tr '\n' ' ')
  echo "Edited by hand since then: ${hand:-nothing}"         # the line on the crosswalk has a generator of its own
  for b in "$@"; do echo "$b $(date +%F)" >> work/new.txt; done
  integrate . work/new.txt work/new.log 'With the new batches'
  new=$(at rev-parse HEAD); at checkout -q "$tip"
  if ! at diff --quiet "$new~" "$new" && ! at cherry-pick -n "$new" 2> /dev/null; then
    echo 'The new text and an edit made by hand touch the same lines. Settle these files in work/repo, then run rehearse.sh --continue:'
    at diff --name-only --diff-filter=U; exit 1
  fi
fi
if at grep -nE '^(<<<<<<<|>>>>>>>) ' -- docs data 'scripts/*.py'; then echo 'These lines still hold a conflict.'; exit 1; fi
./regen.sh "$copy"; at add -A; ./checks.sh "$copy"
{ grep '^#' published.txt; cat work/new.txt; } > work/published.txt
change=$(at diff --cached --shortstat HEAD); echo "Difference to the last commit:${change:- none}"
