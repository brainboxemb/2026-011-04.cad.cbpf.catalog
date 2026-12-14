# Change 0173 — Reconstruct NRK as editable CAD components

| Item | Value |
| --- | --- |
| Status | In development; not accepted |
| Issue | [#480](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/480) |
| Base | DEV, 6c92a0cd4047f73980dadda2e08f66db3a7409d5 |
| Dependencies | CBPF S159 (4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f), SolidCraft 0.61.0 |
| Decision | Owner requested reconstruction of the supplied STEP; final tolerances and design intent [TO CONFIRM] |

## Summary
Reconstruct the supplied NRK assembly as editable components rather than import it as a static solid. Start with five independently measured panels, then recover the machined panels and handle assemblies. Preserve the supplied geometry and original positions until the owner confirms the intended assembled state.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| Onshape STEP with 23 solids and no feature history | Readable CBPF construction with 23 accounted-for solids |
| No catalog model or editable inputs | A dedicated model owner with shared dimensions, local component frames and a Remote project |
| One panel displaced from the main group | Preserve the supplied placement; review the functional position separately |

## Requirements and verification

| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve the independent STEP and its identity. | SHA-256 must equal 8168e548dbf6e89f402a75ac6bf4f2ce002d6a855bd444a4a979b55ca7cbbffe. Retained original Git blob fbd7f22f1abc18ca3c6b0e9a5107cc36af87f8e2. |
| R2 | Reconstruct the five initial panels with exact nominal section, groove and bore dimensions. | Compare reference solids 12, 17, 18, 19, 23 in original placement using independent CAD geometry. Initial diagnostic limits: absolute volume difference and symmetric difference <= 0.01 mm³, envelope difference <= 0.001 mm. These numerical reconstruction limits are not manufacturing tolerances. |
| R3 | Account for all 23 solids before accepting the whole model. | Map reference solids to physical component definitions and occurrences. Verify placements, feature counts, geometry and interface conditions. Final product limits [TO CONFIRM]. |
| R4 | Retain editable shared dimensions and local component ownership. | Edit width and thickness, inspect affected geometry and placements, save/reopen, restore nominal state; use independent expected dimensions and volumes. |
| R6 | Reconstruct the linked support pair and recessed fastener rail. | Match source solids 1, 2 and 13 with the R2 numerical diagnostic limits; verify linked occurrence ownership in the full assembly test. | 
| R5 | Keep partial work out of permanent builds. | Explicitly select only the NRK owner on its DEV-based review branch; activate only on the draft review branch when the owner requests TEST. Do not merge the partial candidate. Verify that permanent DEV and MAIN sources remain unchanged. |

## Out of scope
No dependency upgrade, change to other models, new framework, inferred material specification or modification of reference geometry.

## Rollout
1. Reserve this change and preserve the STEP identity.
2. Recover profiles and local frames, first for five simple panels.
3. Translate confirmed features into public CBPF operations and review source intent.
4. Add remaining machined and perforated panels and distinct handle components.
5. Establish independent geometry and edit checks, then run focused and permanent acceptance according to catalog policy.
6. Obtain owner review through the existing TEST route before integration.

## Risks and rollback
STEP contains no original feature tree. Do not infer shared manufacturing intent from bounding-box similarity alone. Keep the candidate isolated on its draft branch and retain the original reference. Reject the candidate if checks fail; no permanent lane changes are needed to roll back partial work.

## Open questions
- [ ] Physical part names and material specifications.
- [ ] Intended position of the displaced panel.
- [ ] Final design tolerances and which dimensions must remain linked.
- [x] Retain exact STEP bytes in the model owner's reference directory.
- [ ] Final catalog-local delivery step number after checking other active work.

## Evidence
The first five panel profiles were independently reconstructed in Open CASCADE from the STEP, with nominal volume differences below 0.00003 mm³. This is a geometric feasibility check, not a CBPF or SolidCraft test. The five components are now authored with public CBPF Box, fillet, Hole, move and assembly placement operations, and independent nominal expectations are committed. The initial focused CI built only the NRK owner with baseline checks, with the owner process-disabled. The initial SolidCraft baseline build and nominal geometry/parameter checks passed on exact head `9fec16ab4a7ec7c6dda576a6bd1768070b890d87` (CI run 49261197834, job 151555327892). CAD build and verification: 1.40 s; total build pipeline: 14.19 s. Saved edits and complete CAD acceptance remain pending.

## Source review
The S159 model-authoring guide and public Box, fillet, Edges, Hole, Hole.on, Assembly, assembly, Component, component rotation and movement records were read at the pinned revision. Each physical panel has a component-local frame, with placement kept in the assembly. The base depth and the nominal common width and thickness are published; final clearance relationships are provisional. The two inclined placements are literal recovered datum centers, not inferred parametric assembly constraints. The detached panel retains its exported pose. No private commands or imported STEP bodies are used.

## Second panel group
Source solids 1 and 2 have identical material geometry, including the 12.5 mm wide and 6 mm deep groove. An independent six-sided profile extrusion, R1 corner rounds and 180-degree Y rotation reproduced both in their original placement to within 0.000003 mm³ numerical symmetric-volume residual. The 400 × 30 × 12 mm rail (solid 13) has a central Ø5.5 bore and a 4 mm deep, 8 mm across-flats hexagonal recess. Its six R1.5 corner reliefs are overlapping circular cuts, not ordinary convex polygon fillets. A local independent reconstruction with one hexagonal pocket and six circular reliefs agreed within 0.000001 mm³. Translate these into Path2D, linked component copy, RegularPolygon2D and an applied circular pattern. The eight-solid baseline passed in SolidCraft on source 639b63b844a3f95ada773e10d4a0a871023b39af, CI 49261911444 (1.61 s CAD build and verification; 15.20 s total pipeline).

## Owner-requested TEST progress review
On 14 December the owner requested that intermediate results be visible on TEST. The matching branch build now selects only NRK and requests the existing TEST publication path. The model is active only on this draft branch; no permanent integration is authorized. Each physical panel is a separate component definition or linked occurrence in the NRK assembly. Confirm actual SolidCraft occurrence ownership and saved state separately; nominal geometry checks alone do not prove this. Individual standalone catalog targets and per-part downloads are not yet provided.

## Perforated panel and individual part review
The perforated panel is reconstructed from all 60 through openings in source solid 21. It uses one applied 8 × 5 feature pattern, mounting hole patterns and local sketches. The first run failed after a patterned cut because a historical TOP datum was unsupported for that body history. The documented explicit component-cardinal face selector resolved the issue. Exact head 9d876c6784162026ddd16200df5c65eae6d82996 passed CI 49264079696: nominal checks, 7.52 s CAD build and verification, 19.69 s total pipeline. Independent Open CASCADE symmetric-volume integration residual was 0.000022 mm³. Full geometry and parameter-edit tests are still pending.

The owner requested separate parts and progress on TEST. Keep one NRK owner with an assembly target and eight standalone part targets, using the existing catalog variant grouping and Remote project schema 2. Geometry is shared, not copied. Standalone expectations come from the original STEP after undoing the occurrence pose. Check all nine targets against the independent nominal contract, then separately verify saved edits and assembly ownership. The original 1,010,723-byte STEP is retained by its verified Git blob ID. No new framework, dependency or permanent branch integration.

## Part target and cross panel checkpoint
Exact source 2ba10fd3183d1a5c113a503ac960fb8e2cf986b0 passed CI 49264642161: all nine targets (one assembly and eight standalone parts) passed nominal geometry and parameter checks. CAD build and verification 12.51 s with three workers; total pipeline 22.62 s. The exact original STEP is now stored in the repository. Full saved-edit and part ownership checks are pending.

Reconstruct solids 15 and 16 next. The same mechanically derived R7 dogbone with R1 tangent transitions occurs in both recess profiles. Independent Open CASCADE reconstructions agree in nominal volume and intersection to within 0.000001 mm³. Author the shared arc boundary with Path2D, retaining independent width and thickness, and repeat the lower panel's two fixing slots using one linear feature pattern. Add the corresponding standalone part targets and independent local/world expectations. Confirm the full eleven-target baseline before considering this checkpoint passed.

## Third group: reference block and thin right cover insert
The previous eleven-target CI 49265091069 passed (15.10 s CAD, 27.50 s pipeline) and TEST build source 4e70c4380160c1cd3c3616fa7aa953d93f78efb9 was confirmed. Solids 20 and 3 have now been independently measured directly from the retained STEP. Their analytic volume checks agree within 0.001 mm³. Reconstruct the reference block including both raised markings, and the profiled 2 mm cover insert with a single extruded local contour. Add standalone targets. The block is named provisionally because the actual equipment identity and material are not present in the STEP. Keep the 0.001 mm / 0.01 mm³ baseline limits unchanged. CAD result pending.

## Side panel candidate
The thirteen-target baseline passed CI 49265933133 at exact source 7b7fd6abbbcadc4e2842648468afbfd8f4a8c98e (17.54 s CAD / 30.11 s pipeline). Independent STEP analysis establishes both side panels as rounded stock with one through opening and two 4 mm deep pocket regions, one with an island. The independent planar-section reconstruction has zero measured symmetric volume residual. Introduce explicit Path2D profiles, an island-selecting pocket and local XY mirroring. Thickness and recess depth are editable; detailed routed coordinates remain fixed to independently measured source datums, pending final interface parameterization. Both handed components have standalone targets. Verify the supported nested region and whole-body mirror in the actual backend, with no change to nominal geometry limits. If unsupported, isolate and report the upstream operation rather than substitute imported geometry.

## Additional handle machining
The side-panel baseline passed CI 49266776278 at 4dfaaf4bd0b1ff8b7ce53ba8b4f1ca4121d72adb (15 targets, 11.65 s CAD / 25.11 s pipeline). The authored nested-region pocket and mirror succeeded without tolerance or library changes. Add solids 5, 9 and 10 from independently measured local stock and cut geometry. Share the cover outline and handle-panel blank/relief helpers, not the non-identical finished parts. Preserve the observed 0.25 mm offset of the left handle group. The resulting 18-target baseline and TEST publication remain pending.

## Complete nominal candidate
The eighteen-target baseline passed CI 49267585933 at a2b5976f7c69f9733e03e7a530c793143eb9aa18 (17.14 s CAD / 30.92 s pipeline). Reconstruct the five remaining solids 4,6,7,8,11 using independently measured stock and pocket profiles. Keep separate left/right definitions for non-identical handle machining; share outline, seat and bracket construction functions. The candidate now represents all 23 reference solids and 22 standalone parts plus assembly. The next baseline must pass at the unchanged numeric limits before describing the nominal geometry as verified. Full reference comparison, parameter edits, stored ownership and acceptance remain open. No permanent integration.

## Width datum checkpoint — 14 December 2026

The owner confirmed that the original retained NRK.step, including the perforated panel with 60 openings, remains the design reference. The later ZIP exports do not replace it. The Onshape feature history is unavailable; do not infer original feature relations as facts.

The 400 mm transverse panels define the working cabinet width. As a provisional design decision, move the side panels, supports, handle brackets, upper handle panels and covers with their respective cabinet side when width changes. Keep the central block and central cross-panel openings fixed. The right-side fixing slots follow the right panel edge. Retain the source 0.25 mm longitudinal offset between the two handle groups. Do not change the nominal outline, feature geometry, detached panel pose or original overlap contract. Base depth and thickness interface relationships need a separate design checkpoint.

| Requirement | Check |
| --- | --- |
| R8: retain all nominal poses and 23 solids | Existing independent assembly bounds, volume, frames, ownership and 13 source contacts; unchanged limits. |
| R9: side stations move by half the width change | Edit width 400 to 420 mm, measure both side-panel origins at ±212 mm and the translated side-group bodies; restore 400 mm. Central block stays fixed. All nominal labels and ownership remain. |
| R10: preserve local edge offsets in lower cross-panel slots | At width 420 mm, cap-center X coordinates 139 and 191 mm, Y coordinates −61.5 and 13.5 mm; R4 walls through 12 mm. The stock grows by 20 mm; the recess and slot sizes remain unchanged. |

Use the existing pinned S159 first-placement `at(x=..., rotation=(...))` contract. Copy the support before assigning an editable placement. The public specification permits a literal rigid orientation in the first symbolic placement; the backend rejects later symbolic composition. Use the documented symbolic endpoints of SlotCenterToCenter2D. Read `docs/dhf/model-authoring.md`, `api/modeling/components/at-component.yml`, `move-component.yml`, `rotate-component.yml`, `docs/dhf/specifications/transformations/occurrence-placement.yml`, the assembly executor preflight, `examples/occurrence_placement/model.py`, `api/modeling/primitives2d/slot-center-to-center.yml` and its example at the pinned revision.

Run the existing focused NRK-only branch gate. The source overlap of solids 7/22 still fails the SolidCraft contact check; it remains a blocker for assembly edit verification and permanent integration. Do not omit that contact or loosen tolerances. Independent part edits can still run. If symbolic placement or slot changes fail, retain the previous reference-state code and report the exact upstream limitation. No dependency change, other owner change or permanent merge.

### First width checkpoint result

CI 49355194434 on ded6bf15403f03e7b222051335c6fcd675832978 confirmed all 23 nominal assembly bodies and independent bounds/volumes. The original source contact 7/22 still failed. The three base-panel edit transactions passed: width 420, depth 371 with thickness 14, and full nominal restoration. Lower cross-panel width 420 reached a valid closed 420 mm-wide body, but its volume was 609011.224701708 mm³ instead of the independently derived 609050.029438107 mm³ (−38.8047364 mm³). Native parameter change reported no errors and five recomputations. Do not accept the discrepancy or change the volume limit. Add individual cylindrical wall and open-axis checks for the four slot caps to locate whether the discrepancy is in the outline or slot history. The focused profile also incorrectly requires a Python check for every variant. Switch to the existing full owner gate, which supports optional model checks, and add an independent edited-save/reopen check for the base. The 22.62 s CAD batch and 38.00 s build pipeline failed; no permanent integration or full edit acceptance.

### Full checkpoint result

CI [49356860895](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49356860895), exact head 7f469878108d6ed89a50e204e73610cca181b3ab: 21/23 targets passed full verification, two failed (assembly and lower cross panel). CAD build and verification 18.75 s; total build pipeline 34.95 s. Independent nominal STEP regression of all 23 bodies after the placement refactor reproduced the original within the existing limits; see the export comparison record. The base panel passed its declared width edit and three separate cumulative edits. The runner recorded no changed-state reopen for the single-body edit; do not claim persisted edited-state acceptance. Lower cross-panel width edit again produced the 38.8047364 mm³ deficit, while all four R4 cap center, wall area, axial and open-bore checks passed. This isolates the remaining discrepancy away from the slot caps, but the exact contour cause remains unknown. Tracked upstream as [CBPF #1055](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1055). The original overlap 7/22 still blocks assembly width testing. No requirement, pin or tolerance changed. Keep DEV and MAIN untouched.
