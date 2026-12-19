# CSG Cube — Verification Specification

## 1. Model description

The [CSG Cube](../cbpf/model.py) demonstrates constructive solid geometry.
Intersect a centred cube with a sphere, then subtract three cylinders along
the X, Y and Z axes. The resulting solid has rounded outer corners and
three crossing bores. Its centre is the world origin.

One user parameter controls all dimensions. The sphere radius and bore
radius are derived expressions, not additional named parameters.

| Symbol | Meaning | Model parameter or expression | Nominal | Larger | Smaller |
| --- | --- | --- | ---: | ---: | ---: |
| s | Cube side | `size_mm` | 50 mm | 60 mm | 40 mm |
| R | Sphere radius | s/1.5 | 33.3333 mm | 40 mm | 26.6667 mm |
| r | Bore radius | s/3 | 16.6667 mm | 20 mm | 13.3333 mm |
| — | Cylinder length | s | 50 mm | 60 mm | 40 mm |

The construction follows the [original design](../../../../docs/dhf/history/design/models/basic/csg_cube/verification.md).
[model.yml](../model.yml) describes it for presentation. Verification
uses independently calculated bounds and volume, not measured candidate
values.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the CAD model | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 and TC-03 | [model.verify.py](model.verify.py) |

The [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
explains the choice of inspection method.

## 3. Verification checks

CSG stands for constructive solid geometry.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| CSG-01 | Solid and dimensions | One closed body, minimum (−s/2, −s/2, −s/2), maximum (s/2, s/2, s/2). Each bounding coordinate must be within ±0.0001 mm. |
| CSG-02 | Material volume | 36,621.8354519 × (s/50)³ mm³ within ±1 mm³. Appendix A gives the independent derivation. |
| CSG-03 | Parameters | Exactly one user parameter, `size_mm`, with unit mm and the requested value within ±0.00000001 mm. Neither `sphere_radius_mm` nor `bore_radius_mm` may exist as a named parameter. No parameter errors; each change must report successful recomputation or restoration. |

The volume limit is about 0.003% of the nominal volume. These are
numerical CAD comparison limits, not manufacturing tolerances.

### 3.1 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| CSG-01–02 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal geometry; [`single_body()`](../../../../modules/build/src/cad_model_build/model_probe.py) and [`_check_scale()`](model.verify.py) for edited geometry. | CBPF `engine.measure()` |
| CSG-03 | [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py) checks names, values, units and forbidden parameters; [`NativeModelProbe.edit()` / `edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py) apply and check parameter changes. | SolidCraft `doc.open`, `parameters.change`, `parameters.list` |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations |
| TC-02 Scale up | Saved nominal model | 1 | `test_scale_up` |
| TC-03 Scale down | Saved nominal model | 1 | `test_scale_down` |

### TC-01 — Nominal geometry

Build the 50 mm model and save the CAD document. Apply CSG-01 and CSG-02.
Check CSG-03 in the open document in baseline and focused mode; in full
and regression mode, reopen the saved document and check CSG-01 to CSG-03.

Expected: one closed body, bounds ±25 mm in each direction and volume
36,621.8354519 mm³.

### TC-02 — Scale up

Open the saved nominal model. Change `size_mm` to 60 mm. Apply
CSG-01 to CSG-03.

Expected: bounds ±30 mm and volume 63,282.531660883185 mm³.
This is the regression edit test.

### TC-03 — Scale down

Open the saved nominal model independently of TC-02. Change
`size_mm` to 40 mm. Apply CSG-01 to CSG-03.

Expected: bounds ±20 mm and volume 18,750.379751372802 mm³.

Both edited states are checked in memory. The saved nominal document
is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Check nominal model after reopen |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-03 | 2 | No |
| full | TC-01 to TC-03 | 2 | Yes |
| regression | TC-01, TC-02 | 1 | Yes |

The model's ci.yml lists both Python tests in the model group and the
scale-up test in the regression group. There is only one user parameter;
a separate combined edit would repeat an existing test.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model csg-cube --verification full
```

All required checks must pass. CSG Cube is excluded from ordinary DEV
builds but can be selected explicitly.

| Local result file (build/<namespace>/models/csg-cube/) | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and geometry checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- Bounds and volume do not prove the individual sphere or bore radii,
  wall shape or the free passage of all three bores.
- The intersecting cylinders have trimmed walls; a complete cylindrical
  wall assertion would not describe this model.
- The tests do not inspect the Boolean command sequence or compare an
  independent STEP reference.
- Only three sizes are tested. Edited-state save/reopen and arbitrary
  parameter ranges are not qualified.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Independent volume calculation

By reflection and permutation symmetry, the remaining material is 48
times the volume in the sector x ≥ y ≥ z ≥ 0. With a = s/2, R = s/1.5
and r = s/3, the cube and sphere limit x to

`y ≤ x ≤ min(a, sqrt(R² − y² − z²))`.

In this sector the three bores are avoided if y² + z² ≥ r².
Integrate the x-interval length over 0 ≤ z ≤ y ≤ a, excluding points
with no valid x interval or inside the bore condition, and multiply by 48.

At s = 50 mm, the retained independent numerical quadrature gives
36,621.8354519 mm³. All lengths are proportional to s, hence volume
scales by (s/50)³.

| Size (mm) | Bounds on each axis (mm) | Expected volume (mm³) |
| --- | --- | ---: |
| 40 | −20 to 20 | 18,750.38 |
| 50 | −25 to 25 | 36,621.84 |
| 60 | −30 to 30 | 63,282.53 |

Values in the table are rounded; the tests use the unrounded volume
expectation and cubic scaling law.
