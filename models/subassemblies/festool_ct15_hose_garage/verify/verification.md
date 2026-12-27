# Festool CT 15 open mounting frame — verification

The frame surrounds the outer housing. It has no crossbars over the lid or central grip. Two local arms reach the outside of the raised handle surround from opposite perimeter rails. Their jaws turn outward under the outer edge of the finger openings, not under the middle grip.

## Nominal design dimensions

| Feature | Trial value |
| --- | --- |
| Outside frame | 415 × 290 × 8 mm, R15 |
| Single opening | 365 × 250 mm, R12 |
| Local latch arms | 48 × 64 mm, terminating at Y=±61 mm |
| Pivot centres | X=-97, Y=+66 and X=+4, Y=-66; Z=56 mm |
| Jaw width and axle | 30 mm; Ø8 mm axle with 8 mm thick cheeks |
| Locked toe | Y=+65 or -65 mm; shoulder Z=27 mm |
| Nominal outer opening edge | Y=±57.5 mm |
| Nominal underside of lid | Z=28.5 mm |
| Opening rotation | 35 degrees |
| Cord paths | X=34 and 70 mm |

The 7.5 mm nominal toe overlap is with the lid's outer handle rim. There is 1.5 mm vertical clearance: this is a geometry and retention study, not a preload clamp. The original lid release occupies X=-75 to -15 mm near Y=-98 mm. The front arm occupies X=-20 to +28 mm, so the extreme 5 mm of the front arm overlaps the latch's bounding box in plan. The arm is above the latch, but access is not yet demonstrated; this overlap must be eliminated or reviewed before approval. The cord grooves start at X=29 mm, outside the local arm's X extent.

## Motion and closing stop

The nominal positive-Y jaw section is extruded 30 mm across X. Its pivot lies at Y=66 mm. Its outermost retaining toe is at Y=65 mm locked, and the rim edge is at Y=57.5 mm. Thus an upward pull on the frame, producing a downward reaction on the toe, tends to close the jaw against the stop on the arm. This does not prevent opening when unloaded; a detent or equivalent retention and actual preload still need design.

The 35-degree release swings the toe inward and raises the lever. No separate pull pin is required in this trial. The actual ribbed underside and available access must be measured.

An independent polygon/rectangle clipping calculation sampled the section at 0.1 degree increments. Against the nominal surround (Y=57.5–67.5, Z=28.5–38.9), adjacent lid (Y=67.5–120, Z=28.5–34.4), grip (Y=0–12, Z=29.9–38.9), and arm (Y=61–125, Z=40–48), the maximum sampled intersection area was 0 mm². The minimum positive-Y extent was approximately 24.3 mm, at least 12 mm from the central grip in plan. This is an analytical section study, not a native full-assembly interference check. The real underside may differ substantially.

## Numerical CAD checks

Independent volumes:
- Frame: outer rounded rectangle minus inner rounded rectangle, multiplied by 8; add four pads, four lips, two arms and four cheeks; subtract four Ø8.2 bores and two semicircular cord channels over 40 mm of rail = 342612.23386572 mm³.
- Jaw: 943.5 mm² profile area less Ø8.2 bore area, multiplied by 30 = 26720.69482479 mm³.
- Axle: Ø8 × 47 shaft and two Ø12 × 3 heads = 3041.06168867 mm³.
- Assembly: eight closed solids (three unchanged vacuum bodies, frame, two jaws, two axles); rotated bounds calculated from the 14 independent section vertices.

The native checks use 0.01 mm linear and 0.1 mm³ volume comparison tolerances. The frame is not strength-qualified. The grip section, actual outer rim thickness, screw/axle retention, cord access, lever detent, and pressure mechanism must be verified before use. Do not lift the vacuum using the mount.
