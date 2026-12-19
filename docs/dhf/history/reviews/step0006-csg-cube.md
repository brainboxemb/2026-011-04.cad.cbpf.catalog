# Step0006 — CSG Cube verification specification

## Objective

Document the CSG Cube's scale verification and independently check its expected volume.

## Previous situation and problem

The existing single size input and two edit states were sufficient, but the verification description needed to make their purpose explicit.

## Implemented changes

Documented the model contract and selected both scale edits for full verification and scale-up for regression. Kept the source, expected parameter names and tolerances unchanged.

## Verification method

Used independent quadrature for the nominal volume and ran both existing scale edits with the existing CAD checks.

## Verification results

Independent volume was 36621.83544347811 mm³ versus 36621.8354519 mm³ expected: a difference of 0.00000842189 mm³ within the 1 mm³ limit. Candidate tests passed; the parked owner was not rebuilt on permanent DEV.

## Deviations and limitations

Volume and envelope do not independently establish the individual sphere or trimmed bore surfaces. The earlier chat understated the numerical difference. The overnight interval between user turns was not active work. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. The numerical check supports the existing contract; no new geometry or tolerance was adopted.

## Remaining work

Keep the simple one-input test structure. Add surface measurements only if needed by the independent product requirements; edited persistence remains unproved.

## Evidence

Accepted on DEV on 2026-12-09. Issue #199, Change 0028, PR #200.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | c22bdacb / [48158343316](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158343316) | 1 variant, 1 edit, passed | 3.42 | 20.78 |
| Full | dbd7ab03 / [48158545134](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158545134) | 1 variant, 2 edits, passed | 4.35 | 19.97 |
| DEV build | 76952c5e / [48244092512](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244092512) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 76952c5e / [48244113643](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244113643) | 32 Pages module tests passed; no active affected model | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0006-csg-cube.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
