# Linux

**Status: reference material.** You run everything in this repository — training scripts, `mlflow server`, Docker, Git — from a terminal, almost certainly on a Linux machine. This folder teaches the shell and system administration skills underneath every command you've already been running.

## Theory

- [`01-filesystem-and-shell-basics.md`](./01-filesystem-and-shell-basics.md) — filesystem hierarchy, shell, essential commands
- [`02-permissions-processes-and-services.md`](./02-permissions-processes-and-services.md) — users/groups, permissions, processes, `systemd`
- [`03-networking-and-ssh.md`](./03-networking-and-ssh.md) — networking basics, `ip`, `curl`, SSH
- [`04-bash-scripting-and-troubleshooting.md`](./04-bash-scripting-and-troubleshooting.md) — bash scripting, disk management, logs

## Notebook

- [`linux_commands.ipynb`](./linux_commands.ipynb) — filesystem, permissions, process, and disk commands run for real via `subprocess`, inside a disposable `/tmp` sandbox, with real captured output and exercises.

## Practical Labs

Terminal-based, not notebook-based — some things (permissions, process signals, networking) only mean something when you actually run them in a real shell:

- [`labs/lab01_filesystem/README.md`](./labs/lab01_filesystem/README.md)
- [`labs/lab02_permissions/README.md`](./labs/lab02_permissions/README.md)
- [`labs/lab03_processes/README.md`](./labs/lab03_processes/README.md)
- [`labs/lab04_networking/README.md`](./labs/lab04_networking/README.md)
- [`labs/lab05_bash/README.md`](./labs/lab05_bash/README.md) — includes a real, tested script, [`backup_sandbox.sh`](./labs/lab05_bash/backup_sandbox.sh)

## Exercises

- [`../Exercises/linux.md`](../Exercises/linux.md) — additional terminal exercises that connect Linux commands to this repo's own `ResNet18/`, `fast/`, and MLflow processes.

## Prerequisites

None.
