# Linux Filesystem and Shell Basics

## Introduction

### Kernel vs. userspace

The **kernel** is the core program managing hardware (CPU scheduling, memory, device drivers) with privileged access to the machine; **userspace** is everything else — your shell, Python, Docker — running with restricted privileges, talking to the kernel through system calls. This separation is a deliberate safety boundary: a bug in a userspace program (a crashing Python script) can't directly corrupt kernel memory or take down the whole machine the way a kernel-level fault could.

### Distributions

A Linux **distribution** (Fedora, Ubuntu, Debian, Arch) bundles the Linux kernel with a package manager, default software, and configuration conventions. Your environment is Fedora-based (`dnf` is Fedora's package manager, covered in [`02`](./02-permissions-processes-and-services.md)) — commands and package names in this folder assume that, with notes where another distribution (e.g. Ubuntu's `apt`) would differ.

## Prerequisites

None.

## Core Concepts

### The filesystem hierarchy

```text
/            root — everything starts here, there is no "C:\" equivalent
/home/user   your personal files (this repository lives under /home/ahmed_alsafi/Desktop/...)
/etc         system-wide configuration files
/usr/bin     most installed programs
/var/log     log files
/tmp         temporary files, often cleared on reboot
```

Everything — files, directories, and even devices — is represented as a path in this single unified tree, unlike systems with separate per-drive roots.

### The shell

The shell (commonly `bash` or `zsh`, your "Shell" field shows bash) is the program that reads commands you type and executes them. Every command you've run throughout this repository's setup (`python ResNet18/train.py`, `streamlit run ...`) was interpreted by a shell.

### Essential commands

```bash
pwd                      # print working directory — "where am I?"
ls -la                   # list files, including hidden ones, with details
cd "My learing/My-Learing"   # change directory (quote paths with spaces!)
mkdir -p a/b/c            # create nested directories, no error if they already exist
touch newfile.txt         # create an empty file, or update its modified timestamp
cp source.txt dest.txt    # copy
mv old_name.txt new_name.txt   # move or rename — same command for both
rm file.txt                # delete — NO trash/undo, use with care
rm -r some_directory/      # delete a directory and everything inside it
```

**Why `cd "My learing/My-Learing"` needs quotes:** the shell splits unquoted arguments on whitespace by default — `cd My learing/My-Learing` would be parsed as `cd` with the argument `My`, then a separate, invalid command fragment `learing/My-Learing`. This exact gotcha is why this repository's own path (which contains a space, "My learing") requires quoting in every shell command run against it.

### Searching: `find` and `grep`

```bash
find . -name "*.ipynb"                    # find files by name pattern, recursively
find . -maxdepth 1 -type d                 # find only directories, one level deep
grep -r "mlflow.start_run" ResNet18/        # search file CONTENTS for a pattern, recursively
grep -rn "TODO" . --include="*.py"          # with line numbers, only in .py files
```

`find` searches by filesystem metadata (name, type, size, modification time); `grep` searches by file *content*. Confusing the two is a common beginner mistake — `find` won't tell you which files *contain* a word; `grep` won't tell you which files were modified recently.

### Pipes and redirection

```bash
cat file.txt | grep "error" | wc -l        # pipe: feed one command's output into the next
python train.py > training.log 2>&1        # redirect stdout AND stderr into a file
python train.py >> training.log             # APPEND instead of overwrite
echo "config" < input.txt                   # redirect a file's content IN as input
```

The pipe (`|`) is one of the most powerful ideas in Unix: it chains small, single-purpose programs together into a pipeline, each one's output becoming the next one's input — this is the same "small composable pieces" philosophy as the clean-code advice in [`../Software-Engineering/README.md`](../Software-Engineering/README.md). `2>&1` specifically means "redirect stream 2 (stderr) to wherever stream 1 (stdout) is currently going" — order matters here; writing `2>&1 > file.txt` would not capture stderr into the file the way `> file.txt 2>&1` does, because of the order redirections are processed in.

### `head`, `tail`, `less`, `cat`

```bash
head -n 20 detections.csv     # first 20 lines
tail -n 20 detections.csv     # last 20 lines
tail -f training.log          # follow a GROWING file live (e.g. watch a training run's log)
less large_file.txt            # view a large file page by page, without loading it all into an editor
cat small_file.txt             # dump an entire file to the terminal
```

`tail -f` is the standard way to watch a long-running process's log output in real time — directly useful for monitoring `ResNet18/train.py`'s output if redirected to a file, or watching `YOLO/yolo-webcam/main.py`'s periodic console prints as they happen.

## Common Misconceptions

- **"`rm` moves files to a trash/recycle bin."** It doesn't, by default — deleted files are generally unrecoverable through ordinary means. Treat `rm`, especially `rm -r`, as permanent.
- **"`find` and `grep` do the same kind of search."** `find` matches file metadata (names, types); `grep` matches file contents — pick based on whether you're looking for a filename pattern or text inside files.
- **"Pipes work on files, like redirection does."** Pipes connect two *processes'* standard streams directly; redirection connects a process's stream to a *file*. Different mechanisms, often combined in the same command line.

## Summary

Linux represents everything as one unified filesystem tree rooted at `/`; the shell interprets typed commands; `find`/`grep` search by metadata vs. content respectively; pipes and redirection let you compose small commands into pipelines and capture their output.

## Next

[`02-permissions-processes-and-services.md`](./02-permissions-processes-and-services.md).

## Practice

[`../Exercises/linux.md`](../Exercises/linux.md) — run these exercises in your actual terminal, not a notebook.
