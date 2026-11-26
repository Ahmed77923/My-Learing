#!/usr/bin/env bash
set -euo pipefail

SRC_DIR="${1:-.}"
DEST_DIR="archive_$(date +%Y%m%d_%H%M%S)"

mkdir -p "$DEST_DIR"
count=0
for f in "$SRC_DIR"/*.txt; do
    [ -e "$f" ] || continue
    cp "$f" "$DEST_DIR/"
    count=$((count + 1))
done

echo "archived $count file(s) into $DEST_DIR"
