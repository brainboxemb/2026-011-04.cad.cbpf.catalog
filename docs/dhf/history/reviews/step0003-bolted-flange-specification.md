# Step0003 — Bolted Flange verification specification

## Objective

Create a verification specification that an engineer can use without reconstructing the test code.

## Previous situation and problem

The initial specification needed clearer nominal inspection and evidence retention. The maintainer supplied a reviewed shorter version and approved its adoption.

## Implemented changes

Reorganized the specification around independent nominal dimensions, calculation tables, test procedures and acceptance limits. Added the explicit BF-07 nominal operation check; retained numerical requirements.

## Verification method

Checked the 16 nominal and changed volume entries independently, verified 20 relative links, and ran full CAD verification and the permanent DEV gates.

## Verification results

The final specification contains 269 lines rather than 324. The required candidate and permanent checks passed. The original code and accepted limits remained unchanged.

## Deviations and limitations

The first document required further revision. The evidence report still omitted observed cylinder values and some structured limits/check IDs; PR artifacts did not retain every local evidence file. Active labor was not measured.

## Conclusion and acceptance

Accepted on DEV on 8 December 2026 as the reference documentation structure. It does not settle the deferred tolerance/boundary redesign.

## Remaining work

Under #177, make the verification report traceable to observed values and independent limits. Resolve #174 separately. Use the agreed requirements before drafting the next model specification.

## Evidence

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Initial specification candidate | 2881a5be / [48145571876](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145571876) | 1 variant, 16 edits, zero failures | 3.94 | 22.26 |
| Initial DEV baseline | 271670c3 / [48145760194](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145760194) | 1 variant, passed | 1.59 | 16.14 |
| Initial DEV full | 271670c3 / [48145781376](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145781376) | 1 variant, 16 edits, zero failures | 4.83 | 25.58 |
| Final candidate | c11b2347 / [48148276479](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148276479) | 1 variant, 16 edits, zero failures | 5.18 | 24.79 |
| Final DEV baseline | f0d01209 / [48148490983](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148490983) | 1 variant, passed, publication skipped | 1.09 | 19.56 |
| Final DEV full | f0d01209 / [48148510995](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148510995) | 1 variant, 16 edits, zero failures | 6.37 | 21.11 |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0003-bolted-flange-specification.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
