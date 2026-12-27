# CT 15 rotary latch study — verification

This study deliberately shows only one mechanism and a short section of the handle, not the whole mounting frame. The previous pair of tiny controls on a broad frame arm was rejected. The grey outer rim and middle grip are simplified from the existing reference. The middle grip is not used for attachment.

## How to operate it

1. Turn the green paddle away from the orange knob.
2. Turn the orange knob through 90 degrees. Its keyed shaft turns the broad lower tongue under or away from the outer rim.
3. When the orange knob is in the retaining position, turn the green paddle back so its tongue enters the notch. The green paddle blocks rotation of the orange knob.

The blue stepped carrier sits over the outer rim. Its two pivot seats are lowered into the finger opening. Both control tops are level with the nominal raised handle surround, at local Z=10.4 mm; the blue mounting flange rises only 4 mm above it. The original lid and frame are not modified.

## Trial dimensions

| Feature | Value |
| --- | --- |
| Lower tongue | 18 × 40 × 6 mm, R5, 11 mm offset from shaft |
| Orange knob | Ø30 × 4 mm, with swept notch |
| Green T-shaped paddle | 36 × 26 × 4 mm overall |
| Shaft / key | Ø10 mm shaft, 7 mm square × 1.5 mm key |
| Pivot positions | X=0 and 32 mm; Y=-19.5 mm |
| Carrier | 68 mm wide, ledge extends 27 mm into opening |
| Closed tongue | 11.5 mm nominal overlap under the outer rim; 1 mm vertical gap |
| Released tongue | 10.5 mm nominal clearance from rim in plan |
| Fasteners | Recessed core/shoulder screw envelopes; no modeled threads |

The gap is deliberate for the geometry trial; it is not a clamping preload. A detent and end stops are not yet designed. The green paddle can block the orange knob, but it does not yet have a validated means of preventing its own unintended rotation.

## Independent geometry and motion checks

A separate Shapely calculation sampled both rotation sequences at 0.1-degree increments, using the specified nominal profiles rather than CAD measurements.

- Green opening with orange closed: zero sampled intersection, minimum clearance 0.349 mm.
- Orange opening with green open: zero sampled intersection, minimum clearance 4.0 mm.
- Attempted green closing with orange released: 46.062 mm² interference at the closed endpoint.
- Attempted orange rotations of -10 and +10 degrees with green closed: 9.609 and 0.734 mm² overlap, respectively. The interface has angular play.
- Green sweep reaches Y=-42.765 mm at its innermost point; nominal middle grip edge is at Y=-45.5 mm. Minimum nominal separation 2.735 mm.
- Lower dog stays below the rim underside and its released plan envelope clears the rim. Actual rounded corners and internal ribs are not represented in this sample.

These are planar calculations on a simplified section, not full 3D assembly motion or force tests.

## Native checks

The four views use the same eight solids: grey rim and grip, blue carrier, orange lower dog and knob, green paddle, two fastener envelopes. Expected bounds and volumes are derived from the explicit dimensions, circle/polygon areas, and 90-degree coordinate transformations. The exploded view changes only the vertical placement. Volumes (mm³):

| Part | Volume |
| --- | ---: |
| rim | 19250.00000 |
| grip | 21600.00000 |
| carrier | 13554.42482 |
| dog | 4794.61562 |
| actuator | 2362.17019 |
| lock | 2196.76718 |
| dogScrew | 117.30314 |
| lockScrew | 198.96963 |

The orange disk area after the swept notch is 632.29571 mm² (independent planar calculation); the green polygon area is 589.5 mm². The other bodies use elementary rectangular, rounded rectangular and circular sections. Numerical comparison tolerances: 0.01 mm and 0.1 mm³.

Before integrating into a new perimeter frame, review the mechanism, measure the real opening and underside, then design the detent, end stops, contact preload and fastener retention. No physical strength or fit claim. Do not lift the vacuum using the mount.
