# Change 0178 — Add a removable rail fence to the Simple MFT

| Field | Value |
|---|---|
| Status | Concept for visual review |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #488 |
| Base | DEV `953410c87d84f4149cab4e26a4ed48eadb77fa9d` |
| Dependencies | CBPF S159; existing MountingRailM8 and SimpleMFTAssembly |

## Summary

Add a steel fence and sliding stop at the rear edge of the worktop. Three side-mounted saddles attach to the existing support rail and locate the fence from behind and clamp its outer upper lip while it rests directly on the MDF. This keeps the dog-hole row available.

## Behaviour and requirements

| Current | Proposed |
|---|---|
| No fence | Removable 700 mm steel fence with upward C-opening |
| Dog holes available | Remain available; no new worktop holes |
| No stop | Sliding stop concept using the fence channel |

| ID | Requirement and check |
|---|---|
| F1 | Fence outer face aligns with rear worktop edge Y=277.5; working face Y=250.5; rail at Z=worktop thickness, X=-402.5..297.5. Verify frame, bounds and independent rail volume. |
| F2 | Three 40 mm-wide linked saddles at X=-290,-40,210; each has a 6 mm outside plate, a 5 mm thick hook overlapping the outer upper rail lip by 5 mm, and an 8.5 mm wide vertical adjustment slot with 6 mm centre travel. Check slot geometry, volumes, linked placements and clearance from the stop's full longitudinal travel. |
| F3 | Stop extends 20 mm over the worktop; channel fixing at Y=264.0. Check independent volume, bounds and bore. |
| F4 | Preserve all existing 13 bodies and historical reference checks, four saved parameter edits, complete interference and exploded view. Fence ends 24.4 mm before guide envelope. |
| F5 | Review actual assembled TEST view and underside mount detail. Keep DEV unchanged until accepted. |

## Out of scope

Final fastener, channel nut and adjustment design, mechanical loads, fence accuracy, printing orientation and physical qualification.

## Rollout

1. Author the concept using the existing rail and simple extruded profiles.
2. Check independent analytical geometry and actual SolidCraft assembly.
3. Publish TEST for maintainer review before choosing the permanent mounting location.

## Risks and rollback

A stamped C-profile is not a precision-machined fence. Check straightness, contact and perpendicularity on actual stock. The top rail is supported by MDF, not by a cantilevered plastic shelf. The side clamp must resist horizontal loads and longitudinal slip; its strength and friction are unverified. Short underside bolts into the top rail would require a tabletop opening or overhang, so replace those with an outside hook concept. Actual bolts and nuts are not modeled. The rear edge and rail length are provisional. Reject or revise the candidate without changing DEV.

## Open questions

- Final fence orientation and length.
- Actual channel-nut dimensions, bolt head access and thread engagement.
- Whether stop block needs flip-up or fine adjustment.

## Placement revision — 2026-12-15

The first outside-edge candidate passed full CAD CI 49536542873 and was published for review at 312385d4. The maintainer clarified that the fence must rest on the MFT top for support. Move the fence and stop 27 mm inward, keeping the fence outer face flush with the rear edge. The fixed fence occupies the outer 27 mm of the table, leaving 22.5 mm from the last dog-hole row centres to its working face. Replace the former bottom seat with an outside clamping hook. The top hook is limited to the rear 5 mm of the rail so the existing stop envelope, which ends 6 mm from the rear edge, has 1 mm nominal running clearance. The lower adjustment slot permits the hook to be drawn down before the bolt is tightened. This is a proposed mounting mechanism, not a verified friction lock or load test. Retain the former candidate in history; no DEV merge.

## T-profile correction — 2026-12-15

The maintainer's section shows a horizontal seat beneath the fence and a straight upright behind it, not a hook over its upper lip. Replace the previous top hook (CAD CI 49539870886 passed) with a T-like side bracket. A 6 mm seat extends 27 mm inboard over the tabletop and is supported directly by the MDF. The rail rests on the seat, its rear face against the upright. A provisional 90-degree flush countersink (16.5 mm mouth, 8.5 mm bore) allows a short underside bolt through the rail's existing round web hole, with the head below or flush with the seat. Preassemble the fence and brackets before fitting them to the MFT's side channel. The upright reaches the rail top but does not overlap its opening. Preserve the three bracket stations, 700 mm rail, rear edge and lower vertical adjustment slot. Extend the stop down by the seat thickness. Verify volumes and bounds, bore and slot axes, the full stop running envelope and no unintended overlaps at the accepted root edits. The fence is 6 mm above the MDF between brackets; a continuous packing strip or alternative flush mounting may be needed for thin stock. Actual screw dimensions, installation tool access and clamping strength remain unverified. No MDF drilling is assumed.

## Split-lip design — 2026-12-15

The maintainer accepted development of a direct-on-MDF alternative with separate front and rear lip functions. Preserve the green T-seat candidate at 55cc9456 in Git history. The rear hook wraps around the free edge of the rear lip, with 0.3 mm upper and 0.35 mm lower nominal clearance. Feed three hooks from a rail end. A 45-degree peaked side adjustment slot permits flat side printing in +X; the rest of the hook is a constant section. The front stop uses a keyed metal shoe below the opposite lip and an M6 thumb screw concept. The shoe rises 0.35 mm to contact the underside, while the key prevents rotation and keeps the screw axis in the open channel. The CAD screw and shoe use a clearance cylinder rather than modeled threads. Actual tapped shoe, thumb screw, preload, printable tolerances and retention force are not certified.

Independent nominal CadQuery check uses the actual exported thirteen-body MFT assembly and a cropped/rotated actual 700 mm rail. All seven new solids are closed and valid with zero positive-volume interference against the assembly and each other (<1e-5 mm³). A continuous conservative longitudinal envelope for the stop, shoe and screw clears the rail and all three hooks. The shoe clears the rail and stop during 0..0.35 mm tightening travel; 0.36 mm produces lip interference. The rear hook blocks +0.31 mm upward and -0.8 mm inward fence displacement. Nominal hook volume 16752.497747 mm³; 20 mm worktop 17232.497747 mm³. Stop 16874.040674, shoe 1266.287879, thumb screw envelope 2358.079446 mm³. The slot area is 131.1837088 mm², derived from two arcs, straight sides and the 45-degree roof. These are geometric checks, not a physical clamp-force test or slicer qualification. Build the actual CBPF assembly, retain four root edits and original reference checks, and publish TEST before DEV.

### Key refinement before acceptance

The first split-lip key placed the thread envelope too close to its front side. Center the screw axis at 11 mm from the working face on an 8 mm key; widen the shoe to 13 mm. Nominal key wall is 0.9 mm on each side of the simplified 6.2 mm bore. The top cap retains a 1.3 mm pocket wall behind the key. Updated independent volumes: stop 16854.084168 mm³ and shoe 1430.445992 mm³. The unchanged hook and screw retain their previous volumes. Repeated the actual-rail clearance, continuous sliding envelope, 0.35 mm tightening travel and rear directional capture checks successfully. The screw head passes the hooks with 2 mm vertical clearance. The physical threaded part and strength remain open.

## Stiffness revision — 2026-12-15

The maintainer is concerned that the PETG rear brackets could flex. Retain the accepted split-lip interfaces from 4bc8ba0d (green CI 49542753270). Increase the width from 40 to 50 mm and the upright from 6 to 12 mm. Add two full-height exterior ribs with an 8 mm projection, 3 mm outer land and 8 mm long 45-degree transition. This gives a 20 mm deep reinforced section at the ends and a 28 mm clear central bolt-access corridor. Increase the hook cap from 4 to 5 mm without changing its inner profile or covering the stop channel. Retain the 6 mm vertical slot adjustment and original 45-degree slot roof. Print along +X, starting on the flat X=-25 mm side; the second rib grows by no more than 1 mm per mm of build height. The thicker web increases the required side bolt length; real hardware, washer, torque, anisotropy, creep and rail deflection remain unqualified.

The independent CadQuery reconstruction matched the old exported SolidCraft hook exactly (zero Boolean difference both ways). The revised 18/20 mm worktop states are valid single solids, volumes 48267.295494/49691.295494 mm³. Nominal bounds (-25,-8.5,-25)..(25,20,41). Using artifact 16881640243, all 51 new hook versus retained component pairs and twelve conservative stop/shaft/head longitudinal sweep pairs clear (<1e-5 mm³); the external 24 mm diameter tool envelope clears the two ribs. Separate head and shaft envelopes are required because their combined box fills a nonphysical gap. The unchanged capture surfaces block the prescribed upward 0.31 mm and inward 0.8 mm rail translations (positive intersection 1.82449/25.00000 mm³). The solid unperforated horizontal web section's geometric second moment about its centroidal X axis increases from 720 to 7200 mm^4 for the wider, thicker web, and to 15787.106 mm^4 with ribs. This is a local section measure, not a 22-fold prediction for assembled stiffness. Retain all four worktop and guide edits and actual assembly clearance checks. No physical load test or slicer is available in this session. Keep DEV unchanged until visual and engineering review.

## Guided wide stop and edge finish — 2026-12-15

The maintainer requests a neater chamfer finish, locating features against the rails, and a substantially wider, deeper stop that clamps positively. Retain the green stiffened rear hook (0379afc0, CI 49545619304). Add a 50 mm long locating ridge, 8 mm high and 2.5 mm deep, centered in the lower rail's 15 mm opening; 0.6 mm lead-in bevels preserve nominal 0.5 mm clearance at the extremes of the 6 mm vertical adjustment. Extend the existing slot through the ridge. Keep the rear hook's structural ribs and lip contact surfaces. Apply 0.8 mm bevels to the exposed upper hook, rib corners and upper end edges without rounding the bearing surfaces.

Increase the stop width along the fence from 30 to 60 mm. Add two 10 mm wide guide tongues at its ends, projecting 7.5 mm below the lip top, with 0.4 mm clearance to the front lip's free edge and 0.8 mm tip bevels. The two tongues remain ahead of the rear-hook travel envelope. The central 36 × 13 mm metal shoe, with a 26 × 8 mm anti-rotation key, can rise independently between the tongues. The screw is an M6 envelope with a 24 mm knob. Tightening draws the shoe up against the underside of the front lip, while the top stop body rests above the same lip. A 0.35 mm nominal released gap and the guide tongues limit play before tightening. The actual threaded part, knob selection, required preload, slip and strength remain open. Print the stop upside down on its cap, and print the fixed brackets on their original X=-25 side; verify the slicer before manufacture.

Independent CadQuery reconstruction (2.8) gives bracket 48951.865253 mm³ at 18 mm and 50374.585253 mm³ at 20 mm, stop 35113.206835 mm³, shoe 2302.445992 mm³ and screw envelope 3941.442143 mm³. Nominal six replacement solids are valid and have zero positive-volume intersections with the fourteen retained solids from the actual earlier split-lip assembly and each other. All three brackets clear the lower rail at -3, 0, +3 mm adjustment. The enlarged stop components clear the actual fence at seven longitudinal stations, including the three bracket centres. Conservative longitudinal bounding envelopes, split by height for the knob, clear all three rear hooks. Shoe lift 0..0.35 mm clears the rail and stop, and 0.36 mm produces 1.08 mm³ interference with the front lip. These are geometric, not physical clamp-force or print qualification checks. Retain the existing four root edit checks, unchanged fence and MFT geometry, and TEST review before DEV.

## Separate stop assembly, symmetrical left rails and close-fitting registers — 2026-12-15

The maintainer requests a standalone stop subassembly and two standard-pattern pieces on the left short side, connected at the middle. They also request at most approximately 0.5 mm play in the locating ridge of the rear fence mounts. Keep the approved stop geometry, but move the three parts into the reusable MFTFenceStopAssembly owner, consumed by SimpleMFTAssembly. Publish assembled and exploded views. Use two linked 259.5 mm sections cut from the same standard pattern, with both pattern origins at the outside corners and their openings facing left. The upper corner can then use the same standard 12.5/62.5 mm bolt stations and identical bracket definition as the lower corner. Put a 120 × 12 × 20 mm internal steel joining block at the midpoint, with M8 clearance positions 47 mm each side and M6 clearance positions 22 mm each side aligned with the standard round holes and longitudinal slots. Fastener threads and practical fastening access remain [TO CONFIRM]. This block is a concept, not a physical strength qualification.

Increase the rear locating ridge from 8 to 14.5 mm in the nominal 15 mm opening, retaining the 2.5 mm depth and 0.6 mm lead-ins. This intentionally reduces actual available vertical play to 0.5 mm total (±0.25 mm); the existing larger slot remains for bolt access, not 6 mm of usable adjustment. The real rail tolerance and printed fit remain open. No change to fence rail, stop clamp, or long support rails.

Independent local CadQuery 2.8 check using the actual 20-body STEP from 44eec035 / artifact 16883606124: both tight-hook variants valid, volumes 49658.892834 mm³ at 18 mm and 51081.612834 mm³ at 20 mm. Lower rail contact is clear at ±0.25 mm and has 0.620143 mm³ interference at ±0.26 mm. The initial cropped/reversed reference rails each measured 20379.214123 mm³; this reference inadvertently included a partial end hole. See the corrected complete-opening contract below. The independent joining block measures 26617.032929 mm³; each new part is valid, nominal new/retained pair checks have no positive-volume interference. Both corners accept the same bracket geometry. Preserve historical left rail evidence as a historical comparison rather than requiring identical bounds from each split piece. New assembly has 22 physical solids, separate stop has three. Verify ownership and exploded movement, all current root edits and the two complete rail patterns. No DEV merge before review.

## Verification correction after split-rail build

CI 49551877054 generated both models, but the new fixed stop owner incorrectly required a Python parameter-edit test. Remove that requirement, declare an empty parameter table, and retain the independent geometry, ownership, bore and interference checks. The fixed stop does not have a real adjustable dimension; the installed assembly still qualifies the existing four root edits.

The 259.5 mm crop from the old long rail contained the beginning of a round opening centred at 262.5 mm. The standard rail deliberately omits incomplete openings. Independently integrate the folded section and five complete round holes, three longitudinal slots and two transverse slots: 20410.906150917 mm³. The missing circular segment has radius 6.25 mm, cap height 3.25 mm, and thickness 1.25 mm; its volume is 31.692028328 mm³, accounting for the entire discrepancy. Actual STEP/measurements from artifact 16883394898 confirm both complete-opening rails at 20410.906151058 mm³. All 22 exported solids are valid, and an independent CadQuery pairwise intersection check reports no unintended positive-volume overlap. Correct the independent YAML and historical filtering values; do not change geometry or verification tolerances. Full rerun required.

## Standard square nut instead of a custom metal shoe — 2026-12-15

Replace the custom keyed steel shoe with a DIN 557 M8 square-nut envelope (13 × 13 × 6.5 mm nominal maximum; standard dimensions: https://www.westfieldfasteners.co.uk/Standards/Nut-Sq-M.html). Retain the 60 mm PETG stop and separate assembly. Use an M8 × 16 thumb-screw envelope at 10.5 mm from the front datum. This gives 0.5 mm nominal screw-to-lip clearance and 2 mm nut overlap below the front lip. Orient the flat bearing face towards the rail. Actual nut tolerances and chamfers affect contact. Replace the short end guides and custom key pocket with two long guide sections separated by 13.4 mm, leaving 0.4 mm nominal nut clearance while blocking rotation. Feed the preassembled stop from a rail end. No custom metal fabrication required.

Independent CadQuery 2.8 check against the actual 22-body STEP from artifact 16883394898: revised parts valid, all nominal intersections clear, 95 conservative longitudinal sweep pairs clear. Nut lift 0..0.35 mm clear; 0.36 mm produces 0.26 mm³ front-lip interference. Nut rotation by 3° produces 0.04549 mm³ guide interference. Nominal envelope volumes: stop 37139.578562834, nut 755.233878706, screw 4423.362456254 mm³. Actual threads, purchased hardware, printed fit and load/slip tests remain open. The earlier split-rail contract passed full CI 49552923682. Retain four installed edit checks and separate TEST review before DEV.

## Actual square-nut export and left joint seating — 2026-12-15

Exact head c1e4cfd3 passed both full CAD variants, including four installed parameter changes, in CI 49554963247 (92.64 s CAD build and verification / 105.65 s total pipeline). TEST publication 49555458799 and deployment 49555808697 succeeded. Actual export artifact 16886256302: all 22 installed and three standalone solids valid. The three standalone stop parts match the independent CadQuery construction and corresponding installed parts with zero positive-volume Boolean difference in both directions. All 231 installed body pairs clear. The actual nut can lift 0.35 mm; 0.36 mm produces 0.26 mm³ front-lip interference. A conservative 800 mm approach/travel envelope (including the left rail entry and all three fixed mounts) clears all 19 fixed solids for each of five sections. The nominal flat nut bearing area is 26 mm²; a real chamfered nut may have a smaller bearing face. No torque or load rating is inferred. DIN 557 M8 nominal maximum width and height are 13 and 6.5 mm; actual width and height may be smaller (https://www.fasteners.eu/standards/din/557/). Purchase and measure the actual nut before selecting print clearances.

The left internal coupler had a 0.75 mm gap to the inner back web. Move it 0.75 mm toward the back web, locating it from the sheet thickness and half the coupler depth, so bolt tightening does not have to bend the sheet to close the gap. Independent actual-STEP witness: the moved part clears all other parts, and an additional 0.01 mm movement produces 10.21856 mm³ interference with each rail. Retain the 120 × 12 × 20 mm bar and existing standard hole stations. Standard ISO 7380-1 button-head M8 × 25 and M6 × 25 screw candidates, inserted from the outer channel, with washers and nuts on the inside, have clear cylindrical shank/head and conservative nut/washer envelopes. Maximum M8 head Ø14 × 4.4 mm and M6 Ø10.5 × 3.3 mm fit within the 15 mm opening and 4.75 mm recess (dimensions: https://fullerfasteners.com/tech/iso-7380-1-specifications-hex-socket-button-head-screws/). M8 head has only 0.35 mm nominal recess; tolerances, actual driver access, assembly order and bolt purchase still require review. Do not model threads or add fastener BOM entries until the hardware is selected. Verify the new web seating datum at every root edit. No DEV merge requested.

## Refresh on current DEV

Change 0179 parked the acrylic owner on DEV a04ca45c844418729e5fb5a64514e672c2b2bcec. Refresh this review branch on that revision; retain both numbered change records and keep the acrylic owner disabled. No model geometry or acceptance thresholds change during the refresh. Re-run both MFT owners at the refreshed head, including the coupler seating check. No DEV integration without maintainer review.

## Lower rail fastener access — 2026-12-15

The refreshed coupler candidate passed full CAD CI 49557997862. Check the actual side-mount hardware before requesting acceptance. A standard 27×18 rail sliding nut is available in an M8, 21×14×4 mm envelope (Koňařík item 31227108, https://konarik.cz/en/produkt/slide-nut-for-fixing-rail-slide-nut-for-fixing-rail-st/). A flat nut seated behind both lips intersects the full-width 2.5 mm locating ridge by 90.636483 mm³ at each mount. Tightening that arrangement would load the projecting PETG ridge instead of seating the nut against both steel lips. Do not remove the close-fitting register height.

Relieve an 18 mm central section of the ridge, widening to 23 mm at its inner face with 45° transitions. Retain the full 12 mm web, two ribs, 14.5 mm register height and 2.5 mm projection at both ends. The nut can now seat directly against the inside of both lips; a provisional M8×20 bolt and 16×1.6 mm washer have space. Insert the channel nuts before closing the rail ends. Actual nut shape, bolt thread engagement, washer tolerance, installation sequence, print fit and torque remain [TO CONFIRM]. No hardware BOM is added yet.

Independent CadQuery reconstruction of the unrelieved hook matched all three exported hooks from artifact 16886256302 exactly, with zero directional Boolean difference. The revised 18/20 mm thickness states are valid single solids, volumes 49251.009160456 / 50673.729160456 mm³. All three revised brackets, the 21×14×4 mm nut envelope, M8×20 screw envelope and washer clear the retained assembly at nominal position. At ±0.25 mm vertical displacement the register clears the lower rail; at ±0.26 mm it intersects by 0.384375 mm³. Thus the intended 0.5 mm total geometric play is preserved. The right relief transition grows at 45° in the intended +X print direction. This is a geometric envelope assessment, not an actual fastener fit or slicer qualification. Re-run both MFT owners, unchanged tolerances, no DEV merge before review.

## Printed left rail coupler — 2026-12-15

The maintainer clarified that the left rail joint must be a printed part, not a custom steel bar. Use PETG, retaining the 120 mm length, 12 mm depth, back-web bearing datum and four existing bolt positions. Increase the vertical width from 20 to 24 mm to locate the two sections in their 24.5 mm internal straight span. Bevel the two web-side corners by 1.5 mm to clear the folded radii and the two outside corners by 0.8 mm. Print on the broad rail-facing back surface, with all four through-holes parallel to the build direction. Use ordinary metal bolts, washers and nuts; do not rely on printed threads. The earlier M8/M6×25 candidates must be checked with the actual washer and nut stack. In particular, a washer under an M8 head may need to be fed into the channel from an end. The printed part is a locating and joining aid; physical stiffness, creep and joint load limits are not certified.

Independent CadQuery 2.8 check using the actual seated-coupler STEP from artifact 16886749923: the revised body is one valid closed solid with volume 32030.232928727 mm³, zero positive-volume intersections with all 21 other installed bodies, and 0.5 mm total nominal vertical play (±0.25 mm clear; ±0.26 mm produces 5.826 mm³ interference with each rail). Back-web location and fastener axes remain unchanged. Exact independent section area is 12×24−1.5²−0.8² mm²; subtract four cylindrical through-holes. Retain all assembly checks and verify PETG material, revised bounds and volume. Prior rear-nut-relief candidate passed full CAD CI 49558771490. No DEV merge before review.

## Publication recovery and coupler washer seats — 2026-12-15

The printed PETG coupler candidate 7e7ef73c passed full CAD CI 49560174006 (64.14 s CAD build and verification, 77.87 s total pipeline). Change 0180 restored the durable DEV inventory at 6679c8adc0e88834d1f5715a46752497e8ab9f80. Permanent ordinary and independent DEV checks passed. TEST publication 49560562361 attempt 2 succeeded; Pages 49565647318 succeeded and both model pages identify source 7e7ef73c. Refresh the MFT review branch on current DEV, preserving the disabled acrylic owner and the CI correction.

The actual exported coupler cross-section clears both full rail lengths in a conservative continuous axial insertion sweep. All four provisional M8/M6×25 screw, head, inner washer and nut envelopes clear the installed assembly. However, the screw heads bear directly on PETG. Add 2 mm deep pockets on the exposed coupler face for ISO 7089 plain washers (M8: 16×8.4×1.6 mm; M6: 12×6.4×1.6 mm; thickness range 1.4–1.8 mm). Pocket diameters are 16.4 and 12.4 mm, leaving 10 mm of material beneath each pocket. Fit the outer M8 washers into their pockets before sliding the coupler into the rails; their 16 mm diameter exceeds the 15 mm opening. Orient the rail opening upward during assembly so the washers stay seated. The remaining metal fasteners install through the channel and from the inner web side. Standard reference: https://normtorial.com/washers/iso-7089-din-125/ . No change to rail lengths, fixing axes or back-web datum.

Independent actual STEP cut check: revised volume 31066.046727413 mm³; valid single solid, no positive-volume intersections with the 21 retained components. All four hardware stacks clear at 1.4, 1.6 and 1.8 mm washer thickness. Nominal M8 head recess 0.75 mm (minimum 0.55 mm at 1.8 mm washer thickness); M6 nominal 1.85 mm. Remaining nominal screw protrusion after the inner nut at 1.8 mm washer thickness is 3.65 mm M8 / 5.15 mm M6. Nominal PETG bearing area changes from 97.19 to 144.32 mm² at M8 and 53.41 to 78.89 mm² at M6. This is a geometric area comparison, not a strength rating. Verify the four pockets and volume at all edits. Print on the broad back-web face as before; actual hardware, driver access, tolerance, PETG creep and print support remain open. No MFT DEV merge before review.

Consolidate the current verification specification so obsolete shoe, rail and bracket dimensions are not presented as active requirements. Retain historical candidate evidence in this change record and existing reference records; do not reduce any checks.

### Washer seat CAD evidence and review cameras

The washer-seat candidate cf4ed89b passed both full CAD variants in CI 49566515418. Its report records 74.49 s CAD build and verification and 90.29 s total pipeline. Independent actual STEP from artifact 16894270007: 22 valid closed solids, all 231 unordered pairs clear (31 kernel intersections after bounding-box rejection). The printed coupler volume is 31066.046727413 mm³; zero Boolean difference in both directions against the independent chamfered section with four bores and four pockets. TEST staging 49567000402 succeeded.

The prior left-joint screenshot looked along the rail instead of facing the seam. Use the same perpendicular yaw as the existing side view and add a close-up of the coupler in its stored exploded position. These changes affect presentation only. Verify both snapshot names and their actual images; do not alter physical geometry, tolerances or the assembly's stored offsets.

A DIN 557 M8 nut supplier (Böllhoff, https://eshop-hu.boellhoff.com/out/media/pdf/DIN_557_Stahl_5_gv___en.pdf) lists 12.57–13 mm across flats and 5.92–6.5 mm height, with minimum bearing-face diameter 11.5 mm. The 13.4 mm guide slot therefore has 0.4–0.83 mm nominal total side clearance, corresponding to about 1.8–3.9 degrees of ideal square rotation before guide contact. At the existing 10.5 mm screw datum and 6 mm front lip, an ideal 11.5 mm bearing circle has just 1.25 mm overlap and approximately 6.1 mm² cap area, versus 26 mm² for the full nominal square face. These are geometric bounds, not guaranteed actual bearing areas. Use the unchamfered bearing face against the lip and test real hardware before tightening to a specified load. No stop geometry changed in this revision.


## Straight supported left rail joint — 2026-12-15

The maintainer rejected the floating internal joiner and accepted a straight
version of the corner support. Replace it with one 120 mm long PETG
bracket. Its 5 mm wall seats against the outside of both steel back webs;
its 6 mm foot extends beneath the complete 18 mm rail depth. The rail
underside rests at Z=-27 mm and the bracket bottom matches the corner
feet at Z=-33 mm. Retain the two 259.5 mm rails, their standard patterns,
the four existing fixing axes and all other assembly members.

The external wall leaves the C-channel free of printed material. Use
four clearance profiles with round lower sections and 45 degree roofs,
8.5 mm at ±47 mm and 6.6 mm at ±22 mm, with 0.8 mm bevels on the exposed
long section corners. Print flat on the foot. The previous internal
joiner and its independent reference remain historical evidence.
Candidate M8 × 20 and M6 × 16 bolts, washers and nuts replace the former
25 mm hardware; actual driver access and thread engagement remain open.

| Requirement | Independent check |
| --- | --- |
| J1: both rails seat on the bracket foot and back-web datum | At nominal and four root edits: foot datum Z=-27, web datum X=-384.5, bracket bounds (-402.5,-60,-33)..(-379.5,60,0) mm; no overlap |
| J2: four fastening axes stay aligned with the standard rail openings | Check arc axes at ±47 and ±22 mm, local Z=19.5 mm, radii 4.25 and 3.3 mm |
| J3: one support replaces the internal joiner without changing inventory | 22 closed bodies, existing placement/ownership/volume/edit and exploded-view checks; expected bracket volume 31634.697790 mm³ |
| J4: review the supported joint | Generate the assembled and exploded detail views and update the prototype instructions on TEST |

Local independent CadQuery reconstruction of the straight section and
four peaked cuts gives a valid single solid, area 271.72 mm² before holes,
volume 31634.697790227 mm³ and the specified bounds. The independent
unperforated folded rail section has zero positive-volume interference
with the bracket. Moving the bracket 0.01 mm into the web or upward into
the rail produces 24.8142 and 15.9576 mm³ interference respectively over
120 mm. This establishes nominal contact in a local section, not actual
assembly clearance or physical fit. The full assembly CI, actual export,
slicer and prototype tests are separate. No DEV merge before review.

### Supported joint verification correction

The first full run 49574798338 generated both variants and passed their
nominal geometry contracts. The installed model recorded four edits but
failed the final model test. Inspection of the historical reference
selection found that it still excluded the former 31066.046727 mm³
internal joiner by volume, instead of selecting the six components that
actually own historical references. Select those six checked occurrence
paths explicitly. The retained seven-body reference, former left rail
profile, current geometry contract, edit checks, interference and
comparison tolerances remain unchanged. No geometry change is needed.

Local hardware check on the independent perforated rail section and
supported joint: all four candidate hardware stacks clear at washer
thicknesses 1.4, 1.6 and 1.8 mm. With 1.8 mm washers, the heads are
10.55 mm (M8) and 11.65 mm (M6) recessed relative to the channel's
outer face, with nominal screw protrusion beyond the nut of 3.65 and
1.15 mm. This excludes real wrench access, thread runout and tolerances.
An analytical 165-layer screen at 0.2 mm, using a 0.201 mm previous-layer
expansion, found no unsupported area in the foot-down orientation.
The actual slicer and printed prototype are still required.

### Actual supported joint export and camera correction

Independent inspection of actual STEP artifact 16897111559 from 113bbddeb:
22 valid solids, 231 unordered pairs without positive-volume interference
(52 kernel intersections after bounding-box rejection). The new bracket
matches the independent reference in both Boolean directions with zero
difference. Moving it 0.01 mm into the back webs gives 11.576898 mm³
interference with each rail; 0.01 mm upwards gives 7.978778 mm³ with each
rail. All eight installed hardware stack extremes (four positions at
1.4 and 1.8 mm washers) clear the actual 22 solids. Conservative outer
axial driver and inner ring-wrench envelopes also clear the actual
geometry. Actual tool motion, fastener dimensions, friction and strength
are not qualified. The four recorded edit checks and exploded restoration
passed before the historical reference selection failure.

The assembled front and inboard images show the common foot and four
fixing stations. The exploded close-up is partly hidden by the worktop.
Move its camera back to the outside of the assembly (yaw 1.2). Keep
all physical geometry and stored exploded movements unchanged.


## Rear fence end restraint — 2026-12-15

The supported left joint is published at 81f79270; full CI 49575972735
passed. The maintainer accepted continued model development. Preserve the
left support and the three rear hooks. Actual STEP artifact 16898781488
shows that the fence and its stop can move together by -10, -1, +1 and
+10 mm along X with zero positive-volume interference against the other
18 solids. The hooks do not establish an axial datum.

Add a reversible pair of mirrored PETG end keepers on the rear lower rail.
Each uses an 8 mm mounting plate, a 22 mm wide lower fixing and one M8
sliding nut. The mounting axes are 50 mm inward from the fence ends.
The 5 mm end tabs extend 4 mm onto the rear end face with 0.25 mm nominal
clearance per end. The front stop channel stays clear. Fit and remove
the keepers from behind; no new holes in the MDF or custom steel parts.
Print on the broad outside face, with the bolt hole vertical.

| Requirement | Verification |
| --- | --- |
| E1: retain current geometry, add two mirrored closed parts | Nominal and four root edits: 24 solids, all existing checks, independent keeper bounds and volumes, distinct definitions, bore axes, restored exploded view |
| E2: limit axial motion relative to fixed keepers | Independent actual STEP test: ±0.25 mm clear, ±0.26 mm positive end-tab contact; no unintended overlaps |
| E3: keep stop travel and assembly possible | Conservative continuous sweep clears the tabs; sampled rear approach 0..40 mm clears the current assembly; provisional M8 hardware envelopes clear |
| E4: review before integration | Publish both end details and current assembly on TEST; no DEV merge before review |

Independent local CadQuery study against the exact 22-body STEP:
each keeper is one valid closed solid, volume 17617.799862 mm³ at
18 mm thickness. The 20 mm worktop state adds 706 mm³ per keeper.
Both candidates have zero positive-volume interference with the existing
assembly. Moving the fence 0.26 mm longitudinally gives 0.165087 mm³
interference with the corresponding tab; at ±1 mm the overlap is
12.381531 mm³. The complete conservative front-stop sweep clears both
keepers, including the knob whose rear limit is Y=273 mm; the keeper
starts at Y=273.5 mm. Nine sampled rear insertion offsets from 0 to
40 mm clear the assembly. Provisional M8 × 20 bolt, 16 mm washer and
21 × 14 × 4 mm sliding-nut envelopes clear at both positions. The
keepers themselves rely on friction at the lower rail; no positive
lock against lower-rail slip or physical load rating is claimed.

### Square-nut bearing alternative (not adopted)

A small-series ISO 7092 M8 washer is 14.57..15 mm OD, 8.4..8.62 mm bore
and 1.4..1.8 mm thick (https://www.fasteners.eu/en/standards/ISO/7092/).
It could distribute the clamp load over a wider face than a chamfered
DIN 557 nut. Independent local actual-STEP study added a 15.8 mm wide
upper guide pocket, 9.5 mm deep guides and M8 × 20 screw. The centered
washer has 25.16 mm² theoretical lip contact; the minimum-diameter
washer with 0.31 mm rear offset has 18.77 mm², compared with about
6.1 mm² for the minimum DIN 557 bearing circle. The modeled stop is
valid, and the rear washer insertion samples and nominal travel clear.
However, combining 0.25 mm screw clearance and 0.31 mm washer-bore
clearance can move the washer 0.56 mm rearwards and interfere with a
rear hook by 0.136446 mm³. Do not adopt this unqualified option or
reduce the existing hook wall to make it fit. Keep the approved square
nut and 16 mm screw in this review candidate. Actual nut bearing,
clamping force and physical slip remain open.


### End keeper registration and edited volume correction

The first end-keeper candidate 736bdb17 generated all 24 solids and passed
the nominal assembly contracts in CI 49578845483. The third edit failed:
the expected volume expression used 706 mm³ per mm, but the independent
18/20 mm sections differ by 706 mm³ over 2 mm. Correct the slope to
353 mm³ per mm without changing the existing tolerance.

Add the same lower rail register principle as the rear hooks to both end
keepers, rather than relying on one mounting bolt to locate their rotation.
Two 3 mm wide tabs have 14.5 mm height, 2.5 mm engagement and 0.6 mm
lead-in bevels. A 16 mm central relief leaves the sliding nut clear.
Independent local CadQuery study against the actual 81f79270 assembly:
both parts are valid, volume 17833.139862 mm³ at 18 mm thickness and
18539.139862 mm³ at 20 mm. Both tabs and all retained parts clear at
nominal placement. Vertical movement ±0.25 mm is clear; ±0.26 mm
interferes with the lower steel rail by 0.075 mm³. Rotation about the bolt
axis by ±1° clears and ±2° produces 0.578818 mm³ interference with the
lower rail. This is a geometric rotation bound, not a loaded-slip test.
The 14 mm wide nut envelope remains clear. Print on the outside plate
face: the tabs and end lug lie within the earlier plate footprint.
Repeat full assembly verification and actual export checks.


## One-metre fence with a low capped end — 2026-12-15

| Item | Value |
| --- | --- |
| Status | Review candidate: full CI passed with equivalent developed blank; physical approval open |
| Decision | Maintainer, 16:01 CET |
| Issue | #488, PR #489 |
| Baseline | 79266b38, full CI 49579486034 |
| Dependency | CBPF S159, SolidCraft 0.61.0 |

The 700 mm fence stops before the saw guide. The maintainer wants to use a
standard 1000 mm rail and continue its reference face beneath the guide.
Cut the last 200 mm to 6 mm steel height and fit one taped PETG cap.
The first 800 mm stays at the original 18 mm height.

| ID | Requirement | Independent verification |
| --- | --- | --- |
| F1 | Use one standard 1000 mm rail, 40 original web openings. Leave 800 mm high and trim the final 200 mm to 6 mm. | Verify bounds, all 40 opening axes, two heights and independent volume 70359.787392 mm³. |
| F2 | One 250 mm PETG cap, 50 mm internal insertion and 200 mm visible length, 8 mm finished height. The front face is flush with the steel. Allow 0.3 mm for double-sided tape above the bottom web. | Check all bounds, independent volume 39212.5 mm³, zero positive-volume interference and 50 mm insertion. |
| F3 | Keep guide width 184.2 mm and horizontal position unchanged. Shift the fence left 84 mm so the 200 mm low section spans the guide. | High-to-low shoulder X=313.5, guide X=321.9..506.1, fence end X=513.5. Margins 8.4 and 7.4 mm. |
| F4 | Keep the three original hooks and sliding stop. Adapt the two existing end keepers to the left overhang and the high-to-low shoulder. | Check all 25 parts, independent keeper geometry, 0.25 mm end gaps, complete interference and all four existing root edits. |
| F5 | Review the guide in a raised pose representing an 8.5 mm support/workpiece height, with 0.5 mm clearance above the cap. | Check guide placement and original independent guide profile at their distinct heights. Actual workpiece, saw blade path and support are not qualified. |

The cap is one solid. Its 21.6 mm wide base sits 0.3 mm above the
1.25 mm steel web. The 24.1 mm wide upper tongue leaves 0.4 mm total
nominal clearance inside the 24.5 mm internal straight span. The wide
200 mm cover reaches the original 27 mm external width. The cover
underside is at 6.1 mm, leaving 0.1 mm above the cut edge; the exposed
top edges have 0.4 mm bevels. Print top-down. Use thin double-sided
tape on the flat web beside the perforations; actual compressed tape
thickness, preparation and application sequence are [TO CONFIRM].
Do not use the cap as a sacrificial saw strip: steel remains below it.
The guide review pose does not establish a safe cutting path.

Keep the four support rails, the left rail joint, corner sets, seam
supports, bench dog, three rear hooks and stop geometry unchanged.
The left keeper retains its mounting axis at X=-352.5 and reaches
134 mm leftward to the new rail end. The right keeper mounts at
X=263.5 and has an elevated contact tab starting 8.25 mm above the
table, to clear the cap. Their clamping strength remains unqualified.

Independent local CadQuery study against the exact 24-body baseline
STEP (artifact 16897954205): rotate and translate the existing 1000 mm
support rail to the fence datum, trim it with a rectangular cut, and
reconstruct the cap and both keepers independently. The trimmed rail,
cap, left/right keepers and lifted guide are valid single solids and
clear the 20 retained solids and each other at nominal placement.
Keeper volumes at 18 mm worktop thickness: 31945.139862 and
16601.889862 mm³; at 20 mm: 33323.139862 and 17307.889862 mm³.
This is a local design study, not a CBPF build or physical test.

Source plan: reuse the existing folded sheet stock with an explicit
create-time finish enum. The S159 component decorator, Rectangle2D,
fold and sheet-history contracts were read. Change 0261 documents
direct post-fold sketch cuts; the pinned is_direct_sheet_cut accepts
this unpatterned rectangular extrusion. Preserve standard stock as
the default and verify its ordinary and short-length cases. Build the
cap from its two connected sections. Update the independent assembly
contract and retain original profile comparisons at the original and
raised guide poses. Publish the exact review candidate on TEST.
Rollback: return to 79266b38 through a normal reviewed revert; no DEV
merge before review. No physical cutting or purchasing approval.


### Keep steel inside the guide's right edge

Maintainer correction: the fence must not extend past the guide on the
right, where the saw cuts. Preserve the 1000/800/200 mm steel dimensions
and 250/50 mm taped cap. Set a provisional 5 mm setback relative to the
modeled right guide edge, not the actual saw blade. This supersedes F3's
previous 8.4 and 7.4 mm margins and 84 mm overhang.

| Datum | Revised value |
| --- | ---: |
| Steel and cap right end X | 501.1 mm |
| Guide right edge X | 506.1 mm |
| Steel shoulder X | 301.1 mm |
| Guide left edge X | 321.9 mm |
| Left overhang | 96.4 mm |
| Left keeper reach | 146.4 mm |
| Right keeper axis X | 251.1 mm |

Independent CadQuery reconstruction using the actual 79266b38 assembly STEP
confirmed all five changed solids valid and clear of each other and the
20 retained solids. Steel and cap volumes remain 70359.787392 and
39212.5 mm³. Left keeper volume is 34028.339862 mm³ at 18 mm and
35505.539862 mm³ at 20 mm. Right keeper volumes are unchanged.
Both end gaps remain 0.25 mm: ±0.26 mm fence displacement gives positive
interference at the corresponding contact tab. Confirmed 5 mm setback
for steel and cap relative to the modeled guide edge. The real saw blade,
splinterguard, rail position and tolerance stack remain unqualified.

### Build blocker

Refreshed the feature branch against DEV 36534a11, retaining Change 0182
and its release-package code without modification. CI 49590586656 on
6dc6d88f built standard rail stock, its short qualification, the stop and
the completed support models, but the Simple MFT model failed to execute.
SolidCraft 0.61.0 rejects the direct post-fold trim with
"not supported yet at a slant, on a roll or across a bend".
The pinned CBPF sheet-metal contract permits the direct sketch cut; the
specific formed-bend case is a backend limitation. Track it in CBPF #413.
Do not present the revised source as a successful CAD build. The previous
verified assembly remains the accepted reference; no DEV merge.


### Developed blank alternative — review only

The corrected right setback did not change the SolidCraft refusal. CI
49591529821 failed on the same post-fold cut. Before stopping model
development, test a physically equivalent developed sheet geometry.
For the final 200 mm, omit the material beyond the neutral-axis allowance
of the lower bend plus its 3.5 mm straight wall. The half-width is
inner fold centre + half bend allowance + 3.5 mm = 17.248893572 mm.
The first 800 mm uses the original full developed width. The existing
hole patterns and four folds are unchanged. The outer folds cover only
the full-width region; the two lower bends continue to the free end.

This uses the documented S159 Sketch.sheet_metal, Path2D and Shape.fold
contracts (including their executable examples), not a new Forge API.
It changes the CAD construction order, not the real manufacturing
instruction to trim a standard formed rail. Do not describe the new
history as a qualified post-fold cut. The original backend limitation
remains open in #413. Require the exact existing independent reference
volume, all 40 openings, complete 25-body checks and comparison with
the actual formed-stock-cut STEP. If the alternate geometry does not
match or the partial-length outer folds are rejected, stop and retain
the blocker; no relaxed acceptance. The standard rail remains unchanged.

Refreshed the feature branch against DEV 3f23873a (Change 0183) only
because the concurrent release work changed build.yml and blocked the
review PR. Preserve the release implementation and plan, keep the MFT
TEST build selection, and do not integrate this candidate into DEV.


### Developed blank result and installation evidence

The alternative developed blank built successfully in exact CI 49597875685
at c6b4fb82. All seven affected variants passed full verification, including
the standard rail's 28 edits, short rail, corner/support parts, stop,
corner assembly and four Simple MFT root edits. CAD build and verification
83.66 s; total pipeline 98.46 s. Actual export artifact 16909145105.
The actual fence is a single closed 70359.787392 mm³ sheet. Every one of
the 25 exported solids matched the independently constructed stock-cut
assembly in both Boolean directions with zero measured difference.
The 300 unordered pairs had zero positive-volume interference. No
design dimensions or geometry acceptance limits changed. The actual
post-form trim still fails on SolidCraft 0.61.0 (#413); the developed
blank is a valid alternative CAD construction, not a new manufacturing
instruction. This also keeps the standard stock finish unchanged.

The actual exported STEP was used for 15 sampled cap insertion offsets,
with the guide removed, and 17 stop centers over a nominal 740 mm travel
range. No positive-volume interference was found. Two 3 mm × 200 mm tape
lanes in the open lower web leave the 50 mm tongue free; nominal bonding
area 1200 mm². The geometric study supports inserting with 0.15 mm lift,
then seating the cap. The nominal one-axis vertical fit limits are
0.20..0.55 mm tape thickness; 0.19 mm intersects the steel and 0.56 mm
intersects the shoulder keeper. Nominal lateral fit is ±0.20 mm;
±0.21 mm produces steel interference. These are rigid geometry limits
with other dimensions fixed, not combined manufacturing tolerances or
a qualified adhesive procedure. Keep the 0.3 mm nominal tape allowance.
Actual tape, print fit, cutting clearance and physical strength remain
open. Do not cut through the steel.

The original cap detail camera obscured the cap behind the guide.
Adjust the two detail cameras to show the assembled rear and exploded
cap from behind. No physical occurrence or design geometry is changed.
The independent reference script retains the actual export comparison
and installation checks. Matching by the already specified 0.05 mm³
volume limit accommodates STEP numerical differences for existing
chamfered bodies; the Boolean comparison limit is unchanged.


### Remove both end keepers — maintainer decision 2026-12-15 17:26 UTC

The maintainer prefers the simpler fence with three existing rear hooks
and no additional longitudinal end restraints. The two optional printed
end keepers are removed from the model, BOM, installation instructions,
stored exploded view and detail images. The 1000 mm rail, 800/200 mm
height split, 250 mm cap, 50 mm tongue, 5 mm nominal right setback and
all other physical components and poses remain unchanged.

This supersedes E1/E2 and the keeper portion of F4; retain the historical
results above. The revised contract requires 23 valid closed solids and
253 clear unordered pairs, with all retained components matching the
78cdbb5a qualified geometry and placements. Retain all independent
reference checks, four root edits and exploded restoration. The separate
0.5 mm longitudinal end-play limit no longer applies. The 0.5 mm
vertical locator play of the three rear hooks remains unchanged.
The cap insertion, tape contact and stop travel checks remain; the
upper cap clearance witness now uses the guide rather than the removed
shoulder keeper. No additional restraint is modeled.

The hooks provide crosswise capture but no positive axial end stop.
Longitudinal slip at their upper and lower connections is an open
physical acceptance item; the fence must not move towards the blade.
Do not infer safe retention from nominal interference or clearance.
The 5 mm setback is relative to the modeled guide edge only, not a
verified blade clearance. No DEV merge before visual review.


### Public design story

The maintainer requested a concise explanation rather than a technical
information dump. The public page now follows the worktop, rail support,
rear fence and stop, then the low capped end. Model metadata and the
gallery follow the same narrative; nine selected views remain visible,
while the other generated technical views are retained in the build.
Move the detailed parts list, provisional hardware, assembly instructions
and prototype checks to model-owned verify/prototype-notes.md. Preserve
the full verification specification. The presentation revision does not
change any CAD geometry, acceptance criteria or site infrastructure.
