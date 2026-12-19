# Change 0093 — HUB75 clamp and display frame module naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Normalize clamp and direct display-frame reusable filenames as one group.

## Previous situation and problem

Five mixed-case names remained across the two clamp variants, ring and consuming frame.

## Implemented changes

Renamed five modules atomically; shared ring blob unchanged, 11 Python files changed import tokens only. Updated two live metadata files without alias modules.

## Verification method

Reviewed 98-file inventory and exact source scope. Ran two Free clamps with original STEP and eight edits and five display-frame cases with existing contact and reopen checks.

## Verification results

Seven full cases passed in 93.73 s CAD / 104.65 s pipeline; two independent STEP comparisons and eight clamp edits retained. Permanent gates passed.

## Deviations and limitations

Known curved-ring and fixed-pick chamfer limitations remain. Windows untested; no new fit or performance claim.

## Conclusion and acceptance

Accepted via [#358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/358) at `c2e54e669e1335798ba5e74a306ac61e29cad224`. Physical definitions and geometry unchanged.

## Remaining work

Keep upstream capability corrections independent from naming.

## Evidence

Historical runs: [48508534400](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48508534400), [48509007843](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48509007843), [48509022601](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48509022601), [48509011227](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48509011227).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0093-source-naming-hub75-clamp-frame.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Complete a coherent source-name group: the two clamp variants, their shared ring geometry and their direct two-panel frame consumer. One seven-case full qualification covers both owners.

### Scope

Rename Hub75TubeClampFemale.py, Hub75TubeClampMale.py, Hub75TubeClampGeometry.py, Hub75DisplayFrame.py and Hub75MechanicalFrame.py to corresponding lowercase snake_case names. Update imports and live source_files metadata only. Preserve physical names, class and parameter names, model IDs, owner directories, exact source geometry, independent references, toolchain and process flags. No compatibility aliases. Do not modify the existing source geometry, including the known fixed-pick entry chamfer and curved ring limitations tracked upstream.

### Acceptance and checkpoints

1. Review the maintained source, exact import inventory of all 98 maintained CBPF Python files at DEV 1bd42ea4cb39859289e90b0ccc80edd8e348719f and intervening Change 0092; verify no destination module collision. Source reviews at DEV d2ca4feb871e74e4092d2afa9be01e0d957e2716 use the pinned S128 model-authoring guide and public assembly/component, material/placement, Sketch, plane, extrusion, path (ArcTo/LineBy), rounded rectangle, contour mirror, num and chamfer records and linked examples. Retain the qualified Free ring and male/female slide interfaces, linked panel, coupler and tube placements.
2. Rename atomically. Keep unchanged blobs where imports do not change; for changed blobs, show only import changes. Update both metadata files; check all five entrypoints and the two clamp entrypoints. Historical records stay unchanged.
3. Full qualification of hub75-tube-clamp and hub75-display-frame-2panel: two clamp variants (TC-01–05, four edits and independent STEP each) and five frame cases (DF-01–04, full assembly/contact and existing nominal save/reopen). No changed coverage, tolerances or parked-owner activation. Record Linux results separately from untested Windows execution.
4. Review exact head CI, integrate via /merge, check permanent CI and cleanup. No publication or promotion.
