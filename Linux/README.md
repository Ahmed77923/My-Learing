# Linux

**Status: reference material.** You run everything in this repository — training scripts, `mlflow server`, Docker, Git — from a terminal, almost certainly on a Linux machine (your environment is Fedora-based). This folder teaches the shell and system administration skills that sit underneath every command you've already been running.

## What's here

| File | Covers |
|---|---|
| [`01-filesystem-and-shell-basics.md`](./01-filesystem-and-shell-basics.md) | Linux architecture (kernel/userspace), filesystem hierarchy, the shell, essential commands, file/directory management, searching, pipes, redirection |
| [`02-permissions-processes-and-services.md`](./02-permissions-processes-and-services.md) | Users/groups, permissions, processes, `systemd`/services, package management (`dnf`), environment variables |
| [`03-networking-and-ssh.md`](./03-networking-and-ssh.md) | Networking basics, `ip`, `ping`, `curl`/`wget`, SSH |
| [`04-bash-scripting-and-troubleshooting.md`](./04-bash-scripting-and-troubleshooting.md) | Bash scripting, storage/disk management, logs (`journalctl`), troubleshooting |

A full command reference table is folded into each file's relevant section rather than kept separately, so every command is introduced with the concept it belongs to.

## Prerequisites

None.

## Practice

[`../Exercises/linux.md`](../Exercises/linux.md) — terminal labs, not notebooks; these exercises are meant to be run directly in your shell.
