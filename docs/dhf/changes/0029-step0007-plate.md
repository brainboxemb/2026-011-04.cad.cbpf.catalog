# Change 0029 — Plate verification specification and corner checks

Catalog step0007, issue #202. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Verify rounded corners and complete mounting bore walls directly.

## Previous situation and problem

Volume and opening location alone did not establish rounded corners or complete bore walls.

## Implemented changes

Added quarter-cylinder radius, centre, area and orientation checks and complete bore-wall checks. Retained nine edits and added combined seven-input regression.

## Verification method

Used independent nominal and edited dimensions with shared verification functions; ran ten full edits and one regression edit.

## Verification results

Nominal volume 57955.04440784613 mm³. Regression passed in 1.33 s CAD / 24.39 s pipeline; full in 2.47 / 19.49 s. Permanent gates did not exercise parked Plate.

## Deviations and limitations

Bore rays establish axes rather than entire openings. Edge transitions, arbitrary input ranges and edited save/reopen are not independently established.

## Conclusion and acceptance

Accepted through [PR #203](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/203) at `2d143201de4590adfd99eca7df5d86b9e0fc5e2a`. Geometry and tolerances unchanged.

## Remaining work

Require direct evidence before claiming complete opening geometry or edited persistence.

## Evidence

Historical runs: [48244834766](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48244834766), [48245012783](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245012783), [48245135704](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245135704), [48245154221](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245154221). See the [accepted delivery review](../history/reviews/step0007-plate.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0029-step0007-plate.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Plate using the accepted verification specification convention.
Check the corner fillets directly as well as by the volume formula.

### Acceptance

- Preserve CAD source, seven user inputs, original nine parameter edits
  and numerical limits.
- Add an all-seven-input regression edit. Check the four quarter-cylinder
  corners and four complete bore walls at nominal and edited dimensions,
  including clear bore axes, using the existing test helpers.
- Document independent expected geometry, methods, actual test functions,
  limits and evidence. Explicit model and regression groups in ci.yml.
- Select only plate on the work branch; retain process:false on DEV.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.
