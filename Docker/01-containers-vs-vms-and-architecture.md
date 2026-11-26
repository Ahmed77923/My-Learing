# Containers vs. VMs, and Docker's Architecture

## Introduction

### The problem Docker solves

"It works on my machine" — a program that depends on specific library versions, OS packages, and configuration can behave differently (or fail outright) on a different machine. Docker packages an application *together with* its entire runtime environment (dependencies, OS libraries, configuration) into one portable unit, so "works on my machine" becomes "works anywhere Docker runs," which is precisely why [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s deployment pipeline builds an image rather than just copying source files to a server and hoping the server has the right Python version and packages already installed.

## Prerequisites

[`../Linux/02-permissions-processes-and-services.md`](../Linux/02-permissions-processes-and-services.md) (processes).

## Core Concepts

### Containers vs. virtual machines

```text
Virtual Machine:   emulates an entire separate computer, including its OWN kernel.
                   Strong isolation, but heavy — each VM duplicates a full OS, uses
                   significant memory/disk, and takes seconds to minutes to boot.

Container:          shares the HOST machine's kernel, but isolates everything else
                   (filesystem, processes, network) using kernel features (namespaces,
                   cgroups). Much lighter — starts in milliseconds to seconds, uses far
                   less memory/disk, because there's no duplicated OS kernel.
```

```text
Hardware
   │
   ▼
Host OS Kernel  ──────────────────────┐
   │                                   │  (containers share this kernel)
   ▼                                   ▼
Hypervisor          Container Engine (Docker)
   │                     │
   ▼                     ▼
Guest OS #1          Container A (isolated process, own filesystem view)
Guest OS #2          Container B
(each FULL OS)       Container C
```

**Why this matters practically:** you can run dozens of containers on a laptop that could realistically only run two or three full VMs — this is exactly why containers, not VMs, became the standard unit for deploying individual services (a FastAPI app, a database, an MLflow tracking server) at scale.

### Docker's architecture

```text
Docker CLI (what you type: `docker build`, `docker run`)
      │
      ▼  (talks to, usually over a local socket)
Docker Engine / daemon (dockerd) — the background process that actually
      │                             builds images and runs containers
      ▼
Linux kernel features (namespaces for isolation, cgroups for resource limits)
```

The CLI is just a thin client — every `docker ...` command you type is translated into a request to the Docker daemon, which does the actual work of building image layers or starting/stopping containers using kernel-level isolation primitives underneath.

### Images vs. containers — the distinction that matters most

```text
Image:      a read-only TEMPLATE (filesystem snapshot + metadata) — like a class definition
Container:  a RUNNING (or stopped) INSTANCE of an image, with its own writable layer on top —
            like an object instantiated from that class
```

One image can produce any number of running containers simultaneously, each with its own isolated writable state, all sharing the same underlying read-only image layers — this is directly analogous to [`../Python/02-intermediate-oop-and-patterns.md`](../Python/02-intermediate-oop-and-patterns.md)'s class-vs-instance relationship, and it's exactly why `docker build -t my-image:latest .` (your own `CI/CD/cd.yml`) only needs to run *once* per code change, while `docker run my-image:latest` can be executed many times to spin up multiple independent containers from that same built image.

## Common Misconceptions

- **"A container is just a lightweight virtual machine."** It shares the host kernel — this is a fundamentally different isolation mechanism, not merely a smaller VM, and it's exactly why containers start so much faster and use so much less resource overhead.
- **"An image and a container are the same thing, just different names."** An image is a static template; a container is a live, running instance of it — you can delete a container without touching the image it came from, and start a brand new container from that same image immediately after.
- **"Containers provide the same security isolation as VMs."** Because containers share the host kernel, a kernel-level vulnerability can, in principle, be exploited to escape container isolation in a way that's structurally impossible with a full VM's separate kernel — containers trade some isolation strength for speed and efficiency.

## Summary

Containers share the host kernel and isolate everything else via namespaces/cgroups, making them far lighter than VMs, which emulate an entire separate machine including its own kernel. Docker's CLI talks to a background daemon that builds images (read-only templates) and runs containers (live instances of those templates).

## Next

[`02-images-and-dockerfiles.md`](./02-images-and-dockerfiles.md) — actually building an image.

## Practice

[`../Exercises/docker.md`](../Exercises/docker.md).
