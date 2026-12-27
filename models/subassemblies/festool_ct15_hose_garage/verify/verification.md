# Festool CT 15 removable mounting plate — verification

The mounting plate covers the top of the vacuum and rests on four pads on its outer frame. Four lips locate the plate over the sides. Two open channels guide the original elastic cord. Two sliding hooks engage the central carrying grip from below. Each hook is drawn upward with a hand screw and can be lowered and slid outward to release the plate.

The reference in Change 0253 is estimated from photographs. All dimensions below describe the first trial, not measurements of a real CT 15.

## Design and nominal dimensions

| Feature | Trial dimension |
| --- | --- |
| Plate | 415 × 250 × 8 mm, R15 corners; underside Z=40 mm |
| Supports | Four 24 × 60 × 6 mm pads at X=±190, Y=±75 mm |
| Side lips | Four 4 × 60 × 20 mm lips; inner faces X=±203.5 mm |
| Windows | Two 65 × 174 mm through-openings, R12 |
| Cord channels | R5 open semicircular channels at X=34 and 70 mm |
| Guide openings | Two 20 × 26 mm through-slots at X=-85, Y=31 and X=-5, Y=-31 |
| Hook stem | 18 × 12 mm |
| Hook foot | 18 × 27 × 5 mm; extends 15 mm inward past the stem |
| Release movement | Lower 3 mm and slide each hook 12 mm away from the grip |
| Hardware | M6 shaft envelope, Ø30 mm hand knob, Ø32 mm washer, Ø8.5 × 10 mm insert envelope |

The hooks share the same design and face opposite directions. The positive-Y hook is at X=-85 mm and the negative-Y hook at X=-5 mm. This stagger avoids the ends of the grip and keeps the knobs away from the cord channels. The two large windows reduce material while leaving the four support pads intact. The original cord is not modeled as an elastic body.

## Locked and released positions

Viewed in a section through the grip, the sequence is:

1. Lower both hooks by loosening their hand screws.
2. Slide the screws away from the grip, within their guide openings.
3. Lower the mounting plate onto the outer frame with the hooks in this released position.
4. Slide both hooks inward and tighten the screws to draw the feet up under the grip.
5. Reverse the sequence to remove the mount. Do not remove the screws completely.

In the simplified reference, the grip spans Y=-12 to +12 mm at both hook stations. In the locked position the positive-Y foot occupies Y=4 to 31 mm, so it overlaps the grip by 8 mm. Its top is Z=29.9 mm, equal to the nominal underside of the grip. The released foot occupies Y=16 to 43 mm and has 4 mm plan clearance from the grip. Its top drops to Z=26.9 mm. The negative-Y hook uses the mirrored bounds. Both stem positions have at least 1 mm clearance inside the guide slots and retain engagement with the plate. The washer is wider than the slot, so the screw bears on the plate instead of dropping into the guide.

These relationships are derived from the nominal geometry. They do not prove the real mechanism moves freely, clamps securely, or avoids the actual tool holders beneath the lid.

## CAD verification

| Check | Expected result | Method |
| --- | --- | --- |
| Plate | One closed solid; local bounds [-207.5,-125,-20] to [207.5,125,8] | Independent native bounds and volume |
| Hook | One closed solid; local bounds [-9,-21,0] to [9,6,22.1] | Independent native bounds and volume |
| Locked assembly | Twelve closed bodies, including three unchanged CT 15 bodies; both hooks at locked coordinates | Native body bounds and volume |
| Released assembly | Same twelve bodies; feet and insert envelopes translated outward and down, knobs and washers translated outward | Native body bounds and volume |
| Parameters | No editable saved parameters for this first fixed trial | Native parameter table |

CAD dimensional tolerance is 0.01 mm and volume tolerance is 0.1 mm³. These are comparison limits, not manufacturing tolerances. The expectations are calculated from rectangular, rounded-rectangle and circular sections, independent of the CAD output.

- Plate volume: rounded plate area × 8 + four pads + four lips − two rounded windows − two semicylindrical channels − two rectangular guide openings = 675277.68321765 mm³.
- Hook volume: 18 × 27 × 5 + 18 × 12 × 17.1 − π × 4.25² × 10 = 5556.14982695 mm³.
- Insert, washer and hand screw volumes are 265.54311904, 1542.12929383 and 7407.87547716 mm³ respectively, from their circular sections.
- The unchanged vacuum bodies use the independent dimensions and volumes in the [CT 15 reference specification](../../../components/festool_ct15/verify/verification.md).

Review the top and underside views in both poses. Actual interference, the sliding path under load, thread engagement, cord tension, part strength, pad contact, and material choice require separate verification.

## Physical trial

Measure the real top and grip before manufacturing. Verify that both hooks can enter the openings from above, move freely, and engage the underside without damaging the handle or the internal holders. Check the original cord reaches over the plate without rubbing on sharp edges or touching the screws. Select pads, insert type, screw length and tightening torque after fit testing. The 415 mm plate is not designed for a particular printer bed; segmentation, print orientation and reinforcement are open. Do not lift the vacuum using the mount.
