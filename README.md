# Assignment 3: Pricing QA, Testing, and Documentation

**Project owner:** Sandeep Tingilikari
**Project:** Tiered-pricing implementations and their shared QA suite
**Working branch:** `Assignment3_Branche`

This repository contains three pricing implementations, a shared pricing
specification and acceptance dataset, and unit/integration-style tests. The
implementation files were copied from the owner's Assignment 2 folder so a
fresh clone of this repository is self-contained.

## Prerequisites

- Git
- Python 3.10 or later (the source uses Python 3.10 union type syntax)
- pip

The verified environment was Python 3.15.2, pytest 9.2.0, and coverage.py
7.18.0 on Windows PowerShell. No Python compatibility matrix is declared;
versions below 3.15.2 have not been independently tested here.

The project has no application configuration, environment variables, database,
HTTP server, or container requirement. `requirements.txt` lists the test and
coverage tools; the pricing implementations use only the Python standard
library.

## Quickstart

From PowerShell, clone the working branch and install the test dependencies:

```powershell
git clone --branch Assignment3_Branche https://github.com/1246sandeep/Training_Copilot_Assignment3.git
Set-Location .\Training_Copilot_Assignment3
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Run the complete test suite:

```powershell
python -m pytest -q test_pricing_unit.py test_pricing_integration.py
```

The project is a Python library/test exercise, not a long-running application.
For a direct library smoke check using the chain-of-thought implementation:

```powershell
$env:PYTHONPATH = (Resolve-Path .\part_a_prompting_techniques\03_chain_of_thought).Path
python -c "from cot_pricing import calculate_price; print(calculate_price(15, 'vip', 'SAVE5'))"
Remove-Item Env:PYTHONPATH
```

Expected monetary values are subtotal `168.00`, discount `24.36`, and final
price `143.64`. No local config or database setup is needed, and there is no
application process or test database to stop or clean up.

### Quickstart verification

| Check | Result |
|---|---|
| Fresh clone / clean setup | Verified using the commands above on Windows, Python 3.15.2 |
| Dependency installation | `python -m pip install -r requirements.txt` succeeded |
| Unit tests | 114 passed |
| Integration-style tests | 122 passed |
| Independent peer | Pending; this requires a separate reviewer |
| Peer-discovered corrections and final rerun | Pending independent review |

## Running tests

### Unit tests

```powershell
python -m pytest -q test_pricing_unit.py
```

Verified result: **114 passed**. These tests cover acceptance examples,
invalid inputs, output types, quantity-band boundaries, and the decomposed
calculation/discount/rounding helpers.

### Integration-style tests

```powershell
python -m pytest -q test_pricing_integration.py
```

Verified result: **122 passed**. These tests execute the public pricing
functions from all three implementations against shared expected results and
check cross-implementation agreement and accounting invariants. They do not
connect to a database or external service; “integration” here means the
implementations are exercised together through their public function contract.

### Coverage

Generate the branch-aware coverage report and XML/HTML artifacts:

```powershell
python -m coverage erase
python -m coverage run --branch --source=part_a_prompting_techniques -m pytest -q test_pricing_unit.py test_pricing_integration.py
python -m coverage report -m
python -m coverage xml -o coverage.xml
python -m coverage html -d coverage_html
```

Coverage.py 7.18.0 measured all **148/148 executable statements (100% line
coverage)** and **51/54 branches (94.4% branch coverage)**. The combined
coverage.py total is 99%. `coverage.xml` is the XML report; the HTML report is
generated at `coverage_html/index.html`.

| Measure | Baseline | Final | Evidence |
|---|---:|---:|---|
| Line coverage | 100% (148/148) | 100% (148/148) | `coverage.xml` |
| Branch coverage | 94.4% (51/54) | 94.4% (51/54) | `coverage.xml` |
| High-risk uncovered business branches | None identified | None identified | Rationale below |

The baseline is the first coverage run after the implementations were bundled;
the final run was taken after the defect experiment was restored. The three
uncovered branch arcs are the false paths of the implementations' zero-units
guards. Each loop exits as soon as the remaining quantity reaches zero, so a
later band with zero units cannot be reached for valid input. Validation,
every pricing band, VIP and coupon discounts, and invalid-input behavior are
covered. No high-risk uncovered business path was found.

## Deliberate defect experiment

On the temporary local branch `experiment/assignment3-pricing-defect`, the
zero-shot implementation's top-tier rate was changed from `$6.00` to `$7.00`.
The 1000-unit boundary test caught the incorrect rate. The implementation was
restored to `$6.00`; the same test and both suites passed afterward. The
failure output, exit code, and original/restored rule are recorded in
[`evidence/defect-experiment.md`](./evidence/defect-experiment.md). The defect
is not present in the submitted implementation.

## Project structure

```text
.
├── .gitignore
├── README.md
├── conftest.py
├── requirements.txt
├── test_pricing_integration.py
├── test_pricing_unit.py
├── coverage.xml                         # generated report
├── evidence/
│   └── defect-experiment.md
└── part_a_prompting_techniques/
    ├── 01_zero_shot/
    │   └── zero_shot_pricing.py
    ├── 02_few_shot/
    │   └── few_shot_pricing.py
    ├── 03_chain_of_thought/
    │   └── cot_pricing.py
    └── shared/
        ├── acceptance_cases.py
        └── spec.md
```

## Public interface and API documentation

The project exposes **no HTTP API and no command-line application**. Its public
interface is the `calculate_price(quantity, customer_tier, coupon_code=None)`
function in each implementation module. The zero-shot version returns a
dictionary; the few-shot and chain-of-thought versions return frozen
dataclasses. All three follow the shared rules in
[`part_a_prompting_techniques/shared/spec.md`](./part_a_prompting_techniques/shared/spec.md).
An OpenAPI document is not applicable.

## Inline documentation review

The public pricing functions and decomposed helpers have docstrings describing
inputs, outputs, and validation behavior. Comments in the decomposed
implementation identify its calculation stages. No behavior changes were
needed during this documentation review.

## Pull request and review

**Target repository:** `1246sandeep/Training_Copilot_Assignment3`
**Working branch:** `Assignment3_Branche`
**Pull request URL:** [#2](https://github.com/1246sandeep/Training_Copilot_Assignment3/pull/2)

The pull request description summarizes the bundled source and tests, includes
the test and coverage results above, links the defect experiment evidence,
states that there is no HTTP API, and identifies the still-pending independent
peer verification.

### Copilot claim-review log

| Claim | Verification | Correction |
|---|---|---|
| The checkout contains the three tested pricing implementations. | Confirmed by the tracked source files and passing test imports. | None |
| The project needs no database, environment variables, or HTTP service. | Confirmed by source inspection and the test suite. | None |
| The stated test and coverage results are current. | Commands were run on Python 3.15.2 with pytest 9.2.0 and coverage.py 7.18.0. | None |

## Submission checklist

- [x] Unit tests pass and cover important pricing rules
- [x] Integration-style contract tests pass
- [x] Coverage report generated and high-risk gaps assessed
- [x] Deliberate defect produces a documented failure
- [x] Restored rule produces a passing test run
- [x] Inline comments and docstrings reviewed
- [x] API documentation status determined (no HTTP API)
- [ ] Independent participant follows quickstart end to end
- [ ] Peer-discovered documentation gaps corrected and final peer rerun recorded
- [x] Pull request opened on the personal repository
- [x] Pull request description reviewed after creation

## Limitations

Python 3.15.2 is the only interpreter version verified during this work.
Independent peer verification has not yet occurred. The implementation and
tests are a local pricing example, not a database-backed or network service.
