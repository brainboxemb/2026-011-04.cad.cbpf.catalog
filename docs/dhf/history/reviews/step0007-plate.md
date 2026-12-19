# Step0007 — Plate verification specification and corner checks

## Objective

Verify rounded corners and mounting bores directly while retaining the existing plate geometry.

## Previous situation and problem

Volume and opening location alone did not establish the four rounded corners or the full bore walls.

## Implemented changes

Added radius, centre, area and orientation checks for the quarter cylinders and complete bore-wall checks. Retained nine edits and added a seven-input combined regression.

## Verification method

Used independent nominal and edited dimensions with shared verification functions; ran ten full edits and one regression edit.

## Verification results

The candidate regression and full verification passed. Independent nominal volume was 57955.04440784613 mm³. Permanent DEV did not exercise the parked Plate owner.

## Deviations and limitations

Bore rays verify the axes, not the whole opening. Edge transitions, arbitrary input ranges and edited save/reopen are not independently established. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 as verification work. No CAD construction or tolerance change.

## Remaining work

Require direct evidence for any future claims about complete opening geometry or edited persistence. Do not select unrelated owners for local verification edits.

## Evidence

Accepted on DEV on 2026-12-09. Issue #202, Change 0029, PR #203.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | f56374be / [48244834766](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244834766) | 1 variant, 1 edit, passed | 1.33 | 24.39 |
| Full | c8e6c6b6 / [48245012783](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245012783) | 1 variant, 10 edits, passed | 2.47 | 19.49 |
| DEV build | 2d143201 / [48245135704](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245135704) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 2d143201 / [48245154221](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245154221) | 32 Pages module tests passed; no active affected model | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0007-plate.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
