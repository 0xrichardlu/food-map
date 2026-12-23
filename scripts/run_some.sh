#!/bin/bash
# Usage: scripts/run_some.sh <worker> <id:Name>...   (resumable michelin -> list -> select -> scan -> build -> dishes for given cities)
cd /Users/richard/Projects/food-map
W="$1"; shift
for pair in "$@"; do
  id="${pair%%:*}"; name="${pair#*:}"
  # keep RAM in check: wait while free memory is below 25%
  while [ "$(memory_pressure | awk '/free percentage/ {print $NF+0}')" -lt 25 ]; do echo "low memory, waiting $(date +%H:%M)"; sleep 120; done
  (cd scripts && python3 -c "import select_lib as s,sys; sys.exit(0 if '$id' in s.MICHELIN_SLUGS else 1)") && { W=$W scripts/michelin.sh "$id" > "scripts/out/$id-michelin.log" 2>&1 || echo "MICHELIN FAIL $id"; }
  W=$W scripts/list.sh "$id" "$name" > "scripts/out/$id-list.log" 2>&1 || echo "LIST FAIL $id"
  (cd scripts && python3 select.py "$id" > "out/$id-select.log" 2>&1) || echo "SELECT FAIL $id"
  W=$W scripts/scan.sh "$id" > "scripts/out/$id-scan.log" 2>&1 || echo "SCAN FAIL $id"
  (cd scripts && python3 build_city.py "$id" > "out/$id-build.log" 2>&1) || echo "BUILD FAIL $id"
  scripts/dishes.sh "$W" "$id" > "scripts/out/$id-dishes.log" 2>&1 || echo "DISHES FAIL $id"
  # the user took over the browser: stop this worker instead of failing through the queue
  if grep -qs "with the user" scripts/out/$id-*.log; then echo "USER TOOK CONTROL at $id $(date +%H:%M), stopping"; exit 2; fi
  echo "done $id $(date +%H:%M)"
done
