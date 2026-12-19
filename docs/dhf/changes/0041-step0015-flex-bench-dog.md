# Change 0041 — Flex Bench Dog verification specification

Catalog step0015, [issue #242](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/242), authorized component review resumed after Change 0040.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Document Free and Installed geometry and consolidate independent nominal expectations.

## Previous situation and problem

Nominal parameters, geometry and limits were duplicated in YAML and Python; historical reference represented a different design.

## Implemented changes

Reused nominal contract in Python; kept five independent changed volumes and Installed evidence. Explicitly selected both existing tests for full and regression, documented eleven logo locations and three reference files.

## Verification method

Ran ten dimensional edits, two configuration changes, Installed edited reopen, logo observations and independent nominal Free STEP.

## Verification results

Regression 5.90 s CAD / 21.47 s pipeline; full 4.28 / 18.55 s, both passed equivalent coverage. Parameter-change calls 1.59 / 1.13 s; 44 logo rays in regression. All 13 relative links resolve.

## Deviations and limitations

Different runner CPUs prevent causal timing comparison. Installed checks do not simulate elastic deformation or prove fit. Only Installed edited state reopened; STEP covers Free.

## Conclusion and acceptance

Accepted on DEV at `7a82730f22b17555441f31a479f04dee3f68b963` through [PR #243](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/243). Parked owner not automatically rebuilt.

## Remaining work

Retain historical production STEP as history; establish physical fit separately. No justified construction optimization at this cost.

## Evidence

Historical runs: [48276389331](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276389331), [48276589893](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276589893), [48276784378](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276784378), [48276800396](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276800396). See the [accepted delivery review](../history/reviews/step0015-flex-bench-dog.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0041-step0015-flex-bench-dog.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Preserve FB-01–FB-05, five independent dimension edit/restore pairs, actual Free/Installed configuration rule and its save/reopen, eleven logo ray points and independent regular-logo STEP. Preserve original expected YAML, CAD source, reference files and limits.
- Reuse the loaded independent nominal YAML for parameter restoration, bounds, nominal volume and shared limits. Keep independent changed volumes and Installed geometry evidence, not measurements from the CAD candidate.
- Use explicit owner-local test selection for the two existing tests. Both are needed in recurring regression: one proves dimensional edits, the other proves configuration, logo and persistence. No state reduction or shared runner changes.
- Document all three reference files with relative links and original blob IDs. Describe product dimensions, test states and limits in plain engineering English. Verify links and unchanged geometry/reference assets.
- Measure isolated full and regression. Investigate actual model construction only if measured cost warrants it; no speculative redesign or changed acceptance thresholds. Follow governed DEV integration and permanent gates, then final review. Retain process:false, S128 and publication freeze.
