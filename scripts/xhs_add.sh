#!/bin/bash
# Usage: scripts/xhs_add.sh <worker> <id>...   after editing queries/<id>-extra.json: select -> scan (new only) -> build -> dishes
cd /Users/richard/Projects/food-map
W="$1"; shift
for id in "$@"; do
  (cd scripts && python3 select.py "$id" > "out/$id-select.log" 2>&1) || echo "SELECT FAIL $id"
  W=$W scripts/scan.sh "$id" > "scripts/out/$id-xscan.log" 2>&1 || echo "SCAN FAIL $id"
  (cd scripts && python3 build_city.py "$id" > "out/$id-build.log" 2>&1) || echo "BUILD FAIL $id"
  scripts/dishes.sh "$W" "$id" > "scripts/out/$id-dishes.log" 2>&1 || echo "DISHES FAIL $id"
  if grep -qs "with the user" scripts/out/$id-xscan.log scripts/out/$id-dishes.log; then echo "USER TOOK CONTROL at $id"; exit 2; fi
  echo "done $id $(date +%H:%M)"
done
