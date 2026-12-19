# Change 0148 — Star Knob revolved blank

| Field | Value |
| --- | --- |
| Status | Accepted on DEV; Standard and Luxury illustrative variants |

## Objective

Deliver the owner-reviewed Star Knob example and drawings while documenting unresolved tutorial and CAD API differences.

## Previous situation and problem

The tutorial drawing and screenshots required sequential interpretation. Initial blank diameter was clarified, then restored to Ø54 for the finished grip. Drill point, semantic selections, grouped modifiers and luxury blends required independent checks.

## Implemented changes

Built a revolved blank, six repeated R17 grip reliefs (center radius 39 mm), shoulder R2, 1 mm lower chamfer then Ø10×20 blind bore; yellow appearance #FFD000. Added shared Standard/Luxury entries, Luxury R2 vertical and crown blends, separate drawings, original tutorial assets. Used dimension-derived seed picks and a second circular fillet pattern per owner's later direction. Retained provisional flat drill floor and upstream issues.

## Verification method

Independent cylinder/crown/relief arithmetic and CadQuery/OCCT blend construction; saved Standard edits and original geometry checks, drawings with measured Ø54 and 16 mm plus nominal notes. Isolated failed grouped pattern, bottom selectors and crown fillet; independently imported actual Luxury STEP and converged volume. Final both-variant exact CI and permanent gates required.

## Verification results

Initial R22 checkpoint passed two edits (1.01 s CAD); six reliefs passed (4.24 s); revised yellow Standard passed 12 edits (6.52 s CAD). Drawing failed on arbitrary circular point and seam before passing actual vertices/radial pick. Earlier Luxury measured 41629.299111 mm³ vs independent 41629.367913 mm³, discrepancy 0.068802 mm³; actual STEP independently measured 41629.299243 at relative tolerance 1e-10. Owner explicitly accepted the small blend difference and both variants on 12 December. Final [#464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/464) CI and permanent ordinary/independent DEV checks passed.

## Deviations and limitations

No exact tutorial or manufacturing equivalence: flat floor instead of 118° drill point, provisional R2 luxury blends, numeric picks pending semantic API, saved Luxury edits unproved. Grouped detached Combine rejected; separate fillet pattern executed, crown blend experiments included failure. STEP evidence disproved measurement-precision-only explanation for earlier difference. Owner-approved Luxury-only volume limit 0.10 mm³ retains independent reference; Standard 0.05 mm³ unchanged. Final acceptance timings not recovered.

## Conclusion and acceptance

Accepted via [#464](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/464) at `08d1d91d9508b38bc34dc4fd961512d46225dfb9`, superseding closed #438 and earlier draft-only decisions. Owner expressly requested normal delivery; not a manufacturing master.

## Remaining work

Retain upstream CBPF #957/#967/#968/#972/#975/#983/#947 and SCPF #1070 as applicable; do not infer missing capabilities resolved. Keep independent reference and explicit Luxury limitations.

## Evidence

Historical runs: [48961000297](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48961000297), [48995281236](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48995281236), [48998193262](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48998193262), [48998309517](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48998309517), [48998420844](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48998420844), [49001806662](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49001806662), [49002204522](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49002204522), [49008594440](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49008594440), [49018789691](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49018789691), [49011651208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49011651208), [49020566420](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020566420), [49020756557](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020756557), [49020775093](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020775093), [49020758564](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49020758564).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0148-star-knob-revolved-blank.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

Step0046 / #437. First user-requested modeling checkpoint only, separate from MAIN promotion #436. Source: supplied drawing and XZ sketch screenshots, [tutorial](https://www.youtube.com/watch?v=4-Mcu9bwIks). Video playback unavailable; dimensions are interpreted from drawing. Provisional part name Star Knob.

### Design
Five independent inputs: height 35, head Ø44, stem Ø28, straight head rim height 16, crown radius 130 mm. Interpret 16 as measured from the underside shoulder to the outer crown edge, not the apex. Crown center on Z axis at Z=35-130. Rim at 33.124939024 mm, shoulder at 17.124939024 mm. Sharp external section only; bore, scallops, R2 shoulder fillet, bottom chamfer and presentation deferred. One closed XZ sketch and a 360° revolve around Axis.Z.

### Source and verification
CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Read pinned model-authoring guide and ArcTo, cadmath.sqrt, revolve, component API and path/revolve examples. Use a true three-point circular arc with radius-derived coordinates (dimensionless square-root ratios), not an approximated spline. No private API. Model owner is enabled only on the unmerged draft review branch to make it eligible for TEST publication. It is absent from permanent lanes.

Verify one closed solid, extent ±22 mm XY / Z=0..35, nominal volume 36302.207523038 mm³, exact stem and rim cylinder radii and intervals. Independently calculate volume as two cylinders plus spherical cap; verify saved edits of head diameter and crown radius using the same design equations, with 0.0001 mm and 0.05 mm³ absolute limits. Check one revolve command. No complete finished-part STEP or manufacturing acceptance claim. Keep on draft branch until review; no change to DEV or MAIN during ongoing promotion.
