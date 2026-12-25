# Bathroom Gap Shelf — verification specification

The design uses two identical patterned brackets and a separate board. The nominal wall-to-vanity gap is 100 mm. The wall is X=0 and the vanity top Z=0. The bracket lip overlaps the vanity by 20 mm. The lower contact is 1 mm clear of the cabinet side at X=99. The recessed lower wall edge at X=3 leaves room for engagement of the upper wall contact.

## Independent nominal CAD expectations

- Brackets: closed solids with 120 × 18 × 108 mm envelopes. Each frame has four 34 × 34 mm rounded-square openings (R4), 8 mm central cross ribs, and two flat-bottom Ø5.6 × 8 mm insert seats at X=30 and 72, Y=0, drilled from Z=8.
- Board: 119 × 180 × 12 mm, X=1–120. Four Ø4.5 mm through holes with Ø9 mm, 90° countersinks align with bracket seats at X=30 and 72, Y=±65. Installed board bottom is Z=8.
- Assembly: three separate closed bodies, bracket centers at Y=±65, board and bracket top faces meet at Z=8. No furniture or wall is part of the output.

The outer bracket section has area 120×8 + 96×100 + 3×12 mm². Subtract four times the opening area 34² − (4−π)×4², multiply by 18 mm, then subtract two cylindrical insert seats. The board volume is the box volume minus four through-hole cylinders and the additional conical head recesses. The expected YAML records the independently calculated bounds and volumes. The 0.01 mm and 0.1 mm³ limits are CAD measurement tolerances, not print tolerances.

The gap edit to 110 mm increases opening side to 39 mm and screw centers to X=32.5 and 79.5. Verify the bracket and board envelopes and volumes at both states. Restore nominal after the edit. The valid parameter range must preserve positive ribs and adequate material beneath each insert pocket; it is not yet qualified.

## Outstanding qualification and physical acceptance

- Inspect the square openings, wall relief, insert seats, countersinks, and alignment in native CAD; verify changed-state and save/reopen behavior. Nominal volume and bounds alone cannot prove all interfaces.
- Confirm actual wall gap, vanity edge overhang, available drop, board dimensions and installation clearance. Check contact-pad material and fit.
- Select actual inserts and screws. Trial M4 geometry assumes a 5.6 mm seat and 8 mm depth; verify the insert manufacturer's required bore and engagement, countersunk head fit and screw length. Use corrosion-resistant fasteners.
- Print two brackets on their broad XZ faces in a suitable moisture-resistant material; assess print orientation, interlayer bonding and long-term creep. Seal a wooden board against moisture.
- Test insertion and removal, progressively load to 2 kg including eccentric and sustained load, and inspect slip, rotation, deflection, surface marking and damage. Agree duration and numerical acceptance limits before qualification.

No physical load rating is established. The owner remains outside permanent builds until accepted.
