# Model verification

Begin each model specification with a short description of the physical product.
State what is checked, the independently expected result, the method and the
pass/fail limit. Make it understandable without reading the test code. Keep
benchmarking, framework research and historical test outcomes in DHF; link
rather than duplicate them. Do not retain redirect-only verification files.

This guide explains how to write and run tests for a CAD model.
Start with the [verification strategy](verification-strategy.md)
to choose a suitable inspection method. Test the designed part or assembly,
not the CAD engine itself.

## Directory structure

```text
my-model/
  ci.yml                  # build identity and actual product variants
  model.yml               # presentation
  cbpf/
    model.py              # actual product
  verify/
    model.expected.yml    # independent nominal expectations
    model.verify.py       # optional behavioral design checks
    verification.md       # current design requirements and methods
  reference/              # immutable independent design references
```

Nested variants use matching paths: `cbpf/variants/short.py` maps to
`verify/variants/short.expected.yml` and optionally `short.verify.py`.
Only actual model sources belong in `cbpf/`. Test helpers belong in `verify/`.
Write one Verification Specification in `verify/verification.md`. Begin with
the model description and parameters, then describe the test environment,
checks and acceptance limits, test cases, execution and limitations. Name the
actual shared test functions and CAD operations. Keep the model's test selection
explicit in its `ci.yml` where supported. Put longer independent calculations
in an appendix. Follow the Bolted Flange example linked below.
Keep test results and development history separate. Follow the shared
[Python coding style](https://github.com/brainboxemb/meta.cad.solidcraft/blob/main/docs/python-coding-style.md): primary tests before implementation helpers, meaningful docstrings,
explicit types where available and useful failure diagnostics. See the
[Bolted Flange pilot](../../../models/basic/bolted_flange/verify/verification.md).
Machine-generated JSON is evidence under `build/`, never a human-authored test
contract. Do not copy observed candidate output to make a test pass.

## One source for nominal test values

The runner loads the independent expected YAML before calling the model's
Python tests. In these tests, `model.contract` is the loaded YAML; it is
not the CAD model or the measured results. Read the nominal parameter
values, independent nominal reference measurements and shared tolerances
from it. For example:

```python
nominal = {name: row["value"] for name, row in model.contract["parameters"].items()}
changes = {"thickness_mm": 12}
expected = {**nominal, **changes}
body = next(model.edit_sequence((changes,)))
```

Calculate the expected changed geometry from `expected` and the
independent design formulas. Use the existing contract limits for the
same measured quantities. Keep special limits (such as angle tolerance
in degrees) separate from the millimeter limit. Keep the requested
edit values, formulas and independent changed-state reference values in
Python. Do not copy nominal defaults into Python or obtain expectations
from the actual model. The Verification Specification remains a readable
description with numeric examples; it does not supply executable data.

## SMART requirements and verification scope

Write the product requirement before selecting a verification method.
A useful requirement identifies the relevant configuration or parameter
state, an observable quantity or behavior, the independently established
expected result, units, acceptance tolerance or explicit pass condition,
and when it must pass. Cover relevant boundary states and failure risks.
Use descriptive assertion names and retain the independent origin of the
expectations. "Geometry correct" or "anchor works" is not a requirement.

For example, for a plate designed with four through holes:

| Requirement | Acceptance | Evidence and gate |
| --- | --- | --- |
| Plate envelope | 100 × 60 × 10 mm, ±0.0001 mm in each dimension | Native measurement at nominal build |
| Hole locations | Four Ø8 mm bores at X ±35 mm and Y ±15 mm; diameter and center tolerances explicitly justified | Independent analytic wall and open-bore checks at qualification; repeat when affected |
| Thickness edit | Changing 10 to 12 mm retains all four through bores and their centers | Native changed-state geometry at initial qualification and applicable requalification |
| Persistence | Save and reopen the changed state with the same parameter and required geometry | Independent native reopen at the applicable checkpoint |

These are illustrative design requirements, not a new schema or a
manufacturing tolerance recommendation. Use the actual owner's approved
requirements and tolerances.

Choose product dimensional acceptance limits from the material, intended manufacturing process, available design evidence and functional interfaces. Do not copy a kernel-scale numerical allowance to every product. For example, the Simple MFT owner uses 0.01 mm for the MDF worktop and assembly dimensions. This is a CAD acceptance limit, not a claim of achievable fabrication accuracy. Separately justify numerical diagnostics such as analytical volume, exact profile comparison, direction, topology and persistence checks. A linear limit does not directly define a volume limit. Keep exact counts and required interference checks independent of dimensional allowances. Changes to existing product limits require an explicit design rationale and approval; do not apply the MFT value automatically to other owners.

| Activity | Scope |
| --- | --- |
| Development / new model | Explore actual design behavior, investigate failures, verify boundary conditions, and establish an independent oracle. Temporary investigative evidence is separate from the maintained suite. |
| Initial qualification / substantial design change | Demonstrate all applicable accepted design requirements, real variants, relevant parameter limits, fit, persistence and reference parity where required. |
| Routine requalification / toolchain change | Re-demonstrate the applicable accepted requirements at the exact changed source and pin, considering affected owners and failure risks. Do not automatically replay exploratory research or generic upstream API qualification. |
| Regression | Check the relevant previously accepted behavior and affected consumers; use the least expensive sufficient observation. |

Requalification is not permission to reduce an accepted product requirement.
A different test method may prove the same requirement. A changed requirement
or tolerance needs a documented design rationale and independent expectation,
not a performance target or a failing run. Existing baseline/focused/full
execution and promotion gates remain in force; any narrower recurring
qualification selection must first be designed and demonstrated to provide
sufficient evidence, including affected-consumer coverage.

A fixed product has an explicit empty `parameters: {}` contract. Its
model-specific Python checks may use `model.nominal()` to reopen and observe
the saved nominal document without a parameter edit. This returns the same
body or assembly observation type as an edit. The parameter table and geometry
are retained in the named test evidence; an empty test is still an error.
Existing editable products continue to use their declared edit checks.
Use a real user need, not the availability of the CAD API, to justify exposing
a dimension in the saved document.

A better test framework is welcome if it measurably improves readability,
maintenance, capability or execution cost while preserving the applicable
requirements. Prefer improvements to the existing runner where appropriate,
but replacement is not prohibited. Compare alternatives on real tests; avoid
parallel permanent frameworks without a reason, speculative abstractions and
workarounds for CAD defects.

## Small complete example

A nominal 40 × 30 × 10 mm block, centered in X/Y and resting at Z=0:

```yaml
# Independent envelope and volume of the design.
tolerance_mm: 0.0001
tolerance_mm3: 0.01

bodies:
  - closed: true
    minimum: [-20, -15, 0]
    maximum: [20, 15, 10]
    volume_mm3: 12000
```

These values come from the design, not from the measured build output. YAML
supports comments and compact coordinate arrays. Use plain mappings and lists;
duplicate keys, unknown top-level fields, nonfinite tolerances, missing required
fields and invalid booleans are errors. No custom YAML tags or executable
expressions. Units are millimeters, cubic millimeters, degrees and g/cm³.

## Field reference

| Field | Meaning and execution |
| --- | --- |
| `tolerance_mm`, `tolerance_mm3` | Required absolute geometry and volume tolerances; justify using the independent design accuracy. |
| `bodies` | List of physical bodies: `closed`, world-coordinate `minimum` / `maximum` XYZ, `volume_mm3`. Required except for a complete assembly with `unordered_bodies: true` (see below). |
| `unordered_bodies` | When true, use unique geometric matching instead of native enumeration order. |
| `parameters` | Native user parameters by name, each with `value` and `unit`; an empty map explicitly means a fixed model. |
| `forbidden_parameters` | Named derived parameters that must not be published as native user inputs. |
| `holes` | Single-body circular holes: `radius_mm` and XY `centers`. |
| `planar_faces` | Single-body internal plane locations: cardinal `axis`, `interval_mm`, `coordinates_mm` including multiplicity. |
| `cylindrical_walls` | Cylindrical geometry: `center_mm`, `radius_mm`, `z_interval_mm` or `axial_interval_mm`, optional cardinal `axis` (default z), `through` for a clear axis, or `blind_from: high` / `low` for an accessible flat bore floor. Top-level for a single body, or on an independently matched assembly body. |
| `conical_faces` | Independent conical face geometry; see implementation and its negative tests for the supported fields. |
| `appearance`, `presentation` | Native color and, for presentation, material name and density. |
| `assembly` | Named placements, definition ownership, frames, physical body geometry/material and allowed contacts. |
| `joint_motion` | Actual design-required native joint travel, limits, poses and reopen/restore checks. |
| `reference_step` | Independent STEP file, pinned Git blob, body count, comparison tolerances and spacing; optional documented source correction or complete profile proof. Full and regression. |
| `model_checks` | Boolean requiring the matching Python test file. |
| `edit` / `edits` | Existing native user-parameter edit states; one change or atomic `changes` map and independent expected geometry. Full only. Prefer concise Python design checks for new behavior rather than duplicated large literal edit tables. |
| `edited_reopen` | Existing explicit selection of changed parameter states that must be saved and reopened. |
| `native_commands` | Historical native operation-count witnesses. Do not add these for ordinary product geometry unless a real design requirement justifies them. |

Geometry, parameter and assembly contracts are implemented in
`modules/build/src/cad_model_build/{measurements,parameter_verification,assembly_verification}.py`.
Reference and joint contracts are implemented in `reference_verification.py`
and `joint_verification.py`. Their tests are in `modules/build/tests/`.
The YAML loader is in `verification_paths.py`.

### Single-source assembly body expectations

When every physical placement supplies complete body geometry (`closed`,
`minimum`, `maximum`, `volume_mm3`), an assembly with
`unordered_bodies: true` may omit the duplicate top-level `bodies` list.
Single-body placements supply these fields directly; multi-body placements
supply them on every member of their existing nested `bodies` list.
The existing loader projects those same independent values in placement
order. It rejects ambiguous body declarations, duplicate authored labels,
incomplete or invalid geometry, and ordered matching in this compact form.

Both the global body inventory and the per-placement native assembly
checks still execute. An explicit edited `assembly` can also omit its
identical `bodies` list when the nominal contract is unordered and every
edited placement supplies complete body geometry; the same projection
validates the edited state. Compact parameter edits use the same projection and require unique labelled
placements; omitted changes retain the nominal independent expectations. Explicit `bodies` remains
supported unchanged for partial placement contracts or ordered matching.
This is a single authored source of expected data, not reuse of measured CAD output.

### Compact edits of a fixed multi-body placement

Use the existing compact edit syntax for single-body changes. A multi-body
placement with no children may instead declare an independent rigid world
translation from its nominal state:

```yaml
edits:
  - name: panel_recess_depth_mm
    value: 27
    placement_changes:
      Panel-1:
        translation_mm: [0, 2, 0]
  - name: panel_recess_depth_mm
    value: 25
    placement_changes: {}
```

The displacement shifts the expected occurrence origin and every body
minimum/maximum by the same vector, leaving axes, volumes, closure,
appearance, and ownership unchanged. It is not inferred from observed CAD
output or the parameter change. Other placements may use the existing
single-body fields. Each edit is relative to the nominal state, including
restores. Only simple multi-body geometry/appearance fields and a complete
frame are supported by this shorthand. For rotations, shape changes, or
world-coordinate geometric predicates (such as cylindrical walls), author
an explicit edited assembly. Mixing translation with other fields for one
placement is rejected. All expanded geometry, frame, identity, interference
and persistence checks are unchanged.

### Cylindrical geometry of an assembly body

A placement's body expectation (including a nested body in a multi-body
placement) can declare the same `cylindrical_walls` list as a single-body
contract. All coordinates in this field are world coordinates. The existing
assembly matcher selects the unique physical body by its expected ownership,
pose, bounds and volume; the same native verifier checks cylinder radius,
axis, area and axial centroid. When `blind_from: high` or `low` is declared,
a ray from outside the accessible entry must hit the opposite interval
endpoint at the bore center. This verifies the actual floor, not merely
a cylindrical surface. It cannot be combined with `through: true`.
Multiple accessible bores share one ray batch. No body name convention or
additional native parameter change is required. The check runs on nominal,
edited and selected reopened states wherever their body contract declares it.
YAML anchors may reuse independent unchanged wall requirements in edit rows.

### Fixed sheet-metal product

For a fixed product such as Latch, use the actual assembly once. Its placement
contracts identify the bodies and check the native flat development where the
design requires it. A body can declare `flat_pattern` with `rule`, `thickness`,
`k_factor`, `bend_count`, `roll_count`, `cutout_count`, `pocket_count`,
`flat_size_mm`, `uniform_bends` (radius and absolute_angle_deg), exact
`cutout_shapes` / `pockets`, or a `rolls` table (angle_deg, radius, length).
Do not invent adjustable parameters to test a fixed product.

The Latch reference provenance is in
[reference/README.md](../../../models/components/latch/reference/README.md).
Its nominal expectations are in
[model.expected.yml](../../../models/components/latch/verify/model.expected.yml).
Retained historical reports explain where independent values originate.

## Tests for parameter changes

Write named `test_*(model)` functions in `model.verify.py`. The test runner
passes a `NativeModelProbe` object as `model`. This is a helper in
[cad_model_build](../../../modules/build/src/cad_model_build/model_probe.py),
not a SolidCraft or CBPF modelling API. It opens the saved nominal SolidCraft
document, changes parameters and returns the measured geometry.

| Method | What it does |
| --- | --- |
| `model.nominal()` | Reopens and observes the saved nominal geometry of a fixed product (empty parameter map). |
| `model.edit(name, value)` | Opens the nominal document and changes one parameter. Returns the measured body or assembly. |
| `model.edit_sequence(changes)` | Opens the nominal document once, applies each change in turn and returns the measured geometry after each change. Earlier changes remain in the document. |
| `state.part(label)` | Returns the measured body of a labelled single-body placement; rejects multi-body placements. |
| `state.bodies(label)` | Returns the actual individual measured bodies of the labelled placement, with their physical occurrence frame. |
| `state.placements` | Maps all independently labelled placements to their body tuples. `state.parts` is the single-body convenience map. |

A measured body provides its minimum and maximum coordinates, size and
volume, as well as methods for checking faces and holes. The same SolidCraft
process is reused; opening a document does not start another CAD process.

Example: test the actual thickness input of a 40 × 30 mm plate:

```python
from math import isclose

def test_thickness(model):
    body = model.edit("thickness_mm", 12)
    assert isclose(body.size[2], 12, abs_tol=0.0001, rel_tol=0)
    assert isclose(body.volume, 40 * 30 * 12, abs_tol=0.01, rel_tol=0)
```

The example requires that thickness_mm really is a public input. The two assertions use the same measured body. They do not cause another
parameter change or document open.
Shared assembly edit tests reuse raw face observations for the same physical
body and exact edit, but evaluate their own independent bore expectations.
A different body, subsequent native edit or reopened document requires a
fresh observation. Missing observations use the ordinary native query.
For static assemblies with explicitly linked single-body definitions, an
optional `assembly.linked_bore_definitions` list names existing `definition_key`
values. All listed occurrences must have the same independent local bore
contract, one verified native definition and rigid cardinal physical frames.
Baseline and reopened states independently observe every physical body's
cylinder lines and cross-check the transformed definition proof. A bounded
in-memory edit may reuse the observed definition's lines only after the full
physical placement/body/contact checks; each occurrence's independent
expected bore axes are still verified. Do not use for flexible or displayed
exploded states. Evidence distinguishes direct and derived observations.
For the fixed Latch the YAML nominal contract is sufficient; no Python edit
test is needed.

Declare the model and regression test groups in the model owner's `ci.yml`.
The [Bolted Flange configuration](../../../models/basic/bolted_flange/ci.yml) is
an example. List every Python test in `verification.model` and the shorter
subset in `verification.regression`. Names must be unique and match existing
functions in the model's verify file. Full and focused modes run the model
group; regression runs the regression group. An undeclared group means all
tests run. Explicit groups currently support single-source, single-body
models; existing assemblies and other owners keep their full checks.
Nominal, generic saved-document and reference checks retain their existing
mode rules. The build plan records the configured groups and the native
model-checks report records which functions actually ran.

## Running and reviewing tests

Use the repository's existing project runner with a matching `build.yml`.
A focused development branch can select a single owner and the required
modules. For a local full native check (Python 3.12, pinned runtime and Docker):

```bash
PYTHONPATH=modules/build/src python -m cad_model_build \
  --repo . --namespace dev --model latch --verification full
```

Use a clean checkout and do not publish from a local verification command.
For host unit tests without CAD:

```bash
PYTHONPATH=modules/build/src python -m unittest discover -s modules/build/tests
PYTHONPATH=modules/ci/src python -m unittest discover -s modules/ci/tests
```

| Mode | Purpose |
| --- | --- |
| baseline | Build once, check nominal geometry, native parameters and declared baseline assembly/joint evidence. |
| focused | Baseline plus model-owned Python edit checks; no full STEP or legacy edit table. |
| regression | Same saved-document, reference and geometry checks as full; run the explicitly configured regression group. Otherwise run all Python tests. |
| full | Baseline, declared native edit/reopen and all Python tests (including regression cases), independent STEP comparison. |

The full result contains separate measurement, parameter, assembly, model-check
and reference evidence as applicable. A build passing is not the same as
passing full qualification. Review the failing assertion and its model file,
not a dump of internal native IDs. Correct the product or the independently
justified expectation; never relax a tolerance simply to pass CI.

## Choosing the cheapest sufficient verification

The [catalog verification strategy](verification-strategy.md)
contains the decision criteria, alternatives (native inspection, image and
silhouette, STEP), existing S123 benchmark evidence and limitations.
Apply it to each model-local specification; existing gates remain unchanged.

## Maintenance rules

- Every active entry needs an independently authored expectation.
- One physical product and its real variants; do not make test-only modeling
  wrappers, duplicate product geometry or synthetic parameters.
- Store independent references separately; never regenerate an oracle from the
  candidate under test.
- Prefer short named assertions and formulas to repeated measurement dumps.
  Existing large literal assembly/edit tables need a design-by-design cleanup;
  a file-format conversion does not by itself remove duplication.
- Keep actual test evidence and qualification history separate from authoring.
  Do not add generic CAD operation tests to this catalog or upstream merely
  to justify retiring old catalog diagnostics.
