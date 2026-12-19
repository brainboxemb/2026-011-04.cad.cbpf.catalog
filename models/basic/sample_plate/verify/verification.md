# Sample Plate — Verification Specification

## 1. Model description

The [Sample Plate](../cbpf/model.py) is a rectangular plate with four
rounded corners, two mounting holes and a central raised cylindrical
boss. A bore passes through both the boss and plate. The plate is
centred in XY, with its bottom at Z=0.

The model demonstrates three named sketches and a repeated mounting-hole
cut. It also declares a default drawing. The independent
[production STEP](../reference/README.md) records the nominal design;
[model.yml](../model.yml) describes the model for presentation.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| w | Width along X | `width_mm` | 80 mm | 90 mm |
| d | Depth along Y | `depth_mm` | 50 mm | 60 mm |
| t | Plate thickness | `thickness_mm` | 8 mm | 10 mm |

Fixed dimensions: corner radius 6 mm, two Ø8 mounting holes at
X=±(w−24)/2 and Y=0, Ø24 boss extending 14 mm above the plate,
and Ø12 central bore. These dimensions are not extra user parameters.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build, measure and export the CAD model and drawing | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 and STEP reference | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 and TC-03 | [model.verify.py](model.verify.py) |

See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
for the choice of inspection method.

## 3. Verification checks

SP stands for Sample Plate.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| SP-01 | Solid and dimensions | One closed body, minimum (−w/2, −d/2, 0), maximum (w/2, d/2, t+14). |
| SP-02 | Bores and boss | Two cylindrical hole walls of radius 4 at (±(w−24)/2, 0), Z=0 to t; central bore radius 6 at (0,0), Z=0 to t+14; boss outer radius 12 at (0,0), Z=t to t+14. All three bore axes clear. |
| SP-03 | Volume and corners | Volume from Appendix A. Four quarter-cylinder walls of radius 6 at (±(w/2−6), ±(d/2−6)), full plate thickness and outward angular direction. |
| SP-04 | Parameters | Exactly three named mm inputs with the requested values, no parameter errors; each change reports successful recomputation or restoration. |
| SP-05 | Nominal STEP comparison | Pinned reference blob `ef6bb8323241da2d0eea0094c936f425990e53c0`. Comparator reports identical, maximum sampled deviation ≤0.05 mm, absolute volume difference ≤0.05 mm³; sample spacing 0.25 mm. |
| SP-06 | Modeling operations | Three `solid.extrude`, one `solid.fillet`, one `solid.pattern.rectangular` and one `solid.cylinder` in the nominal trace. Implementation check, not a geometry requirement. |
| SP-07 | Drawing output | The declared drawing builds and exports PDF and PNG; inspection JSON contains sheets. The runner checks file formats and nonempty output, not the geometry of each drawing view. |

For a complete cylinder wall of radius r and length h, compare summed
area 2πrh and axial centre halfway along the stated interval. For each
quarter-cylinder corner the area is π × 6 × t / 2 and its transverse
centroid points diagonally outward. A ray along each bore axis from
both ends must return no hit and no warnings.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounds, cylinder radii, centres and axial centre | ±0.0001 mm |
| Cylinder axis and corner direction components (axis sign ignored) | ±0.0001 |
| Wall area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Volume | ±0.05 mm³ |
| Parameter values | ±0.00000001 mm |
| Body count, closure, clear axes, parameter names/units and command counts | Exact |
| STEP comparison | Limits stated in SP-05 |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| SP-01, SP-03 volume | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal bounds and volume; `single_body()` and [`_check_plate()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| SP-02, SP-03 corners | [`verify_cylindrical_walls()` / `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py); edited states use [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces`, `view.pick` |
| SP-04 | [`NativeModelProbe.edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). | `doc.open`, `parameters.change`, `parameters.list` |
| SP-05 | [`verify_saved_reference()` / `verify_comparison()`](../../../../modules/build/src/cad_model_build/reference_verification.py). | `file.insert_step`, `inspect.compare` |
| SP-06 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |
| SP-07 | [`export_declared_drawings()` / `_verify_artifacts()`](../../../../modules/build/src/cad_model_build/drawing_artifacts.py). | CBPF `create_drawing()`, `inspect_drawing()`, `export()` |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations and drawing export |
| TC-02 Cumulative and restore | Saved nominal model | 4 | `test_plate_dimensions` |
| TC-03 Combined | Saved nominal model | 1 | `test_combined_parameters` |

### TC-01 — Nominal geometry

Build the model, export the drawing and save the CAD document. Check
SP-01, SP-03 (volume), SP-06 and SP-07. Check bores, corners and parameters
in the open document in baseline and focused mode. In full and regression
mode, reopen the nominal document and check SP-01 to SP-04; compare with
the retained STEP according to SP-05.

Expected: size 80 × 50 × 22 mm, mounting hole X centres ±28 mm,
four R6 corners centred at (±34, ±19), volume 34,793.84037290878 mm³.

### TC-02 — Cumulative changes and restore

Open the saved nominal model once. Apply one change per row, retaining
earlier values. Restore all three inputs together in the final row.
After each change, apply SP-01 to SP-04.

| Step | Change (mm) | Overall size (mm) | Mounting hole X (mm) | Volume (mm³) |
| --- | --- | --- | ---: | ---: |
| TC-02.01 | w → 90 | 90 × 50 × 22 | ±33 | 38,793.84 |
| TC-02.02 | d → 60 | 90 × 60 × 22 | ±33 | 45,993.84 |
| TC-02.03 | t → 10 | 90 × 60 × 24 | ±33 | 56,304.78 |
| TC-02.04 | w,d,t → 80,50,8 | 80 × 50 × 22 | ±28 | 34,793.84 |

The final state matches the nominal design.

### TC-03 — Combined change

Open the saved nominal model. Change all three inputs to 90, 60 and
10 mm in one request. Apply SP-01 to SP-04.

Expected: overall size 90 × 60 × 24 mm, mounting hole X centres ±33 mm,
corners at (±39, ±24), volume 56,304.778443079034 mm³.

This is the regression edit test. Edited states are checked in memory;
the saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Nominal reopen and STEP comparison |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-03 | 5 | No |
| full | TC-01 to TC-03 | 5 | Yes |
| regression | TC-01, TC-03 | 1 | Yes |

The model's ci.yml lists both Python tests in the model group and the
combined edit in the regression group. Sample Plate is excluded from
ordinary DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model sample-plate --verification full
```

All required checks must pass. Local evidence is under
`build/<namespace>/models/sample-plate/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and face checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `reference-comparison.json` | Nominal STEP comparison |
| `solidcraft.json` | Observed CAD commands |
| `drawing-artifacts.json`, `drawings/` | Drawing manifest, PDF, PNG and inspection |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- A bore ray checks only the axis, not the whole opening. Wall checks
  do not prove every edge transition or exclude every extra cut.
- The independent STEP comparison covers nominal geometry only and
  uses sampled surface comparison.
- Only the specified parameter states are tested; the separate depth
  and thickness changes are cumulative. Input ranges and edited-state
  save/reopen are not qualified.
- The default drawing has no authored dimensions. Export checks do not
  establish view geometry, visual equivalence to the historical drawing,
  or drawing correctness after parameter changes.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations

The rounded plate area is w × d − (4−π) × 6². Subtract two Ø8
holes and the Ø12 central bore, then multiply by thickness. Add the
annular boss of height 14 mm.

`V = [w × d − (4−π) × 36 − 2π × 16 − π × 36] × t + 14π × (144−36)`

| Quantity | Nominal | Combined |
| --- | ---: | ---: |
| Plate material (mm³) | 30,043.75 | 51,554.69 |
| Annular boss (mm³) | 4,750.09 | 4,750.09 |
| Total (mm³) | 34,793.84 | 56,304.78 |
| Central bore length (mm) | 22 | 24 |

Values in the tables are rounded. The tests use the unrounded formula.
See the [original design record](../../../../docs/dhf/history/design/models/basic/sample_plate/verification.md)
and [drawing qualification](../../../../docs/dhf/history/design/models/basic/sample_plate/qualification.md)
for historical evidence.
