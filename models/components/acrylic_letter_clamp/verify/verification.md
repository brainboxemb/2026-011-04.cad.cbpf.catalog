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

The second variant uses one continuous side guide per side. The frame width is 74.4 mm and the assembled jaw width is 80.8 mm. The independent geometry checks five closed solids, the same wood and character dimensions, zero pairwise intersections and longitudinal insertion at nine offsets. The side-specific expected YAML checks rail extension 4 → 5 → 4 mm and saved reopening, with the same dimensional and volume limits. Side jaws remain sharp in this first review; neither longitudinal retention nor printed fit is proven.


### Raised side rails
The initial flat rail passed SolidCraft CI 49148859393: both variants, all eight declared edits and eight reopens. Its groove leaves only 0.6 mm above and below the root. Raise the side rail by 2 mm outside the wood and move the guide center from Z10 to Z11. The top support stays at Z13; the overall jaw height and width do not change. Nominal root wall becomes 1.6 mm above and below (before edge rounds). Independent CadQuery 2.8.0 reference passed five closed solids, ten zero pairwise intersections and nine insertion samples for extension 4 and 5 mm. Frame volumes 9576.470008485096 and 10472.401335900107 mm³; each jaw 2894.4 and 3002.4 mm³ respectively. Frame top Z15, jaw bottom Z8.866666666666667. Existing tolerances unchanged. This is not a strength verification; longitudinal locking and physical fit remain open.

### Rounded side jaw
The side jaw uses the same 0.2 mm fillet parameter as the frame. Apply a single all-edge fillet after the straight extrusion. At 4 mm rail extension, independent CadQuery geometry gives 2891.225982716869 mm³ per jaw; at 5 mm, 2999.191646422977 mm³. The rounded bottom bound is Z8.944151844011227 in both states. All other nominal bounds, component links, fit limits and frame volumes remain unchanged. The independent computation verified the rounded jaw with the unchanged frame at both widths. The full frame R0.2 target remains open; the remaining cut edges are not silently accepted as rounded.

### Final frame fillet candidate
Keep the frame stock and all cut edges sharp until the last operation, then apply R0.2 to every edge. The side jaw already uses one final all-edge fillet. The nominal frame volumes are 9568.360122086493 mm³ at 4 mm rail extension and 10464.291449507655 mm³ at 5 mm. The independent 0.15 mm radius edit at 4 mm gives frame 9572.717879222082 mm³ and each jaw 2892.611621971813 mm³, jaw Z minimum 8.924780549675086. The 0.25 mm diagnostic gives a positive frame/wood intersection (0.009314654008704194 mm³) and is not accepted. No arbitrary radius range is established. Use the same dimensional and volume limits and saved-edit checks; restore the original 0.2 mm. The top-guide model remains unchanged with its separate incomplete edge-rounding requirement.