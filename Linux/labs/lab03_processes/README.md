# Lab 03 — Processes

Theory: [`../../02-permissions-processes-and-services.md`](../../02-permissions-processes-and-services.md)

## Setup

```bash
mkdir -p ~/linux_lab_sandbox/lab03 && cd ~/linux_lab_sandbox/lab03
```

## Instructions & Commands

1. Launch a background process and capture its PID:

```bash
sleep 30 &
SLEEP_PID=$!
echo "Backgrounded sleep as PID $SLEEP_PID"
```

`&` runs the command in the background and returns control to the shell immediately. `$!` holds the PID of the last backgrounded job.

2. Inspect it while it's alive:

```bash
ps -p $SLEEP_PID -o pid,ppid,cmd
```

### Expected output (verified, PID will differ each run)

```
$ ps -p 34002 -o pid,ppid,cmd
    PID    PPID CMD
  34002   33971 sleep 2
```

(ran here with `sleep 2` for a fast verification; use `sleep 30` yourself so you have time to inspect it)

3. After it finishes (wait past your sleep duration), confirm it's gone:

```bash
ps -p $SLEEP_PID -o pid,ppid,cmd || echo "process $SLEEP_PID has exited"
```

Verified: once the sleep duration elapses, `ps -p <pid>` returns nothing and exit status 1, so the `||` branch prints the exited message.

## Task

- Run `sleep 60 &` again, then find it by name instead of by stored PID using `pgrep -af sleep` or `ps aux | grep sleep`.
- Send it a graceful termination signal with `kill $SLEEP_PID` (this sends `SIGTERM`, the default and the correct first choice — see [`../../../Exercises/linux.md`](../../../Exercises/linux.md) exercise 5 for why `kill -9`/`SIGKILL` should be a last resort). Confirm with `ps -p $SLEEP_PID` that it's gone.
- Use `ps aux --sort=-%cpu | head -5` to list the 5 most CPU-hungry processes currently running on your machine.

## Challenge

Start three `sleep 120 &` jobs. Use `jobs` to list them from the current shell, then `ps -eo pid,ppid,stat,cmd | grep sleep` to find them system-wide instead. Kill all three in one command using `pkill -f "sleep 120"`, and verify none remain with `pgrep -af "sleep 120"` (no output = none running). Only ever target processes you started yourself in this lab.
