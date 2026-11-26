# Lab 04 — Networking

Theory: [`../../03-networking-and-ssh.md`](../../03-networking-and-ssh.md)

## Setup

```bash
mkdir -p ~/linux_lab_sandbox/lab04 && cd ~/linux_lab_sandbox/lab04
```

No destructive or external-scanning commands are used here — everything targets your own loopback interface or well-known public endpoints over plain HTTP(S) GET/HEAD requests.

## Instructions & Commands

1. Inspect your loopback network interface:

```bash
ip addr show lo
```

### Expected output (verified)

```
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host noprefixroute
```

`lo` is the loopback interface — traffic to `127.0.0.1` never leaves the machine. This is what `uvicorn`/`mlflow server` bind to by default when you run them locally (see [`../../../FastAPI/`](../../../FastAPI/README.md), [`../../../MLOps/`](../../../MLOps/README.md)).

2. Make a real HTTP request and inspect only the headers:

```bash
curl -sI https://pypi.org | head -3
```

### Expected output (verified)

```
HTTP/2 200
content-security-policy: base-uri 'self'; ...
referrer-policy: origin-when-cross-origin
```

`-s` silences the progress meter, `-I` sends a `HEAD` request (headers only, no body).

## Task

- Start `mlflow ui` or `uvicorn` (from [`../../../fast/`](../../../fast/README.md)) in one terminal, note the port it binds (e.g. `5000` or `8000`), then from another terminal run `curl -s http://127.0.0.1:<port>/` and confirm you get a response.
- Use `ss -tulpn | grep <port>` to see which process is listening on that port (`ss` is the modern replacement for `netstat`).
- Use `ping -c 4 127.0.0.1` and explain, from the output, what RTT (round-trip time) tells you.

## Challenge

With `uvicorn` running (from `fast/`), use `curl` with `-X POST` and a JSON `-d` body to hit one of its endpoints end-to-end from the terminal, without opening a browser or the `/docs` UI — this is the same task as [`../../../Exercises/linux.md`](../../../Exercises/linux.md) exercise 8; use this lab's `ip`/`ss`/`curl` commands to also report, before your `curl` call, which local address and port the server is actually bound to.
