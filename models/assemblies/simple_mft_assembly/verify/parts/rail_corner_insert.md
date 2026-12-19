# MFT Rail Corner Insert — design verification

The insert fills the exposed outside corner between two perpendicular
MFT rails. It is printed separately from the structural bracket.
Two retaining lips and two upright lugs engage the rail openings;
the integral clips are centered vertically on the body.

## Design dimensions

| Dimension | Nominal |
| --- | ---: |
| Outside quarter-circle radius | 18 mm |
| Body height from local Z=0 | 26.6 mm |
| Diagonal notch entry / straight length / radius | 3.2 / 10 / 1.2 mm |
| Retaining lip height / root radius | 17.5 / 0.8 mm |
| Lug height | 12 mm |
| Lip lead-in | 1 × 1 mm |

The retaining lips extend from Z=4.55 to 22.05 mm; the lugs from
Z=7.3 to 19.3 mm. Their lower positions are half the difference between
body and feature heights, not fixed distances.

## Requirements and inspection

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| MI-01 | One closed body; nominal bounds (−18.25, −18.25, 0)..(5.5, 5.5, 26.6) mm; volume 6544.030830062914 mm³. | Measure bounds and independently calculated volume at nominal and all edits; error ≤0.0001 mm and ≤0.01 mm³. |
| MI-02 | R18 outer quarter, R1.2 notch semicircle centered at (−9.3338095, −9.3338095), two R0.8 root quarter-cylinders at (0.8, −12.5) and (−12.5, 0.8). All cylinder orientations and axial intervals match the design. | Inspect four cylinder surfaces and eight internal cap-plane positions including multiplicity at nominal and every edit; dimension error ≤0.0001 mm. |
| MI-03 | Eight named native mm inputs; PETG prototype 1.27 g/cm³, #30343B. | Check native parameter table and physical presentation. Retain three extrusions, four joins, two mirrors using one diagonal construction plane, four moves and one named-edge fillet. |
| MI-04 | Match the original independent STEP after translating only the imported reference by [0,0,26.8] mm. | Surface and volume difference ≤0.05 mm and ≤0.05 mm³; sampling spacing 0.25 mm. Original blob 60d3707736ea6243d167d3044b3b696f681ac056. |
| MI-05 | Both actual assemblies retain the insert placement, body geometry and linked definition behavior. | Existing independent consumer fit, geometry and native edit checks. |

The exact expected values and limits are in
[rail_corner_insert.expected.yml](rail_corner_insert.expected.yml).

## Independent volume calculation

The quarter-circle section is reduced by the entry triangle, straight
notch and semicircular end. Each lip adds 17.1 mm² outside the body;
each lug adds 5.95 mm² after overlap with the lip is removed. Each
concave root fillet adds (1 − π/4) × radius² × lip height. Multiply the
body, lip and lug areas by their respective heights. This calculation
reproduces all previously retained independent nominal and edited volumes.

The eight cumulative edits change notch length to 9.5, radius to 1.1,
body height to 26.4, lip height to 18, lug height to 12.5, root fillet
to 0.7, outer radius to 18.1 and notch entry to 3.3 mm. Each checks
volume, bounds, cylinders, cap planes and presentation. Existing nominal
reopen checks remain; the Python sequence does not reopen each edited
state separately.

## Reference and limitations

[Original independent STEP](../../reference/parts/rail_corner_insert/README.md),
[historical verification](../../../../../docs/dhf/history/design/models/components/mft_rail_corner_insert/verification.md)
and [verification guide](../../../../../docs/dhf/architecture/verification.md).
The native checks establish the modeled interfaces, not the physical
clip force, fatigue or manufactured tolerances.
