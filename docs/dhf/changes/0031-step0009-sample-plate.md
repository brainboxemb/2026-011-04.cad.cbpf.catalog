# Change 0031 — Sample Plate verification specification and corner checks

Catalog step0009, issue #208. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Directly verify rounded corners and add combined regression while preserving the original reference.

## Previous situation and problem

Previous bore and boss checks did not measure rounded corners at nominal and edited dimensions.

## Implemented changes

Added R6 corner checks and a combined three-input edit using existing model-local assertions; retained four original states, nominal STEP and drawing declaration.

## Verification method

Calculated nominal and combined volumes independently; ran full and regression with nominal STEP and drawing checks.

## Verification results

Nominal 34793.84037290878 mm³, combined 56304.778443079034 mm³. Regression one edit passed 4.09 s CAD / 22.30 s pipeline; full five edits 7.00 / 22.69 s. Permanent gates did not exercise parked owner.

## Deviations and limitations

Full-run edit operation 0.36 s, STEP 4.46 s, drawing generation 0.16 s; these are not total build times. Nominal STEP does not prove edited-state equivalence, all edge transitions, drawing accuracy or persistence.

## Conclusion and acceptance

Accepted through [PR #209](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/209) at `6297d2104ae1dfd21fad94c3981b19460e0603c1`; geometry and tolerances unchanged.

## Remaining work

Review nominal STEP cost separately from edits and retain independent reference.

## Evidence

Historical runs: [48246696639](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246696639), [48246861751](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246861751), [48246992034](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246992034), [48247008885](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247008885). See the [accepted delivery review](../history/reviews/step0009-sample-plate.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0031-step0009-sample-plate.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Sample Plate using the accepted verification specification convention.
Check its rounded corners directly and add a short combined regression test.

### Acceptance

- Preserve CAD source, three inputs, all four original edit/restore
  states, numerical limits and the independent STEP reference.
- Refactor only the shared model-local assertions; add an all-three-input
  combined edit and direct checks of the four R6 quarter-cylinder corners.
  Preserve the bore and boss checks.
- Retain the single default drawing declaration and existing drawing
  export checks. Document what the drawing checks do and do not prove.
- Explicit model and regression groups; select only sample-plate on the
  work branch and retain process:false on DEV.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.
