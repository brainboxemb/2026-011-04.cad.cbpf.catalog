# L Bracket — Verification Specification

## 1. Model description

The [Bracket](../cbpf/model.py) is an L-shaped solid with a horizontal
mounting flange, a vertical leg, one rounded outer edge and two mounting
holes. The cross-section lies in XZ; the extrusion is centred on Y=0.
The top mounting face is at Z=0, and the vertical leg extends downwards.
Both legs have the same thickness. The holes are symmetric about Y=0.

The independent design uses the L-section dimensions and the
[accepted centred design](../../../../docs/dhf/history/design/models/basic/bracket/verification.md).
[model.yml](../model.yml) describes the model for presentation.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| L | Flange length | `length_mm` | 40 mm | 45 mm |
| H | Leg height | `height_mm` | 30 mm | 35 mm |
| W | Width | `width_mm` | 60 mm | 70 mm |
| t | Wall thickness | `thickness_mm` | 6 mm | 8 mm |
| R | Outer fillet radius | `fillet_mm` | 2 mm | 3 mm |
| d | Hole diameter | `hole_diameter_mm` | 8 mm | 10 mm |
| x | Hole X coordinate | `hole_x_mm` | 25 mm | 28 mm |
| e | Hole offset from Y edges | `hole_offset_mm` | 15 mm | 20 mm |

The hole Y coordinates are derived from W/2 − e and are not separate
user parameters. Expected values follow from the design inputs, not
measurements of the candidate model.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the CAD model | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 | [model.expected.yml](model.expected.yml) |
| Parameter tests | TC-02 to TC-04 | [model.verify.py](model.verify.py) |

Measurements are taken directly from SolidCraft. The
[verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
explains this method.

## 3. Verification checks

LB stands for L Bracket.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| LB-01 | Solid and dimensions | One closed body, minimum (0, −W/2, −H), maximum (L, W/2, 0). |
| LB-02 | Material volume | Volume from the independent L-section formula (Appendix A), accounting for the outer fillet and two bores. |
| LB-03 | Mounting holes | Exactly two distinct hole centres (x, ±(W/2 − e)), radius d/2, cylindrical walls from Z=−t to 0; clear axes from both ends. |
| LB-04 | Parameters | Exactly eight named user inputs, correct values and units, no parameter errors or cycles; successful recomputation or restoration after each edit. |
| LB-05 | Modeling operations | One `solid.extrude`, one `solid.fillet` and two `solid.hole` operations in the nominal build. Implementation check, not a geometry requirement. |

For each bore, sum the areas of matching cylindrical faces. The total
must equal 2π × (d/2) × t; their area-weighted centre must be at Z=−t/2.
A ray along each axis from above and below must return no hit and no
warnings.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounding coordinates, bore radii, XY centres, wall centre height | ±0.0001 mm |
| Cylinder axis direction | ±0.0001 per vector component, sign ignored |
| Wall area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Volume | ±0.01 mm³ |
| Parameter values | ±0.00000001 in the parameter's unit |
| Body count, closure, hole count, clear axes, parameter names/units and command counts | Exact |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| LB-01–02 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal geometry; `single_body()` and [`_check_design()`](model.verify.py) for edited geometry. | CBPF `engine.measure()` |
| LB-03 | [`verify_hole_centers()`](../../../../modules/build/src/cad_model_build/parameter_verification.py), [`verify_cylindrical_walls()` / `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py); edited states use [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces`, `view.pick` |
| LB-04 | [`NativeModelProbe.edit()` / `edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). | `doc.open`, `parameters.change`, `parameters.list` |
| LB-05 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations |
| TC-02 Cumulative | Saved nominal model | 7 | `test_parameter_sequence` |
| TC-03 Height | Saved nominal model | 1 | `test_height` |
| TC-04 Combined | Saved nominal model | 1 | `test_combined_parameters` |

### TC-01 — Nominal geometry

Build the model at the nominal inputs and save the CAD document. Check
LB-01, LB-02 and LB-05. In baseline and focused mode, check LB-03 and
LB-04 in the open document; in full and regression mode, reopen the saved
document and check LB-01 to LB-04.

Expected bounds: (0, −30, −30) to (40, 30, 0); two Ø8 holes at
(25, ±15); volume 22,385.309769726144 mm³.

### TC-02 — Cumulative changes

Open the saved nominal model once. Apply each change in order, retaining
earlier changes. After every change, check LB-01 to LB-04.

| Step | Change (mm) | X × Y × Z size (mm) | Hole centres X, Y (mm) | Volume (mm³) |
| --- | --- | --- | --- | ---: |
| TC-02.01 | `length_mm` → 45 | 45 × 60 × 30 | 25, ±15 | 24,185.31 |
| TC-02.02 | `width_mm` → 70 | 45 × 70 × 30 | 25, ±20 | 28,316.73 |
| TC-02.03 | `thickness_mm` → 8 | 45 × 70 × 30 | 25, ±20 | 36,655.66 |
| TC-02.04 | `hole_diameter_mm` → 10 | 45 × 70 × 30 | 25, ±20 | 36,203.27 |
| TC-02.05 | `hole_offset_mm` → 20 | 45 × 70 × 30 | 25, ±15 | 36,203.27 |
| TC-02.06 | `hole_x_mm` → 28 | 45 × 70 × 30 | 28, ±15 | 36,203.27 |
| TC-02.07 | `fillet_mm` → 3 | 45 × 70 × 30 | 28, ±15 | 36,128.16 |

### TC-03 — Height change

Open the saved nominal model. Change H to 35 mm, with all other inputs
unchanged. Check LB-01 to LB-04.

Expected size 40 × 60 × 35 mm; hole centres (25, ±15) mm;
volume 24,185.31 mm³.
The minimum Z is −35 mm.

### TC-04 — Combined change

Open the saved nominal model. Change all eight inputs to the Changed
column in Section 1 in one request. Check LB-01 to LB-04.

Expected size 45 × 70 × 35 mm; hole centres (28, ±15) mm; Ø10 bores
through the 8 mm flange; volume 38,928.16 mm³.
Use unrounded expected values.

This is the regression edit test. TC-02 and TC-03 retain the separate
parameter changes. The saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Check nominal model after reopen |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-04 | 9 | No |
| full | TC-01 to TC-04 | 9 | Yes |
| regression | TC-01, TC-04 | 1 | Yes |

The model's ci.yml lists all three Python tests under
`verification.model` and the combined edit under `verification.regression`.
Bracket is excluded from ordinary DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model bracket --verification full
```

All required checks must pass. Local evidence is under
`build/<namespace>/models/bracket/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and face checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `solidcraft.json` | CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- The fillet is checked through its effect on volume and the nominal
  command count, not by an independent radius measurement.
- Bore rays check the axes, not the whole open cross-section.
- Bounds, volume and bore checks do not prove every surface is correct.
  No independent STEP comparison is specified for the centred design.
- All eight inputs are changed, but seven are tested cumulatively rather
  than independently from nominal. Input ranges and saving/reopening
  edited states are not qualified.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations

The area of the sharp L-section is t × (L + H − t). Rounding the outer
corner removes (1 − π/4) × R². Extrude along Y over W and subtract two
cylindrical holes.

`V = W × [t × (L + H − t) − (1 − π/4) × R²] − 2π × (d/2)² × t`

| Quantity | Nominal | Combined |
| --- | ---: | ---: |
| Material volume (mm³) | 22,385.31 | 38,928.16 |
| Hole offset from Y centre (mm) | 15 | 15 |
| Hole wall length (mm) | 6 | 8 |

Values in the tables are rounded. The tests use the unrounded formula.
