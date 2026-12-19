# Step0037 — Coupler common geometry

## Objective

Move genuinely shared coupler mounting dimensions and rear reference geometry into their common owner.

## Previous situation and problem

The previous source-quality change left shared dimensions in individual Center and Edge modules.

## Implemented changes

Moved 41 constants into owner-local common modules with unchanged values. Named Edge stock and support operations and documented the physical sections.

## Verification method

Compared protected verification and reference blobs, scanned active files for stale imports, and ran all 15 affected cases with 21 edits.

## Verification results

All cases passed in 133.60 s CAD / 145.50 s pipeline. All 62 protected blobs were unchanged and no stale imports were found in 68 other files.

## Deviations and limitations

Permanent DEV retained only Bolted Flange as active. No rejected CAD candidate or independent performance comparison was recorded. Tangent domains and entry selection remain separate. Active labor was not separately measured.

## Conclusion and acceptance

Accepted on DEV on 9 December 2026 for shared source ownership; no geometry, parameter or reference change.

## Remaining work

Retain the common ownership and address tangent geometry and entry selection only through independent requirements and affected consumer checks.

## Evidence

Accepted on DEV on 2026-12-09; #133, Change 0064, PR [#314](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/314).

| Gate | Exact revision / run | Result |
| --- | --- | --- |
| Full PR | b3ed07d4 / [48343193828](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343193828) | 15 cases, 21 edits passed |
| DEV primary | [48343965603](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343965603) | Passed |
| DEV impacted | [48343985297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48343985297) | Passed |

The [original delivery record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/df53812f8bca0f4ae52f8bbe5e5c8a2a7ebdf8b1/docs/dhf/history/reviews/step0037-coupler-common-geometry.md) retains exact revisions, detailed checks, original chronology and follow-up evidence. This review was rewritten on 2026-12-19 from that record; no historical tests were rerun.
