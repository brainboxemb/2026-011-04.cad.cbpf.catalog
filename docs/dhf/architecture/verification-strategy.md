# Catalog verification strategy

## 1. Purpose

This guide explains how to choose a method for checking a CAD model.
We can measure the open SolidCraft document, inspect an image or read a
STEP file. Each method answers different questions. Choose the simplest
method that checks the required geometry or behaviour at the required
accuracy.

Work out the expected result from the design, or use an independently
approved reference. Do not generate the expected result from the model
being tested. The [verification guide](verification.md) explains how
to write and run the tests.

## 2. Available strategies

| Method | Use when the requirement is | Strength | Limitation / decision |
| --- | --- | --- | --- |
| Native body measurement | Body count, closure, envelope, volume | Direct numerical observation; very low cost; no export or raster conversion | Cannot distinguish equal-volume, equal-envelope geometries. Use as the first check, not a universal proof. |
| Native face/edge inspection | Explicit dimensions, hole locations, depths, analytic profiles | Direct geometry; numerical measurements of radii, axes and planes | Inspect only relevant boundaries; radius and axis alone do not prove axial extent or an open bore. Add targeted access or boundary checks where needed. |
| Native silhouette | Visible occupancy, outline or opening in a specified direction | Calibrated directional geometry; cheaper than rendering in the measured cases | Projection hides depth and occluded features; resolution must match the requirement. Not a complete 3D oracle. |
| Image (render/screenshot) | Appearance, visible assembly state or visual presentation | Natural evidence for visual requirements; an existing preview may be reusable | Camera, scale, lighting, rasterization, occlusion and comparison algorithm matter. A picture that looks correct does not prove a dimension or through hole. |
| Inspect exported STEP | Dimensions, topology or geometry of the actual exchange artifact, or independent-kernel observation | Same numeric design oracle can be applied to a neutral exported solid, optionally with an independent reader/kernel | Export/read introduces cost and conversion differences; unlike a native check it observes the delivered artifact. Not the same operation as dense STEP comparison. |
| Independent STEP comparison | Required equivalence to a retained independently sourced 3D design, particularly where a simpler analytic oracle is incomplete | Broad 3D geometric coverage under declared comparator resolution and tolerances | Requires reference provenance, correct body mapping, import and comparison. Sampled comparison is not mathematical identity; expensive on measured plates. |
| STEP exchange verification | Correct output file, export/import fidelity or required exported geometry | Tests the artifact actually delivered | Self-export and reimport may prove exchange fidelity only; cannot establish independent design correctness. |
| Native parameter/occurrence inspection | Editability, native ownership, physical placement, joint motion and persistence | Tests the relevant document behavior directly | Neither STEP nor image demonstrates that parameters or joints remain editable. Reopen only when required. |

For a simple part with known dimensions, start by measuring the body.
Add face or edge measurements for details such as hole positions and depths.
Use an image or STEP file when it is a better way to check the design.

An existing preview can provide visual review without another capture.
Manual visual inspection may be appropriate for an explicitly visual design
requirement with a recorded view, criterion and outcome. It is not a
replacement for an automated numerical gate.
Automated visual verification still needs an independent expected image or
occupancy specification, fixed camera/projection/scale, image-processing
method, pass limits and negative controls. Screenshot generation alone is
not such a verification. A 120 mm part filling 600 pixels has a scale of
0.2 mm per pixel; that image alone cannot establish a 0.01 mm dimension.
Do not confuse screen-space acceptance with a 3D tolerance.

STEP can be inspected without comparing it to another STEP: apply the same
independently authored dimensions, volume and boundary expectations to the
exported solid. A different reader/kernel may add independence from native
measurement. It cannot replace native parameter, joint or editability tests.
The earlier measurements do not provide a complete controlled SolidCraft
versus independent STEP-reader timing for this method; do not assign it
the much larger sampled-comparison cost. The supplementary historical Bolted Flange review measures direct STEP reading/inspection in a separate local
environment, not a native-versus-STEP performance comparison. Select it when the exchange file is the
verification target or an independent reader provides needed assurance.

An existing independent STEP remains a valuable design reference. If
its complete relevant boundary can be independently specified, the same
analytic profile checks may be applied to both the generated and reference
solid. Retain the STEP and its provenance; replace sampled comparison only
after equivalent coverage is established, including deliberately incorrect
geometry. This is already implemented for selected profiles, not a global
proposal to remove reference checks.

## 3. Observation interface

The test runner opens a CBPF Forge session connected to SolidCraft.
`engine` is the Forge instance. Calling `engine.measure()` reads the
geometry of the active SolidCraft document. Forge sends the native
`measure` request with `summary: true`. The other commands in the table
are sent through the same SolidCraft connection. See
[backend](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84e953381052c73319491a52aea43ddcc3c7234a/src/cbpf/backend/solidcraft/backend.py)
and [execution context](https://github.com/brainboxemb/lib.py.cad.cbpf/blob/84e953381052c73319491a52aea43ddcc3c7234a/src/cbpf/backend/solidcraft/executors/context.py).
The historical direct-RPC timing is not the Python wrapper or complete model-check time.

| Existing observation | Used for |
| --- | --- |
| `engine.measure()` | Native closed flag, body inventory, bounds, volume |
| `model.faces` | Actual analytic surface properties, including cylinder radius/axis/origin and planar normal |
| `model.edges` | Boundary observations including endpoints, midpoint and length |
| `view.pick` | Targeted accessibility/intersection tests |
| `inspect.silhouette` / screenshot | Directional occupancy / visual evidence (research; not a new mandatory gate) |
| `file.insert_step` / `inspect.compare` | Import pinned independent reference and compare geometry |
| `parameters.list` / `parameters.change` | Native input values and changed-state behavior |

Reuse observations within the same physical body and model state. After
a geometry change or reopening, obtain new observations. Verify the intended
physical or presentation state explicitly: native displayed geometry and
assembled occurrence transforms can differ.

## 4. Measurement evidence

The [historical verification method measurements](../history/verification-method-measurements.md) retain the comparative studies and their limits. Use current equivalent measurements for new performance decisions.

## 5. Choosing and justifying the method per model

1. Specify the design, independent expected values, relevant failure modes
   and acceptance criteria before implementation.
2. Select the representation and observation that can reject those failures.
   Explain what a cheaper alternative misses and why any more expensive
   comparison is or is not needed. Where useful, combine complementary
   observations of the same state.
3. Distinguish initial design qualification, routine regression,
   independent migration-reference parity, and delivered-artifact fidelity.
   Do not automatically replay exploratory engine tests in every model gate.
4. Justify tolerances from the design and the actual observation method.
   Distinguish dimensional limits, derived checks, numerical precision,
   raster/sampling resolution and manufacturing tolerance. Audit hidden
   tighter limits in helper functions (for example fixed face area epsilon
   used to infer axial dimensions). Do not apply a global linear tolerance
   to unrelated units or treat a matching expected identifier as a measured
   result. The Bolted Flange example documents this distinction.
5. Demonstrate the selected method on correct and representative incorrect
   results before replacing accepted checks. For an equivalent replacement,
   compare real owner, source, pin, runner, tolerances, phase cost and coverage.
   Record actual measurements, not assumed time savings. Do not remove
   independent reference obligations or loosen acceptance to improve runtime.
6. Record expected, observed, acceptance limit and outcome with the actual
   evidence. Model specifications link to this strategy and state the
   chosen method and any exceptions; they do not repeat the research.

Existing baseline/focused/full gates remain unchanged. See
[CI](ci.md) and the [authoring manual](verification.md).
Catalog #10 remains the performance workstream. Preserve the existing
reference-import, comparison, profile, edit/reopen and document reset
phase evidence. No new runner, benchmark job or recurring CI requirement
is introduced by this document.
