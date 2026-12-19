# Change 0022 — Explicit model test selection

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Make model and regression test membership explicit in model configuration instead of Python function naming conventions.

## Previous situation and problem

Implicit test_regression naming obscured the intended selection. The approved Bolted Flange reduced regression needed a visible configuration contract.

## Implemented changes

Declare all nine full tests and the single combined regression test in model-local ci.yml. Validate groups during discovery, pass them through the plan to the existing runner and reject unknown, missing, duplicated or invalid names. Full/focused run declared full tests; regression runs the subset; baseline runs no Python edits. Unconfigured owners retain all tests. Initial explicit groups are restricted to single-source single-body owners.

## Verification method

Test schema and runner refusal cases; run the exact Bolted Flange regression and full profiles and permanent DEV gates. Preserve all numerical criteria and geometry.

## Verification results

| Gate | Edits | CAD build and verification | Total build pipeline |
| --- | ---: | ---: | ---: |
| Candidate regression | 1 | 1.49 s | 22.96 s |
| Candidate full | 16 | 4.96 s | 21.57 s |
| Permanent full | 16 | 6.35 s | 20.69 s |

Both candidate profiles passed 253 build software tests. Permanent baseline and full passed.

## Deviations and limitations

The profiles intentionally exercise different work; their timing difference is not a controlled optimization. No general assembly test-selection contract was established. A connector script syntax error was corrected before execution.

## Conclusion and acceptance

Accepted via [#181](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/181) at DEV `7e2529e8578fe7a909e55918d6559e2e537470ef`. Explicit membership replaced implicit naming; publication remained frozen.

## Remaining work

Identify independent requirements protected by every omitted test before extending reduced selection.

## Evidence

Regression [48129231030](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129231030), full [48129508411](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129508411), permanent [48129722851](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129722851) and [48129744712](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48129744712). [Follow-up review](../history/reviews/i003-explicit-model-tests-follow-up.md).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ecdd5420963ead156186dae7ebe1ee5d4af4248/docs/dhf/changes/0022-explicit-model-test-selection.md) preserves all original requirements, decisions, chronology, detailed experiments and evidence. Integration PRs and selected metadata were checked; historical detailed results are from the original records and retained reviews. No historical tests were rerun.

## Original acceptance contract

The original scope and expectations below are historical acceptance conditions, not new implementation instructions. Any rejected or superseded proposals are identified in the review above.

Issue #180. Maintainer approved DEV-first delivery on 2026-12-08.

### Objective
Make the model's ci.yml the visible source of model and regression test membership. The regression selection must not depend on Python function names.

### Implementation and acceptance
- Bolted Flange declares all nine existing tests and the single combined regression test. Rename the combined function to an ordinary test name.
- Full and focused modes execute all declared model tests; regression executes the declared subset. Without a declaration, all discovered tests run, including for assemblies. Baseline runs no Python edits.
- Reject invalid schema, duplicate names, unknown tests, missing full tests and regression names outside the full set. Retain the existing nominal, saved-document and reference checks. Do not change geometry, tolerances or parameter edits.
- Verify full mode (16 edits) and regression (1 edit) on the work branch, then integrate through /merge and check permanent DEV. Publication stays frozen. MAIN and EXP remain untouched.
