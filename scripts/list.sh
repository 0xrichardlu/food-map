#!/bin/sh
# Usage: scripts/list.sh <cityId> "<City name>"
set -e
DIR="$(cd "$(dirname "$0")" && pwd)"
sed "s/__CITY__/$1/; s/__CNAME__/$2/; s/__WORKER__/${W:-scan}/" "$DIR/gmaps-list.js" | ego-browser nodejs
