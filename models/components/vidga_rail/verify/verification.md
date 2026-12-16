# VIDGA single-track reference — verification

The provisional aluminium extrusion represents the two opposed channels
of the IKEA curtain rail. It is not a measured product model.

| Check | Expected result | Acceptance |
| --- | --- | --- |
| Nominal envelope | 15 × 1400 × 22 mm | ±0.0001 mm in CAD |
| Material section | 84.54 mm², from the assumed rectangular wall, web and lip areas | Volume 118356 mm³ ±0.05 mm³ |
| Profile boundary | All 20 straight perimeter segments, end faces and longitudinal faces of the provisional section | Existing analytic profile oracle: 0.00001 mm edge position, 0.05 mm² face area |
| Edited length | 1000 mm, then restored to 1400 mm | Same section, volume proportional to length |
| Parameter | Only length_mm is a design input | Model parameter contract |

These tolerances apply only to the CAD construction of the assumed
section. Physical dimensions, straightness, fit and load remain open.
The track is parked outside automatic DEV and MAIN processing.
