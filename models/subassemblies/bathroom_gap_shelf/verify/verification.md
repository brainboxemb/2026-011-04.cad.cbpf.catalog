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

A is fixed to the tray and cabinet side. Its 12 mm thickness is enclosed by two 6 mm B cheeks with 0.3 mm side clearance. Both B cheeks move together. The wall-side bridge and open-ended dovetail join the halves into a rigid housing; two independent direct screws retain the dovetail. Guide bolts are fixed to A through Ø4.5 holes at X/Z (42,-87) and (49.5,-57). Their Ø8 spacer envelopes run through identical 8.5 mm slots in B, with cap centers (42,-87) and (59.5,-17). The slots are in B, not A. The reference guide hardware has 0.3 mm axial clearance on each side and is not an actual fastener specification.

| Downward B travel | B offset X/Z | Lower bolt in B X/Z | Upper bolt in B X/Z | Width |
| ---: | --- | --- | --- | ---: |
| 0 | 0 / 0 | 42 / -87 | 49.5 / -57 | 95 |
| 20 | -5 / -20 | 47 / -67 | 54.5 / -37 | 100 |
| 40 | -10 / -40 | 52 / -47 | 59.5 / -17 | 105 |

X increases from wall to cabinet. Viewed with cabinet left, wall right, the slots slope down and right. B moving down and towards the wall increases width. A, tray and guide bolts do not move. The end centers are nominal limits; 0.25 mm radial clearance means actual hard stops are not exact at those centers.

B1's 5 mm wall runs along X=5..10 over the 93 mm cheek height and bridges 12.6 mm. At raised B, A's left edge at Z=-9 is X=10.775, leaving 0.775 mm clearance, increasing as B lowers. Local fastening pads reach X=22 over Z=-96..-84 and -76..-64; A's minimum X in those regions is at least 27.73 mm when raised. The male dovetail has root/tip widths 2.5/4.5 mm, depth 3 mm; B2 groove widths 3.1/5.3 mm and depth 3.3 mm. Two Ø2.8×10 direct screw pilots in B1 and Ø4 holes in B2 are centered X=17, Z=-90/-70. Proposed 3.5×16 mm screws are not modeled; check actual fit. Install B1 beside A, slide B2 onto B1 from below, then install housing screws and the fixed guide hardware.

Independent volumes: A = (92+55)/2×120×12 minus two Ø2.8×10 pilots and two Ø4.5×12 guide bores. Base B = (71+56)/2×93×6 minus slot area [8.5×sqrt(17.5²+70²)+π×4.25²]×6. B1 adds 5×12.6×93 bridge, two 12×12×12.6 pads, and (2.5+4.5)/2×3×93 key, then subtracts two Ø2.8×10 pilots. B2 subtracts (3.1+5.3)/2×3.3×93 groove and two Ø4×6 holes. Guide reference volume = π×(2²×12+4²×2×6.3+6²×5). All volumes and placements are independently specified in expected YAML.

Check actual print orientation, dovetail fit, assembly path, full stroke, guide hardware, retention, contact pads and progressive 2 kg loading. Geometry alone does not establish self-locking or a load rating. Do not load before physical qualification.
