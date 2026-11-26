# Lab 01 — Filesystem

Theory: [`../../01-filesystem-and-shell-basics.md`](../../01-filesystem-and-shell-basics.md)

## Setup

```bash
mkdir -p ~/linux_lab_sandbox/lab01 && cd ~/linux_lab_sandbox/lab01
```

Everything below happens inside this sandbox directory. Nothing outside it is touched.

## Instructions & Commands

1. Create a small project tree:

```bash
mkdir -p projects/alpha projects/beta
touch projects/alpha/notes.txt projects/beta/data.csv
echo "hello world" > projects/alpha/notes.txt
```

`mkdir -p` creates parent directories as needed without erroring if they already exist. `touch` creates an empty file (or updates its timestamp if it exists). `echo "..." > file` overwrites `file` with that text.

2. Inspect what you built:

```bash
pwd
ls -la
find . -type f
```

`pwd` prints the current directory (an absolute path). `ls -la` lists all entries (`-a` includes dotfiles) in long format (`-l`: permissions, owner, size, mtime). `find . -type f` recursively lists only regular files under `.`.

### Expected output (verified)

```
$ pwd
/home/<you>/linux_lab_sandbox/lab01

$ ls -la
total 0
drwxr-xr-x.  3 ahmed_alsafi ahmed_alsafi  60 Nov 25 08:33 .
drwxrwxrwt. 29 root         root         720 Nov 25 08:33 ..
drwxr-xr-x.  4 ahmed_alsafi ahmed_alsafi  80 Nov 25 08:33 projects

$ find . -type f
./projects/beta/data.csv
./projects/alpha/notes.txt
```

3. Confirm the content you wrote:

```bash
cat projects/alpha/notes.txt
```
Expected: `hello world`

## Task

- Use `find . -maxdepth 2` to list only the top two levels of the tree.
- Use `grep -rl "hello"` to find which file(s) under `projects/` contain the word "hello".
- Copy `projects/alpha/notes.txt` to `projects/beta/notes_copy.txt` with `cp`, then move it to `projects/beta/notes_final.txt` with `mv`.

## Challenge

Write a single-line `find` command that deletes every empty file under `projects/` **inside this sandbox only** (hint: `find projects -type f -empty -delete`). Verify with `find . -type f` before and after. Do not run this outside your sandbox directory.
