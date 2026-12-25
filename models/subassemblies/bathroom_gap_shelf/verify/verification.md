# Bathroom Gap Shelf — verification specification

The shelf uses two identical patterned brackets and a separate printed tray.
The wall is X=0 and the vanity top Z=0. The nominal gap is 100 mm.
The brackets remain inside the gap; only the tray overlaps the vanity
by 20 mm. Lower cabinet-side clearance is 1 mm and lower wall relief
is 3 mm. Four direct screws join the tray to the brackets without inserts.

## Independent nominal CAD expectations

- Brackets: closed solids with 99 × 18 × 100 mm envelopes, X=0–99,
  Z=-100–0. Four 34 × 34 mm R4 openings have an 8 mm central cross,
  a 14 mm top border and 10 mm bottom border. Two Ø2.8 × 10 mm screw
  pilots at X=30 and 72, Y=0, start at Z=0 and retain 4 mm of material
  below the pilot.
- Tray: 119 × 180 mm, X=1–120. R5 external corners, 4 mm floor,
  3 mm raised perimeter rim of width 2.5 mm. Four Ø4 mm through holes
  with Ø7.5 mm 90° countersinks start at Z=4, at X=30 and 72, Y=±65.
- Four underside ribs: each 3 × 111 × 5 mm below the floor, from
  Y=-55.5 to +55.5. Centers X=12, 37.333333, 62.666667 and 88.
  Their ends clear the bracket faces by 0.5 mm. The ribs stay within
  the gap (X≤89.5) and do not touch the vanity overlap (X≥100).
  The full tray envelope is X=1–120, Y=-90–90, Z=-5–7.
- Assembly: three separate closed bodies, bracket centers at Y=±65.
  Tray underside and bracket tops meet at Z=0. The 20 mm vanity seat
  is flat at Z=0. No wall, vanity or fastener geometry is included.

Bracket volume: subtract four rounded rectangular openings from
(96×100 + 3×12) mm², extrude 18 mm and subtract two Ø2.8 × 10 mm
cylinders. The nominal opening area is 34²−(4−π)×4². Tray volume:
outer rounded rectangle (119 × 180, R5) extruded 7 mm minus the
inner rectangle (114 × 175, R2.5) extruded 3 mm, minus four
countersunk holes and plus four 3 × 111 × 5 mm external ribs.
For the countersinks subtract the Ø4 cylinder below a 1.75 mm
frustum between radii 2 and 3.75 mm. The rib attachment overlap
inside the floor adds no external volume. CAD limits are 0.01 mm
and 0.1 mm³; these are not print tolerances.

Edit gap to 110 mm: opening width becomes 39 mm while height stays
34 mm. Top web remains 14 mm, screw centers become X=32.5 and 79.5,
tray width becomes 129 mm and rib pitch increases. Edit rim to 5 mm
and rib depth to 7 mm; check the resulting separate envelopes and
volumes and restore nominal. No change may consume the vanity seat
or bracket seats. The valid parameter range is not yet qualified.

## Physical acceptance and remaining checks

- Inspect the openings, pilots, countersinks, rim, ribs and screw
  alignment, and verify save/reopen and relevant edited states.
  Envelope and volume alone do not prove these interfaces.
- Confirm actual gap, vanity edge overhang, available drop and contact
  fit. Check that the tray itself rests on the vanity without rocking.
- Trial corrosion-resistant 3.5 × 12 mm countersunk self-tapping or
  plastic-thread-forming screws, nominally 8 mm engagement in the
  10 mm pilots. Confirm actual screw head and pilot fit on a sample.
- Print both brackets flat on their XZ faces. PETG is the trial material.
  The tray ribs require slicer assessment of bridging and supports;
  support-free printing is not yet established. Assess layer adhesion,
  screw retention, deflection, creep and water exposure.
- Incrementally test the fitted shelf to 2 kg, including eccentric
  and sustained loading. Agree numerical deflection and dwell limits
  before acceptance; inspect slip, rotation, marks and damage.

No load rating is established. Keep the owner outside permanent builds until accepted.

## Adjustable housing — experimental alternative

A is fixed to the tray and cabinet side. Its 12 mm thickness is enclosed by two 6 mm B cheeks with 0.3 mm side clearance. Both B cheeks move together. The wall-side bridge carries two rounded dovetail segments. The cover has a bottom-entry groove with a blind upper end and a trial snap detent. No separate housing screws are used; fixed guide bolts remain. Guide bolts are fixed to A through Ø4.5 holes at X/Z (42,-87) and (49.5,-57). Their Ø8 spacer envelopes run through identical 8.5 mm slots in B, with cap centers (42,-87) and (59.5,-17). The slots are in B, not A. The reference guide hardware has 0.3 mm axial clearance on each side and is not an actual fastener specification.

| Downward B travel | B offset X/Z | Lower bolt in B X/Z | Upper bolt in B X/Z | Width |
| ---: | --- | --- | --- | ---: |
| 0 | 0 / 0 | 42 / -87 | 49.5 / -57 | 95 |
| 20 | -5 / -20 | 47 / -67 | 54.5 / -37 | 100 |
| 40 | -10 / -40 | 52 / -47 | 59.5 / -17 | 105 |

X increases from wall to cabinet. Viewed with cabinet left, wall right, the slots slope down and right. B moving down and towards the wall increases width. A, tray and guide bolts do not move. The end centers are nominal limits; 0.25 mm radial clearance means actual hard stops are not exact at those centers.

### Housing and open pattern

- B1's wall spans X=5..10, height 93 mm and depth 12.6 mm. It clears A by at least 0.775 mm at the raised state. The detent pad spans X=10..23 and Z=-96..-84, outside the swept central plate.
- Male dovetail root/tip widths 2.4/4.2 mm, depth 3 mm, tip radius 0.35 mm. The two segments run from Z=-92 to -52 and -42 to -20. Their common center X=8.8. The female groove has widths 3.0/4.8, depth 3.3 and corner radius 0.25. It enters at Z=-102 and stops at -19.7. The upper segment is a second engagement near the top; there is no cross-bridge over A's swept region.
- The trial snap bump is a spherical cap R3, height 0.3 mm, on the low pad at X/Z (19,-90). The matching R3.3 pocket is 0.6 mm deep. A blind stop alone does not prevent reverse sliding. The detent and installed guide bolts must be checked for retention and relative motion. No screw-free lock has been physically established.
- A has three R3 windows: vertices (23,-16),(49,-16),(35,-43); (63,-16),(90,-16),(90,-53); (63,-58),(90,-58),(90,-108),(57,-108). Both B cheeks have two R2.5 triangular windows: (15,-76),(33,-76),(24,-49) and (15,-41),(38,-16),(15,-16). The cutouts do not enter the guide slots, wall bridge or detent pad.

### Independent volume calculation

For a rounded convex polygon, subtract r²[cot(theta/2)−(π−theta)/2] at each vertex from its sharp polygon area. The three A openings remove 331.907744, 473.463960, 1492.145197 mm²; multiply by 12 mm. The two B windows remove 226.542131, 270.617697 mm²; multiply by 6 mm. The rounded male cross-sectional area above the mating plane is 9.79883850 mm² over 62 mm. The female area is 12.82115923 mm² over 82.3 mm. The added low pad area is 13×12 mm² over 12.6 mm. Spherical cap volume is πh²(R−h/3). All independent nominal volumes and existing travel placements are recorded in expected YAML.

### Print and assembly acceptance

- Print A and the two B parts flat on their broad faces, B1 with the wall up and B2 with the groove up. Male flanks expand 0.9 mm per 3 mm height; female groove flanks have the same shallow expansion with clearance. Inspect the rounded tips and blind-end bridge in a slicer. Support-free printing is an objective, not yet established.
- Slide B2 down over the two aligned key segments from above. Verify the actual insertion path, snap retention, release force, and absence of relative B1/B2 movement. A perpendicular upper dovetail is excluded because it would need a different insertion direction or occupy the moving plate's swept space.
- Check actual guide hardware, clearances throughout the stroke, contact pads, printed strength and progressive 2 kg loading. Geometry alone does not establish self-locking or a load rating. Do not load before physical qualification.
