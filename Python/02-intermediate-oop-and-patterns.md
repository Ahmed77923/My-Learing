# Intermediate Python: OOP and Patterns

## Introduction

[`01-fundamentals.md`](./01-fundamentals.md) covered writing individual functions and scripts. This file covers organizing larger codebases — classes, the patterns that make code safer and more reusable, and the tooling (virtual environments, type hints) that keeps a real project maintainable. Nearly every class in this repository — `BasicBlock`, `ResNet18`, `SimpleCNN`, Pydantic's `Item`/`ItemCreate` — is built from the concepts in this file.

## Prerequisites

[`01-fundamentals.md`](./01-fundamentals.md).

## Core Concepts

### Classes, inheritance, polymorphism, encapsulation

```python
class Item(ItemCreate):          # inheritance: Item IS-A ItemCreate, plus more
    id: int
```

This is `fast/main.py`, real code. **Inheritance** lets `Item` reuse every field `ItemCreate` defines without redeclaring them — exactly the motivation explained in [`../FastAPI/01-rest-fundamentals-and-pydantic.md`](../FastAPI/01-rest-fundamentals-and-pydantic.md). **Polymorphism**: code written to accept an `ItemCreate` also accepts an `Item` (since every `Item` *is* a valid `ItemCreate` plus an `id`) — this "a subclass can be used wherever its parent class is expected" property is what makes inheritance actually useful, not just a way to avoid retyping fields. **Encapsulation**: bundling data and the methods that operate on it together inside one class, so a `BasicBlock`'s `forward()` method and its `conv1`/`bn1`/`shortcut` layers live in one coherent unit (`ResNet18/ResNet18.ipynb`) rather than being passed around as loose, disconnected pieces.

### Decorators

```python
@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    ...

@st.cache_resource
def load_model():
    ...
```

Both from your own repo (`fast/main.py`, `ResNet18/app.py`). A decorator is a function that takes another function and returns a (usually modified or wrapped) version of it — `@app.get(...)` registers the function as a route handler without modifying the function's own body at all; `@st.cache_resource` wraps the function so repeated calls return a cached result instead of re-running the expensive body. Decorators are Python's standard mechanism for adding cross-cutting behavior (registration, caching, logging, timing) without cluttering the decorated function's own logic with that concern.

### Generators and iterators

```python
def chunk_stream(path, chunk_size=500):
    with open(path) as f:
        buffer = ""
        for line in f:
            buffer += line
            if len(buffer) >= chunk_size:
                yield buffer      # pauses here, resumes on the next call
                buffer = ""
        if buffer:
            yield buffer
```

`yield` turns a function into a **generator**: calling it doesn't run the body immediately — it returns an iterator that runs the body incrementally, one `yield` at a time, pausing in between. This matters directly for [`../RAG/01-ingestion-and-chunking.md`](../RAG/01-ingestion-and-chunking.md)-style processing of large files: you never need the entire file in memory at once, just one chunk at a time, which is the whole point of writing it this way instead of returning a complete list of chunks up front.

### Context managers

```python
class TimedBlock:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    def __exit__(self, exc_type, exc_value, traceback):
        print(f"Elapsed: {time.perf_counter() - self.start:.3f}s")

with TimedBlock():
    model.predict(frame)
```

This is the general mechanism behind `with mlflow.start_run():` (your own `mlflow/` notebooks) and `with open(...) as f:` (`01-fundamentals.md`) — any class implementing `__enter__`/`__exit__` can be used in a `with` block, and `__exit__` is guaranteed to run even if the block's body raises an exception, which is exactly why `mlflow.start_run()` reliably ends a run even on a training crash.

### Type hints and dataclasses

```python
from dataclasses import dataclass

@dataclass
class Detection:
    class_name: str
    confidence: float
    x1: float
    y1: float
    x2: float
    y2: float
```

Compare this to `YOLO/webcam_results.py`'s hand-written detection dict — a `@dataclass` generates `__init__`, `__repr__`, and `__eq__` automatically from the declared fields, giving you the same structured-data convenience as that dict but with real attribute access (`detection.confidence` instead of `detection["confidence"]`) and static type-checking support. Type hints (`class_name: str`) don't change runtime behavior at all by themselves — Python doesn't enforce them — but they let tools (your editor, `mypy`, and FastAPI's own Pydantic validation, see [`../FastAPI/01-rest-fundamentals-and-pydantic.md`](../FastAPI/01-rest-fundamentals-and-pydantic.md)) catch type mistakes before runtime and self-document a function's expected inputs.

### Virtual environments and package management

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/macOS
pip install -r requirements.txt
```

A virtual environment is an isolated Python installation + package set, separate from your system Python — essential because different projects need different, sometimes conflicting, package versions (one project's `torch==2.0`, another's `torch==2.3`). `requirements.txt` (used by `../Sourse/requirements.txt` and `../YOLO/yolo-webcam/requirements.txt` already) pins exactly what a project needs, which is also precisely what [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s CI pipeline installs fresh on every run — a project without a `requirements.txt` (the root-level gap flagged in that file) can't be reliably reproduced by CI or by another developer at all.

## Common Misconceptions

- **"Type hints are enforced by Python at runtime, like in a statically-typed language."** They're not enforced by the interpreter itself — only by separate tools (type checkers, or Pydantic's own validation layer) that choose to read and check them.
- **"A decorator always makes a function faster."** It wraps behavior around a function — whether that's caching (faster on repeat calls), logging, or validation depends entirely on what the decorator itself does; nothing about the mechanism inherently implies speed.
- **"Generators and lists are interchangeable, just different syntax."** A generator produces values lazily, one at a time, and can't be indexed or iterated twice without regenerating — using one where a real list is needed (e.g. needing `len()` or repeated access) is a common, easy-to-hit bug.

## Summary

Classes with inheritance let you build on existing structure without duplicating it; decorators add cross-cutting behavior without modifying a function's own code; generators process data lazily; context managers guarantee cleanup code runs even on failure; type hints and dataclasses make structured data safer and more self-documenting; virtual environments and `requirements.txt` make a project's dependencies reproducible.

## Next

[`03-advanced-concurrency-and-performance.md`](./03-advanced-concurrency-and-performance.md).

## Practice

[`../Exercises/python.md`](../Exercises/python.md) — intermediate section.
