# Festool CT 15 snap mount — verification

The plate sits on four pads over the outer housing. Four side lips locate it and two open channels guide the original elastic cord. Two identical catches slide in opposite directions. Their lower ramps push them outward as the mount is lowered over the grip; their flat upper shoulders engage beneath it. The compression springs push inward. Moving both thumb tabs outward releases the mount.

The CT 15 dimensions in Change 0253 are photo estimates, not physical measurements. All mechanism dimensions below are first-trial values.

## Nominal dimensions

| Feature | Trial dimension |
| --- | --- |
| Plate | 415 × 250 × 8 mm, R15; underside Z=40 mm |
| Supports and lips | Four 24 × 60 × 6 mm pads, four 4 × 60 × 20 mm lips, 1 mm side clearance |
| Windows and cord channels | Two 65 × 174 mm R12 windows; R5 channels at X=34 and 70 mm |
| Catch guide openings | 20 × 26 mm, at X=-85, Y=31 and X=-5, Y=-31 |
| Catch stem and foot | 18 × 12 mm stem, 15 mm inward toe projection, 10 mm ramp rise over 15 mm run |
| Retaining shoulder | Z=29.4 mm, 0.5 mm below nominal grip underside |
| Carriage / thumb tab | 28 × 16 × 8 mm carriage; 10 × 10 × 8 mm tab |
| Cover | 36 × 62 × 12 mm body, 29 mm inner width, 9 mm inner height, 3 mm roof |
| Cover flanges | 6 mm wide, 4 mm high; four Ø3.5 clearance holes and plate Ø2.5 × 5 pilot holes per cover |
| Spring space | Ø8 outside, Ø5 inside; 38 mm locked, 26 mm released; Ø4 × 8 mm locating pins |
| Release stroke | 12 mm outward, no vertical adjustment |

The two guide covers are fixed to the plate. The carriage is wider than the stem opening and the thumb opening, so it remains trapped between the cover and plate. A flat front wall stops the carriage at the locked position. The outer end of the thumb slot limits outward movement. Covers are shown with assembly screw holes; fasteners are not yet selected or modeled. The spring bodies are space envelopes, not actual helical springs. Spring rate, free length and solid length must be selected and tested.

## Engagement and release

At both catch stations the nominal grip occupies Y=-12 to +12 mm. The positive-Y catch's toe is at Y=4 mm locked and Y=16 mm released. Thus the shoulder has 8 mm overlap under the grip locked and 4 mm plan clearance released. The upper shoulder sits 0.5 mm below the grip when the plate rests on its pads. The sloping lower face rises toward the toe; lowering the mount is intended to push the catch outward against its spring. The spring then returns the shoulder beneath the grip. The opposite catch is rotated 180 degrees.

To release, move the two tabs away from the grip and lift the plate. They must be held outward until the feet clear the grip. The stem stays in the through-slot throughout travel. The cover cavity gives 0.5 mm side clearance per carriage side and 1 mm vertical clearance. At maximum travel the spring locating pins still have 10 mm axial separation. No tightening or threaded clamp adjustment is required.

This is a nominal geometric study only. The ramp may jam or fail to clear the real handle. The internal tool holders, underside curvature, spring force, wear, latch retention and simultaneous release require physical tests.

## Independent CAD checks

| Target | Expected result |
| --- | --- |
| Plate | One closed solid; local bounds [-207.5,-125,-20] to [207.5,125,8] |
| Catch | One closed solid; local bounds [-14,-21,-7] to [14,16,39.6] |
| Cover | One closed solid; local bounds [-24,-12,0] to [24,50,12] |
| Locked and released assemblies | Ten closed bodies each; unchanged vacuum and plate, two fixed covers, two catches and two spring envelopes; catch displacement 12 mm |
| Parameters | No editable saved parameters for these fixed trial targets |

Tolerance for numerical geometry comparisons: 0.01 mm and 0.1 mm³. Nominal volumes are derived from elementary sections:
- Plate: prior plate volume minus eight cylindrical pilot holes = 675081.33367681 mm³.
- Catch: extruded five-sided foot (27 × 12 − 15 × 10 / 2) × 18, stem, carriage, thumb tab and pin = 12984.13096491 mm³.
- Cover: outer box minus cavity and thumb slot, plus two flanges minus four screw bores, plus spring pin = 14784.59292489 mm³.
- Spring envelope: annular area × installed length = 1163.96007816 mm³ locked or 796.39373769 mm³ released.
- The unchanged vacuum bodies use the prior independently checked reference bounds and volumes.

## Physical trial

Before printing the whole plate, measure the real grip and clearance beneath it. Make a small latch test with a real spring and establish whether the entry ramp produces automatic engagement, whether the shoulder holds without spring force carrying the vertical load, and whether both tabs can be deliberately released. Check accidental actuation, friction, wear, print orientation, attachment screws, fit, cord abrasion and spring fatigue. The plate is not designed for a particular printer bed. Do not lift the vacuum using this mount.
