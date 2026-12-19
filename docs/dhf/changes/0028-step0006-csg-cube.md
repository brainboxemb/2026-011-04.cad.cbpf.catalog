# Change 0028 — CSG Cube verification specification

Catalog step0006, issue #199. Authorized 2026-12-08.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Document scale verification and independently check expected volume.

## Previous situation and problem

The existing size input and two edit states needed explicit verification intent.

## Implemented changes

Documented the contract; selected both scale edits for full and scale-up for regression. Kept geometry, parameter names and tolerances.

## Verification method

Independent quadrature of nominal geometry and the existing CAD scale checks.

## Verification results

Independent volume 36621.83544347811 mm³ versus 36621.8354519 mm³ expected; difference 0.00000842189 mm³ within 1 mm³ limit. Regression 3.42 s CAD / 20.78 s pipeline; full 4.35 / 19.97 s. Permanent gates passed without the parked owner.

## Deviations and limitations

Volume and envelope do not independently establish individual sphere or trimmed bore surfaces. Earlier chat understated numerical difference; edited persistence remains unproved.

## Conclusion and acceptance

Accepted through [PR #200](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/200) at `76952c5e5d1a30a51a4ebf07bd373aeddced1d8d`. No new geometry or tolerance.

## Remaining work

Retain simple scale tests; add surface checks only if required by independent design requirements.

## Evidence

Historical runs: [48158343316](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158343316), [48158545134](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48158545134), [48244092512](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244092512), [48244113643](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244113643). See the [accepted delivery review](../history/reviews/step0006-csg-cube.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0028-step0006-csg-cube.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review CSG Cube using the accepted verification specification convention.

### Acceptance

- Preserve CAD source, single editable size, expected volume, forbidden
  derived parameters, existing Python tests and numerical limits.
- Independently recalculate the mathematical volume integral.
- Describe the nominal and two edited states, actual test functions,
  execution and limitations. Do not claim direct bore or sphere inspection.
- Explicit model group includes both scale edits; regression selects scale-up.
  Keep process:false; select only csg-cube on the work branch.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or general infrastructure changes.
