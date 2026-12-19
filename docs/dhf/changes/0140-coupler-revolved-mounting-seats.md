# Change 0140 — Revolved HUB75 mounting screw seats

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Use the proven stepped radial cut for actual panel screw seats.

## Previous situation and problem

Three coaxial Hole operations per station represented one manufactured screw-seat section.

## Implemented changes

Transferred four model sources and eight command-count expectations from 0139. One shared positioned XY revolve per station; same recess, passage, relief, datums and small/medium/large geometry. Retained prior rear-hole changes and original locators.

## Verification method

Checked exact diagnostic transfer and normal 15-case full coupler/frame scope with independent geometry and references; permanent gates required.

## Verification results

Full 25-case diagnostic passed 309 tests, 19 references and 42 edits (115.46 s CAD). Exact normal acceptance CI and permanent ordinary/independent DEV checks passed.

## Deviations and limitations

Diagnostic timing compared separate hosts; no controlled gain. Actual acceptance CAD/pipeline durations not stated in retained record. No extra permanent diagnostic inventory or physical design change.

## Conclusion and acceptance

Accepted via [#424](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/424) at `bd09582acd50ee90d4a5ede5194a1379d1d2ea55`.

## Remaining work

Keep locator experiment separate; retain independent reference and size/fit expectations.

## Evidence

Historical runs: [48889550867](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889550867), [48890309902](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890309902), [48890705928](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890705928), [48890730749](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890730749), [48890709004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890709004).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0140-coupler-revolved-mounting-seats.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Step0045, #415; follow-up to 0139 / #422. Starting DEV `e5026b3cab2d4b29d1f8a7240ae6d934fb383267`. CBPF S139 / SolidCraft 0.61.0 unchanged.

Transfer exact four model source files and eight command-count expectations from `1caaad5881e5144b4efd624364a9a91fc9bfdd66`. The actual screw seat consists of the 0.9 mm deep R4.7 front tube recess, screw passage and 0.2 mm deep rear relief (+0.4 mm radial). One shared dimension-driven positioned XY profile and one direct revolve cut per station replace three coaxial native Hole operations. Center/Edge 6 Hole -> 2 revolve; each Corner 3 -> 1. Preserve all station datums, locator construction, rear reference features, Small/Medium/Large geometry, independent references, editable parameters and tolerances.

Full 25-case diagnostic proof: 309 build tests, 19 independent STEP comparisons and 42 saved-model parameter transactions passed. CAD 115.46 s vs 122.43 s Stage B (separate EPYC 9V74 hosts). Source simplicity and geometry parity justify the candidate; no guarantee of timing improvement. Normal acceptance inventory is ten public couplers plus five frame cases including both patterned assemblies. Preserve all existing independent checks and no diagnostic-only inventory declarations. Exact full PR CI, repository /merge, permanent DEV ordinary and independent impacted gates, and Pages provenance before acceptance. No MAIN promotion. Locator experiment remains separate.
