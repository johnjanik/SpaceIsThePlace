#!/usr/bin/env bash
# publish.sh   carry the rehearsed text into the working tree and note the batches in published.txt. Commit the result yourself.
set -euo pipefail
cd "$(dirname "$0")"
test -f work/published.txt || { echo 'There is no finished rehearsal. Run rehearse.sh first.'; exit 1; }
if [ "$(git -C work/repo rev-parse HEAD)" != "$(git rev-parse HEAD)" ]; then echo 'There is a new commit since the rehearsal, here or in work/repo. Run rehearse.sh again.'; exit 1; fi
if git -C work/repo status --porcelain | grep '^.[^ ]'; then echo 'These files in work/repo changed after the checks. Run rehearse.sh --continue.'; exit 1; fi
late=$(find ./*.json ./*.py $(sed -nE 's|^([AS]..) .*|batches/\1.json batches/\1.second.json rulings/\1.json|p' work/new.txt) -newer work/new.txt 2> /dev/null || true)
if [ -n "$late" ]; then echo 'These files changed after the rehearsal. Run rehearse.sh again.'; echo "$late"; exit 1; fi
git -C work/repo diff-index -p --cached --binary --no-ext-diff HEAD > work/change.patch      # no setting of the user changes this format
if [ -s work/change.patch ]; then git -C "$(git rev-parse --show-toplevel)" apply --whitespace=nowarn "$PWD/work/change.patch"; fi
mv work/published.txt published.txt
./checks.sh
git worktree remove --force "$PWD/work/repo"
echo 'Commit the changed pages, published.txt and the files of this folder that belong to the published batches together.'
