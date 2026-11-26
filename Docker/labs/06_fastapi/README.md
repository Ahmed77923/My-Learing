# Lab 06 — FastAPI in Docker

## Goal

Containerize a real FastAPI service and hit it with `curl` from the host,
the same pattern used by `../../04-containerizing-python-fastapi-and-ml.md`.
This is a fresh, minimal app written for this lab (same style as
[`../../../fast/main.py`](../../../fast/main.py), which is untouched
original work, not modified here).

## Files

- `app.py` — a small items API (`GET /`, `GET /items/`, `POST /items/`,
  `GET /items/{id}`).
- `requirements.txt` — `fastapi`, `uvicorn`.
- `Dockerfile` — installs deps, `EXPOSE 8000`, runs `uvicorn`.

## Instructions

```bash
cd Docker/labs/06_fastapi
docker build -t lab06-fastapi .
docker run -d --rm --name lab06-fastapi-run -p 18000:8000 lab06-fastapi

curl http://localhost:18000/
curl http://localhost:18000/items/
curl -X POST http://localhost:18000/items/ -H "Content-Type: application/json" -d '{"name":"Mouse","price":19.99}'
curl -o /dev/null -w "%{http_code}\n" http://localhost:18000/items/999

docker stop lab06-fastapi-run
docker rmi lab06-fastapi
```

`-p 18000:8000` maps host port 18000 → container port 8000, so the API
inside the isolated container network namespace is reachable from outside.

## Expected Output (actually captured on this machine)

```
=== root ===
{"message":"Running inside Docker"}
=== list items ===
[{"name":"Keyboard","price":49.99,"id":1}]
=== create item ===
{"name":"Mouse","price":19.99,"id":2}
=== get item 404 ===
404
```

## Tasks

1. Open `http://localhost:18000/docs` in a browser while the container is
   running — FastAPI's auto-generated Swagger UI works identically inside a
   container as it would running locally.
2. Change `EXPOSE 8000` / the `-p` mapping to a different host port and
   confirm the container-internal port doesn't need to change.
3. Add a `HEALTHCHECK` instruction to the `Dockerfile` that curls `/` and
   watch `docker ps` show a `(healthy)` status.

## Challenge

Turn this into a two-stage `docker-compose.yml` (like Lab 05) that also runs
`../../../fast/main.py`'s dependencies-free app as a second service on a
different port, so both FastAPI apps run side by side — without modifying
anything under `fast/`.
