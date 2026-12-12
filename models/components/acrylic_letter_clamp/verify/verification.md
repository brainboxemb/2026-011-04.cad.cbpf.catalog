# Acrylic Letter Clamp

The clamp holds a flat acrylic character on a 60 × 10 mm slat. Four short
hooks extend 4 mm under the wood edges. The frame is 56 mm long and each jaw
is 54 mm long. The default has three dovetails per jaw at Y −20, 0 and +20.
The 6 mm X ribs end at Y ±10, between the guide stations, and connect to four 8 mm long retaining pads. A continuous upper rail supports the guide sockets. An editable count of two retains Y ±20, with 40 mm between those keys. Each guide is one trapezoid extruded inward with a 1:10 draft (5.71 degrees), with matching clearance. The socket floor retains at least 0.5 mm above the wood top datum, and a 0.5 mm high vertical relief replaces the sharp upper edge. The letter H is rotated
90 degrees about Z and is 60 mm across the wood.

| Check | Method and expected result |
|---|---|
| AC-01 | Measure five closed solids; bounds in model.expected.yml |
| AC-02 | Independent volume: three-key frame 6504.2317862935615 mm³; each jaw 1393.3958938834535 mm³; letter 6370.832763209781 mm³ |
| AC-03 | Section: 4 mm underlap per side, 52 mm gap, wood Z0–10, frame Z−3.2 to 13 |
| AC-04 | Three keys per jaw, or two outer keys after a count edit; outer station ±20 mm; wider inner end and foot |
| AC-05 | Letter H spans X ±30, Y ±26.8854655, Z13–16; rotation 90°; inboard keys flush with Z13 |
| AC-06 | R0.2 rounds on blank and arms and opening corners; final guide edges remain open under CBPF #982 |
| AC-07 | Check zero positive-volume intersections among five components; linked jaw definition |
| AC-09 | Check minimum socket floor above the wood datum (0.5 mm), 0.5 mm vertical relief and 0.2 mm vertical key clearance. Verify section dimensions from the independent profile and draft calculation. |
| AC-08 | Two-key independent reference: frame 6759.573960712263 mm³; each jaw 1288.198063926682 mm³ |

Bounds tolerance 0.0001 mm; volume tolerance 0.05 mm³. Reference script uses
CadQuery and fontTools offline. Count, outer station, draft ratio and minimum wall are declared parameters. The floor is derived from the full cutter depth and draft ratio. Count edits from three to two and back must retain the independent assembly volumes. The default H is centered
using its baseline; other glyphs may need longitudinal adjustment and rounded
glyphs can overshoot the nominal capital height. Their actual fit is not tested.
Independent reference: both counts produce five valid solids, ten zero pairwise intersections and zero frame/jaw overlap at inward offsets 10, 8, 6, 4, 2, 1, 0.5 and 0 mm. This samples insertion and is not a continuous swept-volume proof. Snap fit, retention, actual saved edits and rounding of the new pad cut edges remain open.
