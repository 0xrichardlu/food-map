#!/bin/sh
# Usage: scripts/list.sh <cityId> "<City name>"
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
C=$(cd "$DIR" && python3 -c "import select_lib as s; print(s.COUNTRY.get('$1', 'DE'))")
sed "s/__CITY__/$1/; s/__COUNTRY__/$C/; s/__CNAME__/$2/; s/__WORKER__/${W:-scan}/" "$DIR/gmaps-list.js" | ego-browser nodejs
