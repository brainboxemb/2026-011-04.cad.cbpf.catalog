# Step0013 — Sheet Metal Bracket verification specification and selection

## Objective

Make the sheet-metal bracket's full and regression coverage explicit without reducing the independent design checks.

## Previous situation and problem

Separate parameter states cover different physical behavior. Replacing them with one combined edit would not establish equivalent evidence.

## Implemented changes

Selected the original ten tests explicitly in both profiles; documented the original ten inputs, twenty edits, bend and flat-pattern checks and thickness reopen.

## Verification method

Ran all ten tests and twenty edits in both modes, retained the nominal production STEP, and checked bend geometry and edited thickness persistence.

## Verification results

Regression CAD took 6.56 s, pipeline 23.63 s; full CAD took 10.60 s, pipeline 25.76 s. Both passed with the same test inventory.

## Deviations and limitations

Several edited checks assert directional changes rather than complete geometry. Only thickness has an edited reopen. Flat-pattern checks do not establish a manufacturing DXF or full unfolded perimeter. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. The same full and regression coverage is intentional; the difference in timing is not proof of different work.

## Remaining work

Keep semantic edge-selection adoption in its separate design change. Do not narrow the regression until equivalent independent evidence is established.

## Evidence

Accepted on DEV on 2026-12-09. Issue #220, Change 0035, PR #221.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 70f0033d / [48251543487](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251543487) | 10 tests, 20 edits, reopen, STEP and bend checks passed | 6.56 | 23.63 |
| Full | f4c91928 / [48251715291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251715291) | 10 tests, 20 edits, reopen, STEP and bend checks passed | 10.60 | 25.76 |
| DEV build | 4eb363ef / [48251878414](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251878414) | Passed; publication skipped | — | — |
| DEV qualification | 4eb363ef / [48251892853](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251892853) | Passed; no active affected model | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0013-sheet-metal-bracket.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
