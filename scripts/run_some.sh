#!/bin/bash
# Usage: scripts/run_some.sh <worker> <id:Name>...   (resumable list -> select -> scan for given cities)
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
  echo "done $id $(date +%H:%M)"
done
