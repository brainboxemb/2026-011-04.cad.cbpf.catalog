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

A slides into the tray's underside dovetail and contacts the cabinet side. Its 12 mm thickness is enclosed by two 6 mm B cheeks with 0.3 mm side clearance. Both B cheeks move together. B1 carries a full upper cross-wall and a continuous wall-side bridge. Two longitudinal side keys and one wide upper key slide along Z into two top-entry grooves with closed lower ends. The guide bolts retain the assembled halves. No separate housing screws are used; fixed guide bolts remain. Guide bolts are fixed to A through Ø4.5 holes at X/Z (46,-106) and (53.5,-76). Their Ø8 spacer envelopes run through identical 8.5 mm slots in B, with cap centers (46,-106) and (63.5,-36). The slots are in B, not A. The reference guide hardware has 0.3 mm axial clearance on each side and is not an actual fastener specification.

| Downward B travel | B offset X/Z | Lower bolt in B X/Z | Upper bolt in B X/Z | Width |
| ---: | --- | --- | --- | ---: |
| 0 | 0 / 0 | 46 / -106 | 53.5 / -76 | 95 |
| 20 | -5 / -20 | 51 / -86 | 58.5 / -56 | 100 |
| 40 | -10 / -40 | 56 / -66 | 63.5 / -36 | 105 |

X increases from wall to cabinet. Viewed with cabinet left, wall right, the slots slope down and right. B moving down and towards the wall increases width. A, tray and guide bolts do not move. The end centers are nominal limits; 0.25 mm radial clearance means actual hard stops are not exact at those centers.

### Full upper and side connection

- B's unrounded outline is (5,-118), (61,-118), (76,-16), (5,-16). The upper edge is 71 mm long, not shortened to fit a key. The 8 mm high upper wall follows the slope from X=76 at Z=-16 to X=74.8 at Z=-24. The 5 mm wall-side bridge extends continuously from Z=-118 to -16.
- A has a full 13 mm shelf flange, a 20 mm cabinet-side spine and a lower web with the original fixed guide centers. Its outline before fillets and the 2 mm top-right chamfer is (38,-120),(100,-120),(100,0),(8,0),(8,-13),(80,-13),(68,-64),(38,-73). The sloped spine follows the moving bridge's swept envelope and the flange sits at least 3 mm above the bridge. The continuous wall-side bridge lies to the wall side of A. These are nominal planar design checks; the complete 3D assembly still needs an independent interference check.
- Two wall-side male key segments are centered at X=8.5 and run along Z=-108..-86 and -72..-48. Their shared female groove is open at Z=-16 and stops at -108.3. The upper key has a 59 mm root spanning X=13..72 and a 60.8 mm tip; it occupies Z=-23.7..-16.3. Its matching groove opens at the top and ends at -24. All three keys engage when B2 is moved upwards from below, along Z. No transverse side pads or horizontal upper sliding rail remain. Male depth is 3 mm, tip radius 0.35 mm; female depth is 3.3 mm, tip radius 0.25 mm. Clearance is 0.3 mm per flank. The flank expansion is 0.9 mm per 3 mm depth.
- All raised walls grow directly from B1's broad face in the Y print direction. The upper end follows B's outer slope; there is no cantilever roof. Actual slicer support requirements remain open. No separate housing screws are proposed. Installed guide hardware must capture both cheeks and prevent relative sliding; test the actual fit and hardware.
- A's tapered upper and lower openings avoid both guide bores. No mounting pilots remain. A retains R2–R3 outer contour rounding and its 2 mm chamfer. B has three rounded triangular windows, R2 at the lower sloping corner, two 1 mm wall corner bevels and rounded dovetail sections. The top rail and wall contact retain their full nominal length apart from entry clearance and the bevel.
- The two side segments share one continuous female groove. The wide upper key is a distinct feature, not a pattern instance. The existing additive feature pattern limitation in the pinned library is unchanged.

### Tray attachment and print layout

- Two integral male rails on A engage grooves recessed into the adjustable tray. No screws, holes or pilots connect the tray to A. The fixed square-bracket variant is unchanged. The guide bolt envelopes remain solely for the sliding B mechanism.
- Support A's rail spans X=12..94. Its symmetric dovetail has a 7 mm root, 12 mm tip and 2.5 mm high 45-degree flanks. A 0.6 mm straight tip land gives an overall height of 3.1 mm. R0.2 tip corners leave a nominal 0.4 mm flat bed-contact land on each broad print face. Inspect its first-layer adhesion in the slicer.
- The tray has local envelope X=1..115, Y=-110..110, Z=0..10. The 220 mm length along the wall leaves the existing support centers at Y=±65. Floor 7 mm, rim 3 mm, outer R5 and rim width 2.5 mm. No underside ribs. Grooves are centered at Y=±65 and span X=1..89.5, giving assembled X=6..94.5. The 20 mm cabinet overlap stays flat. The groove matches the rail: 7.6 mm entrance, 12.6 mm maximum width at Z=2.5 and a flat roof at Z=3.4. The 0.3 mm side and top clearances are trial dimensions. The roof leaves 3.6 mm of floor material. The 12.6 mm bridge requires slicer and print verification.
- Insert each support from the wall-side edge before installing the shelf. The closed groove end has 0.5 mm clearance to the male rail. The installed wall/cabinet contacts limit withdrawal; positive retention when removed from the gap is not established.

### Independent volume calculation

Use signed polygon area and signed circular corner correction r²[cot(theta/2)−(π−theta)/2]. A's outline has R2 corners except R3 at (100,-120) and the 2 mm chamfer at (100,0); net section is 5853.73826318 mm². The R2 upper opening (86,-23),(92,-23),(92,-55),(78,-55) has area 316.32015936 mm². The R3 lower opening (68,-76),(90,-76),(90,-108),(63,-108) has area 776.05593230 mm². Extrude net area by 12 mm, subtract two Ø4.5×12 bores and add the rail area 30.93283185 mm² times 82 mm. Tray volume is outer rounded area 25058.53981634 mm² × 10 minus inner area 23429.63495408 mm² × 3, minus two grooves of area 36.59000000 mm² × 88.5 mm. Expected tray volume 173820.06330114 mm³. B's rounded outline area is 6476.39478219 mm². Its three R2.5 opening areas are 183.73801230, 226.54213050, 188.04440803 mm², with vertices (15,-106),(33,-106),(24,-84); (15,-76),(33,-76),(24,-49); (15,-44),(43,-29),(15,-29). Subtract the unchanged inclined slot area 670.05697912 mm² and extrude 6 mm. B1 adds 13018.32000000 mm³ of raised wall, 9.79883850 mm² × 46 mm for the two side keys and 179.59883850 mm² × 7.4 mm for the upper key, then subtracts 18.6 mm³ wall bevels. B2 subtracts 12.82115923 mm² × 92.3 mm side groove and 199.60115923 mm² × 8 mm upper groove, plus 6 mm³ wall bevels. The side groove starts at X≥6.1 and does not intersect the 1 mm wall corner bevel. Expected volumes: A 59291.13476278, B1 46027.57748924, B2 28461.87724317 mm³.

### Model names

The adjustable CAD definitions are `SupportA`, `HousingB1`, `CoverB2`, `Tray`, `GuideBolt` and `AdjustableShelf`. Assembly occurrences use `Support L/R`, `Housing L/R`, `Cover L/R`, `Guide L1/L2/R1/R2` and `Tray`. The fixed definitions are `FixedBracket`, `FixedTray` and `FixedShelf`. The public catalog IDs and source entry paths are retained.

### Acceptance

- Verify each part has one closed body and the complete assembly has 11 named physical bodies at each travel position. Check actual joint and A-to-B interference, including the assembly insertion path; envelope and volume checks alone do not prove this.
- Check the saved SolidCraft model for the reported hidden shelf tray. Naming it is not a visibility fix.
- Print the three parts flat, inspect the dovetail lips and groove ends in the slicer, and check retention using the actual guide hardware. Support-free printing and 2 kg load qualification are not established.
