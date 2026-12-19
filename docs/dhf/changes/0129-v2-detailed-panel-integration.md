# Change 0129 — V2 detailed panel integration and rear review

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Offer independent V2 Detailed variant, rear review and correct variant-local metadata.

## Previous situation and problem

V2 Basic did not expose actual panel rear geometry; V1 variant gallery/alias was incomplete under variant-owned metadata.

## Implemented changes

Shared only V2 cabinet definition across its two entrypoints, reused purchased Detailed panel. Added rear exploded camera to both owners and fixed variant-local gallery/aliases; retained Basic IDs/references, independent design and physical transforms.

## Verification method

Ran four variants, all 104 original edit transactions, 26 Basic named checks and two Basic STEP comparisons, Detailed 58/61-body checks. V2 compact sidecar 1464 lines, 20 explicit translations, 28 edits and seven reopens. Checked rear gaps, images, restored view and gallery.

## Verification results

Candidate 161.10 s CAD / 175.62 s pipeline; permanent full 256.30 / 272.88 s. V2 nominal data/power/housing gaps 72.73/76/68.5 mm. Nine previous PNG/STEP blobs unchanged in build `f16be4ea491db19d1262c12f6a8e96576f3f93fc`; rear images and original aliases verified.

## Deviations and limitations

One outer panel partly occluded; public HTTP not independently checked. No Detailed production STEP or actual mating plug fit. Both full timings exceeded PR target; stale weights assigned fallback cost 1 to both new Detailed cases on one worker. No controlled speed improvement.

## Conclusion and acceptance

Accepted via [#401](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/401) at `5302b8ecf26af6912b3e64e401d5884389c60c8d`.

## Remaining work

Detailed named presentation verification follows in 0130; electrical routing, fastening and chain design remain #39.

## Evidence

Historical runs: [48592351713](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48592351713), [48594842518](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48594842518), [48594859157](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48594859157), [48594846510](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48594846510).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0129-v2-detailed-panel-integration.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #39. DEV `d2ef57d0f760d8e709ed19a80735428c2500954a`, exact CBPF S128 / SolidCraft 0.57.0. Follow accepted V1 integration 0127 and compact verification 0128; no merge before 0128 permanent acceptance.

### Objective and limits

Add the actual Detailed representation to the independent V2 cabinet. Keep the existing Basic source ID, fourteen parameters, geometry, window, storage, bracket and rear-board design; reuse only the purchased panel component. Share the V2 cabinet definition between its two entrypoints, not with V1. Preserve all Basic reference bytes and verification. Fixed Detailed panels use their existing material/appearance, not the fictitious envelope density. Add one rear-facing exploded camera using the already stored Assembly review view for both display owners. Correct V1 and V2 variant-local aliases and extra_views metadata according to the stable renderer's documented variant ownership; no renderer or schema changes.

### Acceptance

- V2 Basic retains all 26 bodies, 28 edit/restore transactions, seven reopens, 14 named checks and independent STEP/profile correction. V2 Detailed has 26 placements and 61 bodies (21 cabinet, 40 panel), five linked panel occurrences with corrected signed frames, closure, independently specified bounds and volumes, applicable colors, and complete interference. At nominal rear-board plane Y=111, data/power/housing-pin gaps are 72.73/76/68.5 mm. No Detailed production STEP or actual mating plug fit claim.
- Retain the same 28 Detailed cabinet edit states and seven reopens using existing compact edits, including four explicit panel translation groups derived from original V2 frames (Z+2 for thickness and opening height, Y+2 for recess, Z+5 for lower compartment height). No new edit transactions. Existing V1 Basic/Detailed checks unchanged; full both owners as snapshots/metadata change.
- Published variant-local gallery restores original front exploded image and old Basic alias. Detailed gallery additionally presents the rear view, visually inspected from actual durable output; all original images/geometry unaffected where deterministic. View activation and restoration use existing capture path. No new CAD features, hardware, cable geometry, CI architecture or Pages renderer.
- Exact candidate green, predecessor 0128 permanent gates, governed integration and independent permanent full qualification. Inspect actual rear images and generated HTML after publication; disclose any remaining occlusion. Electrical routing and fastening data remain open.
