#!/usr/bin/env bash
set -euo pipefail

SOURCE_DIR="${1:-.}"
BACKUP_ROOT="${2:-$HOME/linux_lab_sandbox/lab05/backups}"
TIMESTAMP="$(date +%Y%m%d_%H%M%S)"
DEST="$BACKUP_ROOT/backup_$TIMESTAMP"

if [ ! -d "$SOURCE_DIR" ]; then
    echo "Error: source directory '$SOURCE_DIR' does not exist." >&2
    exit 1
fi

mkdir -p "$DEST"
cp -r "$SOURCE_DIR"/. "$DEST"/

FILE_COUNT=$(find "$DEST" -type f | wc -l)
echo "Backed up '$SOURCE_DIR' -> '$DEST' ($FILE_COUNT files)"
