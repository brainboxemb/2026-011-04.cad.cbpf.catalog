# Plastic Enclosure Pi — Verification Specification

## 1. Model description

The [Plastic Enclosure Pi](../cbpf/model.py) is an open-top Raspberry Pi 4
case with a rounded rim, four mounting posts, connector openings, five
floor vents and a recessed Pi 4 label. It is centred in XY, with the
bottom at Z=0. The board dimensions determine the outer case size by
adding 10 mm in each horizontal direction.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| w | Board width | `board_width_mm` | 85 mm | 87 mm |
| d | Board depth | `board_depth_mm` | 56 mm | 58 mm |
| H | Case height | `height_mm` | 24 mm | 26 mm |
| t | Wall and bottom thickness | `wall_mm` | 2 mm | 2.2 mm |
| R | Outer corner radius | `corner_radius_mm` | 5 mm | 6 mm |

Fixed nominal design features:

| Feature | Dimensions and location |
| --- | --- |
| Upper rim | 1 mm fillet |
| Mounting posts | Ø6 mm, height 4 mm, Ø2.5 mm bores; seed (−39,−24.5) mm and 58 × 49 mm pitch |
| Front openings | 10 × 4, 8 × 4, 8 × 4 mm; sketch centres (−31.3,9.5), (−16.5,9.5), (−3,9.5) mm |
| Right opening | 50 × 14 mm, centred on Y=0, Z=15 mm |
| Floor vents | Five 28 × 3 mm slots, X from −22 to 6 mm; Y centres −14, −7, 0, 7, 14 mm |
| Recessed label | Pi 4, 6 mm text height, 0.6 mm nominal recess |
| Material | PETG, 1.27 g/cm³, colour #2A8696 |

The [restoration record](restoration.md) describes the independently
corrected connector and vent geometry. The [restored STEP provenance](../reference/README.md)
identifies the accepted reference and the historical comparison evidence.
The earlier production STEP is not the acceptance target.
[model.yml](../model.yml) describes the model for presentation.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the CAD model | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 and restored STEP | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 and TC-03 | [model.verify.py](model.verify.py) |

See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
for the choice of inspection method.

## 3. Verification checks

PI identifies the Pi enclosure checks.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| PI-01 | Solid and dimensions | One closed body, minimum (−(w+10)/2, −(d+10)/2, 0), maximum ((w+10)/2, (d+10)/2, H). |
| PI-02 | Material volume | Match the independent source-replay values in Section 4. |
| PI-03 | Parameters | Exactly five named mm inputs with requested values, no parameter errors; each change reports successful recomputation or restoration. |
| PI-04 | Material and appearance | Final body assigned PETG, density 1.27 g/cm³, colour #2A8696. Reported mass equals measured geometric volume × density / 1,000,000 in kg. |
| PI-05 | Nominal STEP comparison | Pinned restored reference blob `f4da31253e08aed2ce2bd698beef67992d97cc4b`. Comparator reports identical, maximum sampled deviation ≤0.05 mm, absolute volume difference ≤0.05 mm³; sample spacing 0.25 mm. |
| PI-06 | Modeling operations | Nominal counts: box 1, fillet 2, shell 1, extrude 5, sketch rectangular pattern 1, text 1, material creation 1, material assignment 1, solid rectangular pattern 1, plastic boss 0. Implementation check, not a geometric requirement. |

The nominal STEP comparison checks the combined shape, including
the mounting posts, ports, vents, rim and label. The edited-state
tests check envelope, volume and presentation, not each feature separately.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounding coordinates | ±0.0001 mm |
| Volume against independent expectation | ±0.05 mm³ |
| Parameter values | ±0.00000001 mm |
| Density | ±0.000000001 g/cm³ |
| Material-report volume against measured body | ±0.01 mm³ |
| Mass | ±0.000000001 kg or ±0.00001% relative, whichever is larger |
| Body count, closure, parameter names/units, material name, colour and command counts | Exact (colour case-insensitive) |
| STEP comparison | Limits stated in PI-05 |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| PI-01–02 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal bounds and volume; `single_body()` and [`_check_enclosure()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| PI-03 | [`NativeModelProbe.edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). | `doc.open`, `parameters.change`, `parameters.list` |
| PI-04 | [`_verify_presentation()` / `verify_presentation()`](../../../../modules/build/src/cad_model_build/parameter_verification.py); edited states use [`Body.require_presentation()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `assembly.mass_properties`, `material.inspect`, `appearance.list` |
| PI-05 | [`verify_saved_reference()` / `verify_comparison()`](../../../../modules/build/src/cad_model_build/reference_verification.py). | `file.insert_step`, `inspect.compare` |
| PI-06 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations |
| TC-02 Cumulative and restore | Saved nominal model | 6 | `test_parameter_sequence` |
| TC-03 Combined | Saved nominal model | 1 | `test_combined_parameters` |

### TC-01 — Nominal geometry

Build and save the nominal model. Apply PI-01, PI-02 and PI-06.
Check PI-03 and PI-04 in the open document in baseline and focused
mode. In full and regression mode, reopen the saved model, check
PI-01 to PI-04 and compare against the restored STEP (PI-05).

Expected: 95 × 66 × 24 mm, volume 23,844.172022030103 mm³.

### TC-02 — Cumulative changes and restore

Open the saved nominal model once. Change one input per row, retaining
earlier values. Restore all five inputs together in the final row.
Apply PI-01 to PI-04 after each change.

| Step | Change (mm) | Overall size (mm) | Independent volume (mm³) |
| --- | --- | --- | ---: |
| TC-02.01 | w → 87 | 97 × 66 × 24 | 24,283.313614683684 |
| TC-02.02 | d → 58 | 97 × 68 × 24 | 24,846.455207337298 |
| TC-02.03 | H → 26 | 97 × 68 × 26 | 26,106.986172252247 |
| TC-02.04 | t → 2.2 | 97 × 68 × 26 | 28,518.17412900899 |
| TC-02.05 | R → 6 | 97 × 68 × 26 | 28,407.87668549596 |
| TC-02.06 | Restore nominal inputs | 95 × 66 × 24 | 23,844.172022030103 |

The source-replay volumes are retained independent expectations, not
an analytic formula or values fitted to the current model.

### TC-03 — Combined change

Open the saved nominal model. Change all five inputs to the Changed
column of Section 1 in one request. Apply PI-01 to PI-04.

Expected: the same final dimensions and independent volume as
TC-02.05, namely 97 × 68 × 26 mm and 28,407.87668549596 mm³.

This is the regression edit test. Edited states are checked in memory;
the saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Nominal reopen and STEP comparison |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-03 | 7 | No |
| full | TC-01 to TC-03 | 7 | Yes |
| regression | TC-01, TC-03 | 1 | Yes |

The model's ci.yml lists both Python tests in the model group and the
combined edit in the regression group. Plastic Enclosure Pi is excluded
from ordinary DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model plastic-enclosure-pi --verification full
```

All required checks must pass. Local evidence is under
`build/<namespace>/models/plastic-enclosure-pi/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and presentation checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `reference-comparison.json` | Nominal STEP comparison |
| `solidcraft.json` | Observed CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- Edited-state envelope and volume do not prove the individual wall,
  mounting-post, port, vent, fillet or engraving dimensions.
- Only nominal geometry receives a full STEP comparison in this test
  suite. The historical restoration diagnostic compared seven saved
  states; that result is historical evidence, not a current test gate.
- Input ranges, individual isolated edits other than the first width
  change, edited-state save/reopen and Raspberry Pi fit are not qualified.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Independent reference basis

The corrected source replay in [restoration.md](restoration.md) predates
the acceptance candidate. Run 47521106617 qualified the nominal and
five cumulative edits plus the restore against independently produced
STEP files. The retained nominal reference is immutable. The earlier
production STEP represents regressed geometry and must not replace it.

The expected mass for a specified volume V in mm³ is
`m = V × 1.27 / 1,000,000` kg. In the actual material test the mass is
compared with the independently checked measured body volume.

See the [original qualification note](../../../../docs/dhf/history/design/models/basic/plastic_enclosure_pi/verification.md)
for historical development evidence.
