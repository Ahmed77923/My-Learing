# Lab: Project Structure

A minimal, real example of the `src/` layout recommended in
[`../../03-project-structure-and-collaboration.md`](../../03-project-structure-and-collaboration.md).

## Layout

```text
project_structure/
├── pyproject.toml          # package metadata + pytest config, no setup.py needed
├── src/
│   └── mypackage/
│       ├── __init__.py     # defines the public API surface
│       └── pricing.py       # the actual logic (Strategy pattern: pluggable Discount)
└── tests/
    └── test_pricing.py      # mirrors src/ layout 1:1, imports mypackage like any installed package
```

## Why `src/` and not a flat package next to `tests/`

Putting the package under `src/` (instead of importable directly from the repo root) forces tests to
run against the **installed** package, not an accidental same-directory import. That's the difference
between "it works on my machine because I happen to be in the right folder" and "it works because the
package is actually correctly packaged."

## How to install and test it for real

```bash
cd Software-Engineering/labs/project_structure
pip install -e .          # editable install, resolves `mypackage` from src/
pytest -v                 # or: PYTHONPATH=src pytest -v, without installing
```

Verified in this session with `PYTHONPATH=src python3 -m pytest -v`:

```text
collected 7 items

tests/test_pricing.py::test_price_order_no_discount PASSED               [ 14%]
tests/test_pricing.py::test_percentage_discount[0-55.0] PASSED           [ 28%]
tests/test_pricing.py::test_percentage_discount[10-49.5] PASSED          [ 42%]
tests/test_pricing.py::test_percentage_discount[50-27.5] PASSED          [ 57%]
tests/test_pricing.py::test_percentage_discount[100-0.0] PASSED          [ 71%]
tests/test_pricing.py::test_flat_discount_cannot_go_negative PASSED      [ 85%]
tests/test_pricing.py::test_percentage_discount_rejects_invalid_range PASSED [100%]

7 passed in 0.04s
```

## What `pricing.py` demonstrates

`Discount` is an abstract base class with two concrete strategies (`PercentageDiscount`,
`FlatDiscount`). `price_order()` never branches on "what kind of discount is this" — it just calls
`discount.apply(subtotal)`. Adding a `BuyOneGetOneDiscount` later means writing one new class, not
editing `price_order()` — the Open/Closed Principle from
[`../../01-clean-code-and-design-principles.md`](../../01-clean-code-and-design-principles.md).

## Exercise

Add a `TieredDiscount` strategy (e.g. 5% off orders over $100, 10% off orders over $200) without
modifying `price_order()` or either existing `Discount` subclass. Write at least 3 new parametrized
test cases for it.
