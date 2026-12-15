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
