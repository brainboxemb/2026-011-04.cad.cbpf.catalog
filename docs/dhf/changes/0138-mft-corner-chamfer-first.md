# Change 0138 — MFT corner chamfer first

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; desktop symptom unverified |

## Objective

Select only the four stock corner edges before introducing opening boundaries.

## Previous situation and problem

The original operation order selected vertical edges after dog-hole and slot cuts, including additional potential candidates. A saved-document desktop symptom was reported without exact diagnostic.

## Implemented changes

Moved existing 20 mm external stock chamfer immediately after Box and before opening operations. Preserved geometry, S139 and all independent expectations.

## Verification method

Ran full worktop/assembly with original 51 bores and cones, eight slots, nominal 7397120.500187897 mm³, eight worktop and four assembly edits and saved checks.

## Verification results

Original candidate passed both cases in 48.89 s CAD / 64.26 s pipeline. Identical source blob transferred after conflict; refreshed exact CI and permanent DEV checks passed.

## Deviations and limitations

First PR #421 superseded after unrelated #419 conflict. Successful CAD batch and saved checks do not prove the reported GUI issue fixed; no reproduced desktop failure or controlled performance claim.

## Conclusion and acceptance

Accepted via [#423](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/423) at `e5026b3cab2d4b29d1f8a7240ae6d934fb383267`.

## Remaining work

Keep #420 open for actual desktop confirmation; correct stale presentation prose separately (0142).

## Evidence

Historical runs: [48888619126](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48888619126), [48889684272](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48889684272), [48890028907](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890028907), [48890044637](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890044637), [48890032424](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48890032424).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0138-mft-corner-chamfer-first.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Status: candidate; #420. Follow-up to Change 0135 / #414, independent of coupler #415.

### Objective and scope
Move the existing 20 mm external corner chamfer immediately after the stock Box. Edges.VERTICAL then selects only the four stock corners, before the cylindrical seams and slot boundaries exist. The reported failure on opening the saved document is not yet reproduced; the exact diagnostic is unavailable. No geometry, parameters, references, acceptance limits, pin or publication policy changes.

### Authoring review
CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Read catalog authoring skill, pinned model-authoring guide, Box, chamfer, Edges, face and rectangular feature pattern API records and linked examples. Retain the revolve, 51 finished dog holes, 12 excluded grid stations and eight slots. The top planar face remains unique by design.

### Checkpoints and acceptance
1. Apply stock corner chamfer before dog-hole and slot cuts; review source and unchanged parameter relationships.
2. Full existing independent MFT and assembly checks: 51 cones and bores, eight slots, nominal worktop volume 7397120.500187897 mm³ within 0.05 mm³, unchanged envelope and corner geometry, saved parameter edits and reopen, assembly interference and placement.
3. Inspect saved SolidCraft timeline and reproduce opening the document without the reported error. A successful batch alone is not proof of GUI behavior.
4. Exact-head full CI and permanent DEV gates before acceptance; no MAIN promotion. Record actual timing and remaining limitations.
