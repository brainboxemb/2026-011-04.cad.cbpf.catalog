# Acrylic Letter Clamp

The clamp holds a flat acrylic character on a 60 × 10 mm slat. Four short
hooks extend 4 mm under the wood edges. The frame is 56 mm long and each jaw
is 54 mm long. The default has three dovetails per jaw at Y −20, 0 and +20.
The 6 mm X ribs end at Y ±10, between the guide stations, and connect to four 8 mm long retaining pads. A continuous upper rail supports the guide sockets. An editable count of two retains Y ±20, with 40 mm between those keys. Each guide starts with a straight inward extrusion. A 1:10 outward Draft (5.71 degrees) affects only the two socket flanks and the four male flank/neck faces; the horizontal cap planes stay fixed. The socket opens down to the wooden slat without a printed floor over the wood. A 0.5 mm high vertical land replaces the sharp upper edge. The male key has a matching straight neck, and its bottom is flat at Z10.2 along the entire insertion depth. The letter H is rotated
90 degrees about Z and is 60 mm across the wood.

| Check | Method and expected result |
|---|---|
| AC-01 | Measure five closed solids; bounds in model.expected.yml |
| AC-02 | Independent volume: three-key frame 5930.500476294751 mm³; each jaw 1638.5942976330045 mm³; letter 6370.832763209781 mm³ |
| AC-03 | Section: 4 mm underlap per side, 52 mm gap, wood Z0–10, frame Z−3.2 to 13 |
| AC-04 | Three keys per jaw, or two outer keys after a count edit; outer station ±20 mm; wider inner end and foot |
| AC-05 | Letter H spans X ±30, Y ±26.8854655, Z13–16; rotation 90°; inboard keys flush with Z13 |
| AC-06 | R0.2 rounds on blank and arms and opening corners; final guide edges remain open under CBPF #982 |
| AC-07 | Check zero positive-volume intersections among five components; linked jaw definition |
| AC-09 | Check that the socket opens at the wood datum, the upper vertical land is 0.5 mm and the male neck clears the socket by at least 0.2 mm per side and the key underside is uniformly 0.2 mm above the wood. Verify section dimensions from the independent profile and draft calculation. |
| AC-08 | Two-key independent reference: frame 6377.086420708442 mm³; each jaw 1451.6636664247958 mm³ |
| AC-10 | With three keys, change draft ratio to 0.11 and restore 0.1. Frame 5909.660464837353 mm³; each jaw 1646.3655769015022 mm³ at 0.11. All five bounds, closure, links and zero interference remain unchanged. Save and reopen after both edits. |
| AC-11 | With three keys, change the upper land to 0.6 mm and restore 0.5 mm. Frame 5927.46962673877 mm³; each jaw 1637.701380362638 mm³ at 0.6 mm. Retain the same bounds, closure, links and zero interference; save and reopen after both edits. |

Bounds tolerance 0.0001 mm; volume tolerance 0.05 mm³. Reference script uses
CadQuery and fontTools offline. Count, outer station, draft ratio and upper land height are declared parameters. The socket cut starts at Z9.9 and stays at that level. The male underside stays parallel to the wood at Z10.2 without a separate bottom trim. Count edits from three to two and back must retain the independent assembly volumes. The default H is centered
using its baseline; other glyphs may need longitudinal adjustment and rounded
glyphs can overshoot the nominal capital height. Their actual fit is not tested.
Independent reference: both nominal count states and the two additional edited states produce five valid solids, ten zero pairwise intersections and zero frame/jaw overlap at inward offsets 10, 8, 6, 4, 2, 1, 0.5 and 0 mm. This samples insertion and is not a continuous swept-volume proof. Snap fit, retention, parameter combinations beyond the stated cases and rounding of the new pad cut edges remain open.

## Side Dovetail variant

One continuous guide runs along each outside rail. The frame is 56 mm long
and 74.4 mm wide; the two 54 mm jaws span 80.8 mm across the slat. Each
rail extends 4 mm beyond the original frame and rises 2 mm above the Z13
acrylic support. The groove has a 3 mm depth, 4.8 mm root height and 2.8 mm
mouth height, centered at Z11. Its root is at X ±34.2. Nominal material
above and below the groove root is 1.6 mm before edge rounds. The lip
underside stays at Z16.2. The frame and each jaw receive one final
all-edge R0.2 fillet.

| Check | Method and expected result |
|---|---|
| SD-01 | Measure five closed single solids, the same wood and letter references, two linked jaws and all placement bounds in `variants/side_dovetail.expected.yml`. Frame Z−3.2 to 15, jaw Z8.944151844011227 to 18.2 at R0.2. |
| SD-02 | Independent volume at rail extension 4 mm, R0.2: frame 9568.360122086493 mm³; each jaw 2891.225982716869 mm³. |
| SD-03 | Edit extension to 5 mm and restore 4 mm. At 5 mm frame width 76.4 mm, total jaw width 82.8 mm; frame 10464.291449507655 mm³; each jaw 2999.191646422977 mm³. Save and reopen after both edits. |
| SD-04 | With 4 mm extension, edit radius to 0.15 mm and restore 0.2 mm. At 0.15 mm frame 9572.717879222082 mm³, each jaw 2892.611621971813 mm³, jaw Z minimum 8.924780549675086. Save and reopen after both edits. |
| SD-05 | Verify no positive-volume intersections between the five components at every specified state. Bounds tolerance 0.0001 mm; volume tolerance 0.05 mm³. |
| SD-06 | Independent insertion check: at offsets 56, 48, 40, 32, 24, 16, 8, 1 and 0 mm along Y, the moving jaw clears the frame, wood, letter and opposite jaw. Also bound the complete continuous sweep with an extrusion of the rounded longitudinal profile. The actual rounded jaw must be contained in that envelope; the swept envelope must have zero overlap with fixed components. |

Reference: `reference/side_dovetail_reference.py` (CadQuery 2.8.0 and
fontTools). The permitted checked configurations are 4 and 5 mm extension
at R0.2, and 4 mm extension at R0.15. No unrestricted parameter range is
claimed. Extension 2 mm opens the raised root through the lower stock;
extension 3 mm places it at the rounded rail shoulder. Radius 0.25 mm
introduces a positive frame/wood intersection. These are diagnostic
states, not accepted dimensions. Actual snap fit, longitudinal locking,
mechanical loads, wear and printed tolerances remain open.


## Vertical Side Dovetail variant

Three integral downward teeth mate with top-open sockets at Y -20, 0 and +20.
The visible joint lies in YZ, with insertion along X. Each socket is 4.8 mm
wide at the Z13.5 mouth and 11.76 mm wide at the Z4.8 floor. The corresponding
tooth is 4.32 mm wide at Z13.5 and 11.12 mm wide at its Z5 foot.
The nominal wood-to-tail and floor clearances are 0.2 mm. The editable
`dovetail_side_clearance_mm` changes the male widths; default horizontal
clearance per flank is 0.24 mm. The jaw is a continuous L-section:
its underside is Z13.7, 0.2 mm above the rail, and its inner wall at X30.2
overlaps the acrylic edge from Z13.7 to Z16. The lip is Z16.2–18.2
with 2 mm letter overlap. The socket and tooth use the full 5 mm side-wall thickness, open to the wood-facing plane at X30.2. The inner grip ramp is omitted in this variant. The tooth ends at half the wood thickness. Between the lower hooks, the wall extends down to Z1.8, leaving a nominal 3.0 mm web below the socket. The outer face is X ±35.2 from the lower hooks to the jaw, with no
step or cover over the exposed dovetails. Nominal assembled width is 70.4 mm. All printed parts receive one final R0.2 round on every edge.

The base consists of two hooked side rails and a separate X-shaped bridge above the wood. Each end of the bridge has two XY dovetails with vertical walls. The bridge lies at Z10–13 and has a constant outline through its thickness. The rails stay fixed around the wood while the bridge is lowered vertically into the four sockets. The letter and both jaws are installed afterwards. The bare bridge can be lifted out. With the letter H and both jaws fixed in their nominal XY positions, the letter limits upward bridge motion and the jaws allow 0.2 mm nominal letter lift. This is directional geometric retention, not an independent vertical rail lock. The outside YZ dovetails remain integral to the jaws.

| Check | Method and expected result |
|---|---|
| TD-01 | Seven closed solids, linked rails and jaws, separate bridge, same wood and letter; bounds in `variants/transverse_dovetail.expected.yml`. |
| TD-02 | Independent nominal each rail 3579.168831 mm³, bridge 2231.298010 mm³ and each jaw 2446.095401 mm³. |
| TD-03 | Edit side wall 5→6→5 mm; at 6 mm each rail 4098.228974 mm³, each jaw 2888.465065 mm³, width 72.4 mm; save and reopen both states. |
| TD-04 | Edit radius 0.2→0.15→0.2 mm; at 0.15 each rail 3581.434936 mm³, bridge 2233.503351 mm³ and each jaw 2447.629682 mm³; save and reopen both states. |
| TD-05 | At all specified states zero positive-volume intersections. Eight insertion positions at X offsets 10, 6, 4, 3, 2, 1, 0.5 and 0 mm. The unextended union of two section prisms and a lip box must contain the rounded jaw. Extending each prism and the box by 10 mm along X must have zero intersection with fixed components. |
| TD-06 | At +1 mm jaw Z displacement the frame must intersect it by more than 0.01 mm³, demonstrating geometric capture. |
| TD-07 | Edit flank clearance 0.24→0.16→0.32→0.24 mm and save/reopen each state. Each jaw volume at 0.16/0.32 mm is 2466.975401/2425.215401 mm³. Rails, bridge, wood, letter and jaw bounds remain unchanged. |
| TD-08 | With the jaws fixed in place, independently translate the acrylic by ±1 mm along X and +1 mm along Z. It must intersect the corresponding jaw(s) by more than 0.01 mm³ at each checked state. |
| TD-09 | At a hook station, the lower hook, rail and jaw exterior are all on X ±35.2 mm (±36.2 mm after the 6 mm wall edit), excluding the R0.2 or R0.15 edge rounds and the 0.2 mm joint seam. Inspect the generated end view for absence of the previous 4 mm shoulder. |
| TD-10 | The male dovetail foot reaches Z5, female floor Z4.8, and the intervening lower relief ends at Z1.8. Preserve 3.0 mm nominal floor web and the 0.2 mm floor clearance. Inspect the side view. |
| TD-11 | With the letter absent and both rails fixed around the wood, bound the fully rounded bridge by its constant section with vertical edge rounds. Extend this envelope 10 mm along Z; it must contain the initial and raised bridge and have zero positive-volume intersection with both rails and wood (1e-7 mm³). Check eight Z positions as well. A direct 1 mm outward displacement of either rail must intersect the bridge by more than 0.01 mm³. The bare bridge must clear both rails at +1 mm Z. At +1 mm Z the bridge must intersect the installed H by more than 0.01 mm³. At +0.2 mm Z the H must clear the jaws; at +0.21 mm Z it must intersect each jaw by more than 0.01 mm³. The bridge must clear the remaining parts at +0.2 mm Z. These checks hold the letter and jaws in their nominal XY positions. |
| TD-12 | Verify the three sockets are open to the wood-facing plane at X30.2 and the corresponding teeth span the entire side wall. Retain the nominal 0.2 mm gap to the wood. Inspect the part on its X-facing printing surface. |

Independent reference: `reference/transverse_dovetail_reference.py` (CadQuery 2.8.0).
Bounds tolerance 0.0001 mm; volume tolerance 0.05 mm³. The five specified
configurations are checked. Geometric capture is not clamping force.
Outward jaw removal along X and sliding of the letter along Y remain open.
Physical fit, loads, wear and locking remain unverified.
