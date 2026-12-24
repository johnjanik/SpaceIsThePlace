#!/usr/bin/env bash
# publish.sh   carry the rehearsed text into the working tree and note the batches in published.txt. Commit the result yourself.
set -euo pipefail
cd "$(dirname "$0")"
test -f work/published.txt || { echo 'There is no finished rehearsal. Run rehearse.sh first.'; exit 1; }
git -C work/repo diff --cached --binary HEAD > work/change.patch
if [ -s work/change.patch ]; then git -C "$(git rev-parse --show-toplevel)" apply "$PWD/work/change.patch"; fi
mv work/published.txt published.txt
./checks.sh
git worktree remove --force "$PWD/work/repo"
