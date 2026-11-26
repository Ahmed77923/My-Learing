# Python Fundamentals

## Introduction

Python is a dynamically-typed, interpreted language chosen as the default for data science and ML (and used throughout every file in this repository) because of its readable syntax and its enormous ecosystem of numerical/ML libraries — nothing in this repository would be possible without the stack covered in [`04-data-stack-numpy-pandas-viz-sklearn.md`](./04-data-stack-numpy-pandas-viz-sklearn.md), all built in and for Python.

## Prerequisites

None.

## Core Concepts

### Variables and dynamic typing

```python
x = 5          # x is bound to an int
x = "hello"    # now x is bound to a str — no type declaration needed or enforced
```

Python doesn't check or declare a variable's type ahead of time (**dynamic typing**) — a name is just a label pointing at whatever object was last assigned to it. This is convenient but means type errors surface at *runtime*, not before — a core motivation for type hints, covered in [`02-intermediate-oop-and-patterns.md`](./02-intermediate-oop-and-patterns.md).

### Core data types

```text
int, float, str, bool        — scalars
list    → [1, 2, 3]          — ordered, MUTABLE
tuple   → (1, 2, 3)          — ordered, IMMUTABLE
dict    → {"a": 1, "b": 2}   — key-value mapping
set     → {1, 2, 3}          — unordered, unique elements
```

**Mutable vs. immutable matters more than it looks:** passing a list into a function and modifying it in place changes the caller's list too (lists are mutable, and Python passes object references); passing a tuple or int and "modifying" it inside the function creates a new object local to that function, leaving the caller's original untouched. This single distinction explains a large fraction of "why did my variable change unexpectedly" bugs.

### Operators, strings, conditions, loops

```python
# Conditions
if x > 0:
    result = "positive"
elif x == 0:
    result = "zero"
else:
    result = "negative"

# Loops
for item in [1, 2, 3]:
    print(item)

i = 0
while i < 3:
    i += 1

# f-strings — the standard way to format strings
name = "Ahmed"
print(f"Hello, {name}! You have {len([1,2,3])} items.")
```

### Functions and scope

```python
def predict(image, model, class_names, image_size=224):   # default argument
    tensor = preprocess(image, image_size)
    return model(tensor)
```

This exact signature mirrors `ResNet18/app.py`'s real `predict()` function — a default argument (`image_size=224`) lets callers omit it when the common case applies. **Scope**: a variable assigned inside a function is **local** to it by default and doesn't leak out or overwrite a same-named variable outside, unless explicitly declared `global` (rare, usually avoidable) — this is what lets you reuse short variable names like `x` or `i` freely across different functions without them colliding.

### Comprehensions

```python
squares = [x**2 for x in range(10)]                      # list comprehension
evens_only = [x for x in range(20) if x % 2 == 0]         # with a filter
lookup = {k: v for k, v in zip(["a", "b"], [1, 2])}       # dict comprehension
```

A comprehension is a compact way to build a new collection by transforming/filtering an existing iterable — more idiomatic and often faster than the equivalent explicit `for` loop with `.append()` calls, for simple transformations.

### Modules and packages

```python
from fastapi import FastAPI, HTTPException   # import specific names from a package
import torch                                  # import a whole module, access via torch.xxx
```

A **module** is a single `.py` file; a **package** is a directory of modules with an `__init__.py` (or, in modern Python, even without one — "namespace packages"). This is literally the structure of `../fast/`: `fast/main.py` is a module, imported in `fast/test/test_items.py` as `from fast.main import app` — exactly the import pattern this section describes.

### Exception handling

```python
try:
    model = load_model()
except FileNotFoundError:
    print("Checkpoint not found.")
except Exception as error:
    print("Could not load the checkpoint:", error)
else:
    print("Model loaded successfully.")
finally:
    cleanup()
```

This mirrors `ResNet18/app.py`'s real error handling around `load_model()`. **Catching specific exceptions first, generic `Exception` last** matters: catching `Exception` first would silently swallow the more specific, more informative `FileNotFoundError` case too, making debugging harder. `finally` runs regardless of whether an exception occurred — the right place for cleanup that must always happen (closing a file, releasing a resource).

### File handling

```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("This file was produced during a run.\n")
```

This exact pattern appears in `mlflow/mlflow_master_learning_notebook.ipynb`. The `with` statement is a **context manager** (detailed in [`02-intermediate-oop-and-patterns.md`](./02-intermediate-oop-and-patterns.md)) — it guarantees the file is closed automatically when the block exits, even if an exception is raised inside it, which a manual `f = open(...)` / `f.close()` pair does not guarantee without an explicit `try/finally`.

## Common Misconceptions

- **"Python not checking types ahead of time means it doesn't care about types at all."** It's strongly typed at runtime (`"5" + 5` raises a `TypeError`, it doesn't silently coerce) — it's dynamic typing, not weak typing.
- **"Lists and tuples are interchangeable, just different syntax."** Mutability is a real, functional difference, not cosmetic — using a tuple for data that should never change is a deliberate safety choice, not just a style preference.
- **"A comprehension is always better than a loop."** For complex logic with multiple steps or side effects, an explicit loop is clearer and more debuggable — comprehensions are best for simple, single-expression transformations.

## Summary

Python's dynamic typing, built-in collection types, and clean control-flow syntax are what make the rest of this repository's code readable — and the mutability distinction between lists/dicts/sets (mutable) and tuples/ints/strings (immutable) is the single fundamental detail worth internalizing early, since it explains a large share of early bugs.

## Next

[`02-intermediate-oop-and-patterns.md`](./02-intermediate-oop-and-patterns.md).

## Practice

[`../Exercises/python.md`](../Exercises/python.md) — fundamentals section.
