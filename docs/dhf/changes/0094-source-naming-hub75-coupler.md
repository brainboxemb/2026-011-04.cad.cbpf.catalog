# Change 0094 — HUB75 coupler module naming

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Normalize all ten reusable coupler modules together.

## Previous situation and problem

Mixed-case filenames spanned shared profiles, individual coupler modules and direct consumer imports.

## Implemented changes

Renamed ten modules; three original blobs retained, seven changed import tokens only. Updated twenty plain/patterned entrypoints, one direct frame consumer and live metadata. Historical patterned entrypoints remain qualification sources, not new products.

## Verification method

Checked flat-root collisions and exact import scope. Ran ten plain couplers with 21 transactions and nine independent STEP comparisons, plus all five frame cases.

## Verification results

Fifteen full cases passed in 122.83 s CAD / 139.25 s pipeline. Permanent gates and cleanup passed.

## Deviations and limitations

No new source geometry, reference, parameter or verified Windows behavior. Existing separate source/performance work not resolved.

## Conclusion and acceptance

Accepted via [#359](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/359) at `20f3efa7a567e9cdeede3357b0a89f5ea5d90d6b`. Complete reusable filename migration for this family.

## Remaining work

Continue source review under its own requirements and retain independent reference evidence.

## Evidence

Historical runs: [48509613977](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48509613977), [48510145377](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48510145377), [48510162525](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48510162525), [48510149741](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48510149741).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/e740b9636a05fb8b12194c714595676ec96af063/docs/dhf/changes/0094-source-naming-hub75-coupler.md) preserves the complete original decisions, requirements and evidence. Historical integration was checked against retained PR metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #351. Complete the ten reusable coupler modules as one coherent source-only group, including their direct frame consumer.

### Scope

Rename the ten mixed-case Hub75 coupler Python modules to lowercase snake_case, update their imports, all plain and patterned entrypoints, direct display-frame imports and live source_files metadata. Keep physical names, public variant IDs, classes, parameters, geometry, owner directories, exact reference assets, toolchain and process flags unchanged. No aliases. Do not mix in the separate source-quality or performance experiments.

### Acceptance and checkpoints

1. Review the ten reusable sources and exact prior 98-file import inventory, including changes 0092/0093. Check flat-root destination collisions. Review the coupler verification specification, independent reference inventory, S128 model-authoring guide and public sketch/solid pattern, mirror, loft, cylinder/cone, hole and symbolic cadmath records and linked examples. Preserve the rounded stock, guide geometry, mounting seats, rail/receiver interface and optional rear details.
2. Rename atomically, change only import tokens and source metadata, preserve identical blobs where possible. Retain the ten historical patterned standalone entrypoints as qualification sources, not new products. Do not edit historical records.
3. Full qualification of hub75-frame-coupler and hub75-display-frame-2panel: ten plain couplers (21 parameter transactions, nine independent STEP comparisons) and five assembly cases including patterned rail/receiver. No reduced coverage or tolerance changes.
4. Review exact head CI; integrate via /merge; verify permanent CI, qualification and cleanup. No publication or promotion. Windows execution separately unverified unless actually run.
