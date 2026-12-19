# Change 0123 — Display assembly view composition

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Improve visibility of display layers and storage in both exploded review images.

## Previous situation and problem

Initial images showed assembly order but window hid panel faces and V2 lower storage was partly hidden.

## Implemented changes

Increased world-Y layer separation and used more oblique camera; kept four groups, stationary wood frame, default assembled state and existing capture route.

## Verification method

Ran both full owners with 52 edits, 26 named checks, independent STEP and displayed/restored bounds, transforms/BOM/interference. Inspected actual generated images and ordinary artifact identities.

## Verification results

Candidate 84.13 s CAD / 95.50 s pipeline; permanent full 80.23 / 93.05 s. Both ordinary PNG/STEP blobs unchanged. Actual V1/V2 PNGs `b0888f3b0e7676471f8bc5d95f50e1976a3f52ea` / `73447a413282803bcaf187f48803d71019208bda` in build `cb74207210e831cdcc4d207561a395267ef71c55`. Layers and V2 storage readable.

## Deviations and limitations

Far lower bracket pair remains occluded. Illustrative offsets and camera are design choices for visualization, not physical geometry. No electrical/fastener proof or performance gain.

## Conclusion and acceptance

Accepted via [#394](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/394) at `32811c118a575a00fd900fdaeb5229db68178425`; #40 closed for assembly-order review.

## Remaining work

Retain visual limitation and independent physical/electrical design work.

## Evidence

Historical runs: [48580100209](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48580100209), [48580737707](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48580737707), [48580764391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48580764391), [48580742343](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48580742343).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0123-display-view-composition.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Catalog #40. DEV base `3619d4ae42a249c8713320fb5d774cb9f90456ba`; CBPF S128 / SolidCraft 0.57.0. Follow 0121 and 0122 without changing their physical acceptance.

### Objective and limits

Actual V1 and V2 exploded PNG inspection shows the assembly order but the window obscures much of the panel faces and the V2 lower compartment is partly hidden. Improve the existing named presentation by increasing layer separation in world Y and using a more oblique camera. Retain the same four groups, stationary wood frame, default assembled state and existing snapshot/gallery route. The offsets and camera are illustration choices only; no physical geometry, definition, parameter, reference, tolerance, renderer or CI architecture changes.

### Acceptance

- V1 and V2 full qualification, all 52 existing edit transactions, 26 named checks, all existing reopens and independent STEP evidence. The presentation checks use the new exact offsets and prove all 23/26 displayed and restored body envelopes, unchanged transforms/BOM and interference. No new edit transactions.
- Both assembled PNG and STEP blobs remain unchanged against the prior accepted build (where deterministic). Actual exploded images must improve readability of the glazing, panel layer and cabinet/storage; inspect both before closing #40. No PR publication.
- Exact candidate green and 0122 permanent gates pass before governed integration. Inspect durable DEV artifacts and generated gallery after integration.
