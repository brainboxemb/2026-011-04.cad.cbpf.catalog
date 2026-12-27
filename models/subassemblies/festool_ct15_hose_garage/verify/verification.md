# CT 15 recessed rotary latch — verification

The lower orange dog turns 90 degrees in the horizontal plane. The orange top actuator turns with the dog through a square key. A separate green rotary interlock enters the notch of the orange actuator. Open the green interlock first, then turn the orange actuator to release the lower dog. The top controls are flush with the frame top at Z=48 mm. The centre grip is not used as a contact surface.

## Trial geometry

| Feature | Value |
| --- | --- |
| Open frame | 415 × 290 × 8 mm; opening 365 × 250 mm |
| Local arms | 64 × 104 mm; end at Y=±21 mm |
| Dog axes | X=-6, Y=41 and X=-108, Y=-41 |
| Lower dog | 14 × 32 × 6 mm, R5; local Y=-6 to +26 mm |
| Dog shaft | Ø8 mm; 6 mm square key; Ø8.4 floor bore |
| Upper control | 30 × 18 mm overall, 4 mm thick; 6.2 mm square keyway |
| Interlock axis | 12 mm sideways and 20 mm outward from dog axis |
| Interlock | 4 mm thick; Ø5 pivot, Ø5.4 bore |
| Detent provision | Ø2.5 plunger bore; two Ø2.8 × 0.8 mm seats |
| Pocket | 49 × 46 × 4 mm; 4 mm floor thickness |

The dog spans Y=35–67 mm when engaged. Its outward end overlaps the nominal Y=57.5 mm rim edge by 9.5 mm, with 2 mm vertical gap below the nominal lid underside (dog top Z=26.5 mm). In the released position its Y span is 34–48 mm, giving 9.5 mm clearance to the straight opening edge. The rounded opening at the actual station must be checked, as must the unmodeled underside hardware. The front station's released tongue points toward the middle in X, not toward the end of the opening. The two dog stems stay outside the middle grip. The frame arms end at |Y|=21, beyond the nominal |Y|=12 grip boundary.

## Independent motion study

The actuator and interlock outlines are independent planar polygons of areas 347.25 and 180.55 mm². The fixed stop occupies local X=-17 to -10, Y=5.5 to 10 mm. A polygon intersection calculation sampled 901 poses at 0.1-degree steps:
- Interlock opening with the dog closed: zero sampled intersection area.
- Dog opening after the interlock is open: zero sampled intersection with the interlock or fixed stop; minimum sampled gap to interlock 0.514 mm.
- Incorrect attempt to close the interlock with the dog fully open: 9.075 mm² nominal intersection, so the tongue cannot enter the closed position.
- With the interlock closed, a 3-degree attempted positive dog rotation intersects it (0.0387 mm²); a 3-degree negative turn intersects the fixed stop (0.2948 mm²). There is small nominal angular play, not a zero-backlash lock.

These are section checks, not native joint/force tests. The green paddle itself is not yet retained against axial removal or accidental rotation. The modeled detent seats do not constitute an installed spring detent. A captive axle/fastener, detent selection, a deliberate open stop for the dog, actual rim contact/preload, and strength require further design.

## Native CAD checks

Independent volumes:
- Frame: perimeter ring + pads + side lips + two arms, less two rectangular pockets, plus their fixed stops, less four pivot bores, four detent seats and two semicircular cord channels = 370931.89607798 mm³.
- Dog: rounded 14 × 32 profile × 6, plus Ø8 × 17.5 shaft and 6 × 6 × 4 key = 3582.88484104 mm³.
- Actuator: polygon area minus 6.2² keyway, multiplied by 4 = 1235.24000000 mm³.
- Interlock: polygon area × 4, plus Ø5 × 4 shaft, less Ø2.5 × 4 plunger bore = 781.10486225 mm³.
- Installed assemblies: ten closed solids (three unchanged vacuum bodies, frame, two dogs, two actuators and two interlocks). Frame-only mechanism view: seven solids. Quarter-turn bounds calculated independently by swapping axes and signs.

Native comparison tolerances are 0.01 mm and 0.1 mm³. Physical fit and retention are unverified. Do not lift the vacuum using the mount.
