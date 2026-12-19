# Step0023 — Latch model source quality

## Objective

Make the latch assembly source reflect its mechanical parts while retaining the accepted fixed geometry.

## Previous situation and problem

The earlier source mixed construction responsibilities and duplicated radial rivet profiles. The relationship between assembled pivot heights and developed pin positions was not clear.

## Implemented changes

Assigned the foot, spring and rivet to Base; folded handle and hinge pin to Handle; and folded bail and pivot rivets to Bail. Shared one signed radial rivet section and derived pin stations from physical dimensions. Later Changes 0075–0077 refined the same construction.

## Verification method

Ran the existing independent eight-body STEP comparison, three group checks, four sheet developments and nominal reopen. Verified that the product still has no editable parameters.

## Verification results

Both initial structural and dimension-driven candidates passed, each taking 10.06 s CAD. Later full candidates took 14.48, 13.01 and 13.26 s CAD and passed the original LA-01–LA-05 checks.

## Deviations and limitations

Separate runner measurements do not establish an overall speedup. Locking-spring authoring remains limited by the open-path capability in CBPF #138. Fixed geometry does not establish a loaded latch's behavior. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for source readability and equivalent verified geometry; later follow-ups were separately accepted.

## Remaining work

Keep the qualified spring source until the upstream capability is demonstrated. Review physical ownership and independent requirements before refactoring the next assembly.

## Evidence

Accepted on DEV on 2026-12-09. Issue #272, Change 0050, PR #273.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline |
| --- | --- | --- | ---: | ---: |
| Structural candidate full | d9f0532d / [48291608887](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48291608887) | Passed | 10.06 s | 22.21 s |
| Design-dimension candidate full | 11e6f743 / [48292271476](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292271476) | Passed, geometry, nominal reopen, eight-body STEP | 10.06 s | 20.26 s |
| DEV primary | [48292564297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292564297) | Passed; no automatically selected owner | — | — |
| DEV independent qualification | [48292582954](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292582954) | Passed; no automatically selected owner | — | — |
| Cleanup | [48292568822](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48292568822) | Passed | — | — |

| Change / PR | Full run | CAD build and verification | Total build pipeline |
| --- | --- | ---: | ---: |
| 0075 / #335 | 48387643445 | 14.48 s | 25.17 s |
| 0076 / #336 | 48388555814 | 13.01 s | 31.89 s |
| 0077 / #337 | 48389530137 | 13.26 s | 27.86 s |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0023-latch-source-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
