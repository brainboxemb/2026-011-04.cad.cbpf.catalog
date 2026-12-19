# Rounded Plate — Verification Specification

## 1. Model description

The [Plate](../cbpf/model.py) is a rectangular solid with four rounded
vertical corners and four mounting holes. It is centred in XY, with its
bottom at Z=0. One hole is placed on the top face and repeated in a
two-by-two rectangular pattern.

The [original design](../../../../docs/dhf/history/design/models/basic/plate/verification.md)
defines the geometry. [model.yml](../model.yml) describes the model for
presentation. The following dimensions define the independent expectations.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| L | Length | `length_mm` | 100 mm | 110 mm |
| W | Width | `width_mm` | 60 mm | 70 mm |
| t | Thickness | `thickness_mm` | 10 mm | 12 mm |
| R | Corner radius | `fillet_mm` | 2 mm | 3 mm |
| d | Hole diameter | `hole_diameter_mm` | 8 mm | 10 mm |
| X | Hole spacing along X | `hole_spacing_x_mm` | 70 mm | 60 mm |
| Y | Hole spacing along Y | `hole_spacing_y_mm` | 30 mm | 40 mm |

The hole count is fixed at four. Expected geometry is calculated from
these inputs, not from measured model values.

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

PL stands for Plate.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| PL-01 | Solid and dimensions | One closed body, minimum (−L/2, −W/2, 0), maximum (L/2, W/2, t). |
| PL-02 | Volume and corners | Volume from Appendix A. Four quarter-cylinder walls of radius R, with centres (±(L/2−R), ±(W/2−R)), full height t and outward angular direction. |
| PL-03 | Mounting holes | Exactly four distinct centres (±X/2, ±Y/2). Cylindrical walls of radius d/2 from Z=0 to t; clear axes from both ends. |
| PL-04 | Parameters | Exactly seven named mm inputs with the requested values; no parameter errors; successful recomputation or restoration after changes. |
| PL-05 | Modeling operations | One `solid.box`, one `solid.fillet`, one `solid.hole`, one `solid.pattern.rectangular` in the nominal build. Implementation check, not a geometry requirement. |

For a corner wall the expected area is πRt/2; its transverse centroid
points diagonally outward from the cylinder centre. Each hole wall has
area πdt. All eight cylindrical walls have an area-weighted axial centre
at Z=t/2. Split faces are summed. A ray along each hole axis from above
and below must report no hit and no warnings.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounding coordinates, radii, cylinder centre coordinates and axial centre | ±0.0001 mm |
| Axis and corner direction unit-vector components | ±0.0001 (axis sign ignored) |
| Wall area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Volume | ±0.01 mm³ |
| Parameter values | ±0.00000001 mm |
| Body count, closure, hole count, clear axes, parameter names/units and command counts | Exact |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| PL-01–02 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal bounds and volume; `single_body()` and [`_check_plate()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| PL-02–03 | [`verify_cylindrical_walls()` / `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py), [`verify_hole_centers()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). Edited states use [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces`, `view.pick` |
| PL-04 | [`NativeModelProbe.edit()` / `edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). | `doc.open`, `parameters.change`, `parameters.list` |
| PL-05 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations |
| TC-02 Cumulative | Saved nominal model | 3 | `test_parameter_sequence` |
| TC-03 Individual | Saved nominal model for each test | 6 | Individual tests below |
| TC-04 Combined | Saved nominal model | 1 | `test_combined_parameters` |

### TC-01 — Nominal geometry

Build and save the nominal model. Check PL-01, PL-02 (volume) and
PL-05. Check the corners, holes and parameters in the open document
in baseline and focused mode; in full and regression mode, reopen the
saved model and check PL-01 to PL-04 there.

Expected: 100 × 60 × 10 mm, four R2 corners centred at (±48, ±28),
four Ø8 holes at (±35, ±15), volume 57,955.04440784613 mm³.

### TC-02 — Cumulative changes

Open the saved nominal model once. Change one input per row, retaining
earlier values. Apply PL-01 to PL-04 after each change.

| Step | Change (mm) | Thickness (mm) | Hole centres (mm) | Volume (mm³) |
| --- | --- | ---: | --- | ---: |
| TC-02.01 | t → 12 | 12 | (±35, ±15) | 69,546.05 |
| TC-02.02 | X → 60 | 12 | (±30, ±15) | 69,546.05 |
| TC-02.03 | Y → 40 | 12 | (±30, ±20) | 69,546.05 |

### TC-03 — Individual changes

Open the saved nominal model separately for each test. Change only
the specified input and apply PL-01 to PL-04. Thickness alone is
already covered by TC-02.01.

| Test | Change (mm) | Volume (mm³) |
| --- | --- | ---: |
| `test_length` | L → 110 | 63,955.04 |
| `test_width` | W → 70 | 67,955.04 |
| `test_fillet` | R → 3 | 57,912.12 |
| `test_hole_diameter` | d → 10 | 56,824.07 |
| `test_hole_spacing_x` | X → 60 | 57,955.04 |
| `test_hole_spacing_y` | Y → 40 | 57,955.04 |

### TC-04 — Combined change

Open the saved nominal model and change all seven inputs to the Changed
column of Section 1 in one request. Apply PL-01 to PL-04.

Expected: 110 × 70 × 12 mm, four R3 corners at (±52, ±32), four Ø10
holes at (±30, ±20), volume 88,537.38082227994 mm³.

This is the regression edit test. All edited states are checked in
memory; the saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Check nominal model after reopen |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-04 | 10 | No |
| full | TC-01 to TC-04 | 10 | Yes |
| regression | TC-01, TC-04 | 1 | Yes |

The model's ci.yml lists all eight Python tests in the model group
and the combined edit in the regression group. Plate is excluded from
ordinary DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model plate --verification full
```

All required checks must pass. Local evidence is under
`build/<namespace>/models/plate/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and face checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `solidcraft.json` | Observed CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- A bore ray checks only the axis, not the entire opening.
- Wall area, centroid, bounds and volume do not prove every surface
  boundary or edge transition is correct.
- Only the specified parameter states are tested. Arbitrary input ranges,
  edited-state save/reopen and independent STEP comparison are not qualified.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations

The rounded rectangle area is L × W − (4−π) × R². Subtract four
circular holes, then multiply by thickness.

`V = t × [L × W − (4−π) × R² − π × d²]`

| Quantity | Nominal | Combined |
| --- | ---: | ---: |
| Material volume (mm³) | 57,955.04 | 88,537.38 |
| One corner wall area (mm²) | 31.42 | 56.55 |
| One bore wall area (mm²) | 251.33 | 376.99 |
| Axial centre (mm) | 5 | 6 |

The tables display rounded values; the tests use the unrounded formula.
