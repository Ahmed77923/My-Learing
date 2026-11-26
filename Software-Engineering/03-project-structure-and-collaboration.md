# Project Structure and Collaboration

## Introduction

This file covers organizing a codebase so another person (or future you) can navigate it without a guided tour, and the collaboration practices (documentation, code review) that keep a growing project coherent.

## Prerequisites

[`01-clean-code-and-design-principles.md`](./01-clean-code-and-design-principles.md), [`02-testing-and-version-control.md`](./02-testing-and-version-control.md).

## Core Concepts

### Project structure — grouping by responsibility

```text
fast/
├── main.py          # application + routes
└── test/
    └── test_items.py # tests, kept SEPARATE from application code, mirroring its structure
```

Your own `../fast/` is a small, correctly-structured example: application code and test code live in clearly separated locations, and the test file's name (`test_items.py`) directly signals what it tests. As a project grows, the same principle scales up: group files by what they're responsible for (routes, models, database access, tests) rather than, for example, by what type of change happened to touch them most recently — a structure a newcomer can predict ("where would the Pydantic models be?") without having to search.

### Documentation — README-driven navigation

This entire repository's `00_Roadmap/` and per-folder `README.md` files are a direct, large-scale application of one core principle: **a reader should be able to open any folder's `README.md` and immediately know what's there, why it exists, and where to go next** — without needing to read every file in the folder first just to orient themselves. The same principle applies at any scale, from a 20-file personal repository to a professional codebase — a missing or stale README is a real cost paid by every future reader, not a nice-to-have.

### Code review — what a good review actually checks

```text
Correctness:   does the code do what it's supposed to, including the EDGE cases
               (../FastAPI/03-testing-with-pytest.md's "test failure paths, not just
               success paths" applies to review just as much as to writing tests)
Clarity:        can a reviewer understand WHY a change was made, not just WHAT changed
               (this is exactly what a good commit message, 02-testing-and-version-control.md,
               is supposed to make easy for a reviewer)
Test coverage:  does the change include tests for new/changed behavior — a change with no
               corresponding test is a request to trust the author's manual verification alone
Consistency:    does the change follow the same naming/structure conventions as the rest of
               the codebase (01-clean-code-and-design-principles.md)
```

**Why reviewing for clarity matters as much as correctness:** code that works but that nobody besides its author can understand is a liability the moment that author is unavailable to explain it — a reviewer who asks "why did you do it this way?" and gets a clear answer is doing exactly the job review exists for, independent of whether the code was already technically correct.

### Giving and receiving review feedback well

```text
Giving:      be specific ("this loop re-reads the file on every iteration — move it outside")
             rather than vague ("this seems inefficient"); separate "this is wrong" from
             "this is a stylistic preference" explicitly, since they warrant different levels
             of insistence.
Receiving:    treat review feedback as being about the CODE, not a judgment of the person who
             wrote it — the whole point of review is catching things a second pair of eyes sees
             that the original author, having been immersed in the problem, didn't.
```

### Collaboration at the repository level — connecting back to this entire learning system

[`../00_Roadmap/README.md`](../00_Roadmap/README.md)'s own distinction between "your original work" and "the learning system" is itself an application of this file's structure principle at the whole-repository scale — keeping clearly-scoped, clearly-purposed areas of a codebase (or, here, a personal knowledge base) separate is what lets each part be navigated, trusted, and modified independently, without one area's changes threatening to accidentally corrupt another's.

## Common Misconceptions

- **"Good project structure is only something large teams need to worry about."** A solo project benefits identically — the "future reader" a good structure serves is very often just future-you, after enough time has passed to have forgotten the details.
- **"A thorough code review is primarily about finding bugs."** Bugs are one target, but clarity and maintainability checks (will the next person understand this) are just as central to what a good review actually accomplishes.
- **"Documentation is a lower priority than 'real' code, to be added later if there's time."** Documentation that's "added later" is documentation that, in practice, very often never gets written at all, or gets written stale and inaccurate — treating it as part of the deliverable, not an afterthought, is what actually produces a navigable project.

## Summary

Structure a project by responsibility so navigation is predictable; treat README-style documentation as load-bearing, not optional; review for clarity and test coverage as much as raw correctness; give specific, actionable feedback and separate "wrong" from "a style preference" — all of which this very repository's own `00_Roadmap/` and per-folder READMEs were built to demonstrate at scale, not just describe abstractly.

## Practice

[`../Exercises/software-engineering.md`](../Exercises/software-engineering.md) — review your own `fast/main.py` against this file's code-review checklist and write down what you'd flag.
