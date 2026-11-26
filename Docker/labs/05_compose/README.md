# Lab 05 — Docker Compose

## Goal

Run a real two-service app (a Python app + Redis) with one command instead of
manually creating networks, volumes, and containers by hand like in Labs
03/04.

## Files

- `app.py` — connects to a `redis` service, increments a counter, prints it.
- `requirements.txt` / `Dockerfile` — builds the `app` image.
- `docker-compose.yml` — two services (`app`, `redis`) + one named volume so
  Redis's data survives `app` restarts.

## Instructions

```bash
cd Docker/labs/05_compose
docker compose up --build app   # first run
docker compose up app           # second run — counter should have grown
docker compose down -v          # full cleanup: containers + network + volume
```

`depends_on` only waits for the container to *start*, not for Redis to be
ready to accept connections — that's why `app.py` retries `PING` in a loop
instead of connecting once and failing.

## Expected Output (actually captured on this machine)

```
=== first run ===
app-1  | This app has been 'hit' 1 time(s) (counter stored in the redis service).
app-1  | HOSTNAME env var inside this container: 0eafe6defeee

=== second run ===
app-1  | This app has been 'hit' 2 time(s) (counter stored in the redis service).
app-1  | HOSTNAME env var inside this container: 0eafe6defeee
```

The count went from 1 to 2 across two separate `docker compose up` calls
because `redis-data` is a named volume Compose kept around between runs —
exactly the persistence idea from Lab 03, applied to a real dependency
(Redis) instead of your own app.

## Tasks

1. Run `docker compose up -d` (detached) then `docker compose logs -f app`,
   then `docker compose ps`.
2. Scale nothing is needed here, but try `docker compose exec redis redis-cli get hits`
   while the stack is up, to read the counter directly.
3. Delete just the volume (`docker compose down` without `-v`, then
   `docker volume ls` — the `redis-data` volume is still there) and confirm
   the count keeps climbing on the next `up`.

## Challenge

Add a third service, `web`, that's a tiny HTTP server exposing the current
hit count on `GET /`, with a `ports: ["8000:8000"]` mapping, and `curl` it
from your host.
