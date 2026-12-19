# Plastic Enclosure — Verification Specification

## 1. Model description

The [Plastic Enclosure](../cbpf/model.py) is an open-top rectangular
shell with a raised lip, one snap fit, two screw bosses and a central
rest. It is centred in XY, with its bottom at Z=0. The lip follows the
top rim and the bosses, snap fit and rest follow the inner floor height.

The accepted design preserves the original production feature positions:
boss centres (−30, −15) and (30, 15) mm; snap arm planes at Y=19 and
20.5 mm. These XY positions do not move when the enclosure length or
width changes. The [production STEP](../reference/README.md) records
the nominal geometry. [model.yml](../model.yml) describes the model.

| Symbol | Meaning | Model parameter | Nominal | Changed |
| --- | --- | --- | ---: | ---: |
| L | Outer length | `length_mm` | 80 mm | 84 mm |
| W | Outer width | `width_mm` | 50 mm | 54 mm |
| H | Shell height before lip | `height_mm` | 30 mm | 32 mm |
| t | Wall and bottom thickness | `wall_mm` | 2 mm | 3 mm |

Fixed dimensions: lip width 1 mm and height 2 mm; snap arm length 14 mm,
thickness 1.5 mm and width 6 mm, triangular catch depth 1 mm and length
2 mm; two Ø7 × 12 mm bosses with Ø2.5 mm bores; 16 × 24 × 3 mm rest.

The independent design basis and previous placement decisions are recorded
in the [historical verification record](../../../../docs/dhf/history/design/models/basic/plastic_enclosure/verification.md).

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the CAD model | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Model and regression groups | [Model ci.yml](../ci.yml) |
| Nominal expectations | TC-01 and STEP reference | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 and TC-03 | [model.verify.py](model.verify.py) |

See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md)
for the choice of inspection method.

## 3. Verification checks

PE stands for Plastic Enclosure.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| PE-01 | Solid and dimensions | One closed body, minimum (−L/2, −W/2, 0), maximum (L/2, W/2, H+2). Volume from Appendix A. |
| PE-02 | Screw bosses and snap arm | Two distinct bore centres (−30, −15) and (30, 15). At each centre, inner radius 1.25 and outer radius 3.5, both cylindrical walls from Z=t to t+12. Snap arm Y-normal planes at 19 and 20.5 mm. |
| PE-03 | Parameters | Exactly four named mm inputs with requested values, no parameter errors; each change reports successful recomputation or restoration. |
| PE-04 | Nominal STEP comparison | Pinned reference blob `6c3474b65b3d9c53359abd4927536806415b256d`. Comparator reports identical, maximum sampled deviation ≤0.05 mm, absolute volume difference ≤0.05 mm³; sample spacing 0.25 mm. |
| PE-05 | Modeling operations | One `solid.box`, one `solid.shell`, one `plastic.lip`, one `plastic.snap_fit`, two `plastic.boss`, one `plastic.rest` in the nominal trace. Implementation check, not a geometry requirement. |

For each cylindrical wall, compare the summed area 2πr × 12 and
area-weighted axial centre Z=t+6. For the snap arm, compare the Y-normal
face coordinates and multiplicities within the interval from 17.5 to
min(22.9, W/2−t−0.1) mm. This excludes the shell wall and other faces in
the tested configurations. The hole-centre map independently checks
the two distinct bore centres.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounds, cylinder radii, centres, axial centre and plane coordinates | ±0.0001 mm |
| Cylinder axis components (sign ignored) | ±0.0001 |
| Absolute Y component of selected plane normal compared with 1 | ±0.0001 |
| Wall area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Volume | ±0.05 mm³ |
| Parameter values | ±0.00000001 mm |
| Body count, closure, hole count, plane multiplicities, parameter names/units and command counts | Exact |
| STEP comparison | Limits stated in PE-04 |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| PE-01 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal bounds and volume; `single_body()` and [`_check_enclosure()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| PE-02 | [`verify_hole_centers()` / `verify_planar_faces()`](../../../../modules/build/src/cad_model_build/parameter_verification.py), [`verify_cylindrical_walls()` / `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py). Edited states use [`Body.require_cylindrical_walls()` / `require_planar_faces()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces` |
| PE-03 | [`NativeModelProbe.edit_sequence()`](../../../../modules/build/src/cad_model_build/model_probe.py), [`verify_table()`](../../../../modules/build/src/cad_model_build/parameter_verification.py). | `doc.open`, `parameters.change`, `parameters.list` |
| PE-04 | [`verify_saved_reference()` / `verify_comparison()`](../../../../modules/build/src/cad_model_build/reference_verification.py). | `file.insert_step`, `inspect.compare` |
| PE-05 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |

## 4. Test cases

| Case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations |
| TC-02 Edit and restore | Saved nominal model | 8 | `test_parameter_sequence` |
| TC-03 Combined | Saved nominal model | 1 | `test_combined_parameters` |

### TC-01 — Nominal geometry

Build and save the nominal model. Apply PE-01 and PE-05. Check PE-02
and PE-03 in the open document in baseline and focused mode; in full
and regression mode, reopen the saved model, check PE-01 to PE-03
and compare with the retained STEP according to PE-04.

Expected: overall 80 × 50 × 32 mm, boss wall interval Z=2 to 14 mm,
fixed XY boss and snap positions, volume 24,697.81851564578 mm³.

### TC-02 — Edit and restore

Open the saved nominal model once. Each pair changes one dimension and
then restores it before the next pair. Apply PE-01 to PE-03 at every
state. Boss XY centres and snap Y planes remain fixed.

| Step | Change (mm) | Overall size (mm) | Boss interval Z (mm) | Volume (mm³) |
| --- | --- | --- | --- | ---: |
| TC-02.01 | H → 32 | 80 × 50 × 34 | 2–14 | 25,705.82 |
| TC-02.02 | H → 30 | 80 × 50 × 32 | 2–14 | 24,697.82 |
| TC-02.03 | t → 3 | 80 × 50 × 32 | 3–15 | 34,657.82 |
| TC-02.04 | t → 2 | 80 × 50 × 32 | 2–14 | 24,697.82 |
| TC-02.05 | L → 84 | 84 × 50 × 32 | 2–14 | 25,561.82 |
| TC-02.06 | L → 80 | 80 × 50 × 32 | 2–14 | 24,697.82 |
| TC-02.07 | W → 54 | 80 × 54 × 32 | 2–14 | 25,801.82 |
| TC-02.08 | W → 50 | 80 × 50 × 32 | 2–14 | 24,697.82 |

The final state matches the nominal design.

### TC-03 — Combined change

Open the saved nominal model. Change all four dimensions to 84, 54,
32 and 3 mm in one request. Apply PE-01 to PE-03.

Expected: overall 84 × 54 × 34 mm, boss interval Z=3 to 15 mm,
fixed XY boss and snap positions, volume 39,177.818515645784 mm³.

This is the regression edit test. Edited states are checked in memory;
the saved nominal document is not overwritten.

## 5. Test execution

| Mode | Cases | Parameter changes | Nominal reopen and STEP comparison |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-03 | 9 | No |
| full | TC-01 to TC-03 | 9 | Yes |
| regression | TC-01, TC-03 | 1 | Yes |

The model's ci.yml lists both Python tests in the model group and the
combined edit in the regression group. Plastic Enclosure is excluded
from ordinary DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model plastic-enclosure --verification full
```

All required checks must pass. Local evidence is under
`build/<namespace>/models/plastic-enclosure/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and face checks |
| `model-checks.json` | Selected Python tests and edited geometry |
| `reference-comparison.json` | Independent nominal STEP comparison |
| `solidcraft.json` | Observed CAD commands |
| `verification-scope.json` | Selected mode |

CI retains selected verification files and the build plan, not every local file.

## 6. Limitations

- XY feature association to the enclosure edges is not part of the accepted
  literal-position design. Upstream [CBPF #210](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/210)
  tracks that separate capability.
- The edited-state checks measure the boss walls and snap planes, not
  the complete shell, lip, snap catch or rest shape independently.
  No bore-floor ray is specified.
- The sampled STEP comparison covers nominal geometry only.
- Only the specified parameter states are tested. Arbitrary input ranges
  and edited-state save/reopen are not qualified.
- Generic evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations

The volume is the sum of the shell, lip, snap fit, two annular bosses
and rest. The shell removes an inner cavity of dimensions
(L−2t) × (W−2t) × (H−t). The lip is a 2 mm high ring, 1 mm wide
along the inner rim.

| Component | Independent formula | Nominal (mm³) | Combined (mm³) |
| --- | --- | ---: | ---: |
| Shell | LWH − (L−2t)(W−2t)(H−t) | 22,112 | 36,576 |
| Lip | 2[(L−2t+2)(W−2t+2) − (L−2t)(W−2t)] | 496 | 512 |
| Snap fit | 14×1.5×6 + 2×1×6/2 | 132 | 132 |
| Two bosses | 2π(3.5²−1.25²)×12 | 805.82 | 805.82 |
| Rest | 16×24×3 | 1,152 | 1,152 |
| Total | Sum | 24,697.82 | 39,177.82 |

The formula reproduces all eight retained edit/restore volume values.
It assumes these features remain separate except for their intended
connections to the shell. Values in the tables are rounded; the tests
use unrounded expectations.
