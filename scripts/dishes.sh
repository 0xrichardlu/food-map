#!/bin/bash
# Usage: scripts/dishes.sh <worker> <city> [city...] — popular dishes + review quotes for built cities
DIR="$(cd "$(dirname "$0")" && pwd)"
W="$1"; shift
# memory guard: wait while less than 25% free
while [ "$(memory_pressure | awk '/free percentage/ {gsub("%",""); print $5}')" -lt 25 ]; do sleep 60; done
sed "s/__CITIES__/$*/; s/__WORKER__/$W/" "$DIR/gmaps-dishes.js" | ego-browser nodejs
