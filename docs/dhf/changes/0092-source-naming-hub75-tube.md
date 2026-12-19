# Change 0092 — HUB75 frame tube module naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Normalize the two reusable HUB75 frame tube module names.

## Previous situation and problem

Mixed-case source paths and a broken verification source link obscured the actual reusable tube owner.

## Implemented changes

Renamed the two modules with identical blobs, updated standalone and MechanicalFrame imports, two metadata paths and one verification link. Physical class and material retained.

## Verification method

Screened all 98 maintained Python files for consumers and destination collisions. Ran original tube length edits and five frame cases including patterned qualification entries.

## Verification results

Six full cases, three tube edits passed in 97.41 s CAD / 107.66 s pipeline. Permanent ordinary/independent DEV and cleanup passed.

## Deviations and limitations

Tube verification does not require edited reopen or independent STEP; no new evidence for them. Windows unverified. No speedup claimed.

## Conclusion and acceptance

Accepted via [#357](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/357) at `d2ca4feb871e74e4092d2afa9be01e0d957e2716`. Existing annular extrusion unchanged.

## Remaining work

Keep physical class names distinct from filename conventions and retain existing assembly evidence.

## Evidence

Historical runs: [48507623039](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48507623039), [48508089385](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48508089385), [48508104211](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48508104211), [48508092817](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48508092817).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0092-source-naming-hub75-tube.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Continue the accepted lowercase snake_case source naming work.

### Scope

Rename Hub75FrameTube10mm.py to hub75_frame_tube_10mm.py and Hub75FrameTubeMaterials.py to hub75_frame_tube_materials.py. Keep the two module blobs, physical class Hub75FrameTube10mm, material, parameters, public IDs, process flags and independent verification unchanged. Update the standalone entrypoint, mechanical frame consumer, live source metadata and broken current verification source link. Do not retain aliases or touch historical evidence.

### Checkpoints and acceptance

1. Inventory all 98 maintained CBPF Python files at DEV 1bd42ea4cb39859289e90b0ccc80edd8e348719f; identify direct references and check flat-root case-folded names.
2. Review the existing annular profile and assembly placement against the S128 model-authoring guide and component decorator, material, with_material, occurrence at and Sketch.extrude records (pin 18dfc7c33ce0191dc572619cb4c41fbc374efb17), including their linked examples. Retain the single annular extrusion and linked physical tube definitions.
3. Rename atomically with unchanged module blobs; verify import-only consumer changes and live paths.
4. Full qualification of hub75-frame-tube-10mm and hub75-display-frame-2panel (six cases including the two patterned qualification variants). Preserve HT-01–03 and DF-01–04, three tube length edits, all existing assembly/contact and reopen checks; no new gates or changed tolerances. Record exact run evidence and Windows execution separately. Do not activate parked owners or publish.
5. Integrate via /merge only after successful candidate CI and review permanent evidence.
