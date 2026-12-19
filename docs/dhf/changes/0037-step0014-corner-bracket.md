# Change 0037 — Corner Bracket verification specification

Catalog step0014, issue [#226](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/226). Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make the Corner Bracket's three physical variant checks maintainable while preserving independent geometry.

## Previous situation and problem

Duplicated expected values and unclear specification made seat, corner and ordered edit checks difficult to follow.

## Implemented changes

Documented sharp, fillet and chamfer variants, nominal geometry and edit sequence; reused nominal YAML inputs in Python and retained independent Fillet STEP. Original 35 edits and CB-01–CB-06 preserved.

## Verification method

Verified algebraic equivalence for all 35 states, ran three variants and original 35 edits in regression and full, with STEP comparison.

## Verification results

Volume formula difference zero over tested states. Regression 46.31 s CAD / 64.09 s pipeline; final full 43.12 / 65.82 s, both passed 35 edits and STEP. Permanent gates passed without rebuilding parked owner.

## Deviations and limitations

Several runs followed specification and YAML reuse edits. Different runners prevent causal timing attribution. No edited reopen at this stage or physical fastening/strength claim.

## Conclusion and acceptance

Accepted through [PR #227](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/227) at `7d8785f39bd355837e53734acd3d602c0c7106ed`. Later seat and axis changes have separate evidence.

## Remaining work

Keep approved construction Change 0040 and principal-axis Change 0118 separate; unresolved axis-origin semantics tracked upstream.

## Evidence

Historical runs: [48257451279](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257451279), [48257737814](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48257737814), [48261086808](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261086808), [48261375358](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261375358), [48261686425](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261686425), [48261706612](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48261706612). See the [accepted delivery review](../history/reviews/step0014-corner-bracket.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0037-step0014-corner-bracket.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Apply the accepted basic-model specification structure to the three existing variants. Preserve CB-01–CB-06, all 35 cumulative edits and their assertions, nominal YAML, CAD source code, reference blob and tolerances. Apply the accepted Change 0038 pattern: reuse nominal values from YAML in Python, keeping independent calculations.
- Describe dimensions, independent calculations, test cases and limits, including no edited-state reopen and no full-range claim. Retain the prior rejected reduction of the recurring sequence.
- List every retained reference file in its owner README; keep provenance.
- Select only Corner Bracket, retain process:false and the S128 dependency. Run full and regression using existing selection; verify documentation links and unchanged geometry/evidence. Follow merge policy and permanent DEV gates before final review.
- No new infrastructure, publication, MAIN, EXP or changes to other models.
