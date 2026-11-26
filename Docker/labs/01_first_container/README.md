# Lab 01 — First Container

## Goal

Build the smallest possible image and understand `docker build` → `docker run`.

## Files

- `Dockerfile` — `FROM alpine:3.19`, prints a message with `CMD`.

## Instructions

```bash
cd Docker/labs/01_first_container
docker build -t lab01-first-container .
docker run --rm lab01-first-container
docker images lab01-first-container
docker rmi lab01-first-container   # cleanup
```

`--rm` removes the container as soon as it exits, so you don't accumulate
stopped containers while experimenting.

## Expected Output (actually captured on this machine)

```
=== RUN ===
Hello from inside a container! Hostname will differ from your host.
=== IMAGES ===
IMAGE                          ID             DISK USAGE   CONTENT SIZE
lab01-first-container:latest   3a2ed2c355d5       12.5MB         3.42MB
```

## Tasks

1. Change the `CMD` message and rebuild — notice `docker build` reuses the
   cached `FROM` layer and only re-executes the changed step.
2. Run `docker run lab01-first-container` *without* `--rm`, then `docker ps -a`
   — see the stopped container still exists. Remove it with `docker rm`.
3. Run `docker inspect lab01-first-container` and find the `Labels` field you
   set with `LABEL`.

## Challenge

Change the base image to `busybox:1.36` instead of `alpine:3.19`. Rebuild and
compare `docker images` sizes between the two.
