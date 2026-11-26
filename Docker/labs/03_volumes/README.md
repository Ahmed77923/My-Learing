# Lab 03 — Volumes

## Goal

See the difference between a container's own (ephemeral) filesystem and a
named volume that survives across `docker run` invocations.

## Files

- `app.py` — appends a timestamp to `/data/visits.log` and prints the full
  history.
- `Dockerfile` — same shape as Lab 02.

## Instructions

```bash
cd Docker/labs/03_volumes
docker build -t lab03-volumes .
docker volume create lab03-data

# Run 3 times with the SAME named volume mounted at /data
docker run --rm -v lab03-data:/data lab03-volumes
docker run --rm -v lab03-data:/data lab03-volumes

# Run once WITHOUT the volume — a fresh, empty filesystem every time
docker run --rm lab03-volumes

# cleanup
docker volume rm lab03-data
docker rmi lab03-volumes
```

## Expected Output (actually captured on this machine)

```
=== RUN 1 (volume) ===
Total visits recorded in /data/visits.log: 1
 - visited at 2026-11-25T06:34:43.539996+00:00
=== RUN 2 (no volume, fresh) ===
Total visits recorded in /data/visits.log: 1
 - visited at 2026-11-25T06:34:44.784099+00:00
=== RUN 3 (same volume again) ===
Total visits recorded in /data/visits.log: 2
 - visited at 2026-11-25T06:34:43.539996+00:00
 - visited at 2026-11-25T06:34:46.144758+00:00
```

Runs 1 and 3 share the same volume, so the log accumulates to 2 entries.
Run 2 used no volume at all, so it got a brand-new, empty `/data` and the
count reset to 1 — and that container's writes vanished with `--rm`.

## Tasks

1. Inspect where Docker actually stores the volume's data on the host:
   `docker volume inspect lab03-data` → look at `Mountpoint`.
2. Replace the named volume with a bind mount to a folder on your host
   (`-v $(pwd)/host_data:/data`) and open `host_data/visits.log` directly
   with a text editor while it still exists.
3. Run `docker run --rm -v lab03-data:/data:ro lab03-volumes` (note `:ro`) and
   observe the write fail — explain why.

## Challenge

Modify `app.py` so two containers can safely append to the same log file
concurrently without corrupting it (hint: file locking, or have each
container write to its own file inside the shared volume instead).
