# Python Exercises

Solutions: [`solutions/python-solutions.md`](./solutions/python-solutions.md).

## Beginner

1. Write a function that takes a list of detection dicts (like `YOLO/webcam_results.py`'s output) and returns only those with `confidence > 0.5`, without using a list comprehension — then rewrite it WITH one.
2. Write a function with a default argument that mirrors `ResNet18/app.py`'s `predict(image, model, class_names, image_size=224)` signature style, and explain in a comment why the default belongs on `image_size` specifically.
3. Write a `try/except/else/finally` block that attempts to open a file that doesn't exist, and prints a different message for each of the four clauses that actually runs.

## Intermediate

4. Write a class `Detection` using `@dataclass` with fields matching `YOLO/webcam_results.py`'s detection dict, and a method `area()` that computes box area from the stored coordinates.
5. Write a decorator `@timed` that prints how long a function took to run, and apply it to a function that sleeps for a random duration.
6. Write a generator function that yields chunks of a large string, N characters at a time, without ever holding more than one chunk in memory at once.

## Advanced

7. Profile (`cProfile`) two implementations of the same task — one using a Python `for` loop, one using NumPy vectorized operations — on an array of 1 million elements, and report the speed difference.
8. Write a small async script using `asyncio.gather` that "fetches" (simulate with `asyncio.sleep`) 5 items concurrently, and compare its total runtime against doing the same 5 fetches sequentially.
9. Build a small `requirements.txt` and virtual environment for a 2-file toy project, and explain (in your own words, written down) why pinning versions matters for reproducibility, connecting it to [`../MLOps/01-ci-cd-for-ml.md`](../MLOps/01-ci-cd-for-ml.md)'s CI gap.
