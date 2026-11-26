# Networking and SSH

## Introduction

This file covers the minimum networking knowledge needed to deploy or debug anything that talks over a network — which, by this point in the repository, includes [`../FastAPI/README.md`](../FastAPI/README.md)'s API, [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s deployment target (a VPS), and [`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md)'s tracking server.

## Prerequisites

[`02-permissions-processes-and-services.md`](./02-permissions-processes-and-services.md).

## Core Concepts

### IP addresses and ports

An IP address identifies a machine on a network; a **port** (0–65535) identifies a specific service/process on that machine. `mlflow server --host 127.0.0.1 --port 5000` ([`../MLOps/02-experiment-tracking-with-mlflow.md`](../MLOps/02-experiment-tracking-with-mlflow.md)'s own example command) binds the MLflow UI to port 5000 on the loopback address `127.0.0.1` ("this same machine, not reachable from outside it").

```bash
ip addr show                # list this machine's network interfaces and their IP addresses
ping google.com               # check basic connectivity and round-trip latency to a host
```

### `curl` and `wget` — talking to HTTP services from the command line

```bash
curl http://127.0.0.1:8000/                      # GET request, print the response body
curl -X POST http://127.0.0.1:8000/items/ \
     -H "Content-Type: application/json" \
     -d '{"name": "Test", "quantity": 1, "price": 9.99, "category": "Test"}'
wget https://example.com/file.zip                  # download a file
```

This `curl -X POST ...` command is a real, direct way to test your own `fast/main.py` endpoint from [`../FastAPI/02-building-the-api.md`](../FastAPI/02-building-the-api.md) without writing any test code — useful for quick manual checks, though [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md)'s `TestClient` remains the right tool for a real, repeatable test suite.

### SSH — remote access

```bash
ssh user@remote-server.com                 # open a remote shell session
ssh -i ~/.ssh/my_key.pem user@server        # authenticate with a specific private key
scp local_file.txt user@server:/remote/path/   # copy a file TO a remote machine
scp user@server:/remote/file.txt .              # copy a file FROM a remote machine
```

SSH (Secure Shell) is how you'd actually reach the VPS your own `CI/CD/cd.yml` diagram names as its deployment target ([`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)) — connecting to administer it, or `scp`-ing a config file over. Key-based authentication (`-i your_key.pem`) is standard and more secure than password authentication, since a private key is far harder to brute-force or guess than most passwords, and never needs to be typed or transmitted.

### Why this matters for deployment specifically

`CI/CD/cd.yml`'s diagram (`Build Docker Image → Push → GHCR → Deploy to VPS`) ends at a step this folder's content directly enables: SSH-ing into the VPS (or, more commonly in a real automated pipeline, having the VPS itself `ssh`-pull and `docker run` the newly pushed image), and `curl` is the natural first tool to verify a freshly deployed FastAPI or MLflow service is actually responding before considering the deployment successful.

## Common Misconceptions

- **"`127.0.0.1` and your machine's real network IP address are the same thing."** `127.0.0.1` (loopback) is only reachable from the same machine — a service bound to it is invisible to any other machine on the network, even on the same local network, unlike a service bound to `0.0.0.0` or the machine's actual assigned IP.
- **"`ping` working means a specific service/port is reachable."** `ping` only tests basic network connectivity (ICMP) — a service on a specific port can be completely down or blocked by a firewall even while `ping` succeeds.
- **"SSH key-based auth is just a more convenient password."** It's a fundamentally different and stronger authentication mechanism (asymmetric cryptography) — losing a private key is a much more serious event than forgetting a password, since anyone with the key file can authenticate as you with no further secret needed.

## Summary

IP addresses and ports identify machines and specific services on them; `curl`/`wget` let you interact with HTTP services directly from the terminal, useful for testing your own FastAPI/MLflow endpoints; SSH provides secure remote shell access and file transfer, the mechanism underneath any real deployment to a remote server.

## Next

[`04-bash-scripting-and-troubleshooting.md`](./04-bash-scripting-and-troubleshooting.md).

## Practice

[`../Exercises/linux.md`](../Exercises/linux.md).
