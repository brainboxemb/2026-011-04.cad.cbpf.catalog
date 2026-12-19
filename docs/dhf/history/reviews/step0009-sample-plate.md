# Step0009 — Sample Plate verification specification and corner checks

## Objective

Add direct corner verification and a combined edit while preserving the original Sample Plate reference.

## Previous situation and problem

The existing tests covered bores and bosses but did not directly measure the rounded corners at nominal and edited dimensions.

## Implemented changes

Added direct R6 corner checks and a combined three-input edit using the same model-local assertions. Kept the original STEP, four edit/restore states and drawing declaration.

## Verification method

Calculated independent nominal and combined volumes and ran five full edits, one regression edit, nominal STEP comparison and drawing checks.

## Verification results

Nominal volume 34793.84037290878 mm³ and combined volume 56304.778443079034 mm³. Candidate tests passed. Full-run parameter changes took 0.36 s, STEP comparison 4.46 s and drawing generation 0.16 s.

## Deviations and limitations

These operation times are not total build time. The nominal STEP does not prove edited-state equivalence, every edge transition, drawing accuracy or persistence. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026. No source geometry or tolerance change; permanent DEV did not rebuild the parked owner.

## Remaining work

Keep the nominal comparison independent. Review its cost separately from parameter edits. Change 0082 later separated the mounting offset and boss diameter; run 48394683576 passed the affected checks.

## Evidence

Accepted on DEV on 2026-12-09. Issue #208, Change 0031, PR #209.

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Regression | 90419b88 / [48246696639](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246696639) | 1 variant, 1 edit, STEP and drawing passed | 4.09 | 22.30 |
| Full | 7a288f14 / [48246861751](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246861751) | 1 variant, 5 edits, STEP and drawing passed | 7.00 | 22.69 |
| DEV build | 6297d210 / [48246992034](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246992034) | 32 Pages module tests passed; publication skipped | — | — |
| DEV qualification | 6297d210 / [48247008885](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247008885) | 32 Pages module tests passed; no active affected model | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0009-sample-plate.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
