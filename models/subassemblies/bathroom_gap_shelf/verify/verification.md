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

A is fixed to the tray and cabinet side. Its 12 mm thickness is enclosed by two 6 mm B cheeks with 0.3 mm side clearance. Both B cheeks move together. B1 carries a top cross-wall and two side pads with rounded horizontal dovetails. The three matching grooves enter from the wall side and have closed ends. A trial detent assists assembly. No separate housing screws are used; fixed guide bolts remain. Guide bolts are fixed to A through Ø4.5 holes at X/Z (42,-87) and (49.5,-57). Their Ø8 spacer envelopes run through identical 8.5 mm slots in B, with cap centers (42,-87) and (59.5,-17). The slots are in B, not A. The reference guide hardware has 0.3 mm axial clearance on each side and is not an actual fastener specification.

| Downward B travel | B offset X/Z | Lower bolt in B X/Z | Upper bolt in B X/Z | Width |
| ---: | --- | --- | --- | ---: |
| 0 | 0 / 0 | 42 / -87 | 49.5 / -57 | 95 |
| 20 | -5 / -20 | 47 / -67 | 54.5 / -37 | 100 |
| 40 | -10 / -40 | 52 / -47 | 59.5 / -17 | 105 |

X increases from wall to cabinet. Viewed with cabinet left, wall right, the slots slope down and right. B moving down and towards the wall increases width. A, tray and guide bolts do not move. The end centers are nominal limits; 0.25 mm radial clearance means actual hard stops are not exact at those centers.

### Top connection and print direction

- All three dovetails assemble horizontally along X. B2 slides from the cabinet side towards the wall. The two side pads and the upper cross-wall grow from B1's broad XZ face in the Y print direction. The upper cross-wall spans X=10..28, Z=-17..-9. Side pads span X=10..15, centered at Z=-90 and -55, height 8 mm. No unsupported roof is added.
- The upper cross-wall is a genuine cross-connection along the top edge, not another vertical key. Its male key spans X=5.5..27.7; the side keys span X=5.5..14.7. Female groove ends are X=28 and 15 respectively, providing 0.3 mm end clearance. Root/tip widths 2.4/4.2 mm, depth 3 mm and R0.35 tip corners; female 3.0/4.8, depth 3.3 and R0.25 tip corners. Male overhang expands 0.9 mm per 3 mm height, about 16.7 degrees from vertical.
- A's wall-side contour is recessed to clear the top wall throughout travel: (30,0),(30,-15),(23.5,-46),(23.5,-50),(45,-120) at nominal gap. At raised B the top wall reaches X=28 while A's left edge at Z=-17 is about 29.6 mm. At 20 mm travel the top wall reaches X=23 while A's left edge at Z=-37 is about 25.4 mm. At 40 mm travel the wall reaches X=18 while A's left edge is at least 23.5 mm. These are analytical checks, not a continuous native interference sweep.
- A retains the two shelf pilots and guide holes. Its left upper opening is resized to (39,-16),(55,-16),(37,-43). The other two openings are unchanged. Both B upper openings end at Z=-21 to leave material under the top wall. The lower openings are unchanged.
- The outer contour uses R1–R3 fillets on A and R2 on B's lower diagonal corner. A's cabinet-side top edge has a 2 mm chamfer. B's upper diagonal corner is clipped and both wall-contact corners have 1 mm bevels. Contact flats, guide slots and mounting surfaces are retained.
- The R3 spherical detent at X/Z (8,-73) projects 0.3 mm, with an R3.3 pocket in B2. Installed guide hardware limits relative movement; the detent and actual joint retention must still be physically checked.

### Independent volume calculation

Use the signed polygon area and subtract or add r²[cot(theta/2)−(π−theta)/2] at convex or concave corners respectively. A's rounded/chamfered outline is 8224.04992020 mm²; its three windows remove 184.85907721, 473.46395985, 1492.14519711 mm². Multiply net section by 12 mm and subtract two Ø2.8×10 pilots and two Ø4.5×12 bores. B's rounded/clipped outline is 5902.91523261 mm²; its two windows remove 226.54213050, 212.95535414 mm². Subtract the unchanged slot area and multiply by 6 mm. B1 adds 8681.4000 mm³ of raised wall and pads and 9.79883850 mm² of rounded key section over 40.6 mm total length, plus the 0.3 mm spherical cap. B2 subtracts 12.82115923 mm² of rounded groove area over 43 mm and the 0.6 mm pocket cap. Both wall corner bevels remove 1 mm² total section times 18.6 mm for B1 or 6 mm for B2. Nominal B maximum X is 75.67741935 mm before placement. The expected YAML retains the 95/100/105 mm states and independently calculated volumes.

### Print and assembly acceptance

- Print A, B1 and B2 flat on their broad faces, B1 with walls up and B2 with grooves up. Inspect the dovetail lips and first layers in a slicer. Do not claim support-free printing until checked.
- Place B1 beside A and slide B2 sideways onto all three keys. Install the fixed guide hardware after assembly. Check insertion, retention, full travel, and whether the two halves behave as one part.
- Verify guide hardware, physical contact and 2 kg load before use. CAD verification is not a load rating.
