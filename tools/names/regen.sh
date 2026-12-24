#!/usr/bin/env bash
# regen.sh [working tree]   make every derived file of the repository again, in the documented order
cd "${1:-$(dirname "$0")/../..}" || exit 1
log=$(mktemp); trap 'rm -f "$log"' EXIT
for s in build_review_view.py build_evidence_view.py build_bundle.py "check_visualization_manifest.py --write" "check_pilot_05.py --write" \
         check_data.py "check_chart_inventory.py --write" "build_release_report.py --write"; do
  python3 scripts/$s > "$log" 2>&1 || { echo "FAIL $s"; tail -n 5 "$log"; exit 1; }
done
