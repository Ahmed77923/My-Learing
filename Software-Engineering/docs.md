# Software Engineering

See [`README.md`](./README.md) for the full overview.

## Theory

- [`01-clean-code-and-design-principles.md`](./01-clean-code-and-design-principles.md)
- [`02-testing-and-version-control.md`](./02-testing-and-version-control.md)
- [`03-project-structure-and-collaboration.md`](./03-project-structure-and-collaboration.md)

## Practical Implementation

- [`clean_code_and_design_principles.ipynb`](./clean_code_and_design_principles.ipynb) — a messy
  function refactored step by step into SOLID-respecting code, validated by tests at every step.
- [`testing_and_version_control.ipynb`](./testing_and_version_control.ipynb) — the testing pyramid
  as real timed pytest-style assertions, plus a full Git feature-branch workflow including a genuine
  merge conflict and its resolution (run in a disposable temp repo — never touches this repo's own
  `.git`).
- [`project_structure_and_collaboration.ipynb`](./project_structure_and_collaboration.ipynb) — a
  real importable Python package built on disk, plus a concrete code review checklist applied to a
  real code change.
- [`projects/refactoring_kata.ipynb`](./projects/refactoring_kata.ipynb) — a larger test-first
  refactor: characterize behavior, extract responsibilities incrementally, verify nothing broke at
  each step.

## Labs

- [`labs/project_structure/`](./labs/project_structure/README.md) — a real, persistent `src/`-layout
  Python package (not a tempdir demo): `pyproject.toml`, a `Discount` strategy class, and a pytest
  suite, installable with `pip install -e .` and verified in this repo with
  `PYTHONPATH=src python3 -m pytest -v` (7 passed). Complements
  `project_structure_and_collaboration.ipynb`'s ephemeral tempdir package with one you can actually
  open, install, and extend.

## Exercises

[`../Exercises/software-engineering.md`](../Exercises/software-engineering.md). Each notebook also
has its own in-notebook `Exercises`/`Challenge` sections.

## Demonstrated in practice by your original work

[`../fast/`](../fast/README.md), [`../CI/`](../CI/README.md).
