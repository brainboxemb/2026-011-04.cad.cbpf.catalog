# HUB75 Frame Coupler — Verification Specification

## Model and dimensions

The couplers join HUB75 panels at their center, edges and corners. The
standard parts provide the panel mounting and guide geometry. Tube rails
slide into a female-slot clamp; tube receivers accept a male dovetail
clamp. All variants use a shared panel mounting datum. Left and right
corner parts are separate handed designs.

Ten plain variants are selected by [ci.yml](../ci.yml). Optional rear
markings and tapered blind holes are retained in ten historical patterned
contracts; they are not extra standalone catalog products. Assemblies
using patterned parts have their own verification contracts.

| Parameter (mm) | Medium default | Applies to |
| --- | ---: | --- |
| `size_mm` | 80 | All |
| `wall_mm` | 4 | All |
| `base_depth_mm` | 3 | All |
| `guide_depth_mm` | 6 | All |
| `fit_mm` | 0.25 | All |
| `screw_d_mm` | 3.4 | All |
| `screw_x_mm` | 8 | All |
| `key_height_mm` | 4 | Center and Edge family only |
| `dovetail_fit_mm` | 0.2 | Receivers only |

## Independent nominal expectations

Coordinates are in the part's established local frame (X, Y, Z in mm).
Volumes shown here are rounded to six decimal places; the linked YAML
contains the exact independent expectations and limits.

| Variant | Minimum → maximum (mm) | Volume (mm³) |
| --- | --- | ---: |
| [Center](center/variants/plain.expected.yml) | (−40, −3, −40) → (40, 6, 40) | 17837.386444 |
| [Edge](edge/model.expected.yml) | (−40, −3, −40) → (40, 6, 3.855) | 11788.368618 |
| [Corner left](corner/left.expected.yml) | (−19.5, −3, −40) → (40, 6, 19.5) | 12743.414494 |
| [Corner right](corner/right.expected.yml) | (−40, −3, −40) → (19.5, 6, 19.5) | 12743.414494 |
| [Edge rail](edge/tube.expected.yml) | (−40, −3, −40) → (40, 6, 18) | 14890.093727 |
| [Corner left rail](corner/left_tube.expected.yml) | (−19.5, −3, −40) → (40, 6, 19.5) | 11288.770235 |
| [Corner right rail](corner/right_tube.expected.yml) | (−40, −3, −40) → (19.5, 6, 19.5) | 11288.770235 |
| [Edge receiver](edge/tube_receiver.expected.yml) | (−40, −3, −40) → (40, 6, 18) | 14502.135374 |
| [Corner left receiver](corner/left_tube_receiver.expected.yml) | (−19.5, −3, −40) → (40, 6, 19.5) | 11150.298530 |
| [Corner right receiver](corner/right_tube_receiver.expected.yml) | (−40, −3, −40) → (19.5, 6, 19.5) | 11150.298530 |

The independent geometry is derived from the retained original source
coordinates and replayed CAD features. See [reference assets and provenance](../reference/README.md).
The retained Center STEP is the patterned design, not the current plain
variant. For plain Center, the source replay volume of 17601.706933330777
mm³ plus 26.24 mm³ of marking material and 209.43951023931956 mm³ of
blind-hole material gives 17837.3864435701 mm³ at Medium. The plain
Small/Large expectations come from the independent corrected-source replay
of the plain and patterned bodies, not from candidate measurements. Do not compare the plain body against the patterned STEP.

## Requirements and inspection

| ID | Expected result | Inspection and pass limit |
| --- | --- | --- |
| CO-01 | Every selected variant is one closed body with the listed bounds and volume. | Measure each body in SolidCraft; coordinate error ≤0.0001 mm, volume error ≤0.05 mm³. |
| CO-02 | Each listed nominal editable parameter has the specified value and unit; part color #B80D0A. | Check parameter table and appearance against variant YAML. Retain the existing separate construction-count checks where declared. |
| CO-03 | Standard members respond to the three coupled dimension states below; receivers respond to the three dovetail fit states. | Change the parameters in the opened model, verify each state's independent bounds and volume using the same CO-01 limits, check the parameter table and retained appearance. |
| CO-04 | Nine plain variants with a retained independent nominal STEP match its geometry. | Compare surfaces and volumes: distance limit 0.05 mm, volume difference ≤0.05 mm³, sample spacing 0.25 mm. Plain Center uses independent bounds and volume instead. |
| CO-05 | STL export uses the existing 0.04 mm chord setting. | Check the configured export setting. Historical mesh qualification is not a recurring physical print or fit test. |

## Standard size changes

Apply Small, Large and then restore Medium as a single transaction of
the four coupled dimensions per state.

| State | Size | Wall | Base depth | Guide depth |
| --- | ---: | ---: | ---: | ---: |
| Small | 60 | 2 | 2 | 4 |
| Large | 100 | 6 | 4 | 10 |
| Medium | 80 | 4 | 3 | 6 |

| Member | Small volume (mm³) | Large volume (mm³) | Restored Medium (mm³) |
| --- | ---: | ---: | ---: |
| Center | 6694.433406 | 41058.948087 | 17837.386444 |
| Edge | 4219.675425 | 28480.572408 | 11788.368618 |
| Corner left/right | 5577.961839 | 27170.473707 | 12743.414494 |

The exact changed bounds are in each linked YAML. The base depth extends
towards −Y; Small has a 4.4 mm positive Y extent including its locator.
Edge's maximum Z changes from 1.855 (Small) to 5.855 (Large), then
3.855 mm. Left/right corner cut boundaries remain at 19.5 mm in their
respective handed directions.

The model uses native rounded Path2D corners and symbolic radius bounds.
The minimum available arm span must accommodate the neighboring convex
radius, concave radius and 0.25 mm straight segment. For these size states:

| Member | Small inner radius | Medium | Large |
| --- | ---: | ---: | ---: |
| Center / Edge | 8.8734375 | 10 | 10 |
| Corner | 8.8734375 | 10 | 8.395 |

All radii are in mm. Outer radii remain 6 mm. Medium independent source
and nominal references are unchanged. The Small and Corner Large edit
volumes intentionally supersede the defective legacy reversed-tangent
geometry. See [independent corrected source replay](rounded-profile-reference.py).

The four historical patterned standalone size contracts also passed their
three native edits against the independent corrected source. Small
volumes (Center, Edge, Corner L/R) are 6610.99371798616,
4169.739115522141 and 5544.899815693839 mm³ respectively; Corner Large
27064.958402647168 mm³. Full selected standalone and assembly
qualification remains required. These one-time checks did not add
catalog variants.

## Tube interface changes

Tube rail variants have nominal Medium checks only. The three receiver
variants keep Medium size and change only `dovetail_fit_mm` in the
following order. Outer bounds remain as specified above.

| Dovetail fit (mm) | Edge receiver (mm³) | Corner left/right receiver (mm³) |
| --- | ---: | ---: |
| 0.1 | 14516.783441 | 11156.750001 |
| 0.3 | 14483.710216 | 11138.590276 |
| 0.2 (restore) | 14502.135374 | 11150.298530 |

## Execution and limitations

Run the ten variants together in full verification: twelve standard
size transactions and nine receiver fit transactions (21 total), plus
nine independent STEP comparisons. Existing YAML edits run only in
full mode. They are checked in memory after opening the nominal saved
model; no edited save/reopen checkpoint is declared.

The numerical limits are CAD verification limits, not manufacturing
tolerances. Small/Large volume and bounds alone do not prove continuous parameter
ranges or installed physical fit. The corrected rounded profiles address
the known model defect in #11/#12 at the supported size states. No
independent reference replacement, configuration table, panel-pin
suppression, elastic preload or other tube sizes are qualified here.

## References

- [Independent reference inventory](../reference/README.md)
- [Verification guide](../../../../docs/dhf/architecture/verification.md)
- [Historical qualification](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/qualification.md)
- [Center](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/center/verification.md) and [STL history](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/center/stl-verification.md)
- [Edge](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/edge/verification.md) and [Corner](../../../../docs/dhf/history/design/models/components/hub75_frame_coupler/corner/verification.md)
