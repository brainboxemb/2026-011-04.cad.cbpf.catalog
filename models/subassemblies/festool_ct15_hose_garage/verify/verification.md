# CT 15 vertical T-Loc — verification

The owner rejected the previous flat green paddle and asked for the recognisable Systainer shape and a vertical rotation. This trial uses the supplied photos of the broad rounded front, central circular mounting and curved rear features, and the general rotary principle described in [EP2313321B1](https://patents.google.com/patent/EP2313321B1/en). The exact Thingiverse model was not accessible. No third-party CAD was imported. Dimensions and the matching rib are independent trial values, not an original spare part.

## How it works

The orange knob turns in the horizontal XY plane about Z. Its lower tongue captures the outer handle rim. The green T-Loc is mounted on a horizontal Y-axis shoulder screw, so its front turns in the vertical XZ plane. The rear curved rib enters the orange disk notch. Turn the green control 90 degrees to move the rib downward, then turn the orange control 90 degrees to remove the lower tongue from beneath the rim. Reverse the sequence to attach the carrier.

## Trial dimensions

| Feature | Value |
| --- | --- |
| T-Loc front | 36 × 27 × 4 mm; rounded corners and tapered lower lobe |
| T-Loc pivot | X=29, Y=-35, Z=-2.5 mm; axis Y |
| Rear locking rib | 17 mm centreline radius, 12 degree arc, 5 mm width, 12 mm axial depth |
| Rear hub | Ø10 × 2 mm |
| Orange disk | Ø30 × 4 mm, with a 9 × 16 mm edge notch |
| Lower tongue | 18 × 40 × 6 mm, R5; unchanged |
| Closed front top | Z=10.5 mm (0.1 above nominal rim) |
| Open front top | Z=15.5 mm (5.1 above nominal rim) |
| Lowest open rib point | Z=-20.649 mm; actual underside clearance unknown |

The green face sits inside the finger opening and has 6.5 mm nominal Y-clearance from the central grip. Its front has a recessed screw for this prototype. The original part's snap-on face cover and exact mounting hub have not been copied. The lower orange tongue retains the original 1 mm vertical gap, so this is not yet a force clamp.

## Independent geometry checks

Rounded front area from the eight straight-sided vertices and circular corner tangent areas: 731.687165 mm². The curved rib area from arc length × width plus two semicircular end caps: 37.437312 mm². The orange disk notch area from integrating the circular segment at X=9 to sqrt(225-2.5²): 35.495054 mm².

The rib section was rotated in the XZ plane in increments of 0.1 degrees, with the original handle and blue support represented by their nominal sections. Zero sampled area intersection was found with the remaining ledge, bearing block, closed orange disk outside its recess, and lower dog envelope. The open rib is below the lower dog. At Z=7.5 mm the rib reaches X≈12.26 to 17.56 mm. A projected footprint check of the rib against the disk shows overlap at attempted wrong-lock angle 90 degrees, and at -10 and +20 degrees of attempted disk rotation with the rib engaged. There is angular play before contact; it is not a zero-backlash clamp. These are conservative sampled section checks, not a full native moving-assembly test.

The native checks use independent bounds and volumes, with 0.01 mm and 0.1 mm³ comparison tolerances.

| Part | Volume (mm³) |
| --- | ---: |
| rim | 19250.00000 |
| grip | 21600.00000 |
| carrier | 14280.82128 |
| dog | 4794.61562 |
| actuator | 2518.44053 |
| lock | 3329.36889 |
| dogScrew | 117.30314 |
| lockScrew | 275.93865 |

The standalone T-Loc uses the same component as the assembly and is shown from the front and back. The two control axes are perpendicular, not parallel. A detent and physical travel stops for the green lock, fit below the real lid, clamping preload, material strength and real fasteners still need design and validation. The prototype is not load-qualified. Do not lift the vacuum using the mount.
