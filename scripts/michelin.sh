#!/bin/sh
# Usage: scripts/michelin.sh <cityId>   (env W=worker name). Skips if scripts/out/<cityId>-michelin.json exists.
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
[ -f "$DIR/out/$1-michelin.json" ] && { echo "michelin cached $1"; exit 0; }
SLUGS=$(cd "$DIR" && python3 -c "import json,sys,select_lib as s; print(json.dumps(s.MICHELIN_SLUGS['$1']))")
CENTER=$(cd "$DIR" && python3 -c "import json,select_lib as s; print(json.dumps(list(s.CENTERS['$1'])))")
sed "s|__CITY__|$1|; s|__SLUGS__|$SLUGS|; s|__CENTER__|$CENTER|; s|__WORKER__|${W:-scan}|" "$DIR/michelin.js" | ego-browser nodejs
