#!/bin/bash
# Full pipeline, 5 parallel workers (each its own ego-browser TaskSpace "food map wN").
# Steps per city: category lists -> candidate pick -> detail scan. All steps resume from saved output.
cd /Users/richard/Projects/food-map
worker() {
  local W="$1"; shift
  for pair in "$@"; do
    id="${pair%%:*}"; name="${pair#*:}"
    W=$W scripts/list.sh "$id" "$name" > "scripts/out/$id-list.log" 2>&1 || echo "LIST FAIL $id"
    (cd scripts && python3 select.py "$id" > "out/$id-select.log" 2>&1) || echo "SELECT FAIL $id"
    W=$W scripts/scan.sh "$id" > "scripts/out/$id-scan.log" 2>&1 || echo "SCAN FAIL $id"
    echo "done $id $(date +%H:%M)"
  done
}
worker w1 koeln:Köln wuppertal:Wuppertal &
worker w2 bonn:Bonn bielefeld:Bielefeld &
worker w3 essen:Essen bochum:Bochum &
worker w4 dortmund:Dortmund duisburg:Duisburg &
worker w5 muenster:Münster aachen:Aachen &
wait
echo ALL DONE
