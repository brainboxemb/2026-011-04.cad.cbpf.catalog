# Step0025 — Mounting Rail M8 source quality

## Objective

Make the M8 mounting rail source readable and preserve the folded section and complete opening patterns.

## Previous situation and problem

The developed blank and fold geometry needed clearer ownership and physical dimensions. The short rail also has a distinct transverse-pattern suppression condition.

## Implemented changes

Used a rectangular developed blank and symbolic centre, retaining independent sketch patterns, physical cuts, four folds and the accepted fold datum. The 27 × 18 × 1.25 mm section, R1.25/K0.40 and 15 mm opening were unchanged.

## Verification method

Ran the standard and short rail cases and the affected bracket and assemblies with the existing independent geometry and edit checks.

## Verification results

Five full cases and 47 edits passed in 62.92 s CAD / 78.77 s pipeline. The 250 mm rail took 32.43 s and the short case 2.83 s. Two comparison operations took 13.54 s. The historical two-opening volume delta remains 222.4104647545135 mm³.

## Deviations and limitations

Simple MFT still dominated a worker. Runtime preparation was 9.30 s, including overlapping image and wheel preparation; those sub-times cannot be added. No equivalent before/after benchmark established a speedup. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for equivalent geometry and readable source. The parked consumers were explicitly checked, not reactivated.

## Remaining work

Keep the physical fold datum until equivalent construction is demonstrated. Investigate rail verification and the expensive MFT assembly separately. Review the worktop's misleading hole count in its own change.

## Evidence

Accepted on DEV on 2026-12-09. Issue #278, Change 0052, PR #279.

| Gate | Exact revision / run | Result | CAD build and verification | Total pipeline |
| --- | --- | --- | ---: | ---: |
| Full | 8c77ac47 / [48309631689](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48309631689) | Five cases, 47 edits, all passed | 62.92 s | 78.77 s |
| DEV primary | [48310047176](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310047176) | Passed; no automatically selected owner | — | — |
| DEV qualification | [48310065653](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310065653) | Passed; no automatically selected owner | — | — |
| Cleanup | [48310052037](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48310052037) | Passed | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0025-m8-rail-quality.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
