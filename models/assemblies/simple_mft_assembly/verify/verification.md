# Simple MFT assembly — verification specification

The assembly combines the 805 × 555 mm perforated MDF worktop with a
195 mm right extension, an 800 mm Festool guide, three M8 support rails,
two left corner brackets and inserts, two linked seam supports, and one installed FlexBenchDog.
The worktop is centered in XY and its underside defines world Z=0. Its 46 dog holes and eight slots share a 1 mm × 45 degree top lead-in; the installed dog station and existing assembly root parameters are unchanged.

## Layout and acceptance

| Component | Nominal position or dimensions |
| --- | --- |
| Worktop / extension | 805 × 555 × 18 mm / 195 × 555 × 18 mm; extension from X=402.5 to 597.5 mm |
| Guide | 800 × 184.2 × 10.5 mm; center X=414 mm, bottom Z=18 mm |
| Long rails | 1000 mm; start X=−384.5 mm, Y=±259.5 mm, center Z=−13.5 mm |
| Left cross rail | 519 mm; start (−384.5, −259.5, −13.5) mm |
| Brackets / inserts | Both left rail intersections; bottom Z=−33 / −26.8 mm |
| Seam supports | X=365.5..440.5, Y=±259.5 rail web, Z=−33..0; rail stations 762.5 and 812.5 |
| Bench dog | Grid column +4, row −3 at (304, −228, 18) mm |

All three C-openings face outward. The long rails and the corner inserts
each share one native definition; the left rail and the two brackets
have distinct definitions. The upper bracket and insert are rotated −90°
about Z to follow the rail intersection.

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| MA-01 | Thirteen closed bodies at the specified world poses; linked and distinct definitions as specified; no unintended overlapping material. | Nominal and saved/reopened assembly contract: inventory, component ownership, frames, bounds, volumes, materials, appearance and complete interference. At every root edit independently check all thirteen frames, envelopes, volume and stable ownership, plus complete interference. Product dimensions ≤0.01 mm; frame directions ≤1e−8 and volumes ≤0.05 mm³ are separate numerical CAD checks. |
| MA-02 | Guide length 800 → 820 → 800 mm; thickness 18 → 20 → 18 mm. Guide and installed dog follow the worktop top datum; worktop and extension volume follow thickness; the worktop retains its 46 full cones, 16 half-cones, 16 sloping slot sides, cylindrical bores and slot throats. | Four native edit transactions, independent geometry and full placement/clearance checks; no regeneration from Python. |
| MA-03 | Long rails 1000 mm each, 40 complete openings each; left rail 519 mm, 21 complete openings. All rail Z bounds −27..0 mm. | Independent physical station enumeration, local cylindrical axes, analytical folded section area minus cut area × 1.25 mm, at every edit. |
| MA-04 | Lower bracket bore stations 12.5/62.5 mm on both arms; upper X arm 31.5/56.5 mm, upper Y arm 12.5/62.5 mm. Screw access R7 and screw bore R2.75 at (20,20) mm in each bracket local frame. | Check bracket bore axes, independent lower/upper volumes 58804.356597/61953.105310 mm³ and installation datums at every edit; 4.2 mm transverse slot half-width accepts nominal M8 shank radius 4 mm. |
| MA-05 | Original seven-body STEP retained; worktop, extension, guide and three rails match their independent profiles except the approved five restored central worktop stations and top lead-ins on all 54 openings, and the accepted 17 additional left-rail openings. Installed dog has current approved logo and installed volume 11654.439532946024 mm³. | Pinned STEP and exact independent profile observations on current and reference geometry, analytical worktop layout, bevel and rail opening deltas and eleven logo rays. Reference profile checks use their existing 0.05 mm / mm³ acceptance. |
| MA-07 | Two linked seam supports span the transition at X=402.5. | Check both physical frames, two M8 bore axes, two optional wood screw axes, independent volume and zero unintended overlap at each edit. |
| MA-06 | Stored native Assembly review view separates all thirteen occurrences without changing physical placements, volumes or BOM. | On the reopened document after restoring both nominal parameter values, select the stored view, compare each displayed body envelope with the assembled envelope plus its exact offset, and verify physical transforms and BOM remain unchanged. Restore assembled in a finally block; verify original envelopes and complete interference. |

The full independent [nominal YAML](model.expected.yml) gives the exact
body envelopes, volumes, materials and poses. Materials and appearance
are inspected at the nominal and baseline reopen gate; the four edit
states do not independently repeat those presentation checks or save
and reopen each edit. The historical STEP comparison uses independent
profile observations, not the superseded sampled assembly comparison.

## Assembly review view

The following fixed offsets are world-space presentation distances in mm,
not design parameters or physical occurrence positions.

| Member | X | Y | Z |
| --- | ---: | ---: | ---: |
| Worktop | 0 | 0 | 140 |
| Right extension | 150 | 0 | 140 |
| Guide rail | 300 | 0 | 530 |
| Bench dog | 0 | −180 | 550 |
| Upper rail | 0 | 500 | −470 |
| Lower rail | 0 | −220 | 0 |
| Left rail | −170 | 0 | 0 |
| Lower left bracket | −310 | −210 | −75 |
| Upper left bracket | −310 | 210 | −405 |
| Lower left insert | −230 | −145 | −30 |
| Upper left insert | −230 | 145 | −250 |
| Lower seam support | 0 | −180 | −100 |
| Upper seam support | 0 | 180 | −100 |

The saved assembly opens assembled. The view is selectable in SolidCraft
and its separate exploded PNG is generated through the existing snapshot
mechanism. The model does not export physically displaced design geometry.

## Reference and limits

[Retained production reference](../reference/README.md) and
[historical verification record](../../../../docs/dhf/history/design/models/assemblies/simple_mft_assembly/qualification.md).
The 0.01 mm dimensional limit applies to the assembled product; the standalone component and historical profile diagnostics retain their own limits. The source-derived worktop dimensions and the nominal bolt/slot fit
are not a manufacturer drawing, physical load proof or printed-part
fit test. No physical motion of the installed dog is simulated.
