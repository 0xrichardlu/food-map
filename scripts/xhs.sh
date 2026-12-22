#!/bin/sh
# Usage: W=x1 scripts/xhs.sh <cityId> "<kw1>,<kw2>"
DIR="$(cd "$(dirname "$0")" && pwd)"
sed "s/__CITY__/$1/; s/__KW__/$2/; s/__WORKER__/${W:-x}/" "$DIR/xhs-scan.js" | ego-browser nodejs
