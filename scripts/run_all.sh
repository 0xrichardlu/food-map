#!/bin/bash
# Full pipeline for all new cities: category lists -> candidate pick -> detail scan.
cd /Users/richard/Projects/food-map
CITIES=(koeln:Köln bonn:Bonn essen:Essen dortmund:Dortmund muenster:Münster aachen:Aachen duisburg:Duisburg bochum:Bochum wuppertal:Wuppertal bielefeld:Bielefeld)
for pair in "${CITIES[@]}"; do
  id="${pair%%:*}"; name="${pair#*:}"
  echo "== $id list"; scripts/list.sh "$id" "$name" > "scripts/out/$id-list.log" 2>&1 || echo "LIST FAIL $id"
  (cd scripts && python3 select.py "$id" | tail -1)
  echo "== $id scan"; scripts/scan.sh "$id" > "scripts/out/$id-scan.log" 2>&1 || echo "SCAN FAIL $id"
  echo "done $id $(date +%H:%M)"
done
