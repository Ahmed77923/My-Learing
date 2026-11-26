# Permissions, Processes, and Services

## Introduction

This file covers who is allowed to do what (permissions), what's currently running (processes), and how long-running services are managed (`systemd`) — the three concerns that come up the moment more than one user or more than one running program exists on a machine.

## Prerequisites

[`01-filesystem-and-shell-basics.md`](./01-filesystem-and-shell-basics.md).

## Core Concepts

### Users and groups

Every file is owned by a user and a group; every process runs as some user. This is the foundation permissions are built on — "can I modify this file" ultimately reduces to "am I the owning user, in the owning group, or neither."

### Permissions

```bash
ls -l train.py
# -rwxr-xr-- 1 ahmed_alsafi ahmed_alsafi 4096 Nov 20 train.py
#  └┬┘└┬┘└┬┘
#   │  │  └─ others:  r-- (read only)
#   │  └──── group:   r-x (read + execute)
#   └─────── owner:   rwx (read + write + execute)

chmod +x script.sh        # add execute permission
chmod 755 script.sh        # set permissions numerically: owner=7(rwx), group=5(r-x), others=5(r-x)
chown ahmed_alsafi:ahmed_alsafi file.txt   # change owner:group
```

```text
r (read) = 4,  w (write) = 2,  x (execute) = 1  →  sum the bits you want per category
755 = rwx (7) for owner, r-x (5) for group, r-x (5) for others
```

**Why execute permission matters for scripts specifically:** a `.py` or `.sh` file without execute permission can still be *run* via `python script.py` or `bash script.sh` (you're asking another program to read and interpret it), but cannot be run directly as `./script.py` — the shell refuses to treat it as an executable program without that bit set.

### Processes

```bash
ps aux                    # list all running processes, in detail
ps aux | grep python       # find your training script's process, piped through grep (see 01)
top                        # live, continuously updating process monitor
htop                        # a friendlier, colorized alternative to top (may need installing)
kill 12345                  # politely ask process 12345 to terminate (SIGTERM)
kill -9 12345                # forcibly terminate it (SIGKILL) — use when a plain kill doesn't work
```

**Why `kill -9` is a last resort, not a default:** plain `kill` sends `SIGTERM`, which a well-behaved program can catch and use to clean up (close files, save state) before exiting — exactly the kind of graceful shutdown your `YOLO/yolo-webcam/main.py`'s `finally:` block relies on to save its final CSV summaries. `kill -9` (`SIGKILL`) cannot be caught or ignored at all — the process is terminated immediately, with no chance to run cleanup code, potentially leaving files half-written or resources (like a camera handle) not properly released.

### `systemd` and services

`systemd` manages long-running background services (a web server, a database, `mlflow server` if you wanted it to persist across reboots):

```bash
systemctl status docker          # check if a service is running
systemctl start docker            # start it now
systemctl enable docker           # make it start automatically on every boot
journalctl -u docker -f           # follow a service's logs live (see 04 for more on journalctl)
```

### Package management with `dnf`

```bash
sudo dnf install python3-pip     # install a package
sudo dnf update                   # update all installed packages
dnf search tensorflow              # search for a package by name
sudo dnf remove package-name       # uninstall
```

`sudo` ("superuser do") temporarily elevates a command to run with root (administrator) privileges — required for system-wide changes like installing packages, but deliberately *not* the default for every command, so an ordinary typo in a casual command can't accidentally damage system files.

### Environment variables

```bash
export MLFLOW_TRACKING_URI="sqlite:///mlflow.db"
echo $MLFLOW_TRACKING_URI
```

Environment variables configure a process's behavior without hardcoding values into its code — the exact mechanism behind `CI/CD/cd.yml`'s `${{ secrets.GHCR_TOKEN }}` ([`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)), and a standard way to point MLflow at a specific tracking URI ([`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md)) without editing your training script's source code for every environment it runs in.

## Common Misconceptions

- **"`kill` immediately and forcibly stops a process, always."** Plain `kill` sends a *polite* termination request a process can catch and react to — `kill -9` is the forceful, uncatchable version, and reaching for it first can skip a program's own cleanup logic.
- **"`chmod +x` makes a file 'a program.'** It only grants permission to execute — the file still needs a correct shebang line (`#!/usr/bin/env python3`) or to be a genuine compiled binary to actually run correctly when invoked directly.
- **"Environment variables set with `export` persist after the terminal closes."** They don't, by default — persisting them across sessions requires adding the `export` line to a shell startup file (`~/.bashrc`), which is a separate, deliberate step.

## Summary

Permissions (`rwx` for owner/group/others) gate who can read, write, or execute a file; processes can be inspected (`ps`, `top`) and terminated gracefully (`kill`) or forcibly (`kill -9`); `systemd` manages long-running services; `dnf` manages installed packages; environment variables configure programs without hardcoding values into source code.

## Next

[`03-networking-and-ssh.md`](./03-networking-and-ssh.md).

## Practice

[`../Exercises/linux.md`](../Exercises/linux.md).
