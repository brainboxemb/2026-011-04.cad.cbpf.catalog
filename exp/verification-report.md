# CAD build verification report

Recorded: 2026-12-16T06:45:44+00:00
Source: `exp` / `2cfdc55d5f5c9ec2178ff65e4afcac9232db7cae`
CBPF: `84e953381052c73319491a52aea43ddcc3c7234a` (step0121)
SolidCraft: 0.57.0
Build result: **passed**
Total build pipeline: 15.91 s
CAD build and verification: 3.76 s

GitHub Actions run 49737538390, attempt 1.

This report covers only the selected variants in this attempt. A previous run or an unselected model is not current qualification. Phase and RPC durations are inclusive and can overlap.

## Results by model variant

| Variant | Profile | Build | Verification | Coverage | Recorded parameter-change calls | Seconds |
|---|---|---|---|---|---:|---:|
| bolted-flange | full | passed | passed | performed | 16 | 3.75 |

### bolted-flange

Build: **passed**. Verification: **passed**. Profile: **full**. Coverage: **performed**.

[Verification specification](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2cfdc55d5f5c9ec2178ff65e4afcac9232db7cae/models/basic/bolted_flange/verify/verification.md): `models/basic/bolted_flange/verify/verification.md`.

Independent expectations: [`models/basic/bolted_flange/verify/model.expected.yml`](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/2cfdc55d5f5c9ec2178ff65e4afcac9232db7cae/models/basic/bolted_flange/verify/model.expected.yml).

Nominal geometry (aggregate overview; individual body checks remain authoritative).

| Quantity | Expected | Observed |
|---|---:|---:|
| Bodies | 1 | 1 |
| Closed bodies | 1 | 1 |
| Volume (mm³) | 87289.151880 | 87289.151880 |
| Bounds (mm) | (-50, -50, 0) to (50, 50, 26) | (-50, -50, -2.05814788e-16) to (50, 50, 26) |

Individual body limits: 0.0001 mm; 0.01 mm³.


| Verification evidence | Result |
|---|---|
| [Nominal geometry](models/bolted-flange/measurements.json) | passed |
| [Parameter verification](models/bolted-flange/parameter-verification.json) | passed |
| [Model-specific checks](models/bolted-flange/model-checks.json) | passed |
| Independent STEP comparison | not applicable |
| Assembly verification | not applicable |
| Joint verification | not applicable |
| Drawing exports | not applicable |

Declared parameter sequence: 0 completed edits; edited reopens passed: 0.

Declared edits: 0 completed / 0 planned.
Edited assembly reopens: 0 passed / 0 planned.

Model-specific tests: 9 passed / 9 selected; 9 recorded.

Model-specific checks: 9 recorded tests, 16 recorded edits. These can share transactions with the declared parameter sequence.
- test_bolt_circle: **passed**; 1 recorded edits.
- test_bolt_count: **passed**; 1 recorded edits.
- test_bolt_diameter: **passed**; 1 recorded edits.
- test_bore_diameter: **passed**; 1 recorded edits.
- test_flange_diameter: **passed**; 1 recorded edits.
- test_hub_diameter: **passed**; 1 recorded edits.
- test_hub_height: **passed**; 1 recorded edits.
- test_parameter_sequence: **passed**; 8 recorded edits.
- test_combined_parameters: **passed**; 1 recorded edits.

Returned parameter-change commands (elapsed command time, not total verification).
Feature counts are reported by SolidCraft; zero does not prove that geometry was unchanged.

| Sequence or test | Requested values | Seconds | Recomputed | Restored |
|---|---|---:|---:|---:|
| test_bolt_circle | bolt_circle_mm=76 | 0.11 | 7 | 1 |
| test_bolt_count | bolt_count=8 | 0.13 | 5 | 1 |
| test_bolt_diameter | bolt_diameter_mm=10 | 0.12 | 6 | 1 |
| test_bore_diameter | bore_diameter_mm=26 | 0.03 | 1 | 0 |
| test_flange_diameter | flange_diameter_mm=110 | 0.12 | 8 | 1 |
| test_hub_diameter | hub_diameter_mm=48 | 0.04 | 5 | 0 |
| test_hub_height | hub_height_mm=20 | 0.04 | 5 | 0 |
| test_parameter_sequence | flange_thickness_mm=12 | 0.11 | 8 | 1 |
| test_parameter_sequence | hub_height_mm=20 | 0.04 | 5 | 0 |
| test_parameter_sequence | bolt_circle_mm=76 | 0.10 | 7 | 1 |
| test_parameter_sequence | bolt_count=8 | 0.12 | 5 | 1 |
| test_parameter_sequence | bolt_diameter_mm=10 | 0.13 | 6 | 1 |
| test_parameter_sequence | bore_diameter_mm=26 | 0.03 | 1 | 0 |
| test_parameter_sequence | hub_diameter_mm=48 | 0.04 | 5 | 0 |
| test_parameter_sequence | flange_diameter_mm=110 | 0.19 | 8 | 1 |
| test_combined_parameters | flange_thickness_mm=12, hub_height_mm=20, bolt_circle_mm=76, bolt_count=8, bolt_diameter_mm=10, bore_diameter_mm=26, hub_diameter_mm=48, flange_diameter_mm=110 | 0.13 | 9 | 0 |

| CAD phase | Calls | Failed | Total (s) |
|---|---:|---:|---:|
| focused_model_checks | 1 | 0 | 2.74 |
| parameter_edit | 16 | 0 | 1.49 |
| execute_model | 1 | 0 | 0.21 |
| measure_save | 1 | 0 | 0.16 |
| snapshot | 1 | 0 | 0.10 |
| parameter_verification | 1 | 0 | 0.09 |
| verify_document_reset_open | 10 | 0 | 0.07 |
| load_model | 1 | 0 | 0.06 |
| build_document_reset | 1 | 0 | 0.00 |
| export_step | 1 | 0 | 0.00 |

Direct RPC timings cover catalog-issued SolidCraft calls only. Individual commands inside model generation (execute_model) are not measured here.

| Most expensive recorded direct RPCs | Calls | Total (s) | Mean (s) |
|---|---:|---:|---:|
| parameters.change | 16 | 1.49 | 0.09 |
| model.faces | 17 | 0.39 | 0.02 |
| view.pick | 17 | 0.19 | 0.01 |
| parameters.list | 63 | 0.03 | 0.00 |
| doc.open | 10 | 0.03 | 0.00 |

