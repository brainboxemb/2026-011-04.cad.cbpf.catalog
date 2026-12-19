# HUB75 Panel — Verification Specification

## Model and dimensions

The HUB75 panel represents a purchased display module. Basic is the fixed
clearance envelope used for cabinet layout. Detailed represents the housing,
two data connectors, a power connector and four printed direction marks.
The representations share the same component-local panel datum. Basic is
rotated into the established upright cabinet frame; Detailed lies in XY with
depth along +Z from the front. Both represent fixed measured hardware and
expose no editable CAD dimensions.

| Measured dimension | Nominal (mm) |
| --- | ---: |
| Width (`width_mm`) | 159.7 |
| Height (`height_mm`) | 319.71 |
| Depth (`depth_mm`) | 14.5 |
| Front depth (`front_depth_mm`) | 2 |
| Rear inset (`rear_inset_mm`) | 1.25 |
| Rear side rail (`rear_side_rail_mm`) | 12.5 |
| Rear crossbar (`rear_crossbar_mm`) | 20 |
| Rear end rail (`rear_end_rail_mm`) | 10.75 |
| Mount X offset (`mount_x_mm`) | 72 |
| Mount Y offset (`mount_y_mm`) | 152 |
| Hole diameter (`hole_diameter_mm`) | 3 |

## Independent expected geometry

The Basic envelope volume is width × height × depth = 740336.4615 mm³.
Detailed values come from the [corrected v2 SolidCraft source](../reference/README.md)
and independent source replay, not the current CBPF output.

| Detailed body | Count | Nominal volume per body (mm³) |
| --- | ---: | ---: |
| Housing | 1 | 321824.066089855 |
| Data connector | 2 | 2768.860728 |
| Power connector | 1 | 1820 |
| Down mark | 2 | 5.53896 |
| Right mark | 2 | 7.85 |

All eight bodies belong directly to the single Hub75Panel component.
The housing bounds are (−79.85, −159.855, 0) to (79.85, 159.855, 17.5) mm,
including the locator pins. Each body has its own independent bounds in the
[Detailed expected YAML](detailed.expected.yml).

## Requirements and inspection

| ID | Expected result | Inspection and limit |
| --- | --- | --- |
| HP-01 | Basic: one closed rectangular body; bounds (−79.85, −7.25, 0) to (79.85, 7.25, 319.71) mm; volume 740336.4615 mm³; color #242B32; no editable parameters. | Measure bounds, volume, all six planes, appearance and component pose using [Basic expected YAML](basic.expected.yml). Position ±0.0001 mm; volume ±0.01 mm³. |
| HP-02 | Detailed: eight closed bodies, one component and no child components; exact body positions and volumes, housing #B8B8B8 and marks #FFFFFF; no unintended interference. | Match bodies against independent YAML, check component pose and ownership and appearance; position ±0.0001 mm, volume ±0.05 mm³. |
| HP-03 | Six blind mounting bores at X = ±72 mm, Y = −152, 0, +152 mm; nominal radius 1.5 mm, Z interval 2–15 mm, accessible from +Z with flat floors at Z=2 mm. | Measure cylindrical axis, radius, axial centroid and area, and use center rays to check the accessible floor. Geometry ±0.0001 mm; cylinder area limit 0.01 mm² absolute / 1e−7 relative. Repeat on the reopened nominal document. |
| HP-04 | Both variants have no editable user parameters. The saved document retains nominal geometry, component identities and appearance. | Reopen the saved document independently and check the empty user parameter table and assembly observations. Same limits as HP-01 to HP-03. |

The retained construction checks require one box in Basic and no loft in
Detailed. These are separate from the product geometry requirements.

## Execution and limitations

Run both variants with full verification. Check the original geometry
and the independently reopened saved document. There are no edited-state
requirements for this fixed product. The earlier edit and restore evidence
is retained in Git and the linked historical qualification.

The tolerances above are CAD verification limits, not manufacturing
tolerances. No electrical, material or physical fit claim is made.
No independent STEP file is retained for these variants. The previous
grouped-bore optimization is not accepted; see the technical history.

## References

- [Reference provenance](../reference/README.md)
- [Verification guide](../../../../docs/dhf/architecture/verification.md)
- [Historical panel qualification](../../../../docs/dhf/history/design/models/components/hub75_panel/verification.md)
- [Historical Detailed qualification](../../../../docs/dhf/history/design/models/components/hub75_panel/detailed/verification.md)
