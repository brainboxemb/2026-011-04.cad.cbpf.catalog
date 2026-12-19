# Step0031 — Curved slot investigation and clamp lip verification

## Objective

Determine whether a public curved-slot operation can replace the existing clamp profile while preserving editable fit.

## Previous situation and problem

The existing four-arc construction was verbose. The proposed simpler slot appeared correct at nominal geometry, but its behavior after an interference adjustment was unproved.

## Implemented changes

Tested both candidate curved-slot constructions and a rotated sketch frame. Rejected the geometry change after the edited failure. Retained the original construction and accepted only the independent lip verification improvement.

## Verification method

Compared solved sketch and cylindrical face measurements against independent expected radii after changing interference from 0.4 to 0.3 mm.

## Verification results

The edited centreline radius matched 5.85 mm, but the outer radius was 6.80 instead of 6.85 mm, the inner 4.90 instead of 4.85 mm, and the lip 0.95 instead of 1 mm. Three deliberate experiments failed; the verification-only candidate passed.

## Deviations and limitations

Nominal geometry was insufficient evidence of associative behavior. The failed trials were restricted to the two actual clamp variants; no unrelated assembly work was needed. No geometry adoption or speedup was accepted. Active labor was not separately measured.

## Conclusion and acceptance

Accepted the verification-only change on DEV on 9 December 2026. Rejected the public curved-slot replacement at S128.

## Remaining work

Keep the existing four-arc source until CBPF #791 demonstrates the required edited geometry. Requalify the actual consumer before adopting a replacement.

## Evidence

Accepted verification-only change on DEV, 2026-12-09; #296, Change 0058, PR #297. Curved-slot adoption rejected at S128; upstream CBPF #791.

| Gate | Exact revision / run | Result | CAD seconds | Pipeline seconds |
| --- | --- | --- | ---: | ---: |
| A | 71a008b / 48326571726 | Rejected: first edit | 2.65 | 13.73 |
| B | e0021fc / 48326810091 | Rejected: same failure | 1.61 | 15.55 |
| C | 7da9031 / 48327075153 | Diagnostic confirms wrong width | 1.82 | 15.80 |
| Final | d73700bc / [48327586701](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48327586701) | Both full cases, eight edits passed | 6.46 | 19.05 |
| DEV primary | 48327925758 | Passed | — | — |
| DEV qualification | 48327960694 | Passed | — | — |
| Cleanup | 48327930284 | Passed | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0031-curved-clamp-slot.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
