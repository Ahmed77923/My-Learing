# Bash Scripting and Troubleshooting

## Introduction

This file covers writing repeatable shell scripts, understanding disk usage, reading system logs, and a general troubleshooting method — the skills that turn "I know individual commands" into "I can automate and debug a real workflow."

## Prerequisites

[`01-filesystem-and-shell-basics.md`](./01-filesystem-and-shell-basics.md) through [`03-networking-and-ssh.md`](./03-networking-and-ssh.md).

## Core Concepts

### A real bash script, built from this repository's own needs

```bash
#!/usr/bin/env bash
set -euo pipefail   # exit on error, exit on unset variable, fail a pipeline if any command in it fails

TIMESTAMP=$(date +%Y%m%d_%H%M%S)
OUTPUT_DIR="ResNet18/outputs"
ARCHIVE_DIR="ResNet18/outputs_archive/${TIMESTAMP}"

echo "Running ResNet18 training..."
python ResNet18/train.py

echo "Archiving outputs to ${ARCHIVE_DIR}..."
mkdir -p "${ARCHIVE_DIR}"
cp -r "${OUTPUT_DIR}"/* "${ARCHIVE_DIR}/"

echo "Done. Archived to ${ARCHIVE_DIR}"
```

This is exactly [`../00_Roadmap/learning-roadmap.md`](../00_Roadmap/learning-roadmap.md)'s Stage 0 "build" suggestion, made concrete: automating `ResNet18/train.py` and archiving its `outputs/`. `set -euo pipefail` is close to mandatory in any real script: without `-e`, a failing command (e.g. `python ResNet18/train.py` crashing) wouldn't stop the script — it would barrel ahead into `cp -r` on possibly incomplete or missing output files, silently producing a corrupted archive instead of an obvious failure.

### Variables, conditionals, and loops in bash

```bash
MODEL_NAME="yolo11n"

if [ -f "${MODEL_NAME}.pt" ]; then
    echo "Model checkpoint found."
else
    echo "Model checkpoint missing — run training first."
    exit 1
fi

for f in YOLO/*.py; do
    echo "Checking ${f}..."
    python -m py_compile "${f}"
done
```

**Why quoting variables (`"${MODEL_NAME}"`) matters:** an unquoted variable containing a space (exactly the situation this repository's own path, `"My learing/My-Learing"`, would create) gets word-split by the shell into multiple arguments — the same gotcha from [`01-filesystem-and-shell-basics.md`](./01-filesystem-and-shell-basics.md)'s `cd` example, but now inside a script where a silent word-split can cause a much more confusing failure than at an interactive prompt.

### Disk management

```bash
df -h                       # disk space used/available, per filesystem, human-readable
du -sh ResNet18/data/        # total size of a specific directory
du -sh */ | sort -rh | head -5   # find the 5 largest top-level folders — useful given yolo11n.pt/
                                   # yolo26n.pt and ResNet18/data/'s CIFAR-10 archive are multi-MB
free -h                       # memory (RAM) usage, human-readable
```

`du -sh */ | sort -rh | head -5` is a genuinely useful one-liner for a repository exactly like this one, which has large binary artifacts (pretrained weights, CIFAR-10 archives) mixed in with small text/code files — it immediately shows you where disk space is actually going.

### Logs and `journalctl`

```bash
journalctl -u docker --since "1 hour ago"     # a specific service's recent logs
journalctl -f                                  # follow ALL system logs live
journalctl -p err                               # only error-level and above messages
```

`journalctl` reads `systemd`'s centralized log (the "journal") — the standard place to look when a *service* (as opposed to a script you ran directly in your terminal, whose output you can already see) misbehaves.

### A general troubleshooting method

```text
1. Reproduce the problem reliably — a bug you can't reproduce is extremely hard to fix with
   confidence; random, intermittent failures need MORE investigation, not less.
2. Isolate: is it the code, the data, the environment (missing package, wrong Python version,
   insufficient permissions), or the network?
3. Check the obvious first: does the file/path actually exist (ls), is the process actually
   running (ps), is the service actually listening (curl, from 03-networking-and-ssh.md)?
4. Read the FULL error message/traceback, top to bottom — the root cause is often several lines
   away from the final, most visible error line.
5. Change ONE thing at a time, and re-test after each change — changing several things at once
   makes it impossible to know which change actually fixed (or didn't fix) the problem.
```

This mirrors exactly the discipline [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md) implicitly relies on: CI exists specifically to catch step 1 (reproduce reliably, automatically, on every change) before a human even needs to manually troubleshoot anything.

## Common Misconceptions

- **"A bash script without `set -e` behaves the same as one with it, as long as the commands are correct."** Without `set -e`, a script continues executing every subsequent line even after an earlier command fails — this is a very easy way to end up silently running later steps against broken or missing intermediate results.
- **"`du` and `df` measure the same thing."** `df` reports filesystem-level space usage (an entire mounted volume); `du` reports space used by specific files/directories you point it at — using the wrong one gives a technically-correct but practically useless answer to "why is my disk full."

## Summary

`set -euo pipefail` plus quoted variables make bash scripts fail loudly and predictably instead of silently continuing on broken state; `df`/`du`/`free` diagnose disk and memory usage at different granularities; `journalctl` is where to look for service-level (not script-level) problems; and systematic, one-change-at-a-time troubleshooting beats guessing.

## Practice

[`../Exercises/linux.md`](../Exercises/linux.md) — write the archiving script above yourself, then deliberately break it (remove `set -e`, introduce an unquoted variable) and observe the difference.
