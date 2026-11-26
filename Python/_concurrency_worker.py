"""Worker function for the multiprocessing demo in concurrency_and_performance.ipynb.

Defined in its own module (not inline in the notebook) because ProcessPoolExecutor
needs to pickle the target function, and functions defined directly in an IPython/
Jupyter kernel's __main__ namespace often aren't picklable across process boundaries.
"""


def cpu_bound_task(n: int) -> int:
    """A deliberately slow, pure-Python CPU-bound computation (no numpy)."""
    total = 0
    for i in range(n):
        total += i * i
    return total
