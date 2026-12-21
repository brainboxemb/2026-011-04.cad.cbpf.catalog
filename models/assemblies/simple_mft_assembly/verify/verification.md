# Simple MFT assembly — verification specification

The assembly combines the 805 × 555 mm perforated MDF worktop with a
195 mm right extension, an 800 mm Festool guide, four M8 support-rail pieces,
two left corner brackets and inserts, two handed seam supports, one installed FlexBenchDog, three wooden boards, seven M8 bolt/nut pairs, two printed guide stops and a two-part sliding stop assembly.
The worktop is centered in XY and its underside defines world Z=0. All four external corner cuts are 30 × 30 mm. Its 46 dog holes and eight slots share a 1 mm × 45 degree top lead-in; the installed dog station is unchanged. The four existing metal M8 insert interfaces open from the underside at X=±350.5 mm, Y=±141.5 mm. Their simplified cosmetic thread cores are Ø6.8 mm × 10 mm deep; 10 mm is provisional. The outside insert geometry is not measured and is not included. The assembled document exposes guide rail length and workpiece thickness; the selected MDF stock is fixed at 18 mm.

## Assembly hierarchy

The complete MFT has five direct children: Work surface, Support frame,
Fence, Guide rail and Bench dog. Work surface contains two boards; Support
frame contains eleven rail and bracket parts. Fence contains three boards, fourteen mounting hardware occurrences, two handed guide stops and the two-part Adjustable stop.
Check the parent definitions of all leaves and the occurrence paths through
the fence and stop. All world positions, linked parts and dimensions below
follow the updated layout below.

## Layout and acceptance

The guide remains at its original STEP datum. The 800 mm rear board extends 131.4 mm left of the worktop; both steel rails extend 109.4 mm beyond the nominal cut datum below the worktop. The leftmost stop distance is not a physical cutting capacity or proof of blade clearance. The four M8 supports replace all four former brackets.

| Component | Nominal position or dimensions |
| --- | --- |
| Worktop / extension | 805 × 555 × 18 mm / 195 × 555 × 18 mm; extension from X=402.5 to 597.5 mm |
| Guide | 800 × 184.2 × 10.5 mm; left edge X=321.9 mm, right edge X=506.1 mm, bottom Z=18 + workpiece thickness (36 mm nominal) |
| Long rails | 1000 mm; start X=−384.5 mm, Y=±259.5 mm, center Z=−13.5 mm |
| Left cross rails | Two 259.5 mm sections; starts at (−384.5, ±259.5, −13.5) mm, meeting at Y=0 |
| Left coupler | PETG, 120 × 23 × 33 mm; foot datum (−384.5, 0, −33) mm |
| Brackets / inserts | Both left rail intersections; bottom Z=−33 / −26.8 mm |
| Seam supports | X=315.5..440.5, Y=±259.5 rail web, Z=−33..0; rail stations 712.5 and 812.5; M8 axes (350.5,±141.5) |
| Rear wooden fence | 800 × 18 × 65 mm, X=-533.9..266.1 mm |
| Two low boards | 200 × 18 × 45 mm, X=300.9..500.9 mm, top Z=18 |
| Guide stops | 67 × 16 × 59 mm; right datum X=321.9 mm, upright 25 mm above wood |
| Bench dog | Grid column +4, row −3 at (304, −228, 18) mm |

All four support-rail openings face outward. Each pair of long rails,
left cross rails and corner inserts shares its own
linked definition. The upper bracket and insert are rotated −90°
about Z to follow the rail intersection.

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| MA-01 | Thirty-six closed bodies at the specified world poses; linked and distinct definitions as specified; no unintended overlapping material. | Nominal and saved/reopened assembly contract: inventory, component ownership, frames, bounds, volumes, materials, appearance and complete interference. At every root edit independently check all thirty-six frames, envelopes, volume and stable ownership, plus complete interference. Product dimensions ≤0.01 mm; frame directions ≤1e−8 and volumes ≤0.05 mm³ are separate numerical CAD checks. |
| MA-02 | Guide length 800 → 820 → 800 mm. Only the guide Y extent changes. Its bottom remains at Z=36 mm; the installed dog stays at Z=18 mm; both boards retain their nominal thickness and volume; the worktop retains its 46 full cones, 16 half-cones, 16 sloping slot sides, cylindrical bores and slot throats. | Two saved parameters (guide_rail_length_mm and workpiece_thickness_mm); two guide-length edit transactions, independent geometry and full placement and clearance checks; no regeneration from Python. |
| MA-03 | Long rails 1000 mm each, 40 complete openings each; two left rails of 259.5 mm, ten complete openings each. All rail Z bounds −27..0 mm. | Independent physical station enumeration, local cylindrical axes, analytical folded section area minus cut area × 1.25 mm, at each guide-length edit. |
| MA-04 | Both handed corner brackets retain bore stations 12.5/62.5 mm on each arm and reach the left insert axes (−350.5,±141.5). | Verify handed M8 axes, Ø18 access, independent bracket volume 106440.770729 mm³ each, placement and rail bores at every guide-length edit. |
| MA-05 | Original seven-body STEP retained; worktop, extension, guide and two long rails match their independent profiles (guide compared at its original X position and explicitly raised pose) except the approved five restored central worktop stations top lead-ins on all 54 openings, four underside fixing cores and the measured 30 mm corner cuts. Retain the former one-piece left rail as a historical profile observation. Installed dog has current approved logo and installed volume 11654.439532946024 mm³. | Pinned STEP and exact independent profile observations on current and reference geometry, analytical worktop layout, bevel and rail opening deltas and eleven logo rays. Reference profile checks use their existing 0.05 mm / mm³ acceptance. |
| MA-07 | Two handed seam supports span X=402.5 and attach at the existing right-hand M8 insert locations. | Check both frames, rail bores, upward M8 and tool-access axes, independent volume and zero unintended overlap at each guide-length edit. |
| MA-08 | Three wooden boards, seven M8 bolt/nut pairs, two lateral T-stops and M6 adjustable stop. | Independent closed-solid placement, volume and interference contracts at nominal and all five root edits. Each T-stop has three Ø4.5 mm through holes with Ø9 mm countersinks; see [wooden fence verification](wooden_fence.md). |
| MA-09 | Left coupler supports both rails from below and seats against both outer back webs, with four peaked clearance holes. | Check bounds, analytical volume, 6 mm foot, 5 mm wall, rail underside and back-web datums, and 8.5/6.6 mm arc axes at each edit. |
| MA-11 | Workpiece thickness 18 → 6 → 22 → 18 mm changes guide height only. | Check all 36 occurrence frames and envelopes, guide bottom Z=18+stock, stop and guide lateral datums, 294 mm² flush arm land, 183 mm² underside and 293.656854249 mm² top land, complete interference. |
| MA-12 | Both handed stops and separate wooden parts meet the retained part sizes and corrected Change 0248 layout. | Independent standalone nominal envelopes and volumes, full fence assembly contract and stock-height check. The former steel cap and hook requirements are superseded, not relaxed. |
| MA-06 | Stored Assembly review view separates all thirty-six occurrences without changing physical placements, volumes or BOM. | On the reopened document after restoring the nominal guide length, select the stored view, compare each displayed body envelope with the assembled envelope plus its exact offset, and verify physical transforms and BOM follow the updated layout below. Restore assembled in a finally block; verify original envelopes and complete interference. |

The full independent [nominal YAML](model.expected.yml) gives the exact
body envelopes, volumes, materials and poses. Materials and appearance
are inspected at the nominal and baseline reopen gate; the five guide/stock edit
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

| Rear fence and rear bearing | 0 | 310 | 170 |
| Rear guide stop | 0 | 310 | 210 |
| Front bearing | 0 | -310 | 170 |
| Front guide stop | 0 | -310 | 210 |
| Rear M8 bolts / nuts | 0 | 410 / 180 | 100 / -80 |
| Front M8 bolts / nuts | 0 | -410 / -180 | 100 / -80 |
| Stop block | 0 | 310 | 250 |
| M6 clamp screw | 0 | 420 | 250 |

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

See [wooden fence verification](wooden_fence.md) for the independently specified finished guide stops. The straight boards attach to the steel rails, and the guide sits at the workpiece height rather than on the stops. The rear board has a Ø16 mm, 1 mm deep recess on the inner face, 151.4 mm from the left end and 13.5 mm above its bottom, to clear the existing corner insert. The board remains 800 × 18 × 65 mm; the independent volume removes π × 8² × 1 mm³. The adjustable stop clamps the 20 mm raised rear board with an M6 screw. The right face of a fully supported leftmost 40 mm stop lies at X=-493.9 mm, giving a nominal 1000 mm distance to X=506.1 mm. That stop is supported by the fence itself, not by the worktop; the fence overhangs the worktop by 131.4 mm. The steel rails end 109.4 mm beyond the nominal cut datum, which is 5.2 mm beyond the low boards. These are geometric datums, not a measured blade path. The horizontal T-stop arms are flush with the low boards; only the upright projects above them. Actual screw length, fastening strength, guide support and physical blade clearance remain open.

The previous steel fence, cap, saddles and M8 stop are superseded by Change 0224. Their complete design requirements and evidence remain at [the original revision](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7933e2e8fd523768b0aafe89740f2a3379dbe14/models/assemblies/simple_mft_assembly/verify/verification.md).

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

The family contains the complete MFT, five subassemblies and eighteen part targets. Each has an independent nominal contract. The retained corner, insert, support and corner assembly checks and their immutable references follow the updated layout below. The new wooden boards, stop block, M6 screw and handed guide stops use independent contracts from Changes 0204 and 0225. The installed dog and purchased hardware are reference geometry. The complete assembly follows MA-01–MA-12 above.
