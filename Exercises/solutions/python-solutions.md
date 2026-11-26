# Python Exercise Solutions

Corresponds to [`../python.md`](../python.md).

## Beginner

**1.**
```python
def filter_confident(detections):
    result = []
    for d in detections:
        if d["confidence"] > 0.5:
            result.append(d)
    return result

def filter_confident_comp(detections):
    return [d for d in detections if d["confidence"] > 0.5]
```

**2.**
```python
def predict(image, model, class_names, image_size=224):
    """image_size defaults to 224 because that's what ResNet18 (ImageNet-pretrained) expects;
    callers using a different architecture can override it."""
    ...
```

**3.**
```python
try:
    with open("does_not_exist.txt") as f:
        f.read()
except FileNotFoundError:
    print("except: file genuinely missing")
else:
    print("else: only runs if NO exception occurred")
finally:
    print("finally: always runs, exception or not")
```

## Intermediate

**4.**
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

    def area(self) -> float:
        return (self.x2 - self.x1) * (self.y2 - self.y1)
```

**5.**
```python
import time
from functools import wraps

def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper
```
`@wraps(func)` preserves the original function's name/docstring — without it, `wrapper.__name__` would shadow `func.__name__`, a subtle but real debugging annoyance.

**6.**
```python
def chunk_string(text, chunk_size=500):
    for i in range(0, len(text), chunk_size):
        yield text[i:i + chunk_size]
```

## Advanced

For exercises 7–9, the key graded outcomes are: (7) NumPy should be dramatically faster for large arrays — if it isn't, check you're not accidentally calling `.tolist()` or looping in Python anyway; (8) `asyncio.gather` should run in roughly the time of the SLOWEST single sleep, not the sum of all five; (9) a correctly pinned `requirements.txt` should let `pip install -r requirements.txt` reproduce the exact same package versions on a second machine — test this by actually trying it in a fresh virtual environment.
