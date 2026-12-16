# MFT Rail Support Bracket — design verification

This symmetric PETG concept supports one 27 × 18 mm rail beneath the
transition between the two worktop planks. A 6 mm foot and a tapered solid block contact the
rail and plank. Both optional screws are accessible from below. No fastening method
between the two planks has been selected.

| Dimension | Nominal |
|---|---:|
| Length / inward depth | 75 / 35 mm |
| Rail wall / foot | 5 / 6 mm |
| Height | 33 mm |
| Rail bore diameter / stations | Ø8.5 / 12.5 and 62.5 mm |
| Screw center / through bore | (25,22) and (50,22) / Ø5.5 mm |
| Driver entry / head diameter | Ø14 / Ø10.5 mm |
| Exterior / entry bevels | 0.8 / 0.4 mm |

| ID | Independent expected result and check |
|---|---|
| MS-01 | A single valid closed body, initial reference volume 56659.983158 mm³; bounds (0,−18,0)..(75,35,33). Volume tolerance 0.01 mm³ and dimensional tolerance 0.0001 mm. |
| MS-02 | Two clear Ø14 tool envelopes and two unobstructed Ø10.5 screw-head insertions. A continuous 0.1 mm radial witness shell at each actual 90-degree screw seat must remain supported. Check on the independent solid. |
| MS-03 | Seven independent dimension edits and restorations; compare the saved-model measurements with independent CAD volumes and physical bounds. |
| MS-04 | Two support occurrences span the worktop seam at rail stations 750..825; round rail holes are at 762.5 and 812.5; independent Boolean intersection with every existing assembly body must have zero positive volume. |
| MS-05 | Support-free print intent: 45-degree tunnel roofs and tapered screw access. Inspect actual slicer layers and print PETG before manufacture. |

Reference: `reference/straight_support_reference.py`. Initial CAD kernel
comparison may expose different chamfer miter styles; resolve by geometry
rather than adjusting acceptance tolerances. The component is a concept
and not permanently integrated into the assembly.
