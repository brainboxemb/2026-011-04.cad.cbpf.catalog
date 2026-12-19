# Change 0083 — Raspberry Pi enclosure construction

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make enclosure build describe physical manufacturing operations and separate presentation.

## Previous situation and problem

Shell, posts, openings, vents and engraving were mixed in source; reusable geometry owned material arguments unnecessarily.

## Implemented changes

Separated shell/rim, mounting-post pattern, front/right openings, floor vents and engraving into owning methods. Standalone entrypoint selects PETG through the public component factory; retained exact operations, five inputs, fixed PCB/connector locations and face supports.

## Verification method

Ran PI-01–PI-06, all seven saved edits, nominal reopen, restored independent STEP and material mass/colour checks. Reviewed eight assembly/subassembly dependency declarations; no declared consumer found.

## Verification results

Full passed in 11.39 s CAD / 22.87 s pipeline. Both original patterns and command counts retained; permanent gates passed.

## Deviations and limitations

No proof of separately measured connector or board fit at each edit, no physical redesign or speed gain. Parked owner not automatically rebuilt.

## Conclusion and acceptance

Accepted via [#345](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/345) at `a3513211c4fb706d946c2fdf87a6235868455fcb`. Original geometry and limits retained.

## Remaining work

Treat moved PCB/connector datums and fit as separate design requirements.

## Evidence

Historical runs: [48395339114](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48395339114), [48395763022](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48395763022), [48395794020](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48395794020), [48395767205](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48395767205).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/fb627383aab391c8bc3e69465881c0c4cbe24546/docs/dhf/changes/0083-pi-enclosure-construction.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and retained historical PR/CI metadata where needed. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Source audit #133 A12/A16; step0011 follow-up.

### Design intent

The case is a rounded open shell sized from the board footprint. Form the rim, join one annular mounting post and pattern its four positions, then cut the front USB-C/two HDMI openings and right USB/Ethernet opening, floor vent row and shallow engraving. Keep the original fixed connector and post locations; changing fit or moving PCB datums is a different design. Define the distinct fixed dimensions and make the operation sequence readable from build(). Separate PETG presentation from reusable geometry through the public component factory material variant.

### Scope and dependencies

Read the mandatory Forge skill, pinned S128 model-authoring guide, component material/appearance contracts, actual ComponentFactory source, face-attached sketch/extrude, feature rectangular pattern and sketch linear pattern records. The accepted SimpleMFT entrypoint already demonstrates factory.with_material(Material(...))(). Keep the five original editable parameters, name, reference, exact shell/fillet/cut order and command counts. Keep wall-only connector cuts rather than drilling the opposite wall; keep the rim-based engraving because inner floor is divided by posts. No declared assembly/subassembly dependency on this basic owner was found in the eight CI declarations. No private API, pin, process or publication change.

### Acceptance

Full PI-01–PI-06, all seven saved-model edits, nominal reopen, restored independent STEP and material mass/colour verification. Preserve both native patterns and all existing command counts. No altered reference/tolerance or new parameters. Review exact-head source and results before governed merge; record permanent DEV results. No claim of separately measured connector or board fit at each edited state.
