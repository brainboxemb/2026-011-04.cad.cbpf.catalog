# Change 0135 — Simple MFT revolved dog-hole lead-in

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Adopt the selected revolved lead-in as a deliberate worktop design change.

## Previous situation and problem

Original 51 cylindrical dog holes lacked the requested top lead-in. Historical unchamfered STEP must remain independent evidence, not be replaced by current CAD.

## Implemented changes

Used one radial section, one subtractive revolve and one centered 9×7 feature pattern with twelve omissions. Added standalone hole_chamfer_mm; retained trial 0.5 mm bevel, slots, external contour, material and assembly root inputs. Kept historical profile and independently derived current boundary including cones/seams.

## Verification method

Verified historical STEP against original profile and current full boundary against analytical delta, eight standalone and four assembly edits, reopens, placement, interference and stored view.

## Verification results

Nominal volume 7397120.500187897 mm³; removal 407.228947722 mm³. First standalone passed but assembly first edit invoked an inappropriate one-body presentation assertion. After separating presentation from shared geometry verification, 309 build tests and both cases passed: 64.66 s CAD / 76.80 s pipeline. Permanent full 48.70 / 65.83 s; Pages/deployment passed.

## Deviations and limitations

First failure concerned verifier ownership, not changed geometry; initial deployment-only attempt failed and retry passed. Bevel dimension was implementation assumption, not independently specified physical manufacturing dimension. No controlled speedup.

## Conclusion and acceptance

Accepted via [#414](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/414) at `13b9e35792441980583ccb35f6c6faf907d19339`. Diagnostic #413 closed unmerged; MAIN unchanged at this delivery.

## Remaining work

Retain deliberate historical delta and separate later five-hole omission and 1 mm chamfer changes.

## Evidence

Historical runs: [48847052516](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48847052516), [48847435882](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48847435882), [48847950190](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48847950190), [48847990948](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48847990948), [48848162620](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48848162620), [48848333793](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48848333793).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0135-mft-revolved-dog-holes.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Issue #286. Starting S139 DEV `a4ba8459b17ab1061321df5b056b274dc8884da1`, CBPF snapshot `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Maintainer approved the revolve approach on 2026-12-11 following Change 0134 / #413. Retain the tested 0.5 mm × 45 degree top lead-in as the assumed design dimension; no bottom bevel, slot bevel or other physical change. This is a new intended design delta, not a geometry-equivalent refactor. Historical STEP bytes remain immutable.

### Scope and design

One dimensioned radial section on XZ, one subtractive revolve around Z, one centered 9 × 7 rectangular feature pattern with twelve omitted diagonal stations. Preserve all 51 finished cylindrical bores, eight slots, external contour, material, assembly definition, independent parameters and layout. Expose one additional hole_chamfer_mm parameter on the standalone model; the assembly retains its existing two root parameters and default lead-in. No alternative methods or probe variants in production.

### Checkpoints

1. Reserve this record before implementation; retain exact diagnostic result and reviewed API records (features.revolve, features.shape-rectangular-pattern and primitives2d.path).
2. Transfer only the accepted revolve approach. Keep the historical unchamfered profile and reference pin in an owner-local verification asset. Do not compare the chamfered board as an unchanged prism. Independently prove the complete nominal current boundary (outer perimeter and slot faces/edges unchanged, bottom loops unchanged, smaller cylindrical extent and top mouth radius, conical surfaces and seams) and the old reference against its original independent profile. Preserve existing tolerances and imported reference hash.
3. Reuse the passed trial edited-state bore, cone, slot and volume checks, add nominal and final edited saved reopen; verify existing six dimension edits, independent pitch edit and new bevel edit. Independent volume delta = 51πc²(r+c/3), nominal 407.228947722 mm³. Full standalone and affected assembly verification, including all eleven placements, guide and dog fit, interference, existing root edits, reference profiles of unchanged members and exploded view. No new framework.
4. Green candidate with no scope/pin change, then use normal DEV merge policy and permanent acceptance. Record actual performance against S139 diagnostic without causal claims. Close #413 as superseded only after durable evidence is retained. Coupler experiments are separate geometry-preserving diagnostics.
