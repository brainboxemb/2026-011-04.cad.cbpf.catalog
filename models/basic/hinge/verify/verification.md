# Hinge — Verification Specification

## 1. Model description

The [Hinge](../cbpf/model.py) consists of two identical leaves joined
by a revolute joint (a connection allowing rotation about one axis).
Each leaf is the union of a rectangular plate and a solid cylindrical
knuckle. Leaf A is fixed; Leaf B rotates. The joint starts at 60°,
with limits of 0° and 180°.

| Design dimension | Value |
| --- | ---: |
| Plate length × width × thickness | 40 × 30 × 3 mm |
| Knuckle diameter × length | 8 × 40 mm |
| Knuckle axis centre at its local X=0 end | (0, 33, 4) mm |
| Knuckle extrusion direction | +X |
| Joint frame origin on each leaf | (0, 33, 4) mm |
| Joint frame Z / outward rim normal | (−1, 0, 0) |
| Joint frame X / clocking direction | (0, 0, −1) |
| Initial angle | 60° |
| Joint limits | 0–180° |

The dimensions are fixed design values, not user-editable CAD parameters.
The [supplied SolidCraft source](../reference/SOURCE.md) defines the
geometry and original assembly position. [model.yml](../model.yml)
describes the model for presentation. Each leaf is joined internally
into one solid; the two leaves remain independent components.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build the leaves, create the joint and measure positions | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Model selection | Model identity and build settings | [Model ci.yml](../ci.yml) |
| Expected geometry and motion | TC-01 to TC-04 | [model.expected.yml](model.expected.yml) |
| Joint test functions | Inspect, drive, save and reopen | [joint_verification.py](../../../../modules/build/src/cad_model_build/joint_verification.py) |

See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
for the inspection method.

## 3. Verification checks

HG identifies the hinge checks.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| HG-01 | Leaf geometry | Exactly two closed solids, each 5,576.40676623066 mm³. Fixed bounds (0,0,0) to (40,37,8) mm. Moving bounds follow the angle-specific table in Section 4. |
| HG-02 | Joint and components | Exactly one active revolute joint named Hinge, only angular motion, 0–180° limits, two distinct resolved components with one body each, no root body. Leaf A grounded and Leaf B free. |
| HG-03 | Joint frames and pose | Local frame matches Section 1 on each leaf; world origins coincide and Z axes oppose. Non-flipped joint. Fixed transform is identity; moving transform matches Appendix A at the requested or limited angle. |
| HG-04 | Motion and persistence | All six drive requests give the expected angle, with no errors, conflicts, contact or loop stops. Out-of-range requests report a held value and warning. After saving and reopening at 90°, joint and component IDs, pose and geometry match; final drive restores 60°. |
| HG-05 | Parameters and operations | No user parameters; exactly one `joint.create` and zero `occurrence.move` operations in the build trace. |

HG-01 uses unordered geometry matching rather than the order in which
the CAD system lists bodies. HG-02 and HG-03 also inspect the component
tree and actual occurrence transforms. The joint is not simulated by
manually rotating Leaf B.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Body bounding coordinates | ±0.0001 mm |
| Volume per leaf | ±0.01 mm³ |
| Joint angle and limit values | ±0.0000001° |
| Joint origin coordinates and transform translations | ±0.0000001 mm |
| Frame vectors and rotation matrix entries | ±0.0000001 per entry |
| Body count, closure, IDs, component ownership, grounding, joint type, flip, suppression, parameter inventory and command counts | Exact |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| HG-01 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) | CBPF `engine.measure()` |
| HG-02–03 | [`verify_current_joint()` / `observe_joint()`](../../../../modules/build/src/cad_model_build/joint_verification.py) | `joint.inspect`, `component.list` |
| HG-04 | [`verify_saved_joint()` / `drive_joint()`](../../../../modules/build/src/cad_model_build/joint_verification.py); repeat HG-01–03 | `joint.drive`, `doc.open`, CBPF `engine.save()` |
| HG-05 | [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py), [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) | `parameters.list`, SolidCraft command trace |

## 4. Test cases

| Case | Starting point | Operation |
| --- | --- | --- |
| TC-01 Nominal | New document | Build at 60° |
| TC-02 Travel | Reopened nominal model | Drive 0°, 90°, 180° |
| TC-03 Limits | End of TC-02 | Request 181°, −1° |
| TC-04 Restore | End of TC-03 | Drive 60° |

### TC-01 — Initial assembly

Build and save the assembly. Apply HG-01–03 and HG-05. The fixed leaf
has the bounds stated above. The moving leaf at 60° has minimum
(−40, 29, −26.5788383249) and maximum (0, 48.6339745962, 8) mm.

### TC-02 to TC-04 — Travel, limits and restore

Reopen the saved model, recheck the original pose and execute the
following sequence without rebuilding the leaves. Apply HG-01–04 at
each step. The fixed leaf retains its original transform and bounds;
both leaf volumes stay constant.

| Case / step | Requested angle | Expected angle | Moving minimum XYZ (mm) | Moving maximum XYZ (mm) |
| --- | ---: | ---: | --- | --- |
| TC-02.01 | 0° | 0° | (−40,29,0) | (0,66,8) |
| TC-02.02 | 90° | 90° | (−40,29,−29) | (0,37,8) |
| TC-02.03 | 180° | 180° | (−40,0,0) | (0,37,8) |
| TC-03.01 | 181° | 180° | (−40,0,0) | (0,37,8) |
| TC-03.02 | −1° | 0° | (−40,29,0) | (0,66,8) |
| TC-04.01 | 60° | 60° | (−40,29,−26.5788383249) | (0,48.6339745962,8) |

At TC-02.02 save to a temporary document, reopen it and recheck
the 90° state before continuing. TC-03 must explicitly report that
the requested values were limited. TC-04 restores the original 60°
pose in memory; the original saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Drive requests | Save/reopen at 90° |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| full | TC-01 to TC-04 | 6 | Yes |
| regression | TC-01 to TC-04 | 6 | Yes |
| focused | Not supported for this model | — | — |

The YAML `joint_motion` section defines the complete ordered sequence
and the reopen checkpoint. Full and regression run that same sequence.
There is no model-local Python parameter test, so no
`verification.model` or `verification.regression` list in ci.yml.
The focused mode requires a Python test file and is not applicable.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model hinge --verification full
```

All required checks must pass. Hinge is excluded from ordinary DEV
builds but can be selected explicitly.

| Local result file (build/<namespace>/models/hinge/) | Content |
| --- | --- |
| `measurements.json` | Initial geometry |
| `joint-baseline.json` | Initial joint, component IDs, transforms and geometry |
| `joint-verification.json` | Six drive responses, observations and reopened 90° pose |
| `parameter-baseline.json` / `parameter-verification.json` | Empty user parameter inventory |
| `solidcraft.json` | Observed CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- Envelope, volume and pose do not independently prove every leaf face.
  No independent STEP comparison is specified for this model.
- The six requests test the joint behavior and limits, not continuous
  collision-free motion, hinge strength, fit or manufacturability.
- This is a fixed-dimension joint example, not a complete physical
  pin-and-knuckle hinge with clearance.
- The 90° state is saved and reopened; the restored 60° state is checked
  in memory. No other edited persistence checkpoints are required.

## Appendix A — Independent calculations

### Leaf volume

The plate cross-section has area 30 × 3 = 90 mm². The knuckle
cross-section is a circle of radius 4 mm centred at (Y,Z)=(33,4).
Subtract their overlap from the sum of their areas. The overlap is

```text
A_overlap = integral from y=33-sqrt(15) to 30
            of [sqrt(16-(y-33)^2)-1] dy
V = 40 * (90 + 16*pi - A_overlap)
```

The overlap area is 0.85531330167 mm² and the leaf volume is
5,576.40676623066 mm³.

### Moving leaf pose

Use the row-vector transform convention of the supplied SolidCraft
source. For angle θ, let c=cos(θ), s=sin(θ). The moving leaf transform is

```text
[-1,  0, 0, 0]
[ 0, -c, s, 0]
[ 0,  s, c, 0]
[ 0, Ty,Tz, 1]

Ty = 33 + 33*c - 4*s
Tz =  4 - 33*s - 4*c
```

This keeps the local joint origin (0,33,4) at the same world location.
Transform the plate's eight corners and combine their extrema with the
knuckle bounds (X=−40..0, Y=29..37, Z=0..8). This gives every moving
bound in Section 4, independently of the measured candidate.

The historical [qualification record](../../../../docs/dhf/history/design/models/basic/hinge/qualification.md)
documents the source-frame correction and earlier acceptance.
