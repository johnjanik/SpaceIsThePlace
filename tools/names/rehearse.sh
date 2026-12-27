#!/usr/bin/env bash
# rehearse.sh [A09 A10 ...]   write the published batches and the given ones into work/repo, a copy of the repository, and run all checks.
# rehearse.sh --continue      go on after a conflict was settled in work/repo or a file was corrected there.
# Nothing outside of work/ changes. What was edited by hand after a publication stays: the copy first gets the text of the published
# batches alone, then the text with the new ones, and only the difference of the two is merged into the last commit.
set -euo pipefail
cd "$(dirname "$0")"
copy=$PWD/work/repo; top=$(git rev-parse --show-toplevel); tip=$(git rev-parse HEAD); old=work/old/tools/names
at() { git -C "$copy" -c user.name=rehearsal -c user.email=rehearsal@localhost -c commit.gpgsign=false -c core.hooksPath=/dev/null "$@"; }
integrate() { python3 "$1/integrate.py" "$copy" "$2" > "$3" 2>&1 || { tail -n 20 "$3"; exit 1; }; at add -A; at commit -q --allow-empty -m "$4"; }
text() { echo "# Text $(at rev-parse 'HEAD^{tree}')"; }      # the last line of published.txt: the git tree of the base commit with these batches
published() {                                                 # write that text with the newest version of this folder that yields it
  where=.; grep -q '^# Text' published.txt || where=published.txt      # without that line: the commits that changed the list
  for c in $(git rev-list HEAD -- $where); do
    at checkout -q -f "$base"; at clean -fdq; rm -rf work/old; mkdir work/old; git -C "$top" archive "$c" tools/names | tar -x -f - -C work/old
    if (integrate "$old" published.txt work/old.log 'The published batches') > /dev/null && { ! grep -q '^# Text' published.txt || grep -qxF "$(text)" published.txt; }; then return; fi
  done; return 1; }

base=$(python3 -c 'import plan; print(plan.BASE)'); rm -f work/published.txt
if [ "${1:-}" != --continue ]; then
  if [ -f work/new.txt ] && at diff-index -p --binary --no-ext-diff HEAD > work/replaced.patch 2> /dev/null; then
    echo 'The last rehearsal was not published. work/replaced.patch keeps its text and what was corrected in work/repo.'
  fi
  rm -f work/new.txt                                          # --continue needs it, and it comes back after the merge
  git diff --quiet HEAD -- published.txt || { echo 'The last publication is not committed yet. Commit it first.'; exit 1; }
  for b in "$@"; do
    if grep -q "^$b " published.txt; then echo "$b is published. A correction of it needs no argument."; exit 1; fi
    case $b in S*) check='consistency.py check';; *) check=validate.py;; esac      # S01 and up: the consistency reading
    # shellcheck disable=SC2086
    python3 $check "$b" --second > work/validate.log || { echo "$b does not pass $check --second:"; head -n 20 work/validate.log; exit 1; }
  done
  git worktree remove --force "$copy" 2> /dev/null || rm -rf "$copy"
  git worktree add -q -f -f --detach "$copy" "$base"
  if ! published && ! { [ -f "$(git rev-parse --git-path shallow)" ] && git fetch -q --unshallow origin && published; }; then
    echo 'No commit holds the files of this folder as they were at the last publication. Commit a file that is still missing.'
    echo 'If a ruling or a batch changed after the rehearsal, take the change back, commit, make it again and rehearse.'; exit 1
  fi
  grep -v '^#' published.txt > work/list.txt; echo "Published so far: $(cut -d' ' -f1 work/list.txt | tr '\n' ' ')"
  for b in "$@"; do grep -q "^$b " work/list.txt || echo "$b $(date +%F)" >> work/list.txt; done
  integrate . work/list.txt work/new.log 'With the new batches'; new=$(at rev-parse HEAD); text >> work/list.txt
  grep '^question ' work/new.log || true                      # where the page follows questions.json against a batch
  # shellcheck disable=SC2046
  hand=$(at diff --numstat -I '^\*\*\[Component crosswalk\]' "$new~" "$tip" -- $(at diff --name-only "$base" "$new") | awk '$1 + $2 { print $3 }' | tr '\n' ' ')
  echo "Edited by hand since then: ${hand:-nothing}"         # the line on the crosswalk has a generator of its own
  at checkout -q "$tip"; conflict=
  at diff --quiet "$new~" "$new" || at cherry-pick -n "$new" 2> work/merge.log || conflict=yes
  if [ -n "$conflict" ] && [ -z "$(at ls-files -u)" ]; then cat work/merge.log; exit 1; fi
  mv work/list.txt work/new.txt
  if [ -n "$conflict" ]; then
    echo 'The new text and an edit made by hand touch the same lines. Settle these files in work/repo, then run rehearse.sh --continue:'
    at diff --name-only --diff-filter=U; exit 1
  fi
fi
if [ "${1:-}" = --continue ] && [ $# -gt 1 ]; then echo '--continue takes no batch. Rehearse it after this publication.'; exit 1; fi
if ! [ -d "$copy" ] || ! [ -f work/new.txt ]; then echo 'There is no rehearsal to go on with. Run rehearse.sh first.'; exit 1; fi
if [ "$(at rev-parse HEAD)" != "$tip" ]; then echo 'There is a new commit since the rehearsal, here or in work/repo. Run rehearse.sh again.'; exit 1; fi
if at grep -nE '^(<{7}|={7}|>{7}|[|]{7})( |$)' -- docs data 'scripts/*.py'; then echo 'These lines still hold a conflict.'; exit 1; fi
if at ls-files --others --exclude-standard | grep .; then
  echo 'These files in work/repo are new and belong to no batch. Delete them or add them with git, then run rehearse.sh --continue.'; exit 1
fi
./regen.sh "$copy"; at add -A; ./checks.sh "$copy"
{ head -n 1 published.txt; cat work/new.txt; } > work/published.txt
change=$(at diff --cached --shortstat HEAD); echo "Difference to the last commit:${change:- none}"
