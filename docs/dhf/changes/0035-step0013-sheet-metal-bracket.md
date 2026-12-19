# Change 0035 — Sheet Metal Bracket verification specification and selection

Catalog step0013, issue #220. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make full and regression sheet-metal coverage explicit without reducing design checks.

## Previous situation and problem

Different parameter states exercise different physical behavior; one combined edit would not establish equivalent evidence.

## Implemented changes

Explicitly selected original ten tests in both profiles; documented ten inputs, twenty edits, bend and flat-pattern checks, and thickness reopen.

## Verification method

Ran both profiles, retained nominal STEP, checked bend geometry and edited thickness persistence.

## Verification results

Regression 6.56 s CAD / 23.63 s pipeline; full 10.60 / 25.76 s. Both passed ten tests, twenty edits, reopen, STEP and bend checks. Permanent gates did not exercise parked owner.

## Deviations and limitations

Some edited checks assert directional changes rather than complete geometry. Only thickness has edited reopen. Flat-pattern checks do not prove manufacturing DXF or full unfolded perimeter. Same inventory with varying timing is not proof of different work.

## Conclusion and acceptance

Accepted through [PR #221](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/221) at `4eb363ef091a89e8021bf52ee088e5f00a9d7689`. Equal full and regression coverage intentional.

## Remaining work

Keep semantic edge-selection issue #5 separate; do not reduce coverage without equivalent independent evidence.

## Evidence

Historical runs: [48251543487](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251543487), [48251715291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251715291), [48251878414](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251878414), [48251892853](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48251892853). See the [accepted delivery review](../history/reviews/step0013-sheet-metal-bracket.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0035-step0013-sheet-metal-bracket.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Complete the basic-model verification review using the accepted
specification convention. Retain all established sheet-metal checks.

### Acceptance

- Preserve CAD source, ten inputs, nominal STEP, all twenty existing
  parameter transactions, edited-thickness persistence and numerical limits.
- Independently recalculate the corner extension, hem volume increase and
  four bend allowances. Distinguish exact geometry checks from directional
  volume assertions and persistence comparisons.
- Explicit model and regression lists in ci.yml. Initially retain all ten
  tests in regression; no independent combined-state geometry oracle exists.
- Document actual test functions, selection and limitations.
- Select only sheet-metal-bracket on the work branch; retain process:false.
- Regression and full pass on S128 before governed merge; check
  permanent DEV gates and record the retrospective.
- Semantic edge-selector adoption #5 remains separate. No publication,
  MAIN, EXP or shared infrastructure changes.
