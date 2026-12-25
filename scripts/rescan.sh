#!/bin/bash
# Usage: scripts/rescan.sh <worker> <id>...   retry failed Google lookups (null entries), then rebuild + dishes
cd /Users/richard/Projects/food-map
W="$1"; shift
for id in "$@"; do
  while [ "$(memory_pressure | awk '/free percentage/ {print $NF+0}')" -lt 25 ]; do sleep 120; done
  W=$W scripts/scan.sh "$id" > "scripts/out/$id-rescan.log" 2>&1 || echo "SCAN FAIL $id"
  (cd scripts && python3 build_city.py "$id" > "out/$id-build.log" 2>&1) || echo "BUILD FAIL $id"
  scripts/dishes.sh "$W" "$id" > "scripts/out/$id-dishes.log" 2>&1 || echo "DISHES FAIL $id"
  if grep -qs "with the user" scripts/out/$id-rescan.log scripts/out/$id-dishes.log; then echo "USER TOOK CONTROL at $id"; exit 2; fi
  echo "done $id $(date +%H:%M)"
done
