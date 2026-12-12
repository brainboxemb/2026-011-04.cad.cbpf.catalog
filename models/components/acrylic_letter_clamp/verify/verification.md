# Acrylic Letter Clamp

The frame fits from above on a 60 × 10 mm slat. A 100 mm long wooden
reference shows the fit. Two removable jaws retain flat acrylic directly
against the frame; no lower jaw shelf extends into the center.

| Check | Method and expected result |
|---|---|
| AC-01 | Four closed solids; nominal bounds in model.expected.yml; no component below Z0 |
| AC-02 | Compare frame and jaw volumes to independent rounded reference: 2720.83012 and 483.03770 mm³ respectively |
| AC-03 | Inspect section: 60 mm between pads, 60.4 mm between main leg faces, 1.5 mm pad height and 0.5 mm approach ramps |
| AC-04 | Inspect guide: wider foot, outward opening, 0.2 mm nominal horizontal clearance at equal Z |
| AC-05 | Inspect letter interface: nominal 60.4 mm between walls, 3.2 mm slot, frame top Z13 mm, upper lip underside Z16.2 mm |
| AC-06 | Inspect R0.2 rounds on the frame blank and jaw arm, and R0.2 corners on the central opening. Dovetail edges remain sharp in this diagnostic revision. |
| AC-07 | Check no positive-volume intersections between the four components and linked identity of the two jaws |

Geometry limits remain 0.0001 mm and 0.05 mm³. The offline independent
reference is verify/reference/rounded_clamp_reference.py (CadQuery 2.8.0);
it is not a new CI dependency. Nominal contact is not proof of grip force.
Outward retention and printed fit remain open. Final all-edge rounds remain open. SolidCraft and saved
parameter edits must be checked before design acceptance.
