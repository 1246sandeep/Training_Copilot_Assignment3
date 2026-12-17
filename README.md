# Assignment 2: Quality Assurance, Testing and Documentation

**Project owner:** Sandeep Tingilikari  
**Existing project directory (Windows):** `C:\Assignments\350627_SandeepTingilikari_Assignment 2`  
**Status:** Documentation scaffold. Project source code was not available for inspection, so commands, endpoints, coverage figures and verification results must be completed from the actual repository.

## Overview

This repository contains the Assignment 2 application and its quality-assurance improvements. The objective is to protect observable business behaviour with unit and integration tests, document the application for a new contributor, and provide reproducible evidence that the tests detect a deliberately introduced defect.

> **Before submitting:** Replace every `TODO` below with information verified against the actual project. Do not mark any checklist item complete without evidence.

## Prerequisites

- Windows PowerShell or another supported terminal
- Git
- **TODO:** Specify the runtime, exact supported version and package manager from the project's manifest (for example, Java/JDK and Maven, Node.js/npm, or Python/pip).
- **TODO:** Specify any required environment variables and how to obtain safe development values.
- **Database:** Embedded database or locally installed PostgreSQL for integration tests. **No Docker or other container runtime is required.**

## Quickstart

1. Open PowerShell:

   ```powershell
   Set-Location 'C:\Assignments\350627_SandeepTingilikari_Assignment 2'
   ```

2. Inspect the project root to identify its build system:

   ```powershell
   Get-ChildItem -Force
   ```

3. **TODO:** Install dependencies using the command from the actual project manifest.
4. **TODO:** Create a local configuration file from a committed example (never commit secrets).
5. **TODO:** Initialize the embedded database or configure a local PostgreSQL test database.
6. **TODO:** Run the application using its actual startup command.
7. **TODO:** Verify a concrete success condition, such as a health endpoint response or a successful CLI operation, with the expected output.
8. **TODO:** Stop the application and describe cleanup steps.

### Quickstart peer-verification log

| Field | Result |
|---|---|
| Reviewer | TODO: independent participant |
| Date and environment | TODO |
| Fresh checkout / clean setup | TODO |
| Steps completed | TODO |
| Problems encountered | TODO |
| README corrections made | TODO |
| Final rerun outcome | **Not yet verified** |

## Running tests

### Unit tests

**TODO:** Insert the actual unit-test command and expected output. Unit tests should isolate business rules and assert observable inputs, outputs, exceptions and side effects rather than private implementation details.

### Integration tests

**TODO:** Insert the actual integration-test command, test database configuration and teardown instructions. Use an embedded database or local PostgreSQL, not a container runtime. Each test should isolate data and verify real persistence or API boundaries.

### Coverage

**TODO:** Insert the actual coverage command and report path (HTML/XML). Record the tool and its version.

| Measure | Baseline | Final | Evidence |
|---|---|---|---|
| Line coverage | Not measured | Not measured | TODO: report path |
| Branch coverage | Not measured | Not measured | TODO: report path |
| High-risk uncovered branches | Not assessed | Not assessed | TODO: rationale |

**Gap-closure rationale:** TODO: Identify the highest-risk uncovered branches, why they matter, the tests added, and remaining exclusions. Do not claim a coverage percentage until the report has been generated.

## Deliberate defect experiment

Choose a business rule with an externally visible consequence (for example, rejecting a negative quantity or preventing duplicate records).

1. Record the original rule and a passing test run.
2. Deliberately change **only that rule** on a temporary working branch.
3. Run the relevant tests and save the failing command output, exit code and test name.
4. Restore the original rule.
5. Run the suite again and save passing output and exit code.
6. Ensure the defect is not included in the final pull request.

| Evidence | Location | Status |
|---|---|---|
| Deliberately broken rule and diff | TODO | Pending |
| Failing test log | TODO | Pending |
| Restored rule and diff | TODO | Pending |
| Passing test log | TODO | Pending |

## Project structure

**TODO:** Replace with a tree from the actual repository, identifying application code, unit tests, integration tests, configuration, documentation and coverage artifacts.

## API documentation

**TODO:** Determine whether the application exposes HTTP endpoints.

- If yes: add an OpenAPI 3.x specification at `docs/openapi.yaml` and document authentication, request/response schemas, status codes, error cases and examples. Link to it here.
- If no: state explicitly that the application exposes no HTTP API and describe its public CLI or library interface instead.

## Inline documentation standards

Document public interfaces, business invariants, non-obvious algorithms and error behaviour. Avoid comments that merely restate code. Update comments whenever behaviour changes.

## Pull request and review

**Target:** Personal repository belonging to the project owner.  
**Branch:** TODO  
**Pull request URL:** Not created

The PR description should include:

- What changed and why
- Unit/integration test commands and results
- Coverage baseline, final figures and risk-based gap closures
- Defect experiment: failing and restored passing evidence
- README peer-verification details and corrections
- API documentation status
- Explicit corrections to any inaccurate Copilot-generated claims

### Copilot claim-review log

| Generated claim | Verification | Correction |
|---|---|---|
| TODO | TODO | TODO |

## Submission checklist

- [ ] Unit tests pass and cover important business rules
- [ ] Integration tests pass using embedded DB or local PostgreSQL
- [ ] Coverage report generated and high-risk gaps addressed
- [ ] Deliberate defect produces a documented failure
- [ ] Restored rule produces a documented passing run
- [ ] Inline comments reviewed
- [ ] API specification provided if applicable
- [ ] Independent participant follows quickstart end to end
- [ ] All peer-discovered documentation gaps corrected
- [ ] Pull request opened on personal repository
- [ ] Copilot-generated PR description reviewed and corrected

## Limitations

This README was drafted from the assignment requirements, **not from inspected application source code**. It does not assert that any test, peer walkthrough or pull request has already occurred.
