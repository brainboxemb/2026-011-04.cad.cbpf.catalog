# Simple MFT assembly — verification specification

The assembly combines the 805 × 555 mm perforated MDF worktop with a
195 mm right extension, an 800 mm Festool guide, four M8 support-rail pieces,
two left corner brackets and inserts, two linked seam supports, one low fence back support, one installed FlexBenchDog, a capped rear fence, three saddles and a three-part sliding stop assembly.
The worktop is centered in XY and its underside defines world Z=0. Its 46 dog holes and eight slots share a 1 mm × 45 degree top lead-in; the installed dog station is unchanged. The assembled document exposes only guide rail length; the selected MDF stock is fixed at 18 mm.

## Assembly hierarchy

The complete MFT has five direct children: Work surface, Support frame,
Fence, Guide rail and Bench dog. Work surface contains two boards; Support
frame contains eleven rail and bracket parts. Fence contains the rail, cap,
three linked saddles, low back support and the three-part Stop assembly.
Check the parent definitions of all leaves and the occurrence paths through
the fence and stop. All world positions, linked parts and dimensions below
remain unchanged.

## Layout and acceptance

| Component | Nominal position or dimensions |
| --- | --- |
| Worktop / extension | 805 × 555 × 18 mm / 195 × 555 × 18 mm; extension from X=402.5 to 597.5 mm |
| Guide | 800 × 184.2 × 10.5 mm; center X=414 mm, bottom Z=26.5 mm (raised review pose) |
| Long rails | 1000 mm; start X=−384.5 mm, Y=±259.5 mm, center Z=−13.5 mm |
| Left cross rails | Two 259.5 mm sections; starts at (−384.5, ±259.5, −13.5) mm, meeting at Y=0 |
| Left coupler | PETG, 120 × 23 × 33 mm; foot datum (−384.5, 0, −33) mm |
| Brackets / inserts | Both left rail intersections; bottom Z=−33 / −26.8 mm |
| Seam supports | X=365.5..440.5, Y=±259.5 rail web, Z=−33..0; rail stations 762.5 and 812.5 |
| Low fence back support | X=396.1..496.1, Y=275..289.5, Z=−25..24; two M8 bores 50 mm apart |
| Rear fence | 1000 mm; X=−498.9..501.1, 800 mm high and 200 mm trimmed to 6 mm |
| Fence cap | PETG, 250 mm including 50 mm insertion; top Z=26 mm, nominal tape gap 0.3 mm |
| Bench dog | Grid column +4, row −3 at (304, −228, 18) mm |

All four support-rail openings face outward. Each pair of long rails,
left cross rails, corner brackets and corner inserts shares its own
linked definition. The upper bracket and insert are rotated −90°
about Z to follow the rail intersection.

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| MA-01 | Twenty-four closed bodies at the specified world poses; linked and distinct definitions as specified; no unintended overlapping material. | Nominal and saved/reopened assembly contract: inventory, component ownership, frames, bounds, volumes, materials, appearance and complete interference. At every root edit independently check all twenty-four frames, envelopes, volume and stable ownership, plus complete interference. Product dimensions ≤0.01 mm; frame directions ≤1e−8 and volumes ≤0.05 mm³ are separate numerical CAD checks. |
| MA-02 | Guide length 800 → 820 → 800 mm. Only the guide Y extent changes. Its bottom remains at Z=26.5 mm; the installed dog stays at Z=18 mm; both boards retain their nominal thickness and volume; the worktop retains its 46 full cones, 16 half-cones, 16 sloping slot sides, cylindrical bores and slot throats. | Exactly one saved parameter (guide_rail_length_mm); two edit transactions, independent geometry and full placement and clearance checks; no regeneration from Python. |
| MA-03 | Long rails 1000 mm each, 40 complete openings each; two left rails of 259.5 mm, ten complete openings each. All rail Z bounds −27..0 mm. | Independent physical station enumeration, local cylindrical axes, analytical folded section area minus cut area × 1.25 mm, at every edit. |
| MA-04 | Both corner brackets have bore stations 12.5/62.5 mm on each arm. Screw access R7 and screw bore R2.75 at (20,20) mm in each bracket local frame. | Check bracket bore axes, independent bracket volume 58804.356597 mm³ each and installation datums at every edit; check both round-hole stations. |
| MA-05 | Original seven-body STEP retained; worktop, extension, guide and two long rails match their independent profiles (guide compared at its original and raised heights) except the approved five restored central worktop stations and top lead-ins on all 54 openings. Retain the former one-piece left rail as a historical profile observation. Installed dog has current approved logo and installed volume 11654.439532946024 mm³. | Pinned STEP and exact independent profile observations on current and reference geometry, analytical worktop layout, bevel and rail opening deltas and eleven logo rays. Reference profile checks use their existing 0.05 mm / mm³ acceptance. |
| MA-07 | Two linked seam supports span the transition at X=402.5. | Check both physical frames, two M8 bore axes, two optional wood screw axes, independent volume and zero unintended overlap at each edit. |
| MA-08 | Fence at X −498.9..501.1, Y 250.5..277.5 and Z 18..36; three saddles at X −290, −40, 210 and a sliding stop at X −100. | Check linked saddle identity, nominal frames and volumes, all 40 fence perforations, both arc axes of each saddle adjustment slot, stop bore, 20.8 mm shoulder margin and 5 mm setback from the modeled right guide edge, 0.5 mm vertical clearance to the cap, rear lip capture, peaked slot, 2 mm stop-body clearance, square M8 nut and M8 screw envelope, and fixed 18 mm stock placement at both guide edits. Rail rests on MDF. Threads and fixed fasteners are not modeled. |
| MA-09 | Left coupler supports both rails from below and seats against both outer back webs, with four peaked clearance holes. | Check bounds, analytical volume, 6 mm foot, 5 mm wall, rail underside and back-web datums, and 8.5/6.6 mm arc axes at each edit. |
| MA-11 | First 800 mm of steel 18 mm high; last 200 mm 6 mm high; 250 mm PETG cap, 50 mm insertion, total height 8 mm. | Verify independent volumes 70359.787392 and 39212.5 mm³, all bounds, three steel-height rays, nominal 0.3 mm tape gap, 20.8 mm shoulder margin, 5 mm right setback, and clearance in both guide edit states. |
| MA-12 | External PETG back support, 100 mm wide and 12 mm thick, top at worktop+6 mm, three lower locating segments with 0.5 mm nominal vertical play. | At nominal and each root edit check the independent 59289.039585 mm³ volume at 18 mm thickness, full frame and bounds, two M8 axes 50 mm apart, 5 mm gap to fence end, 10 mm to guide edge and 2.5 mm vertical clearance. Full interference check. Independent STEP comparison and rear steel contact witness. |
| MA-06 | Stored Assembly review view separates all twenty-four occurrences without changing physical placements, volumes or BOM. | On the reopened document after restoring the nominal guide length, select the stored view, compare each displayed body envelope with the assembled envelope plus its exact offset, and verify physical transforms and BOM remain unchanged. Restore assembled in a finally block; verify original envelopes and complete interference. |

The full independent [nominal YAML](model.expected.yml) gives the exact
body envelopes, volumes, materials and poses. Materials and appearance
are inspected at the nominal and baseline reopen gate; the two guide edit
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
| Left rail lower | −170 | −60 | 0 |
| Left rail upper | −170 | 60 | 0 |
| Left rail coupler | −240 | 0 | −50 |
| Lower left bracket | −310 | −210 | −75 |
| Upper left bracket | −310 | 210 | −405 |
| Lower left insert | −230 | −145 | −30 |
| Upper left insert | −230 | 145 | −250 |
| Lower seam support | 0 | −180 | −100 |
| Upper seam support | 0 | 180 | −100 |

| Fence rail | 0 | 310 | 170 |
| Fence cap | 0 | 310 | 225 |
| Fence saddles 1–3 | 0 | 260 | −40 |
| Low fence back support | 0 | 260 | −40 |
| Fence stop | 0 | 310 | 250 |
| Fence stop nut | 0 | 310 | 215 |
| Fence stop screw | 0 | 310 | 295 |

The saved assembly opens assembled. The view is selectable in SolidCraft
and its separate exploded PNG is generated through the existing snapshot
mechanism. The model does not export physically displaced design geometry.

## Reference and limits

[Retained production reference](../reference/README.md) and
[historical verification record](../../../../docs/dhf/history/design/models/assemblies/simple_mft_assembly/qualification.md).
The 0.01 mm dimensional limit applies to the assembled product; the standalone component and historical profile diagnostics retain their own limits. The source-derived worktop dimensions and the nominal bolt/slot fit
are not a manufacturer drawing, physical load proof or printed-part
fit test. No physical motion of the installed dog is simulated.

## Current fence mounting and stop

The 1000 mm fence rests on the MDF with an 96.4 mm left overhang. Its final 200 mm is trimmed to 6 mm steel height; the first 800 mm retains the full C-profile. A one-piece 250 mm PETG cap has a 50 mm internal tongue and an 8 mm finished height. The cap base leaves 0.3 mm for double-sided tape above the bottom web. Actual tape and print fit remain open. The independent exported-geometry study checks 15 insertion offsets with the guide removed, two nominal 3 mm × 200 mm tape lanes, and the 60 mm stop at 17 positions across its 740 mm center-travel interval. These are geometric samples, not a physical test. Each 50 mm wide rear hook
has a 12 mm web, two 8 mm ribs, a 5 mm cap and a peaked adjustment slot.
The 14.5 mm locating ridge is divided into two 2.5 mm deep tabs by an
18 mm nut relief with 45-degree transitions. The 15 mm rail opening
leaves 0.5 mm total nominal vertical play (±0.25 mm). A 21 × 14 × 4 mm
M8 sliding-nut envelope can seat against the steel lips. The independent
hook volumes are 49251.009160 and 50673.729160 mm³ at worktop thicknesses
18 and 20 mm. Print the hooks on their X=-25 mm side.

The separately owned MFTFenceStopAssembly has a 60 mm wide stop, two
7.5 mm deep guides separated by a 13.4 mm slot, a 13 × 13 × 6.5 mm DIN 557
M8 square-nut envelope and an M8 × 16 thumb-screw envelope. The released
nut has 0.35 mm lift to contact and 2 mm nominal lip overlap. Volumes:
37139.578563, 755.233879 and 4423.362456 mm³ respectively. Print the stop
cap-down. The independent travel and clamp witnesses are recorded in
Change 0178; actual thread contact, friction and retention remain open.

The three rear hooks retain the full-height fence. The external back support braces the lowered steel face only; it has no hook over the cap. They capture the rear
lip and locate the fence across its width, but do not provide a positive
longitudinal stop. The maintainer removed the separate end restraints.
The assembled fence must be fixed against slip along its length before
use, especially towards the saw blade. The nominal 5 mm setback is not
a physical safety rating. Confirm retention and real blade clearance
before cutting.

The guide is shown 8.5 mm above the tabletop to review the 8 mm cap
with 0.5 mm nominal vertical clearance. The supporting workpiece is not
modeled. The cap covers steel and is not a sacrificial cutting strip.
Neither steel nor cap extends past the modeled right guide edge. The 5 mm setback is provisional, not verified blade clearance. Actual blade clearance, workpiece support and physical fit are open.

## Left rail joint

Both 259.5 mm left sections contain five round holes, three longitudinal
slots and two transverse slots. Their independent volume is 20410.906151
mm³ each. Both corner brackets use the standard hole pattern.

The 120 × 23 × 33 mm PETG support spans the seam. Its 5 mm fixing wall
is inboard of the steel back web, at world X=-384.5..-379.5 mm. The
6 mm foot extends under the 18 mm rail depth and seats both rails at
Z=-27 mm. The foot underside is at Z=-33 mm, matching the corner brackets.
The channel remains free of printed material.

Four exposed longitudinal section edges have 0.8 mm bevels. At ±47 mm
from the seam there are Ø8.5 mm clearance profiles; at ±22 mm, Ø6.6 mm.
Each profile has a circular lower section and a 45-degree peaked roof.
All four axes are at local Z=19.5 mm. Independent volume is
31634.697790 mm³. Print with the broad foot on the bed.

M8 × 20 and M6 × 16 button-head bolts, nuts and washers are provisional.
Real hardware, driver access, print tolerance, torque, PETG creep,
rail straightness and joint strength are open.

Historical alternatives and their actual CAD and independent checks
are recorded in [Change 0178](../../../../docs/dhf/changes/0178-mft-rail-fence.md).
They are not current design requirements.

## Standalone targets

The family contains 17 distinct physical part targets, the complete MFT and five subassemblies. The work surface, support frame and fence use the same named definitions as the complete MFT. Their standalone contracts use the independent world-space design dimensions translated to their own local datums. Each new part has an independent nominal envelope and volume contract in `verify/parts/`. The retained corner, insert, support and corner assembly checks and their immutable references move with their targets. For the saddle, back support, cap and stop, the standalone frame follows the intended print face. Compare exports to the installed occurrence after undoing the standalone pose; do not treat print orientation as a geometry change. Purchased fastener meshes and the installed dog represent reference geometry only. All independent part and subassembly edit requirements remain in force; the complete assembly follows MA-02 above.
