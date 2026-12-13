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

The three downward teeth mate with top-open sockets at Y -20, 0 and +20.
The visible joint lies in YZ, with insertion along X. Each socket is 4.8 mm
wide at the Z15 mouth and 9.44 mm wide at the Z9.2 floor. The corresponding
tooth is 4.32 mm wide at the neck and 8.8 mm wide at the Z9.4 foot.
The nominal inner-face and floor clearances are 0.2 mm. The lateral
clearance per side at equal elevations is 0.24 mm by default. The editable
`dovetail_side_clearance_mm` changes only the male neck and foot widths. The outer faces of both
parts are flush; there is no wall over the dovetails. The 54 mm retaining
lip is at Z16.2–18.2 with 2 mm letter overlap. Nominal assembled width is
74.4 mm. Both printed parts receive one final R0.2 round on every edge.

| Check | Method and expected result |
|---|---|
| TD-01 | Five closed solids, linked jaws, same wood and letter; bounds in `variants/transverse_dovetail.expected.yml`. |
| TD-02 | Independent nominal frame 9853.75038528328 mm³ and each jaw 1468.0529150151315 mm³. |
| TD-03 | Edit extension 4→5→4 mm; at 5 mm frame 10501.905712696544 mm³, each jaw 1701.7103105896058 mm³, width 76.4 mm; save and reopen both states. |
| TD-04 | Edit radius 0.2→0.15→0.2 mm; at 0.15 frame 9858.239500205764 mm³ and each jaw 1469.550322932635 mm³; save and reopen both states. |
| TD-05 | At all specified states zero positive-volume intersections. Eight insertion positions at X offsets 10, 6, 4, 3, 2, 1, 0.5 and 0 mm. The swept envelope must contain the rounded jaw and have zero intersection with fixed components. |
| TD-06 | With the jaw inserted, a direct upward 1 mm displacement must intersect the frame by more than 0.01 mm³, confirming the geometric undercut. This is not a mechanical load test. |
| TD-07 | At 4 mm extension and R0.2, edit flank clearance 0.24→0.16→0.32→0.24 mm and save/reopen each state. Each jaw volume at 0.16 mm is 1480.456115 mm³; at 0.32 mm it is 1455.649715 mm³. Frame, wood, letter, placement bounds and linked jaws remain unchanged. Apply TD-05 and TD-06 to both additional independent reference states. |

Independent reference: `reference/transverse_dovetail_reference.py` (CadQuery 2.8.0).
Bounds tolerance 0.0001 mm; volume tolerance 0.05 mm³. The five
specified configurations are checked; no unrestricted parameter range
is claimed. Outward removal along X remains possible. Printed fit,
mechanical loads, wear and locking remain open.
