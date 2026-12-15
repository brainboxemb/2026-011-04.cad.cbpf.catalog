# Change 0175 — Print the MFT corner bracket flat without supports

| Field | Value |
| --- | --- |
| Status | Maintainer-approved design; candidate verification pending |
| Decision | 2026-12-15 |
| Issue | #483 |
| Base | Current DEV after Change 0174 |
| Dependencies | CBPF S159; SolidCraft 0.61.0 |

## Summary
Fill the space between the two triangular gussets to make a continuous corner block. Keep the rail support feet and provide access to the existing screws and bolts. Design the block for PETG with its underside on the print bed.

## Problem
The lower gusset starts 6 mm above the bed, and the upper gusset spans an open cavity. Both require support material when printed flat.

## Behaviour
| Current | Proposed |
| --- | --- |
| Two separate triangular plates | Full-height 55 mm triangular block |
| Open space around rail bolts | Access tunnels with 45° roofs |
| Lower Ø14 driver hole | Full-height driver passage with tapered roof and screw seat |
| PETG prototype | PETG prototype; flat underside, no intended supports |

## Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Close the triangular core from the bed to the worktop. | One closed body; nominal bounds (-18,-18,0)..(75,75,33) mm. Independent CadQuery volumes; existing tolerances 0.0001 mm and 0.01 mm³. |
| R2 | Preserve rail supports and fastening geometry. | R18 feet, four Ø8.5 bores at existing standard and asymmetric positions. Full clearance and placement checks in both consuming assemblies. |
| R3 | Keep bolt access. | 14 mm cylindrical tool envelope through each 45°-roof tunnel up to the fixing wall. Provisional tool envelope; verify actual hardware before manufacture. |
| R4 | Keep underside worktop screw access. | Ø14 entry, 45° taper into Ø5.5 bore; retain the nominal Ø10.5 screw seating diameter at Z28. Check independent geometry and screw insertion clearance. |
| R5 | Retain parametric behavior. | Recheck all still-applicable edits and independent nominal and edited volumes. Replace the obsolete separate gusset parameters with one corner leg and seat thickness. |
| R6 | Print flat in PETG without intended supports. | Check 45° tunnel roof and taper analytically. Actual slicer preview and physical print required before claiming support-free manufacture. |
| R7 | Break the exposed exterior edges with a consistent 0.8 mm bevel and add subtle 0.4 mm circular entry bevels. | Independent closed-solid comparison at nominal and all nine edited states plus the asymmetric corner. Preserve nominal bounds, straight bore diameters and cone seating. Confirm all four tool sweeps and the existing 0.1 mm screw-seat witness remain clear or supported as applicable. Verify both assemblies and inspect the actual generated preview. |

## Out of scope
Corner insert redesign, rail and worktop redesign, upstream pin changes, physical strength certification, MAIN promotion.

## Rollout
1. Build independent geometric reference and verify access envelopes.
2. Update the bracket, current verification and both consuming assemblies' independent expectations.
3. Run focused full CAD qualification and publish TEST.
4. Review the geometry and slicer evidence before final production acceptance.

## Risks and rollback
Bolt heads and tools have not been measured. The small circular rail bores retain short local bridges. Intersecting access passages must not remove necessary screw-seat material. Keep the original STEP immutable and record design differences. Revert through the normal PR process if the candidate fails.

## Open questions
- [ ] Actual fastener and tool dimensions.
- [ ] Slicer preview with supports disabled and a physical PETG test.
- [ ] Load, creep and strength in the installed orientation.

## Independent reference evidence

Local CadQuery 2.8.0 checks passed for the nominal state, nine cumulative edited states and the asymmetric Simple MFT upper corner: one valid solid each, all four tool sweeps clear, screw-head insertion clear and a complete 0.1 mm radial witness shell around the screw seat. Nominal volume 59125.989707 mm³; asymmetric 62274.738421 mm³; prior accepted open bracket 49683.073426 mm³. The volume increase is about 19%, not a prediction of printed mass at partial infill. The 6 mm wall edit admits a Ø13 rather than Ø14 bolt tool envelope. A diagnostic 6 mm screw-seat thickness with the cumulative shifted screw center cut away part of the seat; the checked replacement edit is 4.5 mm and retains the complete seat. No tolerance change. The new geometry is authored with public sketch, extrusion, hole pattern, fillet and positioned revolve contracts at the existing pin. Both consumers retain their original reference blobs and all unrelated checks. Slicer executable not available locally; SolidCraft and actual publication are separate pending gates.

## Finishing study — 2026-12-15

The maintainer accepted the countersunk worktop screw and requested neat edge breaks and optional small round-hole reliefs. Use 0.8 mm equal-setback exterior bevels and 0.4 mm equal-setback opening bevels as the initial design. Leave the functional inner rail corner and actual countersunk screw seat intact. Do not introduce a flat annular overhang. Treat the two diagonal tunnel mouths separately: local CadQuery trials of a simultaneous 0.4 mm bevel on their boundaries failed at nominal dimensions; some edited states also added material inside the passages. Keep those edges unchanged until a material-removing construction is proved.

A local independent CadQuery study reconstructed the exact unmodified reference and checked two alternatives. A selected final-body treatment of 26 perimeter edges and six opening rims succeeded at nominal, nine cumulative edited states and the asymmetric corner. All eleven cases were valid single solids, with the original bounds, no added material, four clear tool sweeps, a clear screw insertion and the complete 0.1 mm seat witness. Nominal/asymmetric volumes were 58808.864623/61957.613336 mm³.

A staged alternative bevels the full-height stock and exposed foot edges separately, joins them, then bevels the single bottom perimeter before cutting access tunnels and openings. It also passed the eleven independent geometry and tool/seat checks, with nominal/asymmetric volumes 58804.100597/61952.849310 mm³. Its construction offers a clearer path to named profile edges. It is not identical to the final-body variant and is a diagnostic only until the actual SolidCraft result is checked. Neither alternative has been sliced or printed.

The pinned S159 public API and implementation were read. `Edges.from_faces` requires exactly one planar face in each requested direction, while `Edges.VERTICAL` also includes the tunnel walls. An all-edge or all-vertical selector on the finished body is not a suitable exterior-only selector. The staged construction must be checked in SolidCraft with the named profile and single-bottom-face selections; no fixed topology indices or hidden coordinate-pick workaround. Preserve existing tolerances and independently update affected volume and surface witnesses only once the intended construction is selected.

### First SolidCraft finishing candidate and corner-miter correction

Exact source `2824d1cf7915888194470c68fc80ee677ee4f08d` generated all three selected models in run [49522944339](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49522944339), but the volume gate correctly rejected a 0.256 mm³ difference. CAD build and verification took 20.58 s; total pipeline 32.78 s. Actual exported STEP files from artifact 16871025114 were imported independently. The entire discrepancy consisted of six small convex corner tetrahedra, each 0.8³/12 mm³. There was zero missing material and no difference anywhere else. In the actual SolidCraft style the three bevel planes meet at (c/2,c/2,c/2); the CadQuery simultaneous chamfer additionally clips the triangle through (0,c,c), (c,0,c), (c,c,0). Adopt the pairwise plane style, not the extra clipping plane. Both styles meet the requested 0.8 mm edge break.

The revised independent reference constructs the six exact tetrahedra from nominal and edited dimensions, without reading generated geometry. All eleven cases are valid single solids. Independent Boolean comparisons against the actual exported standalone and both installed brackets (including the asymmetric one) return zero in both directions. The new nominal and asymmetric volumes are 58804.356597 and 61953.105310 mm³. The original cone area and all six circular reliefs remain unchanged. No acceptance tolerance changed. Full SolidCraft edit/assembly rerun and slicer qualification remain required.
