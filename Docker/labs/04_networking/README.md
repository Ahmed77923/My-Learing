# Lab 04 — Networking

## Goal

Make two separate containers talk to each other by name, using Docker's
embedded DNS on a user-defined network.

## Files

- `server.py` / `Dockerfile.server` — a tiny stdlib HTTP server on port 8080.
- `client.py` / `Dockerfile.client` — fetches `http://server:8080` (note:
  `server`, not an IP — this only resolves inside the shared network).

## Instructions

```bash
cd Docker/labs/04_networking
docker build -t lab04-server -f Dockerfile.server .
docker build -t lab04-client -f Dockerfile.client .

docker network create lab04-net
docker run -d --rm --name server --network lab04-net lab04-server

docker run --rm --network lab04-net lab04-client       # works
docker run --rm lab04-client                           # fails: no shared network

docker stop server
docker network rm lab04-net
docker rmi lab04-server lab04-client
```

## Expected Output (actually captured on this machine)

```
=== CLIENT RUN (shared network) ===
Client received: Hello from the server container!

=== NO NETWORK TEST (should fail) ===
...
socket.gaierror: [Errno -2] Name or service not known
...
urllib.error.URLError: <urlopen error [Errno -2] Name or service not known>
```

On the shared `lab04-net` network, Docker's embedded DNS resolves the
hostname `server` (set via `--name server`) to that container's internal IP.
Without a shared user-defined network, there's no DNS entry for `server` at
all — `getaddrinfo` fails immediately, proving the containers are network-
isolated by default.

## Tasks

1. Run `docker network inspect lab04-net` and find both containers' internal
   IPs in the `Containers` section.
2. Try connecting by IP instead of by name from the client (hardcode the IP
   you found) — it should also work, showing the name is just DNS convenience
   on top of real IP connectivity.
3. Start a third container on the same network and curl the server from it
   too, to confirm it's not a 1-to-1 link.

## Challenge

Add a second server replica (`--name server2`) and modify `client.py` to try
`server` then fall back to `server2` — a minimal, manual version of what a
load balancer / service discovery system does for you automatically.
