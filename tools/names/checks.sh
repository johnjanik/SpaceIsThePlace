#!/usr/bin/env bash
# checks.sh [working tree]   run every check script of the repository, four at a time, and print the failures
cd "${1:-$(dirname "$0")/../..}" || exit 1
export logs=$(mktemp -d); trap 'rm -r "$logs"' EXIT
one() { python3 "$1" > "$logs/$(basename "$1").log" 2>&1 || { echo "FAIL $1"; tail -n 3 "$logs/$(basename "$1").log" | cut -c1-300; touch "$logs/failed"; }; }
export -f one
ls scripts/check*.py | xargs -P 4 -I{} bash -c 'one {}'
echo "$(ls scripts/check*.py | wc -l | tr -d ' ') check scripts run"
grep -h passed "$logs/check_data_selftest.py.log"
test ! -e "$logs/failed"
