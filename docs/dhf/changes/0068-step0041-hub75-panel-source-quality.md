# Change 0068 — HUB75 Panel source quality

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make the panel and screen source follow physical construction order.

## Previous situation and problem

Housing, relief, tube, boss and electrical detail operations were mixed in the entrypoint.

## Implemented changes

Separated physical methods, added source diagrams and retained alternating relief/tube and boss/counterbore order, original arcs and entry-level hole datums. Named pitch and centre datums in both screens; public imports only.

## Verification method

Ran both panel variants, both screens, five Display Frame cases and two wooden cabinets, retaining original geometry and 10+28+24 edits.

## Verification results

All 11 cases and 62 edits passed in 225.16 s CAD / 236.22 s pipeline. Permanent gates passed without automatically selecting parked cases.

## Deviations and limitations

Affected assembly inventory cost is not the single panel's cost. No proven speedup, physical fit or continuous input range.

## Conclusion and acceptance

Accepted via [#322](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/322) at `18e001963cf2b72714c57535065f44dda8410c6e`. Original dimensions, geometry and independent expectations retained.

## Remaining work

Measure generation and assembly edited checks separately. Keep alternative grouped bores and design changes separate.

## Evidence

Historical runs: [48363992389](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48363992389), [48365042957](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365042957), [48365066195](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48365066195). See the [accepted delivery review](../history/reviews/step0041-hub75-panel-source-quality.md) for the gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/8c896090da7876c2401c515df70f167c853807d3/docs/dhf/changes/0068-step0041-hub75-panel-source-quality.md) preserves the complete original decisions, requirements, detailed measurements and evidence. Integration status was checked against the historical PRs. Historical results were taken from retained records; no historical tests were rerun.

## Original acceptance contract

The following initial scope and requirements are retained as historical conditions, not new implementation instructions. The review above identifies later accepted or rejected decisions.

Step0041; #133 A12/A14. Base DEV 16faa15ba7234446fd4e538e7ee4db55e02d209c; CBPF S128.

### Objective and limits

Make the actual purchased panel readable as a physical assembly: separate rear bay cut, mounting tube creation, reinforcement bosses, locator pins, mounting bores and side trim in their existing operation order. Separate connectors and orientation marks in build(). Explain the local XY/Z datum, asymmetric boss offsets and rear bay outline in source. Use the existing public CBPF wildcard import. Apply the same import and physical placement documentation to the two screen consumers without renaming their public definitions.

No change to the original dimensions, operation sequence, symbolic parameter expressions, body count, component ownership, appearance, public parameters, independent references, expected values, tolerances or process flags. Retain the explicit original bay arcs and entry-level hole datums; alternate primitives, grouped bores and generated-face selectors need independent separate evidence. No library change.

### Checkpoints

1. Review actual panel and both screen sources and dependency declarations.
2. Refactor method boundaries and add source diagrams; preserve expressions and feature sequence.
3. Review exact diff; full panel qualification (both variants, eleven Detailed inputs, ten edit/restore states and four edited reopens) and all actual consumers: two screens, five Display Frame cases and both wooden cabinets.
4. Exact-head green CI, /merge policy, record permanent gate and disposition in #133. No activation or publication.
