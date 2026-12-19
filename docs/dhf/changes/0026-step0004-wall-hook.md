# Change 0026 — Wall Hook structure and verification

Catalog step0004, issue #193. Authorized 2026-12-08.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Separate drawing ownership and strengthen editable-state verification.

## Previous situation and problem

Drawing declaration was mixed with component construction, and eight existing edit/restore checks lacked a combined regression.

## Implemented changes

Extracted the drawing declaration into a model-local helper, retained geometry and nominal STEP, and added a four-input combined regression.

## Verification method

Independently derived combined volume 10130.320247766707 mm³; checked links, eight original edits plus one combined edit, STEP and drawing export.

## Verification results

Regression passed one edit in 9.40 s CAD / 25.15 s pipeline; full passed nine edits in 14.30 / 28.76 s. Permanent gates passed 32 Pages tests without rebuilding the parked owner.

## Deviations and limitations

Twelve of sixteen inputs remained nominal-only. Drawing export is not proof of all dimensions. Edited countersink cone and tool access were not directly measured.

## Conclusion and acceptance

Accepted through [PR #194](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/194) at `952994f1c6e02ab7758dfc157f5f615674b3f6d5` for source and verification improvements, not manufacturing evidence.

## Remaining work

Identify adjustable dimensions needing direct edited feature checks.

## Evidence

Historical runs: [48150767496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48150767496), [48151025189](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48151025189), [48152618571](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48152618571), [48152647776](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48152647776). See the [accepted delivery review](../history/reviews/step0004-wall-hook.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0026-step0004-wall-hook.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Separate drawing authoring from model geometry and use the accepted Bolted
Flange verification specification structure.

### Acceptance

- Extract the drawing declaration unchanged into a uniquely named local helper.
  The original component remains the model root; no duplicate model build.
- Keep the nominal geometry, parameters, STEP reference and numerical limits.
  Preserve eight existing edit/restore checks. Add one combined regression
  edit with expected volume calculated independently from the reference.
- Document actual checks, shared functions, execution modes and evidence gaps.
  Check drawing export without claiming full drawing content verification.
- Run regression and full verification explicitly for Wall Hook at S128.
  Keep process:false on DEV, and leave all other model configurations unchanged.
- No infrastructure changes, publication, MAIN promotion or EXP changes.
  Integrate through /merge and record a post-acceptance review.
