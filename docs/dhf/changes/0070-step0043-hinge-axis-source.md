# Change 0070 — Hinge axis source

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Use the same physical knuckle coordinates for the fixed hinge anchor and geometry.

## Previous situation and problem

AnchorFrame repeated 33/4 mm Y/Z coordinates already defined by the leaf.

## Implemented changes

Referenced existing knuckle fields, used public wildcard import and documented local axes and non-flipped mating intent. Retained fixed construction-time frame, joint name and limits.

## Verification method

Ran independent bounds/volume and joint-frame/transform checks, six drive requests, 90-degree save/reopen and restored 60-degree pose.

## Verification results

Final full passed in 1.19 s CAD / 16.99 s pipeline. Only model.py changed within Hinge; permanent gates passed.

## Deviations and limitations

S128 AnchorFrame requires literal coordinates; no editable anchor association, arbitrary override qualification, continuous collision-free motion or physical strength proof.

## Conclusion and acceptance

Accepted via [#325](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/325) at `000129e842719656e12768aa8ac95268451c0ddb`. Removes duplicate source dimensions without new API.

## Remaining work

Request associative anchors only for an actual editable design requirement.

## Evidence

Historical runs: [48366979291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48366979291), [48367275071](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48367275071), [48367662206](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48367662206), [48367688219](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48367688219), [48367667199](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48367667199). See the [accepted delivery review](../history/reviews/step0043-hinge-axis-source.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0070-step0043-hinge-axis-source.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0043; #133 A14. Base DEV a17f64f38b8014eed0d9ed179b724dcb1e625df8; CBPF S128.

### Objective

The reusable leaf defines knuckle_y_mm and knuckle_z_mm, but its explicit AnchorFrame duplicates the default 33/4 mm coordinates. Use the same leaf fields to define its fixed construction-time axis and the knuckle placement. Describe the component-local axes and non-flipped mating intent directly in the model. Use the public wildcard import.

This is the existing fixed-dimension joint example. AnchorFrame in S128 requires finite literal coordinates; do not claim native editable anchor association or introduce num() to hide that restriction. Keep the existing field names, native definitions, source pose, joint name, limits, and parameter inventory.

### Qualification

Select only Hinge, full existing independent bounds/volume and joint-frame/transform checks, six drive requests, save/reopen at 90 degrees, and restored 60-degree pose. Retain all expected files and numerical limits. No change to source reference, pin, process flags, or publication. Merge only with exact-head full acceptance and normal permanent gates. No new diagnostic model or claim of arbitrary field override qualification.
