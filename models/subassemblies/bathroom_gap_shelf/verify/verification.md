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

## Adjustable A/B plates — experimental alternative

Based on the maintainer's drawing: A attaches to the tray at the cabinet side, B moves towards the wall in a separate adjacent layer. A is 12 mm thick; B is 6 mm thick. Two guide screw pilots in A at X/Z (60,-68) and (64,-52) align with the closed 4.5 mm slot in B. Slot cap centers are (60,-68) and (74,-12). The slot center distance is sqrt(14²+56²). The guide screws and washers are not modeled; their fit and retention are unverified.

- A area: (85+45)/2 × 100 mm²; extrude 12 mm, subtract two 10 mm and two 9 mm deep Ø2.8 pilots.
- B area: (80+60)/2 × 74 mm²; extrude 6 mm, subtract the slot area [4.5 × sqrt(14²+56²) + π × 2.25²] × 6.
- The two plates meet at their side faces without overlapping material. At travel 0, 20, 40 mm, B translates in X by 0, −5, −10 mm and Z by 0, −20, −40 mm; combined widths are 95, 100, 105 mm.
- The adjustable tray is 5 mm shorter than the fixed tray, with volume reduction 5×(180×7−175×3) mm³. Its assembly origin moves +5 mm in X. At the narrowest position wall X=5 and tray begins at X=6; overlap on cabinet stays 20 mm. Ribs remain above B at the raised position.

Verify the six existing targets plus the separate adjustable tray. CAD expectations retain all three sliding positions and independent volumes. Inspect slot/pilot alignment, screw engagement, contact, travel limits, physical interference and print fit. The 40 mm CAD travel does not establish a safe physical working range. B extends 20 mm below A at full travel. No automatic load-driven tightening is established. Do not load before physical retention and 2 kg testing.
