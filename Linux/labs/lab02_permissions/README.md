# Lab 02 — Permissions

Theory: [`../../02-permissions-processes-and-services.md`](../../02-permissions-processes-and-services.md)

## Setup

```bash
mkdir -p ~/linux_lab_sandbox/lab02 && cd ~/linux_lab_sandbox/lab02
```

## Instructions & Commands

1. Create a file and lock it down to owner-only read/write:

```bash
touch secret.txt
chmod 600 secret.txt
ls -l secret.txt
```

`chmod 600` sets permissions to `rw-------` (owner: read+write, group: none, others: none). The three octal digits map to owner/group/other, each a sum of read=4, write=2, execute=1.

### Expected output (verified)

```
$ ls -l secret.txt
-rw-------. 1 ahmed_alsafi ahmed_alsafi 0 Nov 25 08:33 secret.txt
```

2. Loosen it back to the common default and compare:

```bash
chmod 644 secret.txt
ls -l secret.txt
```

Expected: `-rw-r--r--` (owner read+write, group/others read-only).

3. Check your own identity and group memberships:

```bash
id
whoami
```

### Expected output (verified)

```
$ id
uid=1000(ahmed_alsafi) gid=1000(ahmed_alsafi) groups=1000(ahmed_alsafi),10(wheel),970(docker) ...

$ whoami
ahmed_alsafi
```

Membership in the `docker` group (shown above) is exactly why you can run `docker` commands without `sudo` — see [`../../../Docker/`](../../../Docker/README.md).

## Task

- Create a directory, `chmod 700` it, and explain in your own words why a directory needs the **execute** bit to be enterable (not just read).
- Use `chmod u+x,g-r,o-r secret.txt` (symbolic form) instead of octal, then `ls -l` to confirm the result matches what you expect.
- Use `stat secret.txt` and identify which field shows the permissions in both symbolic and octal form.

## Challenge

Without using `sudo`, try `chmod 000 secret.txt` followed by `cat secret.txt`. Predict the error before running it, then explain why it happens even though you own the file. Restore access afterward with `chmod 600 secret.txt`.
