# Bolted Flange — Verification Specification

## 1. Model description

The [Bolted Flange](../cbpf/model.py) is a round mounting plate with a raised
hub in the centre, a bore through both, and a ring of mounting holes through
the plate. The result is one solid.

The origin is at the centre of the bottom face (X = Y = 0, Z = 0).
The hub sits on top of the plate. The first mounting hole lies on +X;
the others follow at equal angles from +X towards +Y.

This specification checks the geometry at the nominal dimensions and after
parameter changes. The table below defines the expected design values;
[model.yml](../model.yml) describes the model for presentation. The executable
test expectations must agree with the design values.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| D | Flange diameter | `flange_diameter_mm` | 100 mm | 110 mm |
| t | Flange thickness | `flange_thickness_mm` | 10 mm | 12 mm |
| H | Hub diameter | `hub_diameter_mm` | 44 mm | 48 mm |
| h | Hub height | `hub_height_mm` | 16 mm | 20 mm |
| B | Bore diameter | `bore_diameter_mm` | 24 mm | 26 mm |
| d | Mounting hole diameter | `bolt_diameter_mm` | 9 mm | 10 mm |
| P | Bolt circle diameter | `bolt_circle_mm` | 70 mm | 76 mm |
| n | Number of mounting holes | `bolt_count` | 6 | 8 |

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft | CAD system running in a container | [Root ci.yml](../../../../ci.yml), `dependencies.solidcraft` |
| CBPF Forge | Builds the model and provides the measurement interface | [Root ci.yml](../../../../ci.yml), `dependencies.forge` |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | GitHub Actions and `cad_model_ci` select the build mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Python tests for model and regression modes | [Model ci.yml](../ci.yml) |
| Nominal expectations | Values for TC-01 | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02, TC-03 and TC-04 | [model.verify.py](model.verify.py) |

CAD dependency versions are listed in the root `ci.yml`. Measurements come
directly from the SolidCraft model: body data, face data and test rays.
The [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
explains why this method is used.

## 3. Verification checks

BF stands for Bolted Flange. Expected values follow from the requested
parameters (Section 1 and Appendix A), never from the measured model.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| BF-01 | Flange wall | Cylinder of radius D/2 on the Z axis, complete from Z = 0 to t. |
| BF-02 | Hub wall | Cylinder of radius H/2 on the Z axis, complete from Z = t to t + h. |
| BF-03 | Central bore | Cylinder of radius B/2 on the Z axis, complete from Z = 0 to t + h, with a clear axis. |
| BF-04 | Mounting holes | Exactly n distinct centres of cylinders with radius d/2 at the calculated positions. Each wall is complete from Z = 0 to t, with a clear axis. |
| BF-05 | Solid | One closed body. X and Y from −D/2 to +D/2, Z from 0 to t + h. Volume as calculated. |
| BF-06 | Parameters | Exactly the eight user parameters of Section 1 with the requested values and units, no parameter errors or cycles. Each change reports successful recomputation or restoration. |
| BF-07 | Modeling operations | The nominal build uses two `solid.cylinder`, two `solid.hole` and one `solid.pattern.circular` operation. This is an implementation check, not a design requirement. |

**Complete wall.** The faces matching the expected radius, centre and axis
must together have the area 2 × π × r × length. Their area-weighted centre
must be halfway along that length. This check supports split cylinder faces.

**Clear axis.** A ray along the hole axis, sent once from above and once
from below, must hit nothing. The ray response must be valid and contain
no warnings.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounding coordinates, radii, XY centres, wall centre height | ±0.0001 mm |
| Cylinder axis direction | ±0.0001 per vector component, sign ignored |
| Wall area | ±0.01 mm² or ±0.00001% of the expected area, whichever is larger |
| Volume | ±0.01 mm³ |
| Parameter value | ±0.00000001 in the parameter's unit |
| Body count, closure, hole count, clear axes, parameter names and units, operation counts | Exact |

These are numerical CAD comparison limits, not manufacturing tolerances.
A redesign of the limits is deferred ([issue #174](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/174)).

### 3.2 Test functions and CAD operations

The shared functions below belong to the catalog's Python build module.
The nominal checks use `model.expected.yml`; the change tests use
`model.verify.py` and the same shared geometry checks.

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| BF-01–04: cylinder walls and clear axes | [`verify_cylindrical_walls()` and `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py); the edit tests call these through [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py). | SolidCraft `model.faces`, `view.pick` |
| BF-04: hole positions | [`verify_hole_centers()`](../../../../modules/build/src/cad_model_build/parameter_verification.py); also called by `Body.require_cylindrical_walls()` when hole centres are supplied. | SolidCraft `model.faces` |
| BF-05: solid | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal geometry; [`single_body()`](../../../../modules/build/src/cad_model_build/model_probe.py) and [`_check_flange()`](model.verify.py) for edited geometry. | CBPF `engine.measure()` |
| BF-06: parameter changes and values | [`NativeModelProbe.edit()` / `edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py) apply changes and check the response; [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py) checks parameter values. | SolidCraft `doc.open`, `parameters.change`, `parameters.list` |
| BF-07: modeling operations | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands observed during the build. | SolidCraft command trace |

## 4. Test cases

| Test case | What changes | Starting point | Changes | Python test |
| --- | --- | --- | ---: | --- |
| TC-01 Nominal | Nothing | New document | 0 | YAML expectations |
| TC-02 Cumulative | One parameter per step, earlier steps kept | Saved nominal model | 8 | `test_parameter_sequence` |
| TC-03 Individual | One parameter only | Saved nominal model, for each case | 7 | One per case |
| TC-04 Combined | All eight parameters at once | Saved nominal model | 1 | `test_combined_parameters` |

TC-01 checks BF-01 to BF-07. The change tests repeat BF-01 to BF-06.
Edited models are never saved. The saved nominal model stays as it was.

### TC-01 — Nominal geometry

1. Build the model in a new document with the nominal inputs and save it.
2. Check body measurements and modeling operations (BF-05 and BF-07).
3. In baseline and focused mode, check BF-01 to BF-04 and BF-06 in the open
   document. In full and regression mode, reopen the saved model and check
   BF-01 to BF-06 in that document.

Expected: height 26 mm, six mounting holes, volume 87,289.15 mm³.
All seven checks must pass.

### TC-02 — Cumulative changes

Open the saved nominal model once. Make the changes in the order below.
After each step, apply BF-01 to BF-06, using all changes made so far.

| Step | Change | Height (mm) | P (mm) | n | Volume (mm³) |
| --- | --- | ---: | ---: | ---: | ---: |
| TC-02.01 | t → 12 mm | 28 | 70 | 6 | 101,328.93 |
| TC-02.02 | h → 20 mm | 32 | 70 | 6 | 105,601.50 |
| TC-02.03 | P → 76 mm | 32 | 76 | 6 | 105,601.50 |
| TC-02.04 | n → 8 | 32 | 76 | 8 | 104,074.68 |
| TC-02.05 | d → 10 mm | 32 | 76 | 8 | 102,642.12 |
| TC-02.06 | B → 26 mm | 32 | 76 | 8 | 100,128.84 |
| TC-02.07 | H → 48 mm | 32 | 76 | 8 | 105,909.37 |
| TC-02.08 | D → 110 mm | 32 | 76 | 8 | 125,701.41 |

### TC-03 — Individual changes

For each case, open the saved nominal model, change one parameter and apply
BF-01 to BF-06. All other parameters remain nominal. A change of t alone is
already covered by TC-02.01.

| Case | Change | Python test | Height (mm) | P (mm) | n | Volume (mm³) |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| TC-03.01 | h → 20 mm | `test_hub_height` | 30 | 70 | 6 | 91,561.72 |
| TC-03.02 | P → 76 mm | `test_bolt_circle` | 26 | 76 | 6 | 87,289.15 |
| TC-03.03 | n → 8 | `test_bolt_count` | 26 | 70 | 8 | 86,016.81 |
| TC-03.04 | d → 10 mm | `test_bolt_diameter` | 26 | 70 | 6 | 86,393.80 |
| TC-03.05 | B → 26 mm | `test_bore_diameter` | 26 | 70 | 6 | 85,247.12 |
| TC-03.06 | H → 48 mm | `test_hub_diameter` | 26 | 70 | 6 | 91,913.58 |
| TC-03.07 | D → 110 mm | `test_flange_diameter` | 26 | 70 | 6 | 103,782.51 |

### TC-04 — Combined change

Open the saved nominal model. Change all eight parameters to the Changed
values of Section 1 in one step. Apply BF-01 to BF-06.

Expected: height 32 mm, eight mounting holes, volume 125,701.41 mm³.

This is the regression edit test. It shows that the model can still be
edited, not that each parameter works on its own. TC-02 and TC-03 cover that.

## 5. Test execution

### 5.1 Modes

| Mode | Test cases | Parameter changes | Check nominal model after reopen |
| --- | --- | ---: | --- |
| `baseline` | TC-01 | 0 | No |
| `regression` | TC-01, TC-04 | 1 | Yes |
| `focused` | TC-01 to TC-04 | 16 | No |
| `full` | TC-01 to TC-04 | 16 | Yes |

The model's `ci.yml` defines `verification.model` (all nine Python tests)
and `verification.regression` (the combined change). The
[CI description](../../../../docs/dhf/architecture/ci.md) defines when CI uses each mode.

To run the full test locally, from the repository root, with Python 3.12,
PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model bolted-flange --verification full
```

Use `--verification regression` for the shorter repeat test. This command
does not publish the model.

### 5.2 Pass and fail

The model passes when every required check of every selected test case
passes. A failure stops the remaining checks for this model.

### 5.3 Evidence

Local results are written to `build/<namespace>/models/bolted-flange/`.

| File | Content | Modes |
| --- | --- | --- |
| `measurements.json` | Body measurements of the nominal build | All |
| `parameter-baseline.json` | Nominal parameters and face checks | baseline, focused |
| `parameter-verification.json` | Nominal parameters and geometry after reopen | regression, full |
| `model-checks.json` | Per Python test: parameters, measurements and result | All except baseline |
| `solidcraft.json` | Observed CAD commands for BF-07 | All |
| `verification-scope.json` | Which mode ran | All |

The build plan in `build/<namespace>/build-plan.json` records the selected
model and test groups. CI retains selected verification files and the plan
as artifacts; BF-07 also reports its result in the CI log.

## 6. Limitations

**Geometry and parameter coverage**

- A ray only tests the hole axis. It does not find an obstruction beside it.
- Wall and volume checks cannot rule out every extra cut or addition.
- Only the specified parameter states are tested; valid input ranges are
  not established. Edited models are not saved and reopened.
- This specification does not check the exported STEP file.

**Recorded evidence**

- The cylinder wall report records the expected radius and centre, not
  the measured values. Area and axial centre are measured.
- Results do not contain a complete record of comparison limits or
  structured BF and TC identifiers. Use the test names and Section 4.
- The PR verification artifact does not include `measurements.json`,
  `parameter-baseline.json` or `solidcraft.json`.

Generic improvements to the test evidence belong to
[the infrastructure review (i004)](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations

### Height

Height = t + h

### Mounting hole centres

For hole i = 0 … n − 1:

- angle = i × 360° / n
- X = P/2 × cos(angle)
- Y = P/2 × sin(angle)

| Hole | Nominal (X, Y) in mm | Changed (X, Y) in mm |
| --- | --- | --- |
| 1 | (35, 0) | (38, 0) |
| 2 | (17.5, 30.31089) | (26.87006, 26.87006) |
| 3 | (−17.5, 30.31089) | (0, 38) |
| 4 | (−35, 0) | (−26.87006, 26.87006) |
| 5 | (−17.5, −30.31089) | (−38, 0) |
| 6 | (17.5, −30.31089) | (−26.87006, −26.87006) |
| 7 | — | (0, −38) |
| 8 | — | (26.87006, −26.87006) |

### Volume

V = π/4 × [(D² − B² − n × d²) × t + (H² − B²) × h]

| Part | Nominal (mm³) | Changed (mm³) |
| --- | ---: | ---: |
| Flange plate | 78,539.82 | 114,039.81 |
| Hub | 24,328.49 | 36,191.15 |
| Bore | −11,762.12 | −16,989.73 |
| Mounting holes | −3,817.04 | −7,539.82 |
| **Total** | **87,289.15** | **125,701.41** |

The values shown are rounded. The tests compare with unrounded values.
