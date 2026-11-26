# Advanced Python: Concurrency, Performance, Testing, Clean Code

## Introduction

This file covers what matters once a Python program needs to do more than one thing at once, needs to be fast, or needs to be trusted by other people (and future you) — concurrency models, performance basics, testing, logging, and clean code principles.

## Prerequisites

[`02-intermediate-oop-and-patterns.md`](./02-intermediate-oop-and-patterns.md).

## Core Concepts

### The GIL, and why Python's concurrency story is unusual

CPython (the standard Python implementation) has a **Global Interpreter Lock (GIL)**: only one thread can execute Python bytecode at a time, even on a multi-core machine. This is the single most important fact shaping every concurrency decision in Python.

```text
I/O-bound work (waiting on a network request, a file read, a webcam frame):
    threading works well — a thread WAITING on I/O releases the GIL, letting another
    thread run meanwhile. This is why threading can still help even with the GIL.

CPU-bound work (heavy numeric computation in pure Python):
    threading does NOT help — only one thread runs Python bytecode at a time regardless.
    multiprocessing (separate processes, each with its own GIL) is the real answer.
```

**The important exception:** NumPy, PyTorch, and similar libraries release the GIL internally during their actual heavy computation (which happens in optimized C/CUDA code, not Python bytecode) — this is exactly why `ResNet18/train.py`'s GPU-bound matrix operations aren't bottlenecked by the GIL the way pure-Python numeric code would be.

### Threading

```python
import threading

def download_image(url, results, index):
    results[index] = requests.get(url).content

threads = [threading.Thread(target=download_image, args=(url, results, i)) for i, url in enumerate(urls)]
for t in threads: t.start()
for t in threads: t.join()
```

Good for exactly the I/O-bound case above — downloading several files concurrently, where each thread spends most of its time waiting on the network, not computing.

### Multiprocessing

```python
from multiprocessing import Pool

def process_image(path):
    return expensive_cpu_bound_transform(path)

with Pool(processes=4) as pool:
    results = pool.map(process_image, image_paths)
```

Each process gets its own Python interpreter and its own GIL, so CPU-bound work genuinely runs in parallel across cores — at the cost of more memory overhead (each process has its own copy of the interpreter and loaded data) and the need to explicitly pass data between processes (they don't share memory directly the way threads do).

### Async programming

```python
import asyncio

async def fetch_prediction(session, image):
    async with session.post("/predict", json=image) as response:
        return await response.json()

async def main():
    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*[fetch_prediction(session, img) for img in images])
```

`async`/`await` is a *single-threaded* concurrency model (no GIL contention between tasks at all, since there's only one thread) that interleaves many I/O-bound operations efficiently by explicitly yielding control at each `await` point whenever a task is waiting on I/O — this is exactly the mechanism underneath FastAPI's `async def` endpoints from [`../FastAPI/02-building-the-api.md`](../FastAPI/02-building-the-api.md): many concurrent requests can be in-flight, each waiting on I/O, without needing one OS thread per request.

```text
Threading:       OS-level threads, GIL-limited for CPU work, good for moderate I/O concurrency
Multiprocessing: separate processes, true CPU parallelism, higher overhead
Async:            single thread, cooperative yielding at I/O points, scales to many concurrent
                  I/O-bound tasks with very low overhead per task
```

### Performance — profile before optimizing

```python
import cProfile

cProfile.run("train_one_epoch(model, train_loader, criterion, optimizer)")
```

**The single most important performance habit:** measure where time is actually spent before changing anything. Intuition about what's slow is frequently wrong — a profiler might reveal that 90% of `ResNet18/train.py`'s epoch time is spent in data loading (disk I/O, image decoding), not the GPU forward/backward pass you'd naturally suspect, in which case optimizing the model architecture would be effort spent in the wrong place entirely.

### Testing, logging, and clean code

Testing is covered in depth, with real examples, in [`../FastAPI/03-testing-with-pytest.md`](../FastAPI/03-testing-with-pytest.md) — that file's principles (arrange-act-assert, test both success and failure paths, avoid order-dependent tests) apply to any Python code, not just APIs.

```python
import logging

logger = logging.getLogger(__name__)
logger.info("Starting training run with lr=%s, batch_size=%s", lr, batch_size)
```

Prefer `logging` over scattered `print()` statements in any code meant to run unattended (a training script, a deployed service): logging supports severity levels (`debug`/`info`/`warning`/`error`), can be redirected to a file, and can be filtered/toggled without editing the code — none of which a bare `print()` supports.

**Clean code, briefly:** every file in this repository that was praised for clarity in earlier docs (`fast/main.py`'s clearly-separated route sections, `ResNet18/train.py`'s numbered section comments) demonstrates the same underlying principle — organize code so a reader can understand *what* a section does from its structure and naming alone, reserving comments for *why*, not *what* (the same guidance given at the very top of how this documentation itself was written).

## Common Misconceptions

- **"Threading in Python gives true parallelism, like in other languages."** The GIL prevents that for CPU-bound Python code specifically — threading's benefit in Python is concurrency for I/O-bound work, not CPU parallelism.
- **"Async code runs multiple things at the exact same instant."** It's still single-threaded — it interleaves tasks cooperatively at `await` points, never literally running two pieces of Python code at the same instant the way multiprocessing's separate processes can.
- **"Optimizing code you haven't profiled is a reasonable use of time."** It very often optimizes the wrong part of the program — profile first, always.

## Summary

Python's GIL makes threading suit I/O-bound work, multiprocessing suit CPU-bound work, and async suit high-concurrency I/O-bound work with minimal overhead; profile before optimizing anything; prefer `logging` over `print` for anything long-running; clean, well-tested code is what makes a project maintainable by anyone other than the person who just wrote it, including future you.

## Next

[`04-data-stack-numpy-pandas-viz-sklearn.md`](./04-data-stack-numpy-pandas-viz-sklearn.md).

## Practice

[`../Exercises/python.md`](../Exercises/python.md) — advanced section.
