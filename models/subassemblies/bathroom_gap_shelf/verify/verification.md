# Bathroom Gap Shelf — verification specification

The shelf uses two identical patterned brackets and a separate printed tray.
The wall is X=0 and the vanity top Z=0. The nominal gap is 100 mm, lip
overlap 20 mm, lower side clearance 1 mm and lower wall relief 3 mm.
No screws enter the vanity or wall. Four direct screws join the tray
to the brackets; no threaded inserts or special installation tools are required.

## Independent nominal CAD expectations

- Brackets: closed solids with 120 × 18 × 108 mm envelopes, four
  34 × 34 mm R4 square openings, 8 mm cross ribs, and two flat-bottom
  Ø2.8 × 12 mm screw pilots at X=30 and 72, Y=0, starting at Z=8.
  The upper web is 16 mm deep at these stations, leaving 4 mm below the pilot.
- Tray: 119 × 180 × 9 mm, X=1–120. The rounded outer corners are R5,
  the floor is 6 mm thick, the perimeter rim rises 3 mm and is 2.5 mm wide.
  Four Ø4 mm through holes with Ø7.5 mm 90° countersinks start at the floor
  surface, at X=30 and 72, Y=±65. Installed tray bottom is Z=8.
- Assembly: three separate closed bodies, bracket centers at Y=±65.
  Tray underside meets the bracket tops at Z=8. No wall, vanity or
  fastener geometry is included.

Bracket volume: subtract four rounded-square openings from the outer
section area (120×8 + 96×100 + 3×12 mm²), extrude 18 mm and subtract
two Ø2.8 × 12 mm cylinders. Tray volume: subtract the inner rounded
rectangle (114 × 175, R2.5) extruded 3 mm from the outer rounded
rectangle (119 × 180, R5) extruded 9 mm. Subtract four countersunk
holes: a Ø4 cylinder up to the conical recess and a 1.75 mm deep
frustum between radii 2 and 3.75 mm. Use A=width×length−(4−π)r²
for both rounded rectangles. The independently calculated volumes
and bounds are stored in the expected YAML. CAD tolerances are
0.01 mm and 0.1 mm³; these are not print tolerances.

Edit gap to 110 mm: opening side becomes 39 mm, screw centers
X=32.5 and 79.5, tray width 129 mm. Edit rim height to 5 mm:
tray height becomes 11 mm, floor and screw geometry are unchanged.
Restore nominal values. The supported parameter range remains open;
larger openings or deeper pilots may reduce the upper web.

## Physical acceptance and remaining checks

- Inspect the openings, pilots, countersinks, tray rim and screw alignment;
  verify save/reopen and relevant edited states.
- Confirm actual gap, vanity edge overhang, available drop and contact fit.
- Trial corrosion-resistant 3.5 × 16 mm countersunk self-tapping or
  plastic-thread-forming screws. With a 6 mm tray floor, nominal engagement
  is 10 mm. Confirm actual screw dimensions, pilot fit and retention
  with a printed test piece; avoid excessive tightening.
- Print both brackets flat on their XZ faces and the tray flat on its base.
  PETG is the trial material. Assess layer adhesion and creep. The raised
  perimeter is intended to retain objects, not to seal water; dry the tray
  after wet use.
- Incrementally test the fitted shelf to 2 kg, including eccentric and
  sustained loading. Agree numerical deflection and dwell limits before
  acceptance; inspect slip, rotation, surface marks and damage.

No load rating is established. Keep the owner outside permanent builds until accepted.
