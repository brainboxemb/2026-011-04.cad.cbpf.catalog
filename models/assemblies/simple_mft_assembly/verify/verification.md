# Simple MFT assembly — verification specification

The assembly combines the 805 × 555 mm perforated MDF worktop with a
195 mm right extension, an 800 mm Festool guide, three M8 support rails,
two left corner brackets and inserts, two linked seam supports, one installed FlexBenchDog, a rear fence, three saddles and one sliding stop.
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
| MA-01 | Twenty closed bodies at the specified world poses; linked and distinct definitions as specified; no unintended overlapping material. | Nominal and saved/reopened assembly contract: inventory, component ownership, frames, bounds, volumes, materials, appearance and complete interference. At every root edit independently check all twenty frames, envelopes, volume and stable ownership, plus complete interference. Product dimensions ≤0.01 mm; frame directions ≤1e−8 and volumes ≤0.05 mm³ are separate numerical CAD checks. |
| MA-02 | Guide length 800 → 820 → 800 mm; thickness 18 → 20 → 18 mm. Guide and installed dog follow the worktop top datum; worktop and extension volume follow thickness; the worktop retains its 46 full cones, 16 half-cones, 16 sloping slot sides, cylindrical bores and slot throats. | Four native edit transactions, independent geometry and full placement/clearance checks; no regeneration from Python. |
| MA-03 | Long rails 1000 mm each, 40 complete openings each; left rail 519 mm, 21 complete openings. All rail Z bounds −27..0 mm. | Independent physical station enumeration, local cylindrical axes, analytical folded section area minus cut area × 1.25 mm, at every edit. |
| MA-04 | Lower bracket bore stations 12.5/62.5 mm on both arms; upper X arm 31.5/56.5 mm, upper Y arm 12.5/62.5 mm. Screw access R7 and screw bore R2.75 at (20,20) mm in each bracket local frame. | Check bracket bore axes, independent lower/upper volumes 58804.356597/61953.105310 mm³ and installation datums at every edit; 4.2 mm transverse slot half-width accepts nominal M8 shank radius 4 mm. |
| MA-05 | Original seven-body STEP retained; worktop, extension, guide and three rails match their independent profiles except the approved five restored central worktop stations and top lead-ins on all 54 openings, and the accepted 17 additional left-rail openings. Installed dog has current approved logo and installed volume 11654.439532946024 mm³. | Pinned STEP and exact independent profile observations on current and reference geometry, analytical worktop layout, bevel and rail opening deltas and eleven logo rays. Reference profile checks use their existing 0.05 mm / mm³ acceptance. |
| MA-07 | Two linked seam supports span the transition at X=402.5. | Check both physical frames, two M8 bore axes, two optional wood screw axes, independent volume and zero unintended overlap at each edit. |
| MA-08 | Fence at X −402.5..297.5, Y 250.5..277.5 and Z 18..36; three saddles at X −290, −40, 210 and a sliding stop at X −100. | Check linked saddle identity, nominal frames and volumes, all 28 fence perforations, both arc axes of each saddle adjustment slot, stop bore, 24.4 mm guide clearance Rear hook wraps the free rear lip; verify peaked slot, 2 mm stop-body clearance, metal shoe and M6 screw envelope, and thickness-dependent placement at all four edits. Rail rests on MDF. Fasteners not modeled. |
| MA-06 | Stored native Assembly review view separates all twenty occurrences without changing physical placements, volumes or BOM. | On the reopened document after restoring both nominal parameter values, select the stored view, compare each displayed body envelope with the assembled envelope plus its exact offset, and verify physical transforms and BOM remain unchanged. Restore assembled in a finally block; verify original envelopes and complete interference. |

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
| Fence rail | 0 | 310 | 170 |
| Fence saddles 1–3 | 0 | 260 | −40 |
| Fence stop | 0 | 310 | 250 |
| Fence stop shoe | 0 | 310 | 215 |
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

Split-lip nominal independent reference: 48267.295494 mm³ per reinforced hook, 16854.084168 mm³ stop, 1430.445992 mm³ shoe and 2358.079446 mm³ screw. The screw is an envelope, not a modeled thread. Verify actual export against the independently reconstructed geometry, full sliding envelope and 0.35 mm shoe tightening travel. Actual slicer, bolt selection, thread engagement and loads remain open.

The screw axis is centered on the 8 mm wide key, at 11 mm from the front datum. The 6.2 mm clearance envelope leaves 0.9 mm of key wall on each side. The wider 13 mm shoe provides more thread support. The knob clears the rear hooks vertically by 2 mm. These are nominal prototype dimensions, not a strength rating.

## Reinforced rear hook

The web is 12 mm thick and 50 mm wide. Two full-height ribs project 8 mm behind the web; each has a 3 mm outer land and 8 mm long taper. The 28 mm central tool corridor stays open. The hook cap is 5 mm thick. Print with X=-25 mm on the bed, so the far rib grows at 45 degrees. The 45-degree slot roof remains unchanged.

The independent section-area reference predicts 48267.295494 mm³ at 18 mm and 49691.295494 mm³ at 20 mm. Exact nominal bounds in the assembly contract. The 24 mm external tool envelope and split head/shaft stop sweep were checked against the prior exported assembly; these are not actual fastener or slicer acceptance. The unperforated section second moment about its centroidal X axis is 15787.106 mm^4 versus 720 mm^4 for the former hook. This local comparison does not account for bolt slip, printed material, hook compliance or rail deflection.

## Wide guided stop and locating ridge

The three 50 mm rear brackets retain the ribbed web and now register in the lower rail with an 8 mm high, 2.5 mm deep ridge. Lead-ins are 0.6 mm. Visible exposed upper edges and rib corners have 0.8 mm bevels; contact faces are preserved. The stop is 60 mm wide, with two 10 mm end guides reaching 7.5 mm into the front side of the channel. The 36 × 13 mm metal shoe has a 26 × 8 mm key and rises 0.35 mm to the underside of the front lip. The 24 mm knob is an M6 screw envelope. Independent volumes: rear bracket 48951.865253 mm³ (18 mm) / 50374.585253 mm³ (20 mm), stop 35113.206835 mm³, shoe 2302.445992 mm³ and screw 3941.442143 mm³. Nominal closed solids, full installed interference, root edits and existing bores are verified without changing acceptance tolerances. Local clearance checks sampled the entire lower-slot travel and seven stop stations; conservative moving envelopes clear the fixed hooks. Print orientation is cap-down for the stop and side-down for the brackets. Actual thread, load, creep and slicer tests remain open.

## Standard left rail pair and nested stop

The 519 mm span is divided into two 259.5 mm pieces with their standard
pattern origins at the outer corners. Each has ten complete openings and
20410.906151 mm³ volume. Both corner brackets are linked identical parts.
The internal printed PETG 120 × 12 × 24 mm coupler has round clearance axes at ±47 mm
and M6 clearance axes at ±22 mm, matching the standard holes/slots.
The original one-piece rail remains a historical reference, not a current
placement. Its archived geometry and opening pattern are still observed.
All 22 current solids are checked for closure and interference at every edit.
The three stop parts now belong to MFTFenceStopAssembly, with unchanged
physical placement and separate exploded presentation.

The rear locating ridge is 14.5 mm high with 0.5 mm total nominal play.
The original slot remains larger for bolt access, but the ridge now limits
vertical adjustment to ±0.25 mm. Before the central nut relief, bracket volumes 49658.892834 / 51081.612834
mm³ at 18 / 20 mm worktop. Actual hardware, print fit and clamp loads are open.

## Standard square-nut stop

The custom steel shoe is replaced by a DIN 557 M8 square nut envelope.
Two long guides retain it in a 13.4 mm slot; the 60 mm stop width remains.
M8 × 16 screw, 0.35 mm released gap, 2 mm nominal lip overlap. New volumes:
37139.578563 mm³ stop, 755.233879 mm³ nut, 4423.362456 mm³ screw.
The prior shoe values are historical. The complete independent nominal
and conservative longitudinal clearance checks passed. Actual hardware,
thread contact, printing and clamp loads are still open.

### Left coupler bearing datum

The 12 mm deep coupler lies against the inside of both 1.25 mm back webs.
Its outside face is 4.75 mm behind the rail opening, leaving space for
low-profile button-head screws. The M8/M6 × 25 candidates enter from the
channel and use washers and nuts on the inner side. These are provisional
hardware envelopes; the physical screws and assembly access are not yet
qualified. The four installed edit states check the bearing datum.

### Lower rail sliding nut clearance

The 14.5 mm locating ridge is interrupted by an 18 mm central relief,
with 45-degree transitions. The two end tabs retain the 2.5 mm projection
and nominal 0.5 mm total vertical play. The slot opens through the full
12 mm web. A standard 21 × 14 × 4 mm M8 rail nut envelope can seat on both
steel lips without contacting the projecting tabs. Check the revised
independent bracket volumes 49251.009160 / 50673.729160 mm³ at 18 / 20 mm
worktop thickness, unchanged bounds, bore axes, and zero installed
interference. The independent reference also checks the hardware envelope
and vertical travel at ±0.25 mm and ±0.26 mm. Actual nut and bolt fit,
print support and mechanical load remain unqualified.

### Printed joint

The PETG joiner retains the four clearance bores and sits against both
steel back webs. Its 24 mm width leaves 0.5 mm total nominal play in the
rail cavity. The bearing-side corners have 1.5 mm bevels for the folded
radii; the exposed long corners have 0.8 mm bevels. Independent volume:
32030.232929 mm³. Print with the broad bearing face on the bed and the
four bores vertical. Standard metal bolts, washers and nuts provide the
clamping force; actual fastener fit and joint strength are open.
