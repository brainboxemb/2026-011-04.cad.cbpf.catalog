# Bathroom Gap Shelf — verification specification

The prototype bridges a 100 mm nominal wall-to-vanity gap. The vanity top is Z=0; the wall is X=0. The lower stop has 1 mm nominal clearance from a flush vanity side. The shelf has a 20 mm overlap and is 180 mm long.

## Nominal CAD checks

The shared native checks must observe a single closed solid with the bounds and parameter values specified in model.expected.yml. The 0.01 mm bound tolerance is a CAD limit, not a print-fit allowance.

The section consists of a 120 × 8 mm shelf, an 8 × 60 mm wall and a 91 × 8 mm lower extension. Each of the two concave R3 corners adds 9 − 9π/4 mm². Multiply the combined area by 180 mm for the expected volume. The 0.1 mm³ limit is a numerical measurement allowance.

## Additional acceptance before permanent activation

- Edit gap and length independently, verify the resulting bounds and section relationships, and save and reopen the model.
- Confirm the actual wall gap, top overhang and lower cabinet-side clearance.
- Confirm insertion, removal, protective pads and resistance to rotation with the actual mating surfaces.
- Test the printed part progressively up to 2 kg, including eccentric load and sustained loading; agree duration and deflection criteria before acceptance.
- Inspect print orientation, layer adhesion, corner stresses, long-term creep and moisture resistance.

No load rating is established by nominal CAD verification. The physical checks and native changed-state checks are outstanding.
