# Deliberate pricing defect experiment

## Setup

- Temporary working branch: `experiment/assignment3-pricing-defect`
- Rule under test: zero-shot pricing charges units 200+ at `$6.00` each.
- Original rule: `TOP_RATE = Decimal("6.00")`
- Intentional temporary change: `TOP_RATE = Decimal("7.00")`

Temporary diff:

```diff
-TOP_RATE = Decimal("6.00")
+TOP_RATE = Decimal("7.00")
```

Only the top-tier rate was changed. The 1000-unit boundary test checks the
breakdown and detects the incorrect per-unit rate.

## Failing run

Command:

```powershell
python -m pytest -q test_pricing_unit.py -k "tier_boundaries and 1000 and zero-shot" --tb=short
```

Exit code: **1**

```text
FAILED test_pricing_unit.py::test_tier_boundaries_have_exact_breakdown[1000-expected_breakdown6-zero-shot]
E   AssertionError: assert [(9, Decimal(...imal('7.00'))] == [(9, Decimal(...imal('6.00'))]
E   At index 3 diff: (801, Decimal('7.00')) != (801, Decimal('6.00'))
1 failed, 113 deselected
```

## Restored run

The rate was restored to `TOP_RATE = Decimal("6.00")`.

Restoration diff:

```diff
-TOP_RATE = Decimal("7.00")
+TOP_RATE = Decimal("6.00")
```

Command:

```powershell
python -m pytest -q test_pricing_unit.py -k "tier_boundaries and 1000 and zero-shot" --tb=short
```

Exit code: **0**; result: **1 passed, 113 deselected**.

The full suites then passed separately: **114 unit tests** and **122
integration-style tests**. The intentionally incorrect rate is not present in
the working implementation.
