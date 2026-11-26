# Clean Code and Design Principles

## Introduction

Code is read far more often than it's written — by other people, and by you, months later, having forgotten the details. Clean code principles exist to minimize the cost of that reading, not to satisfy abstract aesthetic rules.

## Prerequisites

[`../Python/02-intermediate-oop-and-patterns.md`](../Python/02-intermediate-oop-and-patterns.md).

## Core Concepts

### Naming — the cheapest, highest-leverage clean-code habit

```python
# Unclear
def proc(d, t):
    return d[d['c'] > t]

# Clear — directly grounded in ../YOLO/webcam_results.py's own real naming style
def filter_detections_by_confidence(detections, threshold):
    return detections[detections["confidence"] > threshold]
```

Your own `YOLO/webcam_results.py` and `YOLO/yolo-webcam/main.py` already demonstrate this well: `class_name`, `confidence`, `inference_fps`, `box_width` — every variable name states exactly what it holds, with no abbreviation requiring the reader to cross-reference anything else. A good name eliminates the need for a comment explaining what a variable is — compare that to a name like `d` or `t` above, which forces a reader to trace backward through the code to even know what's being filtered.

### Function design — single responsibility, small surface area

```python
# fast/main.py's create_item does exactly ONE thing: create a new item with a generated ID.
# It doesn't also validate business rules (that's update_stock's job), doesn't also serialize
# to JSON (FastAPI's response_model handles that), doesn't also log the request.
@app.post("/items/", response_model=Item)
async def create_item(item: ItemCreate):
    new_id = max([existing_item.id for existing_item in items], default=0) + 1
    new_item = Item(id=new_id, **item.model_dump())
    items.append(new_item)
    return new_item
```

**Why narrow responsibility matters practically, not just stylistically:** a function doing one thing is easier to name accurately (per the previous section), easier to test in isolation ([`02-testing-and-version-control.md`](./02-testing-and-version-control.md)), and easier to reuse elsewhere without dragging along unrelated behavior. Your own `fast/main.py` already separates concerns this way across its five endpoints — each handles exactly one CRUD operation, with no endpoint trying to also do another endpoint's job.

### SOLID principles, briefly, with a concrete example from this repository

```text
S — Single Responsibility:   a class/function should have one reason to change.
                             (fast/main.py's Item vs. ItemCreate — one represents the API
                             CONTRACT for creation, one represents the full STORED entity —
                             see ../FastAPI/01-rest-fundamentals-and-pydantic.md)

O — Open/Closed:              extend behavior without modifying existing, working code.
                             (ResNet18/ResNet18.ipynb's _make_layer method lets you build
                             layer1 through layer4 by calling the SAME function with different
                             arguments, rather than writing four separate, duplicated blocks
                             of layer-construction code — new layer configurations are added
                             by calling it differently, not by editing its internals)

L — Liskov Substitution:      a subclass should be usable anywhere its parent class is expected.
                             (fast/main.py's Item IS a valid ItemCreate wherever one is needed —
                             see ../Python/02-intermediate-oop-and-patterns.md's polymorphism)

I — Interface Segregation:    don't force a class to implement methods it doesn't need.

D — Dependency Inversion:     depend on abstractions, not concrete implementations
                             (FastAPI's dependency injection system, not used explicitly in
                             fast/main.py's current code but a direct application of this
                             principle, would let you swap the in-memory `items` list for a
                             real database without changing any endpoint function's own logic)
```

**Why these aren't just abstract rules:** every one of them reduces the *blast radius* of a future change — Single Responsibility means a bug fix in one place doesn't risk breaking unrelated behavior; Open/Closed means adding a feature doesn't require editing and re-testing already-working code; Dependency Inversion means swapping an implementation detail (in-memory list → real database) doesn't ripple through every file that uses it.

### Comments — what they're for, and what they're not for

```python
# BAD: restates what the code already says
# increment i by 1
i += 1

# GOOD (from ResNet18/ResNet18.ipynb, real comment): explains a non-obvious WHY
# The shortcut connection is used to match the dimensions of the input and output if they
# are different
identity = self.shortcut(x)
```

A comment explaining *what* code does is redundant with well-named code (and risks going stale the moment the code changes but the comment doesn't); a comment explaining *why* — a non-obvious design decision, a workaround, a constraint — earns its place because that information isn't recoverable just by reading the code itself. This is exactly the standard your own `ResNet18/ResNet18.ipynb` comment above meets, and it's the same rule this entire documentation system was written under.

## Common Misconceptions

- **"Shorter code is always cleaner code."** Needlessly terse code (single-letter variables, deeply nested one-liners) often costs more reading time than it saves writing time — clarity, not brevity, is the actual goal.
- **"More comments make code more maintainable."** Comments explaining *what* the code does duplicate information and rot the moment the code changes without the comment being updated to match — prefer good naming, reserve comments for genuinely non-obvious *why*.
- **"SOLID principles should be applied exhaustively to every function, regardless of size."** Over-engineering a 10-line script with full SOLID-compliant abstractions adds complexity with no payoff — these principles earn their cost on code that's actually going to grow, change, or be reused, not universally.

## Summary

Clear naming is the cheapest clean-code habit with the highest payoff; narrow, single-purpose functions (as your own `fast/main.py` already demonstrates) are easier to test and reuse; SOLID principles reduce the blast radius of future changes; comments should explain *why*, never restate *what* well-named code already shows.

## Next

[`02-testing-and-version-control.md`](./02-testing-and-version-control.md).

## Practice

[`../Exercises/software-engineering.md`](../Exercises/software-engineering.md).
