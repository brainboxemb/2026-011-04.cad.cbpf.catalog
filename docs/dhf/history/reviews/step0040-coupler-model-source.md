# Step0040 — Coupler model source

## Objective

Replace unclear coupler contours and duplicated mounting coordinates with physically dimensioned public CAD operations.

## Previous situation and problem

Center, Edge and Corner geometry used less readable construction and long imports. Independent replay needed to distinguish the supported discrete radius domains from unverified continuous ranges.

## Implemented changes

Introduced short owner-local imports, public Path2D radii, bounded inner radii and local physical methods. Reconciled concurrent candidates without replacing the retained independent source geometry.

## Verification method

Ran independent replay and original references for all affected cases, including Center, Edge and Corner patterned members, then repeated the accepted final source after correcting the oracle and branch reconciliation.

## Verification results

PR #319 passed 15 cases/21 edits (102.75 s CAD / 117.95 s pipeline); #320 passed 15/21 (101.18/118.40 s); #321 passed 8/11 (88.33/105.55 s). The final Center diagnostic passed three edits after correction of stale independent rectangle coordinates.

## Deviations and limitations

The first Center replay used outdated coordinates and failed. Concurrent changes required source reconciliation and requalification. These runs differ in scope and do not establish a performance trend. Continuous radius ranges and manufacturing fit remain unproved. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for the tested discrete source constructions. No new CBPF API or general radius-domain guarantee.

## Remaining work

Complete shared-source reconciliation before launching full verification. Keep independent oracle inputs aligned with approved geometry, not with candidate measurements. Track remaining numeric rail-entry selection separately.

## Evidence

Accepted on DEV on 2026-12-09; #133, #318, Change 0067, PRs [#319](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/319), [#320](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/320), [#321](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/321).

| PR | Qualified source | Full run | Cases / edits | CAD / pipeline (s) | DEV primary / impacted |
| --- | --- | --- | --- | --- | --- |
| #319 | 99c378a1f69c99080c104829fb40e89530faa896 | [48347709402](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48347709402) | 15 / 21 | 102.75 / 117.95 | [48348416458](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48348416458) / [48348451401](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48348451401) |
| #320 | 90b60618e279564ed19572d5016e5e7e0e4df082 | [48354452407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48354452407) | 15 / 21 | 101.18 / 118.40 | [48362662299](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362662299) / [48362685379](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362685379) |
| #321 | eb55920a004633d8326aa93b6962564e4793c033 | [48362932854](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48362932854) | 8 / 11 | 88.33 / 105.55 | [48363714192](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363714192) / [48363736577](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363736577) |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0040-coupler-model-source.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
