# Lab 05 — Bash Scripting

Theory: [`../../04-bash-scripting-and-troubleshooting.md`](../../04-bash-scripting-and-troubleshooting.md)

This lab includes a real, tested script: [`backup_sandbox.sh`](./backup_sandbox.sh).

## Setup

```bash
mkdir -p ~/linux_lab_sandbox/lab05 && cd ~/linux_lab_sandbox/lab05
```

## The script

```bash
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
```

### Explanation

- `set -euo pipefail`: `-e` exits on the first failing command, `-u` errors on unset variables, `pipefail` makes a pipeline fail if any stage fails (not just the last). This is the standard "fail fast" header for real scripts — see [`../../04-bash-scripting-and-troubleshooting.md`](../../04-bash-scripting-and-troubleshooting.md).
- `"${1:-.}"` / `"${2:-...}"`: positional arguments with defaults — if you don't pass a source/dest, it falls back to the current directory / a default backups folder.
- `$(date +%Y%m%d_%H%M%S)`: command substitution to build a sortable, collision-free timestamp.
- `cp -r "$SOURCE_DIR"/. "$DEST"/`: the trailing `/.` copies the *contents* of the source directory, not the directory itself, into the destination.

## Run it (verified)

```bash
chmod +x backup_sandbox.sh
mkdir -p demo_src && echo "a" > demo_src/a.txt && echo "b" > demo_src/b.txt
./backup_sandbox.sh demo_src demo_backups
ls demo_backups
```

Actual output from running this exact sequence:

```
Backed up 'demo_src' -> 'demo_backups/backup_20261125_083404' (2 files)
backup_20261125_083404
```

(your timestamp will differ — that's expected and correct)

## Task

- Run the script twice in a row and confirm it creates two separate timestamped backup folders rather than overwriting the first.
- Run it with a source directory that doesn't exist (e.g. `./backup_sandbox.sh does_not_exist`) and confirm you get the `Error:` message and a non-zero exit code (`echo $?` right after).
- Modify the script to also print the total size of the backup using `du -sh "$DEST"`.

## Challenge

Extend the script so it also writes a plain-text manifest (`manifest.txt`) inside each backup folder listing every file that was copied, one per line, generated with `find "$DEST" -type f`. Then write a *second* script, `restore_sandbox.sh`, that takes a backup folder as its argument and copies it back to a `restored/` directory, reusing the same `set -euo pipefail` safety header. Test both scripts end-to-end inside `~/linux_lab_sandbox/lab05` only.
