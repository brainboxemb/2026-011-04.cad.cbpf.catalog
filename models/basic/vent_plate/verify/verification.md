# Vent Plate — Verification Specification

## 1. Model description

The [Vent Plate](../cbpf/model.py) is a rectangular plate with rounded
vertical corners and a rectangular grid of through openings. The plate
is centred in XY, with its bottom at Z=0. One rectangular opening is cut
through the plate and repeated in X and Y.

The seed opening is located relative to the left and front edges of the
plate. The [original design](../../../../docs/dhf/history/design/models/basic/vent_plate/verification.md)
defines the geometry. [model.yml](../model.yml) describes the model for
presentation.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| L | Plate length | `length_mm` | 120 mm | 130 mm |
| W | Plate width | `width_mm` | 80 mm | 90 mm |
| t | Thickness | `thickness_mm` | 4 mm | 6 mm |
| R | Corner radius | `fillet_mm` | 8 mm | 10 mm |
| a | Opening length along X | `vent_length_mm` | 6 mm | 8 mm |
| b | Opening width along Y | `vent_width_mm` | 14 mm | 12 mm |
| x₀ | X offset from left edge | `offset_x_mm` | 21 mm | 23 mm |
| y₀ | Y offset from front edge | `offset_y_mm` | 19 mm | 21 mm |
| c | Columns | `columns_count` | 6 | 5 |
| n | Rows | `rows_count` | 3 | 2 |
| pₓ | X pitch | `pitch_x_mm` | 16 mm | 18 mm |
| pᵧ | Y pitch | `pitch_y_mm` | 22 mm | 24 mm |

There are 18 nominal openings and 10 after the combined change.
All expected results follow from these design inputs, not measured CAD
values. The selected openings stay separated and inside the rounded
plate throughout all tested states.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the CAD model | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 to TC-04 | [model.verify.py](model.verify.py) |

See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
for the choice of inspection method.

## 3. Verification checks

VP stands for Vent Plate.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| VP-01 | Solid and dimensions | One closed body, minimum (−L/2, −W/2, 0), maximum (L/2, W/2, t). |
| VP-02 | Volume and corners | Volume from Appendix A. Four quarter-cylinder walls of radius R at (±(L/2−R), ±(W/2−R)), full height t and outward angular direction. |
| VP-03 | Opening grid | X-normal and Y-normal internal face coordinates, including repetitions, agree with the grid formula in Appendix A. There are 2cn faces in each coordinate list. |
| VP-04 | Parameters | Exactly twelve named inputs, ten in mm and two dimensionless counts, with the requested values; no parameter errors; successful recomputation or restoration after changes. |
| VP-05 | Modeling operations | One each of `solid.box`, `solid.fillet`, `sketch.create`, `sketch.rectangle.center`, `solid.extrude`, `solid.pattern.rectangular` in the nominal build. Implementation check, not a geometry requirement. |

For a corner wall, compare its summed area πRt/2, its axial centre t/2,
and the outward direction of its transverse centroid. For the internal
planes, select X-normal faces between −L/2+1 and L/2−1 mm, and Y-normal
faces between −W/2+1 and W/2−1 mm. Compare the sorted coordinate lists,
including multiplicity, excluding the outside plate walls.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounding coordinates, internal plane positions, radii, cylinder centres and axial centre | ±0.0001 mm |
| Cylinder axis and corner direction unit-vector components (axis sign ignored) | ±0.0001 |
| Absolute X or Y component of selected plane normal compared with 1 | ±0.0001 |
| Wall area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Volume | ±0.01 mm³ |
| Parameter values | ±0.00000001 in the parameter's unit |
| Body count, closure, coordinate multiplicities, parameter names/units and command counts | Exact |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| VP-01–02 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal bounds and volume; `single_body()` and [`_check_grid()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| VP-02 | [`verify_cylindrical_walls()` / `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py); edited states use [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces` |
| VP-03 | [`verify_planar_faces()`](../../../../modules/build/src/cad_model_build/parameter_verification.py); edited states use [`Body.require_planar_faces()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces` |
| VP-04 | [`NativeModelProbe.edit()` / `edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). | `doc.open`, `parameters.change`, `parameters.list` |
| VP-05 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations |
| TC-02 Cumulative | Saved nominal model | 9 | `test_parameter_sequence` |
| TC-03 Individual | Saved nominal model for each test | 6 | Individual tests below |
| TC-04 Combined | Saved nominal model | 1 | `test_combined_parameters` |

### TC-01 — Nominal geometry

Build and save the nominal model. Check VP-01, VP-02 (volume) and
VP-05. Check the corners, internal planes and parameters in the open
document in baseline and focused mode; in full and regression mode,
reopen the saved model and check VP-01 to VP-04 there.

Expected: 120 × 80 × 4 mm, R8 corners, 18 openings of 6 × 14 mm,
first centre (−39, −21) mm, last centre (41, 23) mm; volume
32,132.247719318984 mm³.

### TC-02 — Cumulative changes

Open the saved nominal model once. Change one input per row, retaining
earlier values. Apply VP-01 to VP-04 after every change.

| Step | Change | Opening count | Volume (mm³) |
| --- | --- | ---: | ---: |
| TC-02.01 | c → 5 | 15 | 33,140.25 |
| TC-02.02 | pₓ → 18 mm | 15 | 33,140.25 |
| TC-02.03 | n → 2 | 10 | 34,820.25 |
| TC-02.04 | t → 6 mm | 10 | 52,230.37 |
| TC-02.05 | a → 8 mm | 10 | 50,550.37 |
| TC-02.06 | b → 12 mm | 10 | 51,510.37 |
| TC-02.07 | x₀ → 23 mm | 10 | 51,510.37 |
| TC-02.08 | y₀ → 21 mm | 10 | 51,510.37 |
| TC-02.09 | pᵧ → 24 mm | 10 | 51,510.37 |

### TC-03 — Individual changes

Open the saved nominal model separately for each test. Change only the
specified input and apply VP-01 to VP-04.

| Test | Change | Opening count | Volume (mm³) |
| --- | --- | ---: | ---: |
| `test_row_count` | n → 2 | 12 | 34,148.25 |
| `test_pitch` | pₓ → 18 mm | 18 | 32,132.25 |
| `test_thickness` | t → 6 mm | 18 | 48,198.37 |
| `test_length` | L → 130 mm | 18 | 35,332.25 |
| `test_width` | W → 90 mm | 18 | 36,932.25 |
| `test_fillet` | R → 10 mm | 18 | 32,008.64 |

### TC-04 — Combined change

Open the saved nominal model. Change all twelve inputs to the Changed
column of Section 1 in one request. Apply VP-01 to VP-04.

Expected: 130 × 90 × 6 mm, four R10 corners, ten openings of 8 × 12 mm,
first centre (−42, −24) mm, last centre (30, 0) mm; volume
63,924.95559215388 mm³.

This is the regression edit test. Edited states are checked in memory;
the saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Check nominal model after reopen |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-04 | 16 | No |
| full | TC-01 to TC-04 | 16 | Yes |
| regression | TC-01, TC-04 | 1 | Yes |

The model's ci.yml lists all eight Python tests in the model group and
the combined edit in the regression group. Vent Plate is excluded from
ordinary DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model vent-plate --verification full
```

All required checks must pass. Local evidence is under
`build/<namespace>/models/vent-plate/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and face checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `solidcraft.json` | Observed CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- Internal face-coordinate lists are checked independently along X and Y.
  They do not prove the pairing or connectivity of every opening wall.
  No separate clear-ray or wall-depth check is performed for rectangular
  openings. Volume provides an additional, not exhaustive, check.
- Corner-wall checks do not prove every surface boundary or edge transition.
- Only the specified parameter states are tested. Arbitrary input ranges,
  count boundaries, edited-state save/reopen and independent STEP
  comparison are not qualified.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations

The rounded plate area is L × W − (4−π) × R². Subtract cn rectangular
openings of area ab and multiply by the thickness.

`V = t × [L × W − (4−π) × R² − c × n × a × b]`

For column i = 0 … c−1 and row j = 0 … n−1:

- opening centre X = x₀ − L/2 + i × pₓ
- opening centre Y = y₀ − W/2 + j × pᵧ
- X-normal face positions = X ± a/2, each repeated n times per column
- Y-normal face positions = Y ± b/2, each repeated c times per row

| Quantity | Nominal | Combined |
| --- | --- | --- |
| X centres (mm) | −39, −23, −7, 9, 25, 41 | −42, −24, −6, 12, 30 |
| Y centres (mm) | −21, 1, 23 | −24, 0 |
| Number of internal faces in each coordinate list | 36 | 20 |
| Material volume (mm³) | 32,132.25 | 63,924.96 |

Values in the tables are rounded. The tests use the unrounded formula.
