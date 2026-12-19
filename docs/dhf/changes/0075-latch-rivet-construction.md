# Change 0075 — Latch rivet construction

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Express the turned rivets by physical axial dimensions and reuse the identical bail rivet.

## Previous situation and problem

The source used less direct profiles and repeated radial geometry instead of describing the measured head, shank and chamfer dimensions.

## Implemented changes

Used connected relative Path2D sections and principal-axis revolves. Revolved bail rivet about X, copied and turned it 180 degrees, placed both at X=±6.25 and the original pivot. Locking rivet uses Z. Kept three groups and eight bodies.

## Verification method

Independently summed cylinders and conical frustums; ran LA-01–LA-05, four sheet developments, original eight-body STEP and nominal reopen.

## Verification results

Bail length 4.87 mm, volume 68.3069683885946 mm³; locking length 3.24 mm, volume 29.32205503228034 mm³. Analytic values match retained independent values at double precision. Full passed in 14.48 s CAD / 25.17 s pipeline; permanent gates passed.

## Deviations and limitations

No new load, manufacturing or motion evidence. Locking spring open-path API gap remains separate. No controlled speed comparison.

## Conclusion and acceptance

Accepted via [#335](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/335) at `919d2a4397849be26cf9296ba5a348a4803eed4a`. Original independent geometry unchanged.

## Remaining work

Keep physical dimensions in owning construction; review bail forming separately.

## Evidence

Historical runs: [48387643445](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387643445), [48387952896](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387952896), [48387975777](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387975777), [48387958593](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48387958593).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0075-latch-rivet-construction.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #329, source review #133; follow-up to step0023 / Change 0050. No new functional step for this source-only correction.

### Design intent

The purchased latch contains one locking-spring rivet and two identical bail rivets. Define the turned axial half-sections from measured head diameters, shank diameters, axial lengths and end chamfers. Construct the bail rivet on its own X axis once, copy it, turn the copy 180 degrees and place both bodies at the bail pivot in its local frame. Keep the three rigid groups and eight physical bodies.

### Required reading and API

Read the Forge model-authoring skill, pinned S128 model-authoring.md, api/modeling/primitives2d/path.yml, features/revolve.yml, body/copy.yml, transformations/rotate.yml, relevant examples (path_mixed, revolve_cylinder, body_copy), and source path_elements.py. Path2D relative segments and full principal-axis revolves express the measured sections; copy and rotate use the authored origin. Preserve fixed design dimensions; no new visible parameters or geometry.

### Scope and limits

Only the two rivet construction methods and their placements change. The locking spring open-path API gap and bail sheet-fold readability remain separate tasks within #329. Do not mix in new geometry, material, reference bytes, test tolerances, pin or activation changes.

### Independent checks

The retained measured sections give bail axial length 4.87 mm, volume 68.3069683885946 mm³ per rivet, and locking rivet length 3.24 mm, volume 29.32205503228034 mm³ (sum of cylindrical and conical-frustum volumes). Keep exact existing LA-01–LA-05 geometry, material, sheet development and saved reopen checks, including independent eight-body STEP. Inspect the final source and actual SolidCraft copy/placement behavior; no bypass of qualification.
