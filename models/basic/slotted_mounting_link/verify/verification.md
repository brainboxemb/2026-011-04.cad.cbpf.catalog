# Slotted Mounting Link verification

The part is a capsule-shaped base with a circular boss and a raised slot rim.
Dimensions are independently derived from the supplied two-view drawing.
The left slot center is the origin; the other slot center is at X=14 mm and
the tower center at X=32 mm. The drawing and end-result screenshot have no
independent STEP file.

## Nominal checks

- One closed body; bounds (-10,-10,0) to (42,10,20) mm.
- Ø14 bore at (32,0), open through Z=0–20 mm.
- Base top Z=8 mm, rim top Z=11 mm; inner slot radius 3 mm and outer rim
  radius 5 mm, both with center separation 14 mm.
- Check slot openness and boundary locations with native face/edge inspection
  and targeted access checks. These detailed checks are still to be implemented.

For a straight slot with center distance L and radius r, area is
2rL + πr². The final nominal volume is the base volume plus the tower and
rim extensions, less the full-depth slot and bore:

    8(640 + 100π) + 12(100π) + 3(140 + 25π)
    - 11(84 + 9π) - 20(49π) = 4616 + 996π mm³.

The CAD acceptance tolerances are 0.01 mm and 0.02 mm³. They are numerical
comparison limits, not manufacturing specifications.

## Parameter changes and persistence

Change the outward offset from 2 to 2.5 mm and verify the analytical volume
increase. Change the slot width from 6 to 8 mm and verify the analytical
volume change with the rim width remaining 2 mm. Both Python edit checks passed in candidate CI run 52565357043. Inspect both contours directly in the native
document, then save and reopen the changed model and repeat relevant checks.

A true offset operation in the native feature history is a separate
acceptance requirement. The current example does not satisfy it, even if its
volume checks pass. No independent STEP parity claim is made.
