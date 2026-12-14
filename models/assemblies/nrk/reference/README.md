# Original NRK design reference

The owner supplied NRK.step (Onshape, HOOPS Exchange 2026.8, AP242, mm,
exported 2026-12-14T09:54:39+00:00).

- File SHA-256: 8168e548dbf6e89f402a75ac6bf4f2ce002d6a855bd444a4a979b55ca7cbbffe
- Original file size: 1,010,723 bytes.
- Retained original: `NRK.step`; Git blob `fbd7f22f1abc18ca3c6b0e9a5107cc36af87f8e2`.
  The uploaded Git blob matches the locally calculated original Git blob ID exactly.
  Do not substitute a newly exported model for these independent source bytes.
- Issue #480 owns the reconstruction.

## First reconstruction evidence

Open CASCADE imported 23 solids. Five were reconstructed independently
from local analytic primitives, corner fillets, through bore and full-width
grooves. Each was placed back in its reference frame. The volume and
intersection calculations were made on the supplied STEP and independent
diagnostic solids, not on SolidCraft output.

| Reference solid | Reference volume (mm³) | Reconstructed volume (mm³) | Absolute symmetric volume residual (mm³) |
| --- | ---: | ---: | ---: |
| 12 | 2585193.696914059 | 2585193.696914059 | <0.000001 |
| 17 | 1285589.699111843 | 1285589.699111843 | 0 |
| 18 | 1732789.699111843 | 1732789.699111843 | 0 |
| 19 | 850935.000014866 | 850935.000000000 | 0.000015 |
| 23 | 504789.699083952 | 504789.699111842 | 0.000029 |

A tiny negative residual for solid 19 before taking its absolute value
comes from numerical integration of the intersection. The diagnostic
does not establish the CBPF build or saved-edit behavior.

## Reference placement

Panel center and rotation about X, in mm and degrees:

| Solid | X | Y | Z | X rotation |
| --- | ---: | ---: | ---: | ---: |
| 12 | -0.5 | -7.5 | -339.831799854 | 90 |
| 17 | 0 | 363.25 | 127.75 | 90 |
| 18 | 0 | 180.5 | 6 | 0 |
| 19 | 0.25 | 224.59879661075 | 412.00681952075 | -45 |
| 23 | 0 | 31.34231841263634 | 554.7731962751251 | 15 |

The detached panel remains in the exact supplied pose. Center placement
is provisional where the original feature and assembly constraints are
not known. The 399 and 399.5 mm widths are modeled as provisional
clearances relative to the 400 mm panel width; this relationship must
be confirmed before the completed assembly is accepted.

## Second group reconstruction evidence

| Solid | Reference volume (mm³) | Independent reconstruction (mm³) | Absolute symmetric volume residual (mm³) |
| --- | ---: | ---: | ---: |
| 1 | 33621.898845229 | 33621.898842250 | 0.000003 |
| 2 | 33621.898845229 | 33621.898842250 | 0.000003 |
| 13 | 143568.146956980 | 143568.146956972 | <0.000001 |

The pair shares one six-sided section: inner height 30, outer height 60,
width 70, outer land 6, corners R1, central groove 12.5 wide and 6 deep.
The left pose is the right pose rotated by 180 degrees about world Y and
translated by -330 mm in X. No mirrored geometry definition is needed.
The fastener rail has a 4 mm deep 8 mm across-flats hexagonal pocket,
with six overlapping R1.5 circular reliefs centered at a distance
8/sqrt(3) - 1.5 mm from the axis. Rounding the hexagon corners would
remove too little material. The independent Boolean comparison establishes
the relief geometry; the CBPF circular pattern is a separate CAD test.

## Perforated panel (solid 21)
The local panel measures 400 × 400 × 12 mm with R1 corners and is rotated
−45° about X. Center in assembly coordinates: (0, 159.89574192415674,
358.26948835834327) mm. Independent STEP face wires give 60 through
openings: 40 ventilation slots (3.5 wide, 6 cap-center distance, 8 × 13 mm
pitch), seven additional mounting slots, twelve Ø3.5 bores and one
300 × 110 mm rectangular window. The hole pattern is asymmetric.
An independent Open CASCADE reconstruction using analytic rectangles,
slots and circular cuts gave volume 1504178.748457859 mm³ against
1504178.748479551 mm³ measured in the centered reference. Absolute
symmetric-volume integration residual 0.000022 mm³; this is not a
SolidCraft result or an acceptance tolerance change.

## Standalone targets
Each separate component target uses the same component definition as the assembly. The independent expectations in `verify/parts/` come from undoing the supplied occurrence pose on the original source solid. The part is centered in its own local machining frame, not exported with the cabinet placement. The shared support is supplied once with a quantity of two.

## Cross panel reconstruction (solids 15 and 16)
The two horizontal cross panels have common R7 dogbone reliefs and R1 tangent blends at the inside corners. The upper panel has a 226 mm projecting tab, 28 mm shoulder depth, 22 mm tab extension and a 4 mm deep underside recess (193 mm width). The lower panel has a 196 mm wide, 133.5 mm deep open recess and two 60 × 8 mm through slots, 75 mm apart. The source wire and analytic reconstruction use the same local datum dimensions but independent CAD operations.

| Solid | Reference volume (mm³) | Independent reconstruction (mm³) | Absolute symmetric volume residual (mm³) |
| --- | ---: | ---: | ---: |
| 15 | 164740.871210689 | 164740.871210609 | <0.000001 |
| 16 | 564530.029438107 | 564530.029437784 | <0.000001 |

Upper and lower component centers are (0,25,183) and (0,136.25,106) respectively. The R1 transitions are tangent between the nominal flat wall and the R7 relief; a simple R7 fillet would not reproduce the machined opening. SolidCraft acceptance is separate.

## Stepped block and right cover insert (solids 20 and 3)
Independent measurements from the retained STEP on 14 December:
- Solid 20: 196 × 164 × 169 mm envelope; rectangular base height 149 mm, top raised 20 mm with 3 mm side/front inset and a central 108 × 49 mm rear tab. Separate raised plus and minus outlines have areas 18.03482 and 6.22509 mm². The reference does not establish a manufacturer or equipment identity. The provisional name is Stepped Block. The calculated volume from these independent areas is 5,321,381.1982 mm³; measured volume 5,321,381.198304 mm³.
- Solid 3: local 105.1 × 138.5 × 2 mm with 5√3 mm shoulder setback, two R2.6 semicircular reliefs, six R1 corner rounds and 119 mm central extension. The analytical area formula yields 28,729.900538 mm³; measured volume 28,729.900565 mm³. Rotated about Y by 30°, center (161.6570945882,111.25,153.4163429470). No opposite-hand identical insert is assumed; the source has only one thin insert.
These are independent dimensions and volume calculations, not a CAD build result.

## Side panel analysis (solids 14 and 22)
Direct Open CASCADE inspection confirms equal volume, 137 faces each, and a single inside machining level 4 mm below the inner surface. The two panels reflect through the cabinet YZ plane. Separate independent regions measured from solid 14: outside outline 202437.054421 mm², through opening 11820.831859 mm², peripheral recess 28376.137506 mm², diagonal recess 5174.456567 mm². The analytic calculation (outline − opening) × 12 − (peripheral + diagonal) × 4 gives 2153192.294512 mm³ versus source 2153192.294549 mm³. An independent OCCT extrusion of the retained source planar boundaries and subtraction of the two pocket regions produced one valid solid, volume 2153192.294604 mm³ and zero measured symmetric volume residual. This is a feasibility check, not CBPF evidence. The authored stock outline derives from five rounded polygon corners, roof angles, and measured datums. The hand opening uses analytic R15/R140 tangent transitions. The complex routing boundaries retain measured arc points in local cabinet datums; they are not yet a fully associative derivation of the adjoining parts. The candidate uses one 4 mm pocket with an island, one diagonal groove and a through opening, with a second mirrored definition. Actual SolidCraft tests pending.

## Additional handle parts (solids 5, 9 and 10)
The left and right upper handle panels share a 138.5 × 127.5 × 12 mm R1 blank, but the openings differ. Solid 9 has a sharp 25 mm square and two relieved 18.3 × 15.5 mm connector openings (R1.6 corner reliefs) at 29.6 mm pitch, combined with a 60 × 25 × 4 mm underside pocket. The independent section-area formula yields 193762.779841 mm³ versus source 193762.779782 mm³. Solid 5 has a 28.3 × 22.4 mm relieved opening, 38.3 × 22.4 mm underside widening, a 17 mm R3 rounded square, two Ø3.2 holes, and two stepped bores (Ø7.5/20 and Ø12.2/30). Its independently measured volume is 189009.304028 mm³. Solid 10 shares the 105.1 × 138.5 mm profiled cover outline with solid 3 except for the end margin, and has two underside rebate steps. Its independently calculated volume is 165410.985946 mm³ versus source 165410.985917 mm³. The source distinguishes left/right cover machining and has a 0.25 mm Y offset for the left group. These offsets are preserved; intended installation clearance is not inferred.

## Remaining cover and handle brackets (solids 4, 6, 7, 8, 11)
The right recessed cover (6) retains the 105.1 × 138.5 × 12 mm outline, with the two R2.6 clearances entering the tab rather than the shoulder. Its stepped lip has 4 mm and 2 mm top lands. Its connector opening has three levels: 43 × 89 mm R3 for 3 mm, a 37 × 83 mm maximum cross-shaped R3 pocket for 7 mm, and 27 × 73 mm R2.6 for the outer 2 mm. Independently measured section areas (3819.274334, 2922.768108 and 1965.197166 mm²) establish the calculated volume 127636.981927 mm³; source 127636.981913 mm³.

The four brackets retain source cabinet X/Z datums. Rear stock area 9584.247447 mm²; right and left 4 mm pocket areas 3047.151760 and 3382.724580 mm². Front stock area 22348.037921 mm²; common lower groove area 1205.216113 mm², right/left seat areas 3578.080773 and 3382.724579 mm². Independent area × thickness minus pocket-area × depth calculations agree with the source volumes to better than 0.001 mm³. The front right lower relief and rear right triangular land are intentionally preserved as distinct measured geometry; the STEP does not establish their design intent. The four physical placements preserve Y=40, 40.25, 182.5, 182.75 mm. All 23 source solids are now mapped to proposed component definitions/occurrences. Complete nominal CAD baseline passed for all 23 targets on source e694784715f06bf97ecb683d16984b5a6319cd05 (CI 49268278448). This is not full reference equivalence or final design acceptance.
