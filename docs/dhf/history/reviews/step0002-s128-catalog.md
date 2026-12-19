# Step0002 — Temporary full catalog qualification on S128

## Objective

Determine whether the 33 previously active owners still pass full CAD verification with CBPF S128.

## Previous situation and problem

The preceding dependency check covered only Bolted Flange. The maintainer required the wider inventory to be enabled temporarily, not permanently.

## Implemented changes

Explicitly built the full inventory and restored the original 32 process flags before integration. No geometry, reference, tolerance, test or dependency changes were needed.

## Verification method

Ran all 52 CAD cases including three internal cases, inspected the actual inventory, and compared the restored source tree and configuration with the pre-test DEV tree.

## Verification results

All 52 cases passed. The full trial elapsed 8m42s; the final source restored the single active owner. The permanent gates did not select the 52-case inventory and therefore provide no second full-catalog result.

## Deviations and limitations

The initial bulk connector operation exceeded its call limit. The temporary activation required correction before merge. Active labor and comparable timing across runners were not measured.

## Conclusion and acceptance

Accepted on DEV on 8 December 2026 as a temporary compatibility trial. This is not permission to reactivate every owner or a promotion receipt for the restored tree.

## Remaining work

Use explicit temporary work selection instead of changing persistent activation flags. Preserve the trial evidence separately and retain the publication freeze until restoration is approved.

## Evidence

| Gate | Exact revision / run | Result | CAD build and verification (s) | Total build pipeline (s) |
| --- | --- | --- | ---: | ---: |
| Full temporary catalog | c8285b43 / [48137218892](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48137218892) | 424 software tests, 52 variants, 307 edits, zero failures | 483.34 | 499.20 |
| Restored single-model candidate | d8a066c9 / [48139912380](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48139912380) | 424 software tests, one variant, 16 edits, zero failures | 5.55 | 30.79 |
| Permanent DEV build | 3af822a3 / [48140193246](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140193246) | Passed, no affected items | — | — |
| Permanent DEV qualification | 3af822a3 / [48140211603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48140211603) | Passed, changed-impact selection empty | — | — |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0002-s128-catalog.md) retains the exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
