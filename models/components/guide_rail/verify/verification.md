# Guide Rail — Verification Specification

## 1. Model description

The [Guide Rail](../cbpf/component.py) represents the aluminium extrusion
of a Festool or Makita guide rail. The fixed cross section lies in the
XZ plane and is extruded along Y, centred at Y=0. Only the length is
editable. The profile is selected when creating the model.

| Profile | Cross-section width (mm) | Height (mm) | Area (mm²) | Polygon points |
| --- | ---: | ---: | ---: | ---: |
| Festool | 184.2 | 10.5 | 446.7737 | 59 |
| Makita | 182.5 | 10.28 | 461.2817955 | 99 |

Nominal length is 600 mm. The tested length changes are 400 and 1000 mm,
then a return to 600 mm.

## 2. Test environment and reference basis

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF | Build, measure, save, reopen and edit | [Root ci.yml](../../../../ci.yml) |
| Runner | CAD checks | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| Expected results | Independent nominal measurements and material | [Festool YAML](festool.expected.yml), [Makita YAML](makita.expected.yml) |
| Tests | Length changes | [Festool test](festool.verify.py), [Makita test](makita.verify.py), [shared calculation](verification.py) |
| Profile coordinates | Pinned historical source polygons | [Festool](../scpf/profiles/festool.py), [Makita](../scpf/profiles/makita.py) |
| Selection | Two variants | [Owner ci.yml](../ci.yml) |

The active CBPF section definitions are in [profiles.py](../cbpf/profiles.py).
The historical source files above are unchanged and parsed as literal
independent design inputs; their Git blob hashes are checked.
The coordinate sources identify the Festool FS 1400/2 and Makita 199141-8
STEP profiles and their calibration to TSO Products comparison dimensions.
Festool X is scaled from 183.60 to 184.20 mm; Makita X/Z from about
183.00/10.40 to 182.50/10.28 mm. The original third-party CAD files are
not retained. Small rounded Makita edges are approximated by straight
segments. The polygon coordinates are the retained design input, not a
manufacturer-certified reference.

## 3. Verification checks

| ID | Subject | Pass criterion |
| --- | --- | --- |
| GR-01 | Body and envelope | Exactly one closed solid; X spans 0 to profile width, Z spans 0 to profile height, Y spans −L/2 to L/2. Volume equals independent polygon area × length L. |
| GR-02 | Length | Exactly one user parameter, length_mm (mm), nominal 600; requested values 400, 1000 and 600 are applied and read back. |
| GR-03 | Presentation | Aluminium, density 2.7 g/cm³, colour #C4C8CB; nominal and changed states. |
| GR-04 | Complete extrusion boundary | Every profile line segment generates two end edges, one longitudinal edge per vertex and one side face. Require exactly 177 edges and 61 planar faces (Festool) or 297 edges and 101 planar faces (Makita), including end caps. Check positions, edge midpoints and lengths, face normals, planes and areas at every edited length. |

| Quantity | Limit |
| --- | --- |
| Body bounds | ±0.0001 mm |
| Volume | ±0.05 mm³ |
| Parameter values | Existing runner limit 1e-8 mm |
| Body count, closure and parameter inventory | Exact |
| Boundary positions and edge lengths | 0.00001 mm |
| Face normal vector difference | 1e-8 |
| Individual face area | 0.05 mm² |

The nominal command trace checks one extrusion as a construction check.

## 4. Test cases

| Case | Starting point | Action |
| --- | --- | --- |
| TC-01 | New model, each profile | Nominal GR-01–03 |
| TC-02 | Saved nominal Festool | Length 400 → 1000 → 600 mm; GR-01–04 |
| TC-03 | Saved nominal Makita | Same length changes and GR-01–04 |

| Length (mm) | Y bounds (mm) | Festool volume (mm³) | Makita volume (mm³) |
| ---: | --- | ---: | ---: |
| 400 | −200 to 200 | 178709.48 | 184512.7182 |
| 1000 | −500 to 500 | 446773.70 | 461281.7955 |
| 600 | −300 to 300 | 268064.22 | 276769.0773 |

The X and Z bounds remain fixed. Derive the reference area from the
polygon using the shoelace formula: half the absolute sum of
(x_i z_{i+1} − z_i x_{i+1}), closing the final edge to the first point.
The independent nominal YAML stores the resulting area × 600 mm.
The shared test reads that nominal volume and length, calculates the
area, and multiplies by each requested length. It reads bounds and
presentation from the same YAML; no measured candidate values supply
the expected geometry.

## 5. Execution

| Mode | Cases | Length edits |
| --- | --- | ---: |
| baseline | TC-01 | 0 |
| focused | TC-01–03 | 6 |
| full | TC-01–03 | 6 |
| regression | TC-01–03 | 6 |

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model guide-rail --verification full
```

## 6. Limitations

The complete boundary is checked after each native length edit, including
the return to 600 mm. No individual edited-state save/reopen is asserted.
The pinned historical coordinates validate the active model's extrusion,
not the original manufacturer's design or fit. There is no
original STEP comparison and no reference directory is needed.

See the [historical verification](../../../../docs/dhf/history/design/models/components/guide_rail/verification.md)
for earlier design evidence.
