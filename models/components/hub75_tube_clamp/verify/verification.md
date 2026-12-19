# HUB75 Tube Clamp — Free verification specification

The two clamps attach the HUB75 frame to a round tube. Female Slot receives a slide rail; Male Dovetail enters a matching receiver. Both use a 270° open ring with rounded lips. Free is the unstressed manufacturing geometry, not an installed deformation model. The reusable component classes are `Hub75TubeClampFemale` and `Hub75TubeClampMale`, with shared ring geometry in `Hub75TubeClampGeometry`. These names identify the physical parts; a future Installed configuration belongs to the same components.

## Dimensions

| Dimension | Nominal |
| --- | ---: |
| Tube diameter (`tube_d_mm`) | 10 mm |
| Diametral interference (`clamp_interference_mm`) | 0.4 mm |
| Derived Free bore diameter | 9.6 mm |
| Ring wall / axial width | 2 / 12 mm |
| Ring opening | 90° |
| Rounded lip radius | 1 mm |
| Interface run | 16 mm |
| Female slot mouth / depth / end stop | 5.8 / 1.75 / 1 mm |
| Female entry chamfer | 0.14 mm |
| Male head / neck / depth | 12 / 10.8 / 2.05 mm |
| Male groove flat / flank angle | 0.4 mm / 45° |

Only the first two dimensions are editable. The bore radius is
`r = (tube_d_mm - clamp_interference_mm) / 2`. The ring axis is Z;
the slide runs along Y. Interface dimensions are design context;
the nominal independent STEP comparison checks their combined geometry,
not separate dimension measurements at every edited state.

## Requirements and inspection

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| TC-01 | One closed body per variant; envelope minimum (−r−4.05, −8, −6), maximum ((r+1)/√2+1, 8, 6), in mm. | Measure body count, closure and bounds at nominal and all four edited states; coordinate error ≤0.0001 mm. |
| TC-02 | Independent volume per state as listed below. | Measure volume; error ≤0.05 mm³. |
| TC-03 | Bore centered at X=Y=0, axis Z, radius r, nominal axial interval −6 to 6 mm and 270° seat. | Match cylindrical face radius, center and axis components within 0.0001; axial centroid at Z=0 within 0.0001 mm; expected area 18πr mm² within 0.01 mm² absolute or 1e−7 relative. Two axial center rays, from Z=±7, must both pass without a hit. Check nominal and every edit. |
| TC-04 | Both nominal Free bodies match their independent source-replay STEP. | Compare surfaces and volumes: distance ≤0.05 mm, volume difference ≤0.05 mm³, sample spacing 0.25 mm. See pinned [Female](female.expected.yml) and [Male](male.expected.yml) contracts. |

| TC-05 | At each edited state, bore angular midpoint faces −X; two semicircular lips remain R1 with centers at ((r+1)/√2, ±(r+1)/√2), axis Z, axial interval −6 to 6 mm. | Reuse the same cylindrical face observation as TC-03; each lip has area 12π mm². Match radius, center, axis and axial centroid within 0.0001 mm (axis components dimensionless), area within 0.01 mm² absolute or 1e−7 relative, and normalized bore centroid direction within 0.0001 per component. |

TC-05 also checks the restored nominal state. The original nominal STEP
comparison covers the overall source geometry. The seat and lip checks
do not prove every point of the bore or outer wall is unobstructed.
See the rejected curved-slot investigation in [Change 0058](../../../../docs/dhf/changes/0058-step0031-curved-clamp-slot.md).

## Parameter changes

Each variant starts from its saved nominal model. Apply the four
transactions cumulatively, including the atomic change to both inputs
in state 3. Check the parameter table, successful recomputation, one closed
body, envelope, volume, bore and rounded lips after each transaction.

| State | Tube (mm) | Interference (mm) | Bore (mm) | Female volume (mm³) | Male volume (mm³) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nominal | 10 | 0.4 | 9.6 | 1064.314862608 | 1217.331135018 |
| 1 | 10 | 0.3 | 9.7 | 1074.699294706 | 1227.708487681 |
| 2 | 10 | 0.5 | 9.5 | 1053.805295836 | 1206.828775086 |
| 3 | 11 | 0.4 | 10.6 | 1118.179541490 | 1271.184673021 |
| 4 — restore | 10 | 0.4 | 9.6 | 1064.314862608 | 1217.331135018 |

Exact independent edit values are in [Female checks](female.verify.py)
and [Male checks](male.verify.py). Both use the same
[verification helper](verification.py).

## Execution and limits

Full and regression run the existing four-edit Python test for each
variant and both nominal STEP comparisons. Focused runs the same Python
edits without STEP comparison. No separate shorter regression group is
declared. Edited states are checked in memory; no edited save/reopen or
edited STEP comparison is claimed.

The configured STL chord is 0.01 mm; historical mesh qualification used
0.1% relative mesh volume and 0.05 mm sampled surface/bounds targets.
These historical mesh checks are not a recurring fit test. The limits
above are CAD verification limits, not manufacturing tolerances.
Installed behavior, elastic preload, physical fit and continuous
parameter ranges are not established.

## References

- [Independent STEP and authoring sources](../reference/README.md)
- [Verification guide](../../../../docs/dhf/architecture/verification.md)
- [Historical clamp qualification](../../../../docs/dhf/history/design/models/components/hub75_tube_clamp/verification.md)
