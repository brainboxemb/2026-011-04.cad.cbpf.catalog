# Sheet Metal Bracket — Verification Specification

## 1. Model description

The [Sheet Metal Bracket](../cbpf/model.py) is formed from a rectangular
sheet with three upward flanges and an inward return hem. The blank
lies in XY, starting at (0,0). The two long edges receive identical
inside flanges; the right edge receives an inclined inside flange.
The left edge receives the hem. The sheet rule sets thickness, bend
radius and K-factor (the neutral-axis position as a fraction of thickness).

| Symbol | Meaning | Model parameter | Nominal | Test change |
| --- | --- | --- | ---: | ---: |
| W | Blank size along X | `width_mm` | 120 mm | 125 mm |
| D | Blank size along Y | `depth_mm` | 60 mm | 65 mm |
| t | Sheet thickness | `thickness_mm` | 2 mm | 2.5 mm |
| R | Inner bend radius | `bend_radius_mm` | 2 mm | 2.5 mm |
| K | K-factor | `k_factor` | 0.44 | 0.45 |
| H | Long flange height | `long_flange_height_mm` | 30 mm | 35 mm |
| α | Long flange angle | `long_flange_angle_deg` | 90° | 85° |
| h | End flange height | `end_flange_height_mm` | 20 mm | 22 mm |
| β | End flange angle | `end_flange_angle_deg` | 60° | 65° |
| L | Hem return length | `hem_length_mm` | 8 mm | 10 mm |

Each test changes only one input. The rule is named Steel 2mm; the
inherited hem gap is 0.01 mm. The [supplied design](../reference/SOURCE.md)
defines the geometry and feature sequence. The independent
[production STEP](../reference/README.md) defines the nominal solid.
[model.yml](../model.yml) describes the model for presentation.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the folded sheet, inspect its rule and flat pattern | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 and STEP reference | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 to TC-11 | [model.verify.py](model.verify.py) |

See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
for the inspection method.

## 3. Verification checks

SM identifies the sheet-metal checks.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| SM-01 | Nominal solid | One closed body, minimum (−2.005,0,−2.01), maximum (133.378113837,60,30) mm; volume 30,855.259738563425 mm³. |
| SM-02 | Nominal STEP comparison | Pinned reference blob `c6323c6ebe53cfcdc5f5af10e0578235ab646326`. Comparator reports identical, maximum sampled deviation ≤0.05 mm, absolute volume difference ≤0.05 mm³; sample spacing 0.5 mm. |
| SM-03 | Blank and flange dimensions | Changed bounds, volume direction and restoration according to TC-02 to TC-06. |
| SM-04 | Thickness, angles and bend radius | Thickness increases volume and extends negative Z; edited save/reopen retains parameters and measured geometry. Angle edits change volume. Radius edit produces measured R2.5 and R4.5 cylindrical surfaces. Restore nominal after each edit. |
| SM-05 | Sheet rule and bend allowances | At K=0.45 and 0.44, rule and flat-pattern K match the requested value; four bends match the ordered angle, radius and direction in Appendix A. Thickness is 2 mm. Each allowance matches BA = angle in radians × (R + Kt). |
| SM-06 | Parameters and operations | Exactly ten named user inputs, seven in mm, two in degrees and one dimensionless. Correct values and no parameter errors; each change reports successful recomputation or restoration. Nominal trace has three `sheet.flange`, one `sheet.hem`, one `sheet.manage_rules`, zero `sheet.fold` and zero `sheet.perforate`. |

SM-03 and SM-04 contain several directional assertions rather than a
complete edited-solid reference. The individual criteria are given in
Section 4. Every edit must leave exactly one closed body.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounding coordinates, cylinder radii, flat thickness, bend radii and bend allowances | ±0.0001 mm |
| Bend angles | ±0.0001° |
| Volume at nominal and restored states, hem volume increase and edited persistence | ±0.05 mm³ |
| Parameter values and sheet-rule K-factor | ±0.00000001 in the parameter's unit |
| Body count, closure, parameter names/units, bend count/direction and command counts | Exact |
| Directional volume growth or minimum-Z decrease | Strict inequality |
| Angle edit volume change | Absolute difference greater than 0.05 mm³ |
| STEP comparison | Limits stated in SM-02 |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| SM-01, SM-03 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal geometry; `single_body()`, [`_check_bounds()` / `_check_extension()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| SM-02 | [`verify_saved_reference()` / `verify_comparison()`](../../../../modules/build/src/cad_model_build/reference_verification.py) | `file.insert_step`, `inspect.compare` |
| SM-04 | [`test_thickness()` / `_check_edited_reopen()` / `_check_changed_flange()` / `test_bend_radius()`](model.verify.py) | CBPF `engine.measure()`, `engine.save()`; `doc.open`, `parameters.list`, `model.faces` |
| SM-05 | [`test_k_factor()`](model.verify.py) | `sheet.rules`, `sheet.flat_pattern` |
| SM-06 | [`NativeModelProbe.edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py), [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) | `doc.open`, `parameters.change`, `parameters.list`, SolidCraft command trace |

## 4. Test cases

### TC-01 — Nominal geometry

Build and save the folded bracket. Apply SM-01 and SM-06. In baseline
and focused mode check the parameters in the open document; in full
and regression mode reopen the saved document and repeat geometry and
parameter checks, including SM-02 against the retained STEP.

### TC-02 to TC-11 — Independent parameter changes

Each test opens the saved nominal model, changes one input to the value
below, verifies the edited state, then restores that input. Apply
SM-06 and check closure after each change. After each restore, require
the nominal bounds and volume (SM-01). The changed-state criteria
are not derived from candidate measurements, except for the expressly
defined persistence comparison.

| Case | Test function | Change and restore | Edited-state criterion |
| --- | --- | --- | --- |
| TC-02 | `test_blank_width` | W: 125 → 120 mm | Maximum X=138.378113837 mm; other bounds unchanged; volume increases. |
| TC-03 | `test_blank_depth` | D: 65 → 60 mm | Maximum Y=65 mm; other bounds unchanged; volume increases. |
| TC-04 | `test_long_flange_height` | H: 35 → 30 mm | Maximum X=136.264865183 mm; Z=35 mm; other bounds unchanged; volume increases. |
| TC-05 | `test_hem_length` | L: 10 → 8 mm | All bounds unchanged; volume increases by 240 mm³. |
| TC-06 | `test_end_flange_height` | h: 22 → 20 mm | All minimum coordinates and maximum Y unchanged; volume increases. |
| TC-07 | `test_thickness` | t: 2.5 → 2 mm | Volume increases; minimum Z becomes less than −2.01 mm. Save and reopen the changed state before restore. |
| TC-08 | `test_end_flange_angle` | β: 65 → 60° | Volume differs by more than 0.05 mm³. |
| TC-09 | `test_long_flange_angle` | α: 85 → 90° | Volume differs by more than 0.05 mm³. |
| TC-10 | `test_bend_radius` | R: 2.5 → 2 mm | At least one measured cylinder of each radius 2.5 and 4.5 mm. |
| TC-11 | `test_k_factor` | K: 0.45 → 0.44 | Rule K and four flat-pattern bends pass SM-05 at both values. |

At TC-07, save the 2.5 mm state to a temporary document and reopen it.
Compare the complete user-parameter table with the requested inputs.
Require the same single closed body, volume and bounding coordinates
as measured before saving. Continue with the restore in that document.
The original saved nominal model is not overwritten.

TC-11 compares both K-factor states with independent bend-allowance
calculations (Appendix A). The final state must also match nominal
bounds and volume.

## 5. Test execution

| Mode | Cases | Parameter changes | Edited thickness reopen | Nominal STEP |
| --- | --- | ---: | --- | --- |
| baseline | TC-01 | 0 | No | No |
| focused | TC-01 to TC-11 | 20 | Yes | No |
| full | TC-01 to TC-11 | 20 | Yes | Yes |
| regression | TC-01 to TC-11 | 20 | Yes | Yes |

Both lists in ci.yml explicitly select the ten existing Python tests.
Regression retains the complete suite: the separate changes have
distinct independent criteria, and no combined-state reference has
been established. The runner executes the tests in the listed order;
each begins from the saved nominal model, so test numbering does not
imply shared state between tests.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model sheet-metal-bracket --verification full
```

All required checks must pass. Sheet Metal Bracket is excluded from
ordinary DEV builds but can be selected explicitly.

| Local result file (build/<namespace>/models/sheet-metal-bracket/) | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter checks |
| `model-checks.json` | Edited geometry, cylinder radii, sheet rules, flat pattern and persistence observations |
| `reference-comparison.json` | Nominal STEP comparison |
| `solidcraft.json` | Observed CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- Edited-state checks do not establish the complete folded shape or
  compare each edit against a separate STEP. Several checks establish
  only the direction or presence of a geometric change.
- The radius test detects two cylinder radii; it does not identify and
  verify every bend surface. The flat-pattern test checks bend inventory
  and allowances, not the entire unfolded perimeter or a production DXF.
- Only the thickness edit has a save/reopen checkpoint.
- Combined parameter changes, arbitrary input ranges, manufacturing
  tolerances and fabricated-part behavior are not qualified.
- The source selects the three flange/hem stages by cardinal top-edge
  anchors (#5). Association is checked only at the listed saved edits;
  arbitrary combined input changes are not qualified.

## Appendix A — Independent calculations

The inclined end flange meets the long flange at the corner. Increasing
the long flange height by ΔH=5 mm changes the X intersection by

`ΔX = ΔH / tan(60°) = 2.886751345948 mm`.

The nominal maximum X of 133.378113837 mm therefore increases to
136.264865182948 mm.

The inward hem extension increases material volume by the full 60 mm
hem span × 2 mm thickness × 2 mm additional length = 240 mm³.
The exterior envelope does not change.

The bend allowance is BA = radians(θ) × (r + Kt). For the two long
flanges and the end flange, r=2 mm; for the 180° hem with 0.01 mm
gap, r=0.005 mm. At t=2 mm:

| Bend | Angle | Inner radius (mm) | Direction | BA at K=0.44 (mm) | BA at K=0.45 (mm) |
| --- | ---: | ---: | --- | ---: | ---: |
| Long 1 | 90° | 2 | Up | 4.523893421 | 4.555309348 |
| Long 2 | 90° | 2 | Up | 4.523893421 | 4.555309348 |
| End | 60° | 2 | Up | 3.015928947 | 3.036872898 |
| Hem | 180° | 0.005 | Down | 2.780309498 | 2.843141351 |

The tests use unrounded calculations. The retained nominal volume in the
Python tests differs from the YAML reference by approximately
0.00000000146 mm³, far below the unchanged 0.05 mm³ tolerance.

See the [original reference evidence](../reference/README.md) and
[historical qualification](../../../../docs/dhf/history/design/models/basic/sheet_metal_bracket/qualification.md)
for the provenance of the existing checks.
