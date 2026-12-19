# Change 0095 — HUB75 panel module naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Complete lowercase snake_case for maintained CBPF Python filenames.

## Previous situation and problem

HubPanel.py was the final mixed-case reusable module in the reviewed inventory.

## Implemented changes

Renamed to hub75_panel.py retaining exact blob and physical classes. Updated seven consumers (two standalone entries and five assemblies) plus live source metadata.

## Verification method

Reviewed 98-file inventory and owner dependencies; checked collision absence. Ran panel variants, both screens, five frame cases and both cabinets against original independent expectations.

## Verification results

All 98 filenames matched convention. Eleven cases, 62 edits, 16 edited reopens and two cabinet STEP comparisons passed in 215.23 s CAD / 232.93 s pipeline. Permanent gates passed.

## Deviations and limitations

No Windows run, physical fit proof or controlled speed comparison. Directory spelling remains separate.

## Conclusion and acceptance

Accepted via [#360](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/360) at `e176051eaa9c7361d0aade74c6d1c168d3bb7132`. Maintained Python filename normalization complete at that revision.

## Remaining work

Normalize remaining owner directories without altering public IDs; check future additions with existing discovery tests.

## Evidence

Historical runs: [48510471375](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48510471375), [48511297789](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511297789), [48511317146](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511317146), [48511300973](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48511300973).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0095-source-naming-hub75-panel.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Complete lowercase snake_case for the final mixed-case maintained CBPF Python filename.

### Scope

Rename HubPanel.py to hub75_panel.py (physical acronym retained as hub75 in filenames). Preserve the exact model blob and class names Hub75Panel and RenderDetail, both representations and their original placement and material behavior. Update qualified module references and import statements in the two standalone entrypoints and five assembly consumers (five-panel screen, two-panel screen, display frame, both wooden cabinets); update panel source_files metadata. No alias, geometry, reference, process flag or toolchain change. Owner-directory naming is separate.

### Acceptance and checkpoints

1. Review the 98-file source inventory, actual panel source and seven importing sources, declared owner dependencies, independent panel and consumer verification specifications. Read the S128 guide and relevant public component/assembly instance, placement, TaperedBox, Polygon2D, sketch, path, hole/absolute entry and primitive records/examples. Retain the single panel definition, measured drafted housing and eight-body Detailed representation, Basic envelope, panel datum and linked occurrences.
2. Atomic rename using identical Git blob; update import/module tokens and live metadata only. Confirm all 98 maintained CBPF Python filenames match lowercase snake_case and destination has no flat-root case-insensitive collision.
3. Full qualification of six owners: hub75-panel (two variants; ten detailed edits, four edited reopens and bore inspections), hub75-screen and hub75-screen-2panel (linked placements), hub75-display-frame-2panel (five cases), wood-leddisplay-v1/v2 (24/28 edits, five/seven edited reopens and independent cabinet STEP checks). Eleven cases total. Existing acceptance checks unchanged.
4. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup. No publication or promotion. Do not claim Windows execution without actual evidence.
