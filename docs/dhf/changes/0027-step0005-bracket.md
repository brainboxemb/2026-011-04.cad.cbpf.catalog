# Change 0027 — Bracket verification specification and parameter coverage

Catalog step0005, issue #196. Authorized 2026-12-08.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Strengthen bore and parameter verification without altering bracket geometry.

## Previous situation and problem

Existing hole position checks did not establish the complete cylindrical walls; seven cumulative edits omitted a separate height edit.

## Implemented changes

Added complete bore-wall and axis checks, an independent height edit and a combined eight-input regression; retained original edits and tolerances.

## Verification method

Used independent L-section volume less holes; checked nominal geometry and edited states.

## Verification results

Nominal volume 22385.309769726144 mm³; height edit 24185.309769726144 mm³. Regression passed one edit in 1.11 s CAD / 17.83 s pipeline; full passed nine in 2.25 / 19.46 s. Permanent checks did not rebuild the parked bracket.

## Deviations and limitations

Fillet geometry is inferred from volume and operation count. Rays establish bore axes, not entire open cross-sections. No edited reopen or continuous range proof.

## Conclusion and acceptance

Accepted through [PR #197](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/197) at `d6cece0de7fe4a679c63f0be88a093db72c8d299` as verification work.

## Remaining work

Add an independent fillet radius measurement if required by the product contract.

## Evidence

Historical runs: [48153842496](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48153842496), [48154036750](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154036750), [48154266542](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154266542), [48154288263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48154288263). See the [accepted delivery review](../history/reviews/step0005-bracket.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0027-step0005-bracket.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Bracket using the accepted Bolted Flange specification structure.
Preserve the model and strengthen its parameter verification.

### Acceptance

- Preserve CAD source, eight existing inputs and numerical limits.
- Retain seven cumulative edits; add a separate height edit and a combined
  regression edit of all eight parameters. Calculate all expected volumes
  from the independent L-section formula.
- Apply the same bore-wall and axis-clearance checks at nominal dimensions
  as after edits. Retain nominal hole centres and command counts.
- Explicit model and regression groups in the model's ci.yml; keep
  process:false and select only bracket on the work branch.
- Record the actual shared test functions, expectations and limitations.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or general infrastructure changes.
