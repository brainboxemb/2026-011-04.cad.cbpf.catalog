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

A is fixed to the tray and cabinet side. Its 12 mm thickness is enclosed by two 6 mm B cheeks with 0.3 mm side clearance. Both B cheeks move together. B1 carries a top cross-wall and two side pads with rounded horizontal dovetails. The three matching grooves enter from the wall side and have closed ends. The guide bolts retain the assembled halves. No separate housing screws are used; fixed guide bolts remain. Guide bolts are fixed to A through Ø4.5 holes at X/Z (46,-106) and (53.5,-76). Their Ø8 spacer envelopes run through identical 8.5 mm slots in B, with cap centers (46,-106) and (63.5,-36). The slots are in B, not A. The reference guide hardware has 0.3 mm axial clearance on each side and is not an actual fastener specification.

| Downward B travel | B offset X/Z | Lower bolt in B X/Z | Upper bolt in B X/Z | Width |
| ---: | --- | --- | --- | ---: |
| 0 | 0 / 0 | 46 / -106 | 53.5 / -76 | 95 |
| 20 | -5 / -20 | 51 / -86 | 58.5 / -56 | 100 |
| 40 | -10 / -40 | 56 / -66 | 63.5 / -36 | 105 |

X increases from wall to cabinet. Viewed with cabinet left, wall right, the slots slope down and right. B moving down and towards the wall increases width. A, tray and guide bolts do not move. The end centers are nominal limits; 0.25 mm radial clearance means actual hard stops are not exact at those centers.

### Top connection and print direction

- B's horizontal upper edge extends from X=5 to 28 at Z=-9. A raised wall spans that entire edge and carries a rounded dovetail from X=5.5 to 27.7. The cabinet-facing shoulder slopes down to X=74, Z=-32.958333; it is not an unsupported roof. The shorter horizontal edge preserves A's original shelf screw positions. Connecting across the old 71 mm top would collide with A during travel.
- B extends down to Z=-118. Its lower right corner is rounded R2. The clipped diagonal shoulder retains maximum X=75. The two guide centers are moved down and towards the cabinet to maintain material around the slot. The 95–105 mm width range, 40 mm vertical travel and guide inclination remain unchanged.
- The upper wall spans X=5..28, Z=-17..-9; side pads span X=10..15 at Z=-90/-55 with height 8 mm. All walls grow directly from the broad face in the Y print direction. The three key sections retain their 2.4/4.2 mm root/tip widths, 3 mm depth and R0.35 tips. Female sections retain 3.0/4.8 mm widths, 3.3 mm depth and R0.25 tips.
- The former snap bump is omitted. After the guide bolts are installed, both matching inclined slots prevent horizontal separation of the two dovetail halves beyond their clearance. Actual retention is not yet demonstrated.
- A retains the previous contour, windows, screw pilots and chamfer. The two guide bores and the two shelf pilots use native linear feature patterns. The general additive dovetail join is not a supported pattern source at the pinned revision; the three distinct joins are explicit. The final bodies carry functional names, including Shelf tray instead of Body18.

### Independent volume calculation

A retains its previous independent volume of 72378.12629285 mm³ because both relocated guide bores remain completely inside the solid. B outline vertices: (5,-118),(61,-118),(75,-39.6),(74,-32.958333333333),(28,-9),(5,-9). Subtract the R2 corner correction at (61,-118). The resulting area is 6502.31835228 mm². Subtract the two rounded openings (226.54213050 and 212.95535414 mm²) and unchanged slot area (8.5×sqrt(17.5²+70²)+π×4.25²); extrude 6 mm. B1 adds 9689.4000 mm³ of raised wall/pads plus 9.79883850 mm² × 40.6 mm male key section, and subtracts 18.6 mm³ for the two outer wall bevels. B2 subtracts 12.82115923 mm² × 43 mm groove section and 6 mm³ for the wall corner bevels. No spherical detent volumes remain.

### Acceptance

- CAD: each physical part has one closed body; the full assembly contains 11 named physical bodies, including the tray, with no solid interference at the three travel positions. Verify saved design and parameter edits with the existing independent contract.
- Desktop: confirm the tray is visible after opening the native file. Naming it is not a visibility fix by itself. The previous published commands identify Body18 as the tray, not an extra body.
- Print the three parts flat, inspect the dovetail lips in the slicer, and check joint insertion and retention on a sample. Support-free printing and 2 kg load qualification are not established.
