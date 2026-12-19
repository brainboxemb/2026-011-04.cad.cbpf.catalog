# Change 0032 — Plastic Enclosure verification specification and test selection

Catalog step0010, issue #211. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Consolidate existing verification states into a readable test sequence.

## Previous situation and problem

Eight YAML edit/restore rows obscured execution order; the legacy single-body runner did not reopen edited states.

## Implemented changes

Represented the original eight states in one Python sequence with existing body, plane, cylinder and hole checks. Added all-four-input combined regression; retained fixed XY positions, support normal, nominal STEP and limits.

## Verification method

Reproduced original volume values independently from shell, lip and feature dimensions; checked original geometry observations and both profiles.

## Verification results

All eight original volume expectations matched exactly. Regression passed one edit in 9.17 s CAD / 27.51 s pipeline; full nine edits in 10.85 / 26.70 s. Permanent gates did not rebuild parked model.

## Deviations and limitations

No edited-state persistence check was removed, because none existed for this model. Arbitrary ranges and full edited STEP equivalence remain unproved. No demonstrated runtime reduction.

## Conclusion and acceptance

Accepted through [PR #212](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/212) at `f41929111bd62beff149a3921c74a78173b0cb40` for readability and retained coverage.

## Remaining work

Keep associative XY placement #210 separate; add edited reopen proof before claiming persistence.

## Evidence

Historical runs: [48247729296](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247729296), [48247888219](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48247888219), [48248040132](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248040132), [48248051692](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48248051692). See the [accepted delivery review](../history/reviews/step0010-plastic-enclosure.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0032-step0010-plastic-enclosure.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Plastic Enclosure using the accepted verification specification
convention and separate full and regression parameter tests.

### Acceptance

- Preserve CAD source, accepted literal XY positions, support-normal
  association, nominal STEP, four inputs and numerical limits.
- Move the eight existing single-body YAML edit/restore checks to
  model-local Python using the same measurement and face-check helpers.
  Independently derive shell, lip and feature volume; match every old
  expected state exactly, including all hole centres and plane intervals.
- Add an all-four-input combined regression edit. Preserve the nominal
  YAML contract and command inventory. The single-body YAML runner did
  not save and reopen edited states; do not claim new persistence proof.
- Explicit model and regression groups; select only plastic-enclosure on
  the work branch; retain process:false on DEV.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- Upstream associative XY placement #210 remains deferred. No publication,
  MAIN, EXP or shared infrastructure changes.
