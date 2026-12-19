# Latch Hook — verification specification

The Latch Hook is the fixed sheet-metal keeper for an over-centre latch.
Two mounting holes attach its flat foot; a single fold forms the hook.
The retained SolidCraft outline uses R5 mounting lobes and tangent
straight transitions.

## Design dimensions

| Dimension | Nominal |
| --- | ---: |
| Sheet thickness | 2 mm |
| Formed side projection / height | 20 / 10.5 mm |
| Mounting width / neck width | 24 / 15 mm |
| Mounting holes | 2 × Ø4.3 mm |
| Hole pitch / edge datum | 14 / 5 mm |
| Bend radius / K-factor | 2.1 mm / 0.44 |
| Fold angle | 138.7667505744678° |
| Fold line X / flat outline end X | 15.9 / 28.14928735268115 mm |

These are fixed source dimensions, not editable user inputs. The
independent formed volume comes from the outline polygon and two
circular segments, less the mounting circles, multiplied by thickness
and corrected for the bend mid-surface versus neutral-axis allowance.

## Requirements and inspection

| ID | Expected result | Inspection and acceptance |
| --- | --- | --- |
| LH-01 | One closed body; minimum (0, −12, 0), maximum (20, 12, 10.5) mm; volume 966.4232651134778 mm³. | Measure bounds and volume; coordinate error ≤0.0001 mm, volume error ≤0.05 mm³. |
| LH-02 | Two mounting holes, R2.15 mm, XY centers (5, −7) and (5, 7). | Inspect cylindrical faces; two distinct XY origins at the specified radius, radius and coordinate error ≤0.0001 mm. Full STEP comparison checks formed geometry, including the holes. |
| LH-03 | Galvanized steel, density 7.85 g/cm³, color #B7BDC2; nominal mass approximately 7.58642 g. | Check final body material name, material definition, density error ≤1e−9 g/cm³, color, volume consistency ≤0.01 mm³ and mass = measured volume × density (absolute error ≤1e−9 kg or relative ≤1e−7). |
| LH-04 | Match the independent production STEP. | Compare surfaces and volumes: distance ≤0.05 mm, volume difference ≤0.05 mm³, spacing 0.25 mm. Use the retained pinned STEP. |
| LH-05 | Fixed model; no user parameters. | Inspect user parameter table. In full and regression, reopen the nominal saved model and verify its body geometry, holes and presentation. No edit transaction is required. |

The construction check also requires one sheet-rule command, one sheet
base, one physical extrude cut, one fold, one component creation and
one material creation and assignment. No annotation-only perforate or
solid-combine command is allowed. These counts verify the chosen
construction, not individual fold values or flat pattern geometry.

## Scope and limitations

Run the single owner in full verification. The exact numerical contract
is in [model.expected.yml](model.expected.yml). The nominal geometry
and reference comparison do not independently certify a developed
flat pattern, fold rule values or fabricated-part fit. The XY hole
check does not independently measure the cylindrical axis direction
or use clearance rays. No moving latch assembly or load claim.

## References

- [Independent source and STEP](../reference/README.md)
- [Design background](../README.md)
- [Verification guide](../../../../docs/dhf/architecture/verification.md)
- [Historical qualification](../../../../docs/dhf/history/design/models/components/latch_hook/qualification.md)
