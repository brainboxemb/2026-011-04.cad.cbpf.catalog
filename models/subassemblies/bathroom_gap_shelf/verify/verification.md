# Bathroom Gap Shelf — verification specification

The shelf uses two identical patterned brackets and a separate printed tray.
The wall is X=0 and the vanity top Z=0. The nominal gap is 100 mm for the fixed version and 140 mm for the adjustable version. The first specification below covers the fixed version only.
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

A slides into the tray's underside dovetail and contacts the cabinet side. Its 12 mm thickness is enclosed by two 6 mm B cheeks with 0.3 mm side clearance. Both B cheeks move together. Nominal pad projection is 1 mm per opposing face; the raw B placement is shifted +2 mm in X and its slot coordinates are shifted -2 mm in X. B1 carries a continuous wall-side bridge. Three longitudinal keys slide along Z into one top-entry groove with a closed lower end. The central top stays open to clear the original tapered A. The guide bolts retain the assembled halves. No separate housing screws are used; fixed guide bolts remain. Guide bolts are fixed to A through Ø4.5 holes at X/Z (86,-106) and (93.5,-76). Their Ø8 spacer envelopes run through identical 8.5 mm slots in B, with cap centers (84,-106) and (101.5,-36). The slots are in B, not A. The separate guide hardware uses nominal M4 × 35 mm screws, two 6.6 mm sleeves, two 1 mm washers and one locking nut per station. The 6.6 mm sleeves provide 0.3 mm inner and 0.3 mm outer axial clearance per cheek. The metal parts are simplified thread-free reference geometry.

| Downward B travel | B offset X/Z | Lower bolt in B X/Z | Upper bolt in B X/Z | Width |
| ---: | --- | --- | --- | ---: |
| 0 | 2 / 0 | 84 / -106 | 91.5 / -76 | 135 |
| 20 | -3 / -20 | 89 / -86 | 96.5 / -56 | 140 |
| 40 | -8 / -40 | 94 / -66 | 101.5 / -36 | 145 |

X increases from wall to cabinet. Viewed with cabinet left, wall right, the slots slope down and right. B moving down and towards the wall increases width. A, tray and guide bolts do not move. The end centers are nominal limits; 0.25 mm radial clearance means actual hard stops are not exact at those centers.

### Triangular support and open-top housing

- A's unrounded outline is (85,-120),(140,-120),(140,0),(8,0), a tapered wedge with a 132 mm upper seat and a straight diagonal. R2 at the left corners, R3 at the lower cabinet corner, and a 2 mm top-right chamfer. The rounded minimum X is 9.65966337 mm. The rail is 40 mm longer and both guide centers move 40 mm toward the cabinet; bore sizes and guide spacing remain unchanged.
- B's outline extends 40 mm toward the cabinet; the slot moves by the same amount and pad recesses stay in place. The two cheeks have a 111 mm top edge, but the transverse bridge across that edge is removed. The continuous wall-side bridge spans X=5..10 and Z=-118..-16. At travel 0 its installed X maximum is 12; A's nominal left edge at Z=-16 is 8+77×16/120=18.267 mm. Nominal raw clearance is 6.267 mm and increases with travel. Edge finishing does not add material to this diagonal. Actual insertion and continuous travel still need checking.
- Three equal male dovetail segments at X=8.5 run Z=-108..-86, -76..-54, -44..-22. The third joins the upper region at the wall-side corner instead of crossing A. The existing top-entry groove spans Z=-108.3..-16. The unchanged rounded profiles and 0.3 mm trial clearance apply. No extra housing screws. A full transverse top bridge is intentionally absent.
- All raised geometry grows from B1's broad face in the Y print direction. The repeated additive keys remain explicit joins because the pinned CBPF does not qualify that feature pattern. B2 retains one continuous groove. Check physical fit, guide capture and load.

### Tray attachment and print layout

- Two integral male rails on A engage grooves recessed into the adjustable tray. No screws, holes or pilots connect the tray to A. The fixed square-bracket variant is unchanged. The guide bolt envelopes remain solely for the sliding B mechanism.
- Support A's rail spans X=12..134. Its symmetric dovetail has a 7 mm root, 12 mm tip and 2.5 mm high 45-degree flanks. A 0.6 mm straight tip land gives an overall height of 3.1 mm. R0.2 tip corners leave a nominal 0.4 mm flat bed-contact land on each broad print face. Inspect its first-layer adhesion in the slicer.
- The tray has local envelope X=1..155, Y=-110..110, Z=0..10. The 220 mm length along the wall leaves the existing support centers at Y=±65. Floor 7 mm, rim 3 mm, outer R5 and rim width 2.5 mm. No underside ribs. Grooves are centered at Y=±65 and span X=1..129.5, giving assembled X=6..134.5. The 20 mm cabinet overlap stays flat. The groove matches the rail: 7.6 mm entrance, 12.6 mm maximum width at Z=2.5 and a flat roof at Z=3.4. The 0.3 mm side and top clearances are trial dimensions. The roof leaves 3.6 mm of floor material. The 12.6 mm bridge requires slicer and print verification.
- Insert each support from the wall-side edge before installing the shelf. The closed groove end has 0.5 mm clearance to the male rail. The installed wall/cabinet contacts limit withdrawal; positive retention when removed from the gap is not established.

### Pad seats and open pattern

- tesa Protect 57898, EAN 4042448885067, transparent Ø8 mm, 28 pieces. The manufacturer does not specify the thickness on its product page and does not rate the product as moisture resistant. Use dry contact surfaces; test adhesion and compression. The selected 1 mm pocket depth and nominal 1 mm exposed height are prototype design values, not verified product dimensions.
- Fifteen Ø8.4 × 1 mm blind seats: three beneath the overlap at local X=145, Y=-80,0,80; three on each A cabinet contact face at X=140, Y=0, Z=-96,-60,-24; three on each B1 wall bridge at X=5, Y=6.3, Z=-100,-68,-36. No widened contact strip is needed for Ø8 pads. Seats are cut patterns. Pads are purchased separately and not included in the STL or rigid interference contract.
- Effective gap width is raw gap width plus the two actual exposed pad heights. The nominal 135–145 mm range assumes 1 mm exposed per side. For example, 3 mm thick pads in the 1 mm pockets would yield 137–147 mm before compression. The shelf underside is raised by the exposed pad height on the vanity. Actual installed clearance, grip and load remain unqualified.
- A openings: six identical rounded rectangles 24×20 R4: three at X=118, Z=-92,-60,-28, two at X=86, Z=-60,-28, and one at X=54, Z=-28. The two repeated columns retain 8 mm between columns. B openings: six identical 16×18 R4 rectangles at X=24,56 and Z=-100,-68,-36, generated with a native rectangular cut pattern. The revised slot remains parallel to travel.

### Independent volume calculation

Relative to the qualified 100 mm baseline d034ffd, A's rounded outline grows from 8813.98012351 to 11212.84644863 mm². The new upper opening removes 466.26548246 mm². Multiply the section difference by 12 mm and add 40 mm of rail at 30.93283185 mm² cross-section. Expected A volume 104208.89154204 mm³. Each B cheek gains 40×102×6 mm³ and loses three new rounded openings, each 274.26548246 mm² through 6 mm. Expected B1 56332.33970760 mm³ and B2 48255.07645349 mm³. The tray gains 40×220×10 mm³, loses 40×215×3 mm³ for the recess, and loses 2×40×36.59 mm³ for the longer grooves. Expected tray volume 232926.61021791 mm³. Hardware and pad seat volumes remain unchanged. Hardware positions move +40 mm in X. The effective width states are 135/140/145 mm, conditional on actual pad projection. The new defaults are for this measured 140 mm gap; other nominal design widths are not qualified by these tests.

### Guide stack and independent geometry

- At each station A is 12 mm thick and each B cheek is 6 mm thick, with 0.3 mm clearance to A. Each sleeve is Ø8 outside, Ø4.3 inside, 6.6 mm long, centered at Y=±9.3 relative to A. It projects 0.3 mm outside B. The 8.5 mm slots leave 0.25 mm radial clearance. The washers are Ø12/Ø4.3 × 1 mm, centered at Y=±13.1. The M4×35 screw's under-head face is at Y=-13.6; head Ø7×4 with a nominal 3 mm hex socket 2.5 mm deep. Nut 7 mm across flats, 5 mm high, center Y=16.1. The 35 mm shaft extends 2.8 mm beyond the nut. Nominal dimensions must be compared with the purchased fasteners.
- Independent part volumes: screw 574.27543994 mm³ (shaft and head cylinders minus 3 mm hex socket); sleeve 235.90690475 mm³ and washer 98.57532349 mm³ (annular sections); nut 139.56616372 mm³ (7 mm across-flats hex minus Ø4.3 clearance bore). The nut's actual threads and nylon insert are not modeled.
- The standalone sleeve target is rotated to stand on a circular end; print eight. The assembly contains 7 printed shelf bodies plus 24 separate hardware occurrences, including eight printed sleeves. Check all placements and no unexpected solid interference at the three travel states. Check sleeve bore and fit with a physical sample, free movement after tightening, nut engagement and retention before load.

### Model names

The adjustable CAD definitions are `SupportA`, `HousingB1`, `CoverB2`, `Tray`, `GuideBolt`, `GuideSleeve`, `GuideWasher`, `GuideNut` and `AdjustableShelf`. Assembly occurrences use `Support L/R`, `Housing L/R`, `Cover L/R`, `Bolt L1/L2/R1/R2`, paired sleeve and washer occurrences, and `Nut L1/L2/R1/R2` and `Tray`. The fixed definitions are `FixedBracket`, `FixedTray` and `FixedShelf`. The public catalog IDs and source entry paths are retained.

### Acceptance

- Verify each part has one closed body and the complete assembly has 31 named physical bodies at each travel position. Check actual joint and A-to-B interference, including the assembly insertion path; envelope and volume checks alone do not prove this.
- Check the saved SolidCraft model for the reported hidden shelf tray. Naming it is not a visibility fix.
- Print the three parts flat, inspect the dovetail lips and groove ends in the slicer, and check retention using the actual guide hardware. Support-free printing and 2 kg load qualification are not established.
