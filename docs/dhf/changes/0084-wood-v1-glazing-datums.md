# Change 0084 — Wood LED Display V1 cabinet construction

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Express V1 glazing mitres and cabinet placement by physical dimensions.

## Previous situation and problem

Absolute glazing vertices and unclear placement frames obscured strip width, mitres and cabinet front/depth datums.

## Implemented changes

Replaced four absolute vertices with connected Path2D retaining XZ plane and positive-Y extrusion. Documented bracket, board, panel and glazing frames; preserved all original occurrence placements, materials and parameters.

## Verification method

Independently compared horizontal and vertical profile coordinates at eight nominal/edited combinations; exact full V1 contract includes 23 bodies, 24 edits, five edited reopens, original STEP and clearance/linked identity checks.

## Verification results

Independent arithmetic matched exactly. First run failed before CAD due to literal backslash-n text hiding a statement and causing indentation error; corrected line breaks. Final exact CI passed and permanent DEV ordinary/independent gates and cleanup passed.

## Deviations and limitations

The original failed run provides no CAD acceptance. Separate final CAD/pipeline timings are not available in the retained change record and checked PR metadata. No controlled speedup or new physical fit proof.

## Conclusion and acceptance

Accepted via [#347](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/347) at `71996014e81b8141a7fc7c2d5926936d4d6c0451`. Original pending status superseded by verified merged PR.

## Remaining work

Check generated comment formatting before CI; keep the two cabinet designs independent.

## Evidence

Historical runs: [48490853992](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48490853992), [48491016744](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48491016744), [48491276140](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48491276140), [48491292849](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48491292849), [48491279118](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48491279118).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0084-wood-v1-glazing-datums.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source audit #133 A14, follow-up to the accepted V1 cabinet. Keep the two cabinet designs independent.

### Objective

Make the mitred glazing profile and physical assembly datums readable. Four glazing strips use 45-degree end mitres: the outside length is the clear opening dimension, the inside length is shorter by twice the strip width. The cabinet front is Y=0, opening begins above the bottom board, roof extends beyond both cabinet ends in Y, and the rear board starts at the cabinet-depth datum. Retain the five fixed-pitch panel envelopes, fixed window stock and eight identical corner brackets. Document orientation of the horizontal and vertical retainers and rear/front bracket stations.

### Construction and boundaries

Read the mandatory Forge authoring skill, pinned S128 model-authoring guide, Path2D, extrude-sketch, Box and occurrence placement contracts and linked path/extrusion examples. Replace the four absolute glazing vertices with a connected dimension-driven Path2D, preserving XZ plane and positive-Y extrusion. Keep the public Box anchor and semantic edge selectors for boards, existing linked instances, material variants and explicit first placement. Fixed and symbolic occurrence positions express actual cabinet dependencies; do not introduce new attachment behavior. Use plain English comments and compact layout diagrams. Do not change geometry, physical material, parameter inventory, independent reference, acceptance, pin, process or publication.

### Acceptance

- Compare the original and new glazing profile vertices at nominal and all existing edited states; preserve area width × (outer length − width), depth and the four occurrence frames.
- Full V1-01–V1-08: 23 physical bodies, 24 saved-model edits, five edited reopens, nominal reopen, independent production STEP, material, clearances and linked bracket identity. No altered expectations.
- Inspect exact-head full CI before governed merge; record permanent DEV results separately from full V1 qualification.
