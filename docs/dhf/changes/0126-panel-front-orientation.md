# Change 0126 — Orient HUB75 panel fronts towards glazing

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Orient panel fronts toward the glazing while retaining the existing Basic envelope.

## Previous situation and problem

Both cabinet panel arrangements pointed local rear +Z toward the glazing; origin used recess plus thickness rather than front datum.

## Implemented changes

Corrected both independent owners to front origin Y=panel_recess_depth_mm, odd rotations (90,0,180) and even (-90,0,0). Local rear +Z now points world +Y. Updated independently derived signed frames and origins only, kept envelopes and references.

## Verification method

Full both cabinets with all 52 original edits, 26 named checks and two STEP comparisons, all five actual occurrence frames, reopens, presentation and interference. Inspected generated images.

## Verification results

Candidate 77.51 s CAD / 88.70 s pipeline; permanent full 62.69 / 76.73 s. Nominal front Y=25 mm; rear +Y, changed recess Y=27. Ordinary PNG blobs unchanged; serialized STEP bytes changed but independent geometry comparisons passed.

## Deviations and limitations

Screen parity is not independently verified electrical chain assignment. No Detailed substitution, mating connector or cable/access proof. No speedup claim.

## Conclusion and acceptance

Accepted via [#398](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/398) at `aba7cfb203a07ae044baf0312593e725e1d3f80f`; build `c6fc78d2d5a0244ed45df62978e1ab8718a74e97`.

## Remaining work

Detailed representation and rear access evidence follow separately; hardware data remains needed under #39.

## Evidence

Historical runs: [48587046037](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48587046037), [48587839606](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48587839606), [48587865739](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48587865739), [48587844370](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48587844370).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0126-panel-front-orientation.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #39; maintainer approved correction 2026-12-10 15:55 UTC. DEV base `54aecb2feade1c4de8f6f8c401d14adf14434397`, CBPF S128 `18dfc7c33ce0191dc572619cb4c41fbc374efb17`, SolidCraft 0.57.0.

### Design intent

Hub75Panel owns local front Z=0 and rear +Z; both cabinet Basic occurrences currently point +Z towards the glazing. The cabinet front is world Y=0, window rear is Y=16, panel front must be Y=25 nominal and rear +Y. Preserve the existing Basic envelope, pitch, material, linked definition, five panel centers, geometry and independent STEP references. Use the existing screen's alternating panel orientation, rotated as a complete arrangement by 180 degrees about world Z to face the cabinet front. With absolute XYZ Euler angles (pinned components.at-occurrence / at-component and occurrence_placement example; existing screen's independent frame observations), odd-numbered panels use (90,0,180), even (-90,0,0). Odd local X points -X, local Y +Z; even local X +X, local Y -Z; all local Z +Y. First panel upright relative to the existing screen's parity, not a verified electrical chain assignment. No Detailed substitution, connector or cable geometry, new parameter, or physical enclosure change. Retain all original source/reference assets.

### Acceptance

1. Correct both independent model owners with the existing public instance().at() placement; origin Y=panel_recess_depth_mm, not recess plus thickness. Remove unused fixed depth constant where no longer used. Review explicit source and expected-frame changes only.
2. Nominal and all existing edited/reopened states retain exact 23/26 body envelopes, volumes, shared panel identity, fit and independent STEP comparisons. Update only the independently derived panel origins and signed frame vectors in expected YAML (nominal Y=25, changed recess Y=27; retain all envelope bounds and tolerances). Explicit named recess check verifies front origin, both handed in-plane axes and rear direction on all five actual occurrences. Existing 24/28 edits and 12/14 model-specific checks, V1-09/V2-09 stored presentation proof unchanged; no new edits.
3. Document the corrected datum/alternation and remaining electrical scope in both model-local Verification Specifications. Actual Detailed connector access, chain ordering and pin clearance remain #39 and require hardware data. Full both-owner qualification, governed integration and independent permanent full qualification; inspect assembled and exploded PNGs and physical STEP geometry, without requiring identical serialized STEP bytes if native orientation affects representation.
