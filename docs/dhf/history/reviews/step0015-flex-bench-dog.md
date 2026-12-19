# Step0015 — Flex Bench Dog verification specification

## Objective

Document the Free and Installed bench dog geometry and simplify verification data ownership.

## Previous situation and problem

The nominal parameters, geometry and limits were duplicated between the independent YAML and Python tests. The earlier reference represented a different historical design.

## Implemented changes

Read the nominal contract from YAML and retained independent changed-state and Installed volumes. Documented five changed volumes, configuration states and eleven logo sample locations. Both profiles select the two existing tests.

## Verification method

Ran ten dimensional edits, two configuration changes, an Installed edited reopen and the Free-state STEP comparison. Checked the retained independent volumes and logo geometry.

## Verification results

Regression passed in 5.90 s CAD / 21.47 s pipeline; full passed in 4.28 s CAD / 18.55 s pipeline. Both exercised the same coverage. Parameter-change calls totalled 1.59 s and 1.13 s respectively.

## Deviations and limitations

Different runner CPUs prevent a causal timing comparison. The Installed check does not simulate elastic deformation or prove fit. Only the Installed edited state was reopened; the STEP covers nominal Free. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the stated verification and source-data changes. The model was parked, so permanent DEV provides no additional geometry run.

## Remaining work

Retain the historical production STEP as history, not the current reference. Establish physical fit separately; no CAD construction optimization is justified by these measurements.

## Evidence

Accepted on DEV on 2026-12-09. Issue #242, Change 0041, PR #243.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Regression | 4469804c / [48276389331](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276389331) | Passed, 2 tests, 10 dimension edits, 2 configuration changes, 1 edited reopen, STEP | 5.90 s | 21.47 s | 35 s |
| Full | 6e3d19a7 / [48276589893](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276589893) | Same checks passed | 4.28 s | 18.55 s | 28 s |
| Merge policy | [48276759425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276759425) | Passed | — | — | — |
| DEV build | [48276784378](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276784378) | Passed | — | — | — |
| DEV qualification | [48276800396](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276800396) | Passed | — | — | — |
| Branch cleanup | [48276788254](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48276788254) | Passed | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0015-flex-bench-dog.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
