#!/bin/sh
# Usage: scripts/scan.sh <city>   — Google Maps lookups for scripts/queries/<city>.json via ego-browser
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
sed "s/__CITY__/$1/; s/__WORKER__/${W:-scan}/" "$DIR/gmaps-scan.js" | ego-browser nodejs
