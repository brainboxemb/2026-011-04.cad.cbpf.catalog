# Step0014 — Corner Bracket verification specification

## Objective

Make the Corner Bracket's sharp, fillet and chamfer verification maintainable and preserve independent production geometry.

## Previous situation and problem

The specification and duplicated expected values made the seat, corner and edit checks difficult to follow. Later corrections required separate approval of seat and axis construction.

## Implemented changes

Documented the three physical variants, nominal geometry and ordered edit sequence. Reused the existing independent YAML inputs in Python and retained the Fillet STEP. Later approved changes refined seat construction and principal-axis selection.

## Verification method

Ran the three variants through the original 35 edits and nominal STEP checks, then qualified each approved follow-up with the affected consumers. Retained independent tolerances and reference blobs.

## Verification results

The final original full run passed 35 edits and STEP in 43.12 s CAD / 65.82 s pipeline. The later principal-axis change 0118 passed five variants, 93 edits, 32 named checks and three STEP comparisons in 95.06 s CAD / 107.18 s pipeline.

## Deviations and limitations

Several full runs followed changes to the specification, YAML reuse and seat construction. Different inventories and runners prevent a causal timing comparison. The axis-origin semantics remained an upstream concern. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the original verification change; later approved seat and axis follow-ups have separate evidence. No physical fastening or strength claim.

## Remaining work

Keep the seat and axis issues separate; catalog #331 and CBPF #840 retain the unresolved axis-origin question. Review the exact independent contract before starting full qualification.

## Evidence

Accepted on DEV on 2026-12-09. Issue #226, Change 0037, PR #227.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) | CI job (s) |
| --- | --- | --- | ---: | ---: | ---: |
| Initial regression | 28fc97c7 / [48257451279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257451279) | Passed, 35 edits | 45.90 | 60.82 | — |
| Initial full | e661499d / [48257737814](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257737814) | Passed, 35 edits | 46.07 | 63.48 | 76 |
| Regression after YAML reuse | ee929952 / [48261086808](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261086808) | Passed, 35 edits and STEP | 46.31 | 64.09 | 76 |
| Final full | a248bbb7 / [48261375358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261375358) | Passed, 35 edits and STEP | 43.12 | 65.82 | 78 |
| DEV build | 7d8785f3 / [48261686425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261686425) | Passed | — | — | — |
| DEV qualification | 7d8785f3 / [48261706612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261706612) | Passed; no affected active model | — | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0014-corner-bracket.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
