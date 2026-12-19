# Change 0074 — HUB75 clamp physical names

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Name the actual female and male clamps rather than their Free configuration.

## Previous situation and problem

Free describes the unstressed manufactured state, not the physical identity of the part.

## Implemented changes

Renamed three classes and modules to Hub75TubeClampFemale, Hub75TubeClampMale and Hub75TubeClampGeometry. Updated imports, source links and 32 expected definition names across four rail/receiver frame cases. Preserved occurrence names, variant IDs and physical geometry.

## Verification method

Reviewed affected dependencies and live names; ran both Free variants and all five declared frame cases, retaining independent STEP and eight saved edits.

## Verification results

Seven CAD cases and eight edits passed in 96.62 s CAD / 108.89 s pipeline. Exact candidate and permanent gates passed.

## Deviations and limitations

No Installed deformation or physical fit proof. Ring and numeric chamfer selections remain separate upstream gaps. Parked owners were not automatically rebuilt; no speedup claimed.

## Conclusion and acceptance

Accepted via [#334](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/334) at `8997848dc978d40c8cd4377e20cfdaf40c7e1b7e`. Physical identity corrected without changing geometry.

## Remaining work

Keep #791 curved ring and #752 semantic edge selection separate.

## Evidence

Historical runs: [48386452506](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48386452506), [48387081365](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387081365), [48387101614](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387101614), [48387084827](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387084827).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0074-clamp-physical-names.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #330; source review #133; follow-up to accepted step0033 / Change 0060. No new functional step for this naming correction.

### Design intent

Two physical clamps attach a round tube to the display frame: a female receiving slot and a male protruding dovetail. They share the same 270-degree open ring. Free is the unstressed manufactured shape, not a physical part identity. Installed deformation remains unqualified and out of scope.

### Scope

Rename the three geometry classes and their reusable module files to Hub75TubeClampFemale, Hub75TubeClampMale and Hub75TubeClampGeometry. Update entrypoints, catalog source links, actual assembly imports and definition-name expectations. Preserve existing variant IDs, occurrence labels, parameters, geometry, material, independent references, tolerances, activation and the exact S128 pin.

Read the mandatory Forge model-authoring skill, pinned model-authoring.md and relevant component, sketch, slot and feature contracts. Retain the accepted four-arc ring because CBPF #791 documents an edit defect in the more direct curved-slot operation. Do not mix that correction or the open semantic edge gap into this naming change.

### Acceptance

- Source review: no old active names or module imports in affected owner/consumer files; source links resolve. Historical records remain immutable.
- Both Free variants: full TC-01–TC-05 including four parameter edits each and both independent STEP comparisons.
- Full two-panel display frame owner, including rail, receiver, patterned qualification cases and standard representation; keep body/occurrence counts, placement and independent geometry checks. Only expected definition names may change.
- Exact-head CI before governed merge; permanent DEV checks afterward. Do not activate parked owners or publish.
