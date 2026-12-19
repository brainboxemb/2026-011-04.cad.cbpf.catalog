# Step0012 — Hinge verification specification

## Objective

Document the fixed hinge and verify its supported joint motion without artificial dimensional parameters.

## Previous situation and problem

The hinge has no user dimensions. A generic parameter-edit test would not represent its actual design behavior.

## Implemented changes

Documented the independent leaf geometry, joint frames, angle states, clamped requests, edited reopen and restoration. Preserved original source and YAML expectations.

## Verification method

Integrated the plate/cylinder overlap independently and calculated transformed plate corners. Ran six joint drives, two clamped requests, the 90-degree reopen and 60-degree restoration.

## Verification results

Independent volume is 5576.406766230662 mm³ per leaf. Both candidate profiles passed. Joint motion took 0.19 s and 0.22 s respectively; permanent DEV did not rebuild the parked owner.

## Deviations and limitations

Focused mode requires a Python parameter test and was not used. Discrete motion states do not prove continuous collision-free travel, physical fit or strength. Only the 90-degree edit was reopened. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the stated motion contract, not for fabrication or load capacity.

## Remaining work

Retain the fixed-product test method. Investigate generic selection only if the measured orchestration cost justifies it.

## Evidence

Accepted on DEV on 2026-12-09. Issue #217, Change 0034, PR #218.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | c4aa2c95 / [48250530355](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250530355) | 1 variant, six drives and reopen passed | 1.04 | 19.63 |
| Full | 34e3a520 / [48250677511](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250677511) | 1 variant, six drives and reopen passed | 1.28 | 21.03 |
| DEV build | 10e2fea4 / [48250823217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250823217) | Passed; publication skipped | — | — |
| DEV qualification | 10e2fea4 / [48250834861](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48250834861) | Passed; no active affected model | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0012-hinge.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
