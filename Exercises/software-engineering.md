# Software Engineering Exercises

No solutions file — these are review/design exercises; check your reasoning against [`../Software-Engineering/`](../Software-Engineering/README.md).

## Beginner

1. Review `../fast/main.py` against [`../Software-Engineering/01-clean-code-and-design-principles.md`](../Software-Engineering/01-clean-code-and-design-principles.md)'s naming and function-design checklist, and write down anything you'd flag (even if there's nothing — justify that conclusion too).
2. Rewrite 3 of this repository's actual past commit messages (conceptually — don't rewrite real git history) to be as specific as [`../Software-Engineering/02-testing-and-version-control.md`](../Software-Engineering/02-testing-and-version-control.md)'s example.
3. Identify which of the SOLID principles `../ResNet18/ResNet18.ipynb`'s `_make_layer` method demonstrates, and explain why.

## Intermediate

4. Write a test-driven feature for `../fast/main.py` (pick any small feature) — write the tests FIRST, confirm they fail, then implement until they pass.
5. Create a `git` branch for that feature, commit with a specific, well-written message, and simulate opening a PR (even without actually pushing) by writing the PR description you'd submit.
6. Review your own exercise-4 code against [`../Software-Engineering/03-project-structure-and-collaboration.md`](../Software-Engineering/03-project-structure-and-collaboration.md)'s code-review checklist as if you were a second reviewer, not the author.

## Advanced

7. Audit this entire repository's top-level structure against [`../Software-Engineering/03-project-structure-and-collaboration.md`](../Software-Engineering/03-project-structure-and-collaboration.md)'s "grouping by responsibility" principle, and identify one thing you'd restructure if starting over (acknowledging the constraint that this documentation system was deliberately built to NOT move your original files).
8. Write a short style guide (naming conventions, docstring format, test file conventions) for a hypothetical team continuing this repository's FastAPI project.
9. Pick one of this repository's notebooks and refactor one messy cell (e.g. from `../Sourse/sklearn.ipynb` or `../YOLO/note.ipynb`) into a clean, well-named, tested `.py` function.
