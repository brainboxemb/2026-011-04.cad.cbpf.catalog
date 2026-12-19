# Change 0175 — Print the MFT corner bracket flat without supports

| Field | Value |
| --- | --- |
| Status | Accepted prototype CAD on DEV |

## Objective

Make the MFT corner printable flat in PETG without intended supports, while preserving mounting and tool access.

## Previous situation and problem

Separate triangular gussets created unsupported gaps above the bed.

## Implemented changes

Filled triangular core, retained rail support feet and screw/bolt positions, added 45-degree tool-access roofs and underside screw seat. Added 0.8 mm exterior and 0.4 mm opening bevels with staged construction.

## Verification method

Independent nominal and edited solids, tool envelope, screw seat, assembly placement and interference. Compare actual exported STEP against independently derived bevel planes.

## Verification results

Initial 49522944339 rejected a 0.256 mm³ mismatch. Independent Boolean comparison isolated six c³/12 corner tetrahedra; updated reference to the pairwise bevel-plane style, with zero directional difference against actual STEP and no relaxed limit. Nominal/asymmetric volumes 58804.356597/61953.105310 mm³. Full 49523662963 passed 3/3 cases, 16 edits (72.22 s CAD / 89.43 s pipeline), permanent DEV passed.

## Deviations and limitations

Reference correction is a documented difference in chamfer-miter convention, not measured-volume substitution. Neither slicing nor actual support-free PETG printing, hardware fit or strength was proven.

## Conclusion and acceptance

Accepted via #484 at 112b9d725ca2e1ce76f32972611d4a018d4d1202 after maintainer request.

## Remaining work

Perform slicer and physical hardware/strength tests before claiming manufacturing readiness.

## Evidence

Historical runs: [49522944339](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49522944339), [49523662963](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49523662963), [49527335198](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49527335198), [49527350262](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49527350262).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0175-mft-support-free-corner.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Decision | 2026-12-15 |
| Issue | #483 |
| Base | Current DEV after Change 0174 |
| Dependencies | CBPF S159; SolidCraft 0.61.0 |

### Summary
Fill the space between the two triangular gussets to make a continuous corner block. Keep the rail support feet and provide access to the existing screws and bolts. Design the block for PETG with its underside on the print bed.

### Problem
The lower gusset starts 6 mm above the bed, and the upper gusset spans an open cavity. Both require support material when printed flat.

### Behaviour
| Current | Proposed |
| --- | --- |
| Two separate triangular plates | Full-height 55 mm triangular block |
| Open space around rail bolts | Access tunnels with 45° roofs |
| Lower Ø14 driver hole | Full-height driver passage with tapered roof and screw seat |
| PETG prototype | PETG prototype; flat underside, no intended supports |

### Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Close the triangular core from the bed to the worktop. | One closed body; nominal bounds (-18,-18,0)..(75,75,33) mm. Independent CadQuery volumes; existing tolerances 0.0001 mm and 0.01 mm³. |
| R2 | Preserve rail supports and fastening geometry. | R18 feet, four Ø8.5 bores at existing standard and asymmetric positions. Full clearance and placement checks in both consuming assemblies. |
| R3 | Keep bolt access. | 14 mm cylindrical tool envelope through each 45°-roof tunnel up to the fixing wall. Provisional tool envelope; verify actual hardware before manufacture. |
| R4 | Keep underside worktop screw access. | Ø14 entry, 45° taper into Ø5.5 bore; retain the nominal Ø10.5 screw seating diameter at Z28. Check independent geometry and screw insertion clearance. |
| R5 | Retain parametric behavior. | Recheck all still-applicable edits and independent nominal and edited volumes. Replace the obsolete separate gusset parameters with one corner leg and seat thickness. |
| R6 | Print flat in PETG without intended supports. | Check 45° tunnel roof and taper analytically. Actual slicer preview and physical print required before claiming support-free manufacture. |
| R7 | Break the exposed exterior edges with a consistent 0.8 mm bevel and add subtle 0.4 mm circular entry bevels. | Independent closed-solid comparison at nominal and all nine edited states plus the asymmetric corner. Preserve nominal bounds, straight bore diameters and cone seating. Confirm all four tool sweeps and the existing 0.1 mm screw-seat witness remain clear or supported as applicable. Verify both assemblies and inspect the actual generated preview. |

### Out of scope
Corner insert redesign, rail and worktop redesign, upstream pin changes, physical strength certification, MAIN promotion.

### Rollout
1. Build independent geometric reference and verify access envelopes.
2. Update the bracket, current verification and both consuming assemblies' independent expectations.
3. Run focused full CAD qualification and publish TEST.
4. Review the geometry and slicer evidence before final production acceptance.

### Risks and rollback
Bolt heads and tools have not been measured. The small circular rail bores retain short local bridges. Intersecting access passages must not remove necessary screw-seat material. Keep the original STEP immutable and record design differences. Revert through the normal PR process if the candidate fails.
