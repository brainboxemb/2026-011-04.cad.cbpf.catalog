# Step0020 — HUB75 Tube Clamp verification specification

## Objective

Document and verify the two Free tube clamps using their independent seat and dovetail contracts.

## Previous situation and problem

The verification needed to explain the physical interfaces rather than only the numeric assertions.

## Implemented changes

Documented the two inputs, eight cumulative edit states and both nominal STEP references. Retained cylindrical seat radius, centre, axis, area, axial centroid and clear-axis checks.

## Verification method

Ran both Free variants through eight edits, two nominal STEP comparisons and twenty clear-axis rays.

## Verification results

The full candidate passed in 4.30 s CAD / 18.37 s pipeline (38 s job). Model creation and parameter changes totalled 0.60 and 1.54 cumulative worker seconds.

## Deviations and limitations

Seat-axis rays do not independently establish the full angular opening or every surface. The Male SC container is not retained locally. Edited states were not reopened; Installed deformation and physical fit were not established. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. No geometry or tolerance change, and no separate performance improvement claimed.

## Remaining work

Keep Free and Installed evidence distinct. Evaluate source improvements separately; avoid a redundant regression run unless it provides different evidence.

## Evidence

Accepted on DEV on 2026-12-09. Issue #263, Change 0047, PR #264.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline | CI job |
| --- | --- | --- | ---: | ---: | ---: |
| Full | 10bd82f8 / [48286822972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48286822972) | Passed, 2 variants, 8 edits, 2 STEP comparisons, 20 axial center rays | 4.30 s | 18.37 s | 38 s |
| Merge policy | [48287057707](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287057707) | Passed | — | — | — |
| DEV build | [48287091217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287091217) | Passed | — | — | — |
| DEV qualification | [48287109941](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287109941) | Passed | — | — | — |
| Branch cleanup | [48287095610](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287095610) | Passed | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0020-hub75-tube-clamp.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
