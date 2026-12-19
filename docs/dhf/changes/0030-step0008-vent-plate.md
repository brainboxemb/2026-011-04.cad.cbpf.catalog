# Change 0030 — Vent Plate verification specification and coverage

Catalog step0008, issue #205. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Improve corner verification and exercise length, width and radius independently.

## Previous situation and problem

Twelve prior edits omitted independent main-dimension changes; opening coordinate lists and volume did not establish all geometry.

## Implemented changes

Added three independent dimension edits and one combined edit of twelve inputs; added direct rounded-corner measurements and retained slot coordinates and multiplicity checks.

## Verification method

Calculated opening positions and separation independently; ran sixteen full edits and one combined regression.

## Verification results

Nominal volume 32132.247719318984 mm³. Regression passed in 1.50 s CAD / 21.40 s pipeline; full in 2.46 / 20.19 s. Permanent gates did not select the parked owner.

## Deviations and limitations

Separate coordinates do not prove opening connectivity or through-depth. Arbitrary count boundaries and edited persistence remain unproved. A mistaken module lookup was corrected.

## Conclusion and acceptance

Accepted through [PR #206](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/206) at `e1f2ae4abf468acfc7f76f09f86ea937436328b7`. Improved coverage without geometry change.

## Remaining work

Define wall/through-opening witnesses where required; later pattern work is a separate Change 0082.

## Evidence

Historical runs: [48245784797](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245784797), [48245931223](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48245931223), [48246073381](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246073381), [48246085988](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48246085988). See the [accepted delivery review](../history/reviews/step0008-vent-plate.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0030-step0008-vent-plate.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Vent Plate using the accepted verification specification convention.
Exercise all twelve inputs and check the rounded corners directly.

### Acceptance

- Preserve CAD source, twelve inputs, all twelve original edits and
  numerical comparison limits.
- Add independent length, width and radius edits, plus an all-input
  combined regression change. Keep the existing slot face-coordinate
  and multiplicity checks.
- Check all four quarter-cylinder corners at nominal and edited dimensions
  using the same functions as Plate. Use independent dimensions and formula.
- Document actual test functions, selection and limitations. Explicit
  model and regression groups; select only vent-plate on the work branch.
- Regression and full qualification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- Keep process:false on DEV; no publication, MAIN, EXP or shared
  infrastructure changes.
