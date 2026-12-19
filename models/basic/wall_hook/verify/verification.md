# Wall Hook — Verification Specification

## 1. Model description

The [Wall Hook](../cbpf/model.py) is a reinforced hook with a triangular
window and two mounting holes in its wall-facing rib. A separate access
bore through the diagonal reinforcement allows a screwdriver to reach
the lower screw. The hook is one solid, centred across its width on Y=0,
with its wall face at X=0 and its bottom at Z=0.

The nominal geometry is defined by the retained production design and
[STEP reference](../reference/README.md). [model.yml](../model.yml)
describes the model for presentation. The drawing is declared separately
in [wall_hook_drawing.py](../cbpf/wall_hook_drawing.py) and attached to
the same component.

| Model parameter | Meaning | Nominal | Changed in TC-03 |
| --- | --- | ---: | ---: |
| `overall_height_mm` | Overall height | 57 mm | — |
| `thickness_mm` | Width along Y | 15 mm | — |
| `rib_mm` | Rib thickness | 6 mm | — |
| `opening_width_mm` | Hook opening width | 20 mm | — |
| `opening_depth_mm` | Hook opening depth | 25 mm | — |
| `short_tip_rise_mm` | Short tip rise | 10 mm | — |
| `short_outer_height_mm` | Short tip outer height | 16 mm | — |
| `hole_diameter_mm` | Mounting hole diameter | 4.2 mm | 4.4 mm |
| `upper_hole_from_top_mm` | Upper hole offset from top | 10 mm | 11 mm |
| `lower_hole_from_bottom_mm` | Lower hole offset from bottom | 17 mm | — |
| `front_hole_chamfer_mm` | Screw-entry chamfer | 1 mm | 0.8 mm |
| `rear_hole_relief_mm` | Wall-side relief | 0.3 mm | 0.4 mm |
| `tool_access_diameter_mm` | Lower screw tool access | 8 mm | — |
| `face_chamfer_mm` | Front/back edge chamfer | 1.5 mm | — |
| `profile_fillet_mm` | Outer profile fillet | 2 mm | — |
| `window_fillet_mm` | Window fillet | 2 mm | — |

A dash means the parameter stays nominal. Both tested configurations
have overall dimensions 32 × 15 × 57 mm in X, Y and Z.

## 2. Test environment

| Component | Role | Defined in |
| --- | --- | --- |
| SolidCraft / CBPF Forge | Build and measure the native CAD model | [Root ci.yml](../../../../ci.yml) |
| Test runner | `cad_model_build`, Python 3.12 | [Verification guide](../../../../docs/dhf/architecture/verification.md) |
| CI | Selects model and mode | [CI description](../../../../docs/dhf/architecture/ci.md) |
| Test selection | Full and regression Python tests | [Model ci.yml](../ci.yml) |
| Nominal expectations | Dimensions, parameters, STEP reference | [model.expected.yml](model.expected.yml) |
| Parameter change tests | TC-02 to TC-04 | [model.verify.py](model.verify.py) |

The geometry is measured in SolidCraft. The nominal shape is also
compared with an independent STEP reference in full and regression mode.
See the [verification strategy](../../../../docs/dhf/architecture/verification-strategy.md).

## 3. Verification checks

WH stands for Wall Hook.

| ID | Subject | Pass criterion |
| --- | --- | --- |
| WH-01 | Solid | One closed body; nominal bounds (0, −7.5, 0) to (32, 7.5, 57), within ±0.0001 mm per coordinate. Nominal volume 10,142.262488640554 mm³; changed volume as calculated in Appendix A, within ±0.05 mm³. |
| WH-02 | Mounting bores | Two cylindrical walls along X, at (Y,Z) = (0,47) and (0,17) nominally. Radius 2.1 mm, straight interval X=0.3 to 5 mm. After an edit, use the requested diameter, offsets and entry depths. Both axes must be clear. |
| WH-03 | Nominal shape | Compare with the pinned production STEP, including profile, window, access bore and chamfers. Comparator must report identical; maximum sampled deviation ≤0.05 mm and absolute volume difference ≤0.05 mm³, spacing 0.25 mm. |
| WH-04 | Parameters and appearance | Exactly sixteen user inputs with specified values and units, no parameter errors or cycles. Edits must recompute or restore successfully. Display colour #FFD21A. |
| WH-05 | Modeling operations | Nominal trace has one `solid.fillet`, three `sketch.fillet`, one `solid.chamfer` and four `solid.hole` commands. This is an implementation check. |
| WH-06 | Drawing output | The declared drawing builds and exports PDF and PNG; inspection JSON contains sheets. The runner checks file formats and nonempty output, not every drawing dimension. |

The expected straight cylindrical length is rib thickness minus the front
chamfer and rear relief. Compare its total area (2πr × length) and
area-weighted centre along X. Check a ray from each end of the bore axis.

### 3.1 Comparison limits

| Quantity | Limit |
| --- | --- |
| Bounds, cylinder radii and transverse centre coordinates | ±0.0001 mm |
| Cylinder axis direction | ±0.0001 per vector component, sign ignored |
| Cylinder axial centre | ±0.01 mm |
| Wall area | ±0.01 mm² or ±0.00001% of expected area, whichever is larger |
| Material volume | ±0.05 mm³ |
| Parameter values | ±0.00000001 in the parameter's unit |
| Body count, closure, parameter names/units, colour, clear axes and command counts | Exact |

These are numerical CAD comparison limits, not manufacturing tolerances.

### 3.2 Test functions and CAD operations

| Check | Test function and implementation | CAD interface |
| --- | --- | --- |
| WH-01 | [`verify_measurements()`](../../../../modules/build/src/cad_model_build/measurements.py) for nominal geometry; `single_body()` and [`_check_design()`](model.verify.py) after edits. | CBPF `engine.measure()` |
| WH-02 | [`verify_cylindrical_walls()` and `_verify_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/cylindrical_verification.py); edit tests use [`Body.require_cylindrical_walls()`](../../../../modules/build/src/cad_model_build/model_probe.py). | `model.faces`, `view.pick` |
| WH-03 | [`verify_saved_reference()` / `verify_comparison()`](../../../../modules/build/src/cad_model_build/reference_verification.py). | SolidCraft `inspect.compare` |
| WH-04 | [`verify_table()` / `_verify_appearance()`](../../../../modules/build/src/cad_model_build/parameter_verification.py); edit tests use `NativeModelProbe.edit_sequence()` and `Body.require_appearance()`. | `doc.open`, `parameters.change`, `parameters.list`, `appearance.list` |
| WH-05 | [`execute_model()`](../../../../modules/build/src/cad_model_build/snapshot.py) counts commands. | SolidCraft command trace |
| WH-06 | [`export_declared_drawings()` / `_verify_artifacts()`](../../../../modules/build/src/cad_model_build/drawing_artifacts.py). | CBPF drawing creation, inspection and export |

## 4. Test cases

| Test case | Starting point | Changes | Test |
| --- | --- | ---: | --- |
| TC-01 Nominal | New document | 0 | YAML expectations and drawing export |
| TC-02 Edit and restore | Saved nominal model | 8 | `test_parameter_sequence` |
| TC-03 Combined edit | Saved nominal model | 1 | `test_combined_parameters` |
| TC-04 Window radius | Saved nominal model | 2 | `test_window_radius` |

### TC-01 — Nominal geometry

Build the nominal model, export the declared drawing and save the native
document. Check WH-01, WH-02, WH-04 and WH-05, and the drawing output
(WH-06). In full and regression mode, check the saved nominal geometry,
parameters and appearance after reopen and compare the nominal geometry
with the retained STEP (WH-03).

### TC-02 — Edit and restore

Open the saved nominal model once. Apply each change in order, retaining
earlier values. Each pair changes one input and restores it before the
next pair. Check WH-01, WH-02 and WH-04 at every step.

| Step | Change (mm) | Upper hole Z (mm) | Straight X interval (mm) | Expected volume (mm³) |
| --- | --- | ---: | --- | ---: |
| TC-02.01 | Diameter → 4.4 | 47 | [0.3, 5] | 10,125.367003 |
| TC-02.02 | Diameter → 4.2 | 47 | [0.3, 5] | 10,142.262489 |
| TC-02.03 | Front chamfer → 0.8 | 47 | [0.3, 5.2] | 10,148.034642 |
| TC-02.04 | Front chamfer → 1 | 47 | [0.3, 5] | 10,142.262489 |
| TC-02.05 | Rear relief → 0.4 | 47 | [0.4, 5] | 10,141.261368 |
| TC-02.06 | Rear relief → 0.3 | 47 | [0.3, 5] | 10,142.262489 |
| TC-02.07 | Upper offset → 11 | 46 | [0.3, 5] | 10,142.262489 |
| TC-02.08 | Upper offset → 10 | 47 | [0.3, 5] | 10,142.262489 |

The final state matches the nominal geometry and colour.

### TC-03 — Combined edit

Open the saved nominal model. Change the four inputs in Section 1 in
one request. Check WH-01, WH-02 and WH-04.

Expected: unchanged overall dimensions and colour, two Ø4.4 bores,
upper Z=46 mm, lower Z=17 mm, straight X interval [0.4, 5.2] mm,
volume 10,130.320247766707 mm³ within ±0.05 mm³.

This is the regression edit test. It does not replace the individual
edit/restore checks. Edited states are checked in memory, not saved.

### TC-04 — Window radius edit and restore

Change the radius from 2 to 1.8 mm and restore it to 2 mm in the saved
model. Both states must contain one closed solid. In the XZ triangle the
upper left interior angle is 90° and upper right is 45°. With window top
Z = H − opening depth − rib and upper-right X = Z − rib × √2 + rib,
the cylinder centers are (rib + r, Z − r) and (upper-right X −
r × (1 + √2), Z − r). The corresponding arc sweeps are 90° and 135°,
with straight axial interval Y = −6 to +6 mm after the 1.5 mm face chamfer.
Use the same cylindrical geometry limits as WH-02. Exclude the lower arc
from this area check because the tool-access bore crosses its region.
The restored state also passes WH-01 and WH-02 with nominal volume.

## 5. Test execution

| Mode | Cases | Parameter changes | Nominal reopen and STEP comparison |
| --- | --- | ---: | --- |
| baseline | TC-01 | 0 | No |
| focused | TC-01 to TC-04 | 11 | No |
| full | TC-01 to TC-04 | 11 | Yes |
| regression | TC-01, TC-03 | 1 | Yes |

The model's ci.yml lists three Python tests in the model group and the
combined edit in the regression group. Wall Hook is parked for ordinary
DEV builds but can be selected explicitly.

To run locally with Python 3.12, PyYAML and Docker:

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model wall-hook --verification full
```

All required checks must pass. Local results are written under
`build/<namespace>/models/wall-hook/`.

| File | Content |
| --- | --- |
| `measurements.json` | Nominal body measurements |
| `parameter-baseline.json` / `parameter-verification.json` | Nominal parameter and geometry checks |
| `model-checks.json` | Python tests, edits and observations |
| `reference-comparison.json` | Independent nominal STEP comparison |
| `solidcraft.json` | Observed CAD commands |
| `drawing-artifacts.json`, `drawings/` | Drawing manifest, PDF, preview and inspection |
| `verification-scope.json` | Selected mode |

CI retains selected verification evidence, not every local file.

## 6. Limitations

- The STEP comparison samples nominal geometry; it is not mathematical
  proof of identical boundaries.
- The edited-state checks cover the mounting bores, bounds, volume, colour
  and the two upper window arcs. They do not directly measure the tool-access diameter or
  countersink cone shape, or compare the entire edited profile with STEP.
- Eleven inputs are checked only at nominal values. Parameter ranges and
  edited-state save/reopen are not qualified.
- A ray checks only the bore centreline. Drawing output validation does
  not establish drawing dimension correctness or parity with the historical
  drawing, and the drawing uses nominal face points and notes.
- Shared evidence limitations are tracked in [i004](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/177).

## Appendix A — Calculations and reference

The nominal bounds are X=0 to 2 × rib + opening width, Y=±thickness/2,
Z=0 to overall height. The upper hole is at overall height minus upper
offset; the lower hole is at the lower offset.

The independent nominal volume comes from the retained production STEP
(Git blob `21eb544aef8ff4e80de28eb5db09ba4c9ea92eed`).
See [reference provenance](../reference/README.md).

For bore radius r, wall thickness s and 90° chamfer radial depths f and b,
the volume removed by one hole is:

`Vhole = π × [s × r² + r × (f² + b²) + (f³ + b³)/3]`

The changed solid volume is the nominal reference volume minus twice
the change in hole volume. This assumes the two edited holes remain
separate and do not intersect other boundaries. The upper hole offset
does not change removed volume at the tested positions. The combined
edit uses this formula; the individual edit table retains its independently
calculated values. Comparisons use unrounded values.

Historical qualification: [retained report](../../../../docs/dhf/history/design/models/basic/wall_hook/qualification.md).
