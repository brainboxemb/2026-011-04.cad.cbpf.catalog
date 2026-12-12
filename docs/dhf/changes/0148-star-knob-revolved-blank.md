# Change 0148 — Star Knob revolved blank

Step0046 / #437. First user-requested modeling checkpoint only, separate from MAIN promotion #436. Source: supplied drawing and XZ sketch screenshots, [tutorial](https://www.youtube.com/watch?v=4-Mcu9bwIks). Video playback unavailable; dimensions are interpreted from drawing. Provisional part name Star Knob.

## Design
Five independent inputs: height 35, head Ø44, stem Ø28, straight head rim height 16, crown radius 130 mm. Interpret 16 as measured from the underside shoulder to the outer crown edge, not the apex. Crown center on Z axis at Z=35-130. Rim at 33.124939024 mm, shoulder at 17.124939024 mm. Sharp external section only; bore, scallops, R2 shoulder fillet, bottom chamfer and presentation deferred. One closed XZ sketch and a 360° revolve around Axis.Z.

## Source and verification
CBPF S139 `242fa0f5c08fbdad76bca3350ce2688b62c3aefe`, SolidCraft 0.61.0. Read pinned model-authoring guide and ArcTo, cadmath.sqrt, revolve, component API and path/revolve examples. Use a true three-point circular arc with radius-derived coordinates (dimensionless square-root ratios), not an approximated spline. No private API. Model owner is enabled only on the unmerged draft review branch to make it eligible for TEST publication. It is absent from permanent lanes.

Verify one closed solid, extent ±22 mm XY / Z=0..35, nominal volume 36302.207523038 mm³, exact stem and rim cylinder radii and intervals. Independently calculate volume as two cylinders plus spherical cap; verify saved edits of head diameter and crown radius using the same design equations, with 0.0001 mm and 0.05 mm³ absolute limits. Check one revolve command. No complete finished-part STEP or manufacturing acceptance claim. Keep on draft branch until review; no change to DEV or MAIN during ongoing promotion.

## First checkpoint correction and feedback loop

Initial exact head `abaab4e5d55aa87319c00fdf8425b5712a0a89bc`, run 48959677741: 309 build tests, full blank check and two parameter edits passed; CAD 0.96 s, pipeline 14.41 s. The first implementation interpreted the final drawing Ø54 as the initial head diameter. Maintainer clarified that the tutorial starts with radius 22 mm (Ø44); defer interpretation of Ø54 until the later profile. Correct the design input and independently computed expectations, not the tolerances. The diameter edit now uses 48 mm. Use the existing full model build only for the next iteration (no infrastructure source changed) and request the existing TEST candidate artifact. Actual rolling TEST Pages publication remains disabled in the trusted MAIN workflow; no activation or bypass. Keep the candidate draft; no merge or permanent activation.

## TEST candidate eligibility

Full corrected R22 run 48961000297 passed (CAD 1.01 s, pipeline 15.44 s; two parameter edits). The existing rolling publisher excludes process-disabled owners. For review only, set `process: true` on this draft branch; do not merge. No model or verification inputs change. The owner-authorized TEST activation is tracked separately in #439 / Change 0149.

## Review presentation checkpoint

Change 0158 installs automatic TEST publication. The first automatic review
used the unchanged R22 candidate, CI 48961996130 attempt 2, artifact
16619134418, publication 48981025762 and Pages 48981080228.
The TEST plan records the exact source and 52 public variants, including Star
Knob; MAIN, DEV and EXP generated subtrees are unchanged by that publication.

For the second review, add one orthographic side snapshot and its model-page
caption so the crown and shoulder are easier to inspect. Use the existing
model-local snapshot and extra-view contracts (HUB75 coupler and Flex Bench
Dog). Select only Star Knob, no infrastructure tests, with the same full CAD
verification. The geometry source, parameters and independent tolerances
remain unchanged. Acceptance: one selected model; all existing checks pass;
side.png is present and the TEST page shows the exact new source and image.
The model remains a draft and is not accepted for DEV or MAIN.

## Tutorial reference image

Use the existing image downloader repository (`brainboxemb/tool.image.downloader.PRV`), request branch `request/star-knob-thumbnail`, successful run 48982815996, result commit `03429f290994257499cebe656a1b86f3cb318770`. Transfer the exact original JPEG and 320 px WebP blobs, then use the same linked local asset convention as Wall Hook. No change to CAD geometry, verification or the shared website renderer.

## Second construction checkpoint — six grip reliefs

Maintainer corrects the head diameter to 54 mm and supplies tutorial screenshots showing an XY sketch on Z=0, projected head ring, arc center aligned with knob center along a sketch axis, R17, and a 22 mm distance to the nearest point of the relief. The tutorial changes the arc to a complete circle, extrudes 40 mm, cuts the head and repeats the cut six times around Z over 360 degrees (2026-12-12). The 22 mm dimension is interpreted as the minimum radial distance to the relief, so its circle center is 22 + 17 = 39 mm from the axis. Choose +Y for the first circle, matching the plan view; sixfold symmetry otherwise makes the global phase arbitrary. No fillet, bottom chamfer, bore or material changes.

Reconcile on DEV 29b0c24dc9df69b8c6af7ec986594387285cd944, accepted S146. Keep the existing circular crown with symbolic coordinate expressions until CBPF #957/general sketch audit #947 is resolved. No projection is needed for the final full-circle cutter; use the two independent dimensions directly. Draw one XY circle, extrude +40 mm, apply a finite subtractive cut, then repeat the exact applied cutter via circular_pattern(source=..., count=6, angle=360, axis=Axis.Z). Count includes seed. Add mandatory owner-local proj.yml, schema 1. One model, no module build, full verification, rolling TEST after success. No DEV/MAIN model activation.

Independent geometry: R27 head, R14 stem, crown R130, height 35, rim height 16; shoulder Z=16.165246824751605, rim Z=32.165246824751605. Six nonoverlapping R17 relief cylinders with centers 39 mm from Z. Minimum grip radius 22 mm; X extent ±27, Y extent ±25.141025641025642, Z 0..35. Blank volume 49855.355412593846 mm³; relief removal 6556.765091536576 mm³; remaining 43298.59032105727 mm³. Calculate independently using the circular intersection and analytical radial integration of the variable crown thickness, followed by convergent Simpson quadrature in angle. Verify exact six relief axes and radii, surviving exterior cylinder area, full stem, one closed body, volume and bounds; retain prior 0.0001 mm and 0.05 mm³ limits. Saved edits of head diameter, crown radius, relief radius and relief inner radius; restore nominal dimensions. Verify one revolve, one extrusion cut and one circular feature pattern. No claim of completed tutorial or final-part reference.

## Third construction checkpoint — blind hole and lower edge finishing

Maintainer supplies tutorial Hole dialog and lower shoulder/edge screenshots (2026-12-12). The six-relief checkpoint passed CI 48995281236 (six saved edit transactions; CAD 4.24 s), TEST publication 48995342657 and Pages deployment 48995475330. Preserve that geometry and follow the subsequent operation sequence: axial Ø10 blind hole, 20 mm deep from the underside; R2 concave fillet at stem/head shoulder; equal-setback lower outside chamfer, 1 mm as provisionally interpreted from the earlier drawing. The hole dialog uses Simple, not a tapped-thread specification, and shows a 118° drill-point angle. S146 public Hole currently lacks a drill-point argument and produces a flat-bottom bore; this is a documented provisional difference, not a faithful reproduction of the drill tip. No thread modeled. Track drill-point parity and revolved edge provenance in the existing generic capability audit #947.

Use the public Hole.at with explicit +Z inward direction, then fillet and chamfer as separate operations (not earlier profile changes). S146 named profile selectors are qualified for extrusions, not revolved circular edges. Use initial coordinate picks calculated with num() from the actual authored profile for the two exact intended edges. These are numeric selection snapshots, not driving dimensions; saved edit qualification must demonstrate retained feature selections. No raw commands or private helpers. Keep each of the four finishing dimensions editable. Preserve the full existing grip geometry verification and add independent bore, fillet/chamfer volume and dimensional checks. At nominal: add 77.918938415061 mm³ shoulder material, remove 42.935099599061 mm³ by bevel, remove 1570.796326794897 mm³ by blind cylinder; remaining 41762.77783307838 mm³. Stem straight wall from Z1 to Z14.165246824751605, bore R5 from Z0 to Z20. Verify all six relief axes, outer cylinder sweep, one closed body, flat blind floor, one hole/fillet/chamfer, previous edits and finishing edits/restoration. Retain all original limits. No final manufacturing acceptance. Draft TEST only.

## Source review — maintainer corrections

Status: planned source cleanup on the draft branch, not final model acceptance.

| Current behavior | Intended behavior |
| --- | --- |
| One long build method | Separate turned blank, grip relief and finishing steps |
| Explicit Z vector for the central bore | Use the documented inward surface direction |
| Flat blind floor | 118-degree drill point, pending SCPF #1070 and CBPF #967 |
| Fixed coordinate picks for shoulder and bottom | Semantic shoulder and outer bottom edge selection, pending CBPF #968 |

S146 API records reviewed: Hole, Hole.at, Edges, fillet, chamfer, revolve and the model-authoring guide. Edges.from_faces(Faces.BOTTOM) selects all face boundaries, including the bore rim; it is not an outer-loop selector. Do not treat it as one. The final model must not use num() for selection. Until upstream support is qualified, retain the provisional finishing geometry only on the draft branch and do not accept it as finished.

Requirements: R1 separate cohesive mechanical construction methods without changing the existing feature order. R2 omit the redundant drilling vector and retain the same inward bore. R3 retain all independent geometry and saved-edit checks, adding stem diameter and rim height edits to exercise the selected edges. R4 block final acceptance until the drill point and semantic edge selectors are qualified upstream.

Verification: R1 review build() and exact operation counts; R2 check the same bore wall, floor and volume; R3 run the existing full Star Knob checks with unchanged limits and added edits; R4 inspect final source for zero numeric picks and verify drill cone and untouched bore rim after upstream adoption. No dependency upgrade, no permanent activation. Rollback: revert the source cleanup on the draft branch. The provisional chamfer dimension and drill-depth convention remain to be confirmed.

## Fourth review — operation order and yellow appearance

Maintainer requests chamfer before drilling, a bottom-referenced Hole, and yellow display color. Supersede the prior fixed operation-order requirement: apply shoulder fillet, bottom chamfer, then bore. Keep all existing geometry and edit limits. The bottom selector must identify the lowest outer face, not the shoulder plane; drilling last removes the bore rim from the chamfer selection. S146 Edges.from_faces requires one unique normal, and Hole.on(knob.bottom) supports local orientation with a limited extremal selection policy. The stepped shoulder may make both selectors ambiguous. Test actual CAD behavior, not an assumed capability. If blocked, record the precise result and preserve the last passing TEST candidate. Do not edit the library or relax verification. Apply yellow RGB #FFD000 as component appearance outside reusable geometry; shade chosen for review, no physical material assigned. Acceptance: same independently expected volume and 12 edit transactions; exact bottom edge, correct bore, yellow appearance; final upstream drill-point and shoulder selection blockers remain.

### Fourth review results

- Order change and yellow appearance: exact source 92e7295ed0642d8873a7f80608c55bd27d328d0f, CI 48998193262 passed all 12 model-specific edits, volume 41762.777833 mm³, CAD build and verification 6.52 s, pipeline 21.24 s.
- Bottom-referenced Hole: exact source 3f41f424ff802180879489ac129c2e6287aa92c1, CI 48998309517 failed with BACKEND_UNSUPPORTED_OPERATION: local face orientation is not qualified for this body history. The local bottom reference is not yet resolved through cut/revolve history.
- Bottom chamfer before drilling: exact source 25dbaf76f6c1616ac787fee4168d4b388255050e, CI 48998420844 failed with INVALID_EDGE_SELECTION: Expected one exact bottom face. Removing the bore rim does not remove the downward-facing shoulder. Retain the successful operation order and yellow appearance, restore the provisional coordinate picks, and record both semantic selection failures in CBPF #968. No library source change or final acceptance.

## Review closure — 2026-12-12

Maintainer requests a dedicated named revolve edge issue, all related issue links in model.py, yellow appearance and closure of the current review. CBPF #972 owns named revolve edge selection through the existing Edges API and is linked to #968; #957, #967, #968, #972, SCPF #1070 and umbrella #947 remain open. Add explicit links in the source docstring and short comments at the provisional geometry. No geometry changes, no dependency upgrade and no library implementation. The last qualified yellow candidate 7e2b29709ffdd73ce9d8e62b4867a06eccbbd85f passed CI 48998557976 and the generated TEST page references that exact source. Requalify the comment-only source change, confirm yellow display and TEST provenance. Park the reviewed model on the draft branch, not permanent activation or final manufacturing acceptance. Retain all independent limits. Resume after the upstream capabilities are qualified; do not close their issues merely because this review ends.

## DEV integration decision — 2026-12-12

The maintainer explicitly requests merging the reviewed yellow Star Knob. This supersedes the earlier draft-only delivery decision. Accept the current verified geometry as the catalog example, with the documented flat drill floor and provisional edge selections; do not claim exact final tutorial or manufacturing equivalence. Keep all upstream issues open and all independent checks and tolerances unchanged. The model remains enabled for ordinary DEV build and verification; no MAIN promotion is requested. Exact review head 86410f0ec19dcc72488a4fa48395488d00fc2a5d passed CI 48999285716 (12 edit transactions, 7.81 s CAD build and verification, 19.56 s pipeline). Reconcile review status in the plan, run exact-head CI and request integration using the repository /merge workflow. Check permanent DEV build and publication separately. Rollback: revert the integrated change through normal review if permanent qualification fails.

## Technical drawing before DEV integration

The maintainer requests a technical drawing before merging. Use the existing S146 Component.with_drawing, DrawingView, DrawingDimension and DrawingNote contracts, following the catalog Wall Hook example. Add one A4 landscape sheet at 1:1 with front, top, right and shaded isometric views. Place the drawing declaration outside reusable geometry. Show independently verified nominal overall dimensions with measured dimensions where the existing drawing selectors resolve them; record other nominal design values as explicit notes, including R130 crown, six R17 grip reliefs (center radius 39, inner radius 22), Ø10 × 20 flat-bottom blind bore, R2 shoulder and provisional 1 mm chamfer. The current drawing API exposes no underside/section view, so do not claim a section or a drill tip. No manufacturing tolerances or physical material are inferred. Geometry and parameter checks remain unchanged. Acceptance: PDF and PNG generated through the existing catalog export, four views of the same component, actual measured dimensions consistent with the independent nominal contract, readable layout and no false drill-tip claim. Review the exported evidence before the normal merge request. No library or CI architecture changes.

## Rounded grip variant and drawing follow-up — 2026-12-12

Maintainer requests investigation of the failed drawing dimension and a separate luxury variant matching the supplied yellow knob image: fillets along the vertical junctions between head lands and reliefs, and along the upper grip contour. Preserve the existing sharp-grip variant, all lower geometry, yellow appearance and existing checks. Choose R2 mm for each new fillet provisionally; the image does not specify radii. Do not round the lower grip perimeter. Use a shared component definition and catalog variant entry; qualify before activation. First test the 12 vertical edges, then a tangent-chain fillet of the upper contour. Prefer existing semantic selectors; if the upper spherical boundary cannot be selected semantically, record the exact limitation rather than introduce private APIs. Verify one closed body, unchanged bore and stem, sixfold symmetry, actual blend surfaces and independent material removal/envelope checks. No observed volume may be copied into an independent contract. Drawing CI 48999776102 failed because linear dimensions require actual corners, not arbitrary points along a circular edge. Test radial selection on the head arc and linear selection at true cut/land junction corners. Keep nominal notes for dimensions that cannot be associated, explicitly marked as such. No merge before drawing and intended variant acceptance; no library implementation changes.

### Drawing and luxury variant evidence

Drawing CI 48999776102 failed on an arbitrary point with no vertex; CI 49001607970 failed on the +X seam shared by four edges. CI 49001806662 passed with a radial pick inside the circular land at 5 degrees and actual profile junction corners. Reviewed exported PNG: Ø54 and 16 mm measured annotations, four views; the remaining dimensions are explicitly nominal notes. Corrected third-angle placement and removed implicit manufacturing tolerances/default mass and material in follow-up source. Standard geometry and all 12 saved edits passed again in CI 49002204522.

The shared StarKnob definition now exposes Standard and Luxury entries. Luxury uses R2 vertical junction fillets (Edges.VERTICAL), then R2 upper perimeter tangent-chain fillet. The latter uses a numeric on-edge seed away from the seam, tracked with CBPF #968/#972; no private engine calls. Keep the yellow display color. The new variant geometry executed successfully in CI 49002204522; one closed solid and independent bounds match within 0.0001 mm. Its measured volume 41629.299111 mm³ did not pass the independent nominal contract. The initial reference volume 41628.647765 was nonadaptive; the independently converged CadQuery 2.8.0 reference is 41629.367913 mm³ (relative integration tolerance 1e-10), with the original 0.05 mm³ limit retained. Difference 0.068802 mm³ remains outside that limit. The coarse 1e-4 integration gives 41629.294880; investigate measurement precision and geometry, not an accepted tolerance change. Reproducible calculation retained under verify/reference. No merge while the luxury variant is unqualified. Both variants have separate drawing declarations; luxury drawing and remaining geometry/parameter acceptance remain pending.

## Repeated rounded grip — maintainer correction

The maintainer requests a circular feature pattern for the grip fillets instead of globally selecting twelve edges after repeating the cut. S146 API features.shape-circular-pattern supports an ordered sequence of applied sources including a cut and its immediate modifier. Test one relief cut, its two vertical R2 junction fillets, then a single circular pattern of both exact authored results. The upper crown boundary is a continuous tangent contour after the junction fillets; qualify the upper R2 finish separately and investigate whether a seed-local crown segment can also be repeated without modifying the already rounded neighboring portions. Preserve both variants and unchanged independent geometry/volume limits. No Python loop or private feature identifiers in the consumer. Do not equate public source selection support with successful engine execution. The unresolved volume discrepancy and drawing checks remain gated.

### Grouped pattern diagnostic

CI 49008594440 failed in CBPF plan_pattern before execution because the detached one-circle sketch extrusion becomes a Combine step with a separate tool and grouped patterns exclude such steps. CBPF #975 records this reproducible limitation; #939 remains the broader group-pattern issue. Test an equivalent direct Cylinder cut only in Luxury to distinguish grouped direct-feature behavior from grouped Combine behavior. Standard retains the tutorial sketch extrusion and its original checks. Do not treat the alternate primitive as evidence that the detached sketch restriction is resolved. No change to independent geometry limits.

## Explicit grip edge selection — maintainer decision 2026-12-12

The live review showed a skipped tangent edge at (27, 0, 24.165247) when using Edges.VERTICAL. The maintainer requests direct edge picks for now. CBPF is not a geometry kernel: #983 must be limited to existing backend classifications or a documented selection, not geometric inference. Select the twelve sharp junction midpoints directly, using nominal intersection coordinates. Preserve the existing separate fillet operations and the independent volume reference and tolerance. Confirm the selected edges, warning status, geometry and drawing output. Direct picks are nominal coordinates; saved parameter edits of Luxury remain unverified. #975 remains the separate feature-pattern gap.

## Separate circular pattern of the grip fillet

Maintainer requests selecting only the two junctions of one relief and repeating the fillet, rather than listing all twelve points. Keep the existing circular cut pattern first, then apply one R2 fillet to the two +Y junctions and repeat that immediate modifier in a second circular feature pattern. This is distinct from the unsupported grouped cut-and-fillet source in #975. The pinned S146 public circular pattern API explicitly supports immediate fillets on corresponding existing edges. Verify actual engine support, six positions, no seam warning, unchanged independent dimensions and volume limit. The upper continuous crown fillet remains separate. Update the command expectation to two patterns; no other verification limits change.

## Derive the seed edge picks from the model dimensions

The maintainer rejects hardcoded XYZ picks. Calculate the intersections of the concentric head circle and the offset relief circle using their design radii and center distance. For the relief centered on +Y, y = (R² + d² - r²)/(2d), x = ±sqrt(R² - y²), z = shoulder height + half the straight rim height. Resolve these values with num() only where the current point-selection API requires concrete coordinates. This is a calculation of the two authored picks, not a geometry search or kernel algorithm. Saved-document parameter changes must still be checked separately. Retain the single fillet pattern and independent volume contract.

## Separate pattern result and crown blend isolation

CI 49018789691, source 305d9bd4, actual session trace in artifact 16635393343: request 39 applies the dimension-derived two-edge R2 fillet with warning null; request 41 repeats that fillet at six positions, warning null. Request 42, the subsequent crown fillet with tangent_chain=True, fails in SMLib because the result is not closed. The separate pattern is accepted by the CAD backend; its geometric result still needs independent verification. Isolate the crown failure using the same two-edge fillet and pattern, retaining R2 and all independent limits. First test the directly selected crown boundary on a different surviving land to distinguish a seam-related problem from the patterned topology. No heuristic geometry processing in CBPF. Do not remove the required crown blend or accept an incomplete solid.

## Independent measurement of the exported SolidCraft STEP

2026-12-12: imported the actual Luxury STEP from review CI 49011651208, artifact 16632542133, into CadQuery 2.8.0. One valid solid. Volume (mm³) with default integration: 41629.35374607552; relative tolerances 1e-4: 41629.33453500963, 1e-6: 41629.299296390076, 1e-8: 41629.29884995016, 1e-10: 41629.29924263035. The last measurement agrees with SolidCraft 41629.299111220374 within 0.000132 mm³, but differs from the independent construction 41629.36791299992 by 0.068670 mm³. Thus the earlier measurement-precision-only hypothesis is not supported. The exported geometry differs slightly from the independent construction (or its STEP representation); exact origin within the blend geometry remains unknown. Preserve the reference and 0.05 mm³ limit. This evidence concerns the earlier all-junction fillet model, not the failed new circular fillet pattern.

## Owner acceptance and delivery — 2026-12-12

The owner explicitly accepts the visually reviewed Standard and Luxury models, including the reported Luxury volume difference, and requests normal delivery rather than parking the model. This supersedes the earlier provisional review-only decision. Luxury is an illustrative design with provisional R2 blends, not a manufacturing master or exact cross-kernel reference. The two independent constructions have a difference of 0.068802 mm³ (0.0001653% of nominal), while the measured STEP is a valid single solid. The independent reference remains 41629.36791299992 mm³. For the accepted illustrative Luxury variant only, use a rounded absolute volume acceptance limit of 0.10 mm³, chosen to express the accepted small blend difference rather than replacing the reference with the observed value. Retain the old 0.05 mm³ limit for Standard and all dimensional, body, parameter, operation and other checks. This is a model-specific design acceptance decision; it does not change library or catalog-wide policy. Run the existing full checks, including the previously unreached Luxury checks, before normal DEV integration. Document the unresolved blend difference and the limits of saved Luxury edits. Retain upstream issues independently. Restore the original tutorial assets and remove temporary review-only wording. No further geometry development is requested.
