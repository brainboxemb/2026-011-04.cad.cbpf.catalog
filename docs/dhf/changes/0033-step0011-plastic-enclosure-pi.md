# Change 0033 — Plastic Enclosure Pi verification specification

Catalog step0011, issue #214. Authorized 2026-12-09.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Verify combined adjustment of the Pi enclosure's five inputs.

## Previous situation and problem

The six previous edit/restore states lacked an all-input regression.

## Implemented changes

Added combined edit, retained six prior states, material/presentation, restored nominal STEP and fixed PCB/connector positions.

## Verification method

Used independent fifth-state volume and retained geometry checks; ran both profiles with restored STEP comparison.

## Verification results

Combined expected volume 28407.87668549596 mm³. Regression one edit passed 11.41 s CAD / 26.61 s pipeline; full seven edits 17.29 / 35.11 s. Full edit phase 4.89 s, STEP 7.81 s. Permanent gates did not exercise parked model.

## Deviations and limitations

Edited envelope, volume and presentation do not prove all feature dimensions or edited reopen. Historical seven-state reference comparison is not current proof.

## Conclusion and acceptance

Accepted through [PR #215](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/215) at `80e12538171c9c90ad7b3f987cef6bb63ef186f4` as verification work, not redesign.

## Remaining work

Distinguish nominal equivalence, editable behavior and persistence; later PETG/source work separate.

## Evidence

Historical runs: [48249229558](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249229558), [48249381100](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249381100), [48249583089](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249583089), [48249599945](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48249599945). See the [accepted delivery review](../history/reviews/step0011-plastic-enclosure-pi.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0033-step0011-plastic-enclosure-pi.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Review Plastic Enclosure Pi using the accepted verification specification
convention and add an explicit combined regression test.

### Acceptance

- Preserve CAD source, five parameters, six existing edit/restore
  states, material, appearance, numerical limits and restored STEP.
- Share the existing model-local assertions between the cumulative
  sequence and a combined edit of all five inputs. Reuse the independent
  fifth-state expectation, not a measured candidate value.
- Document the nominal geometry, actual checks, test functions and
  limitations. Distinguish the historical seven-state reference
  comparisons from the current nominal STEP comparison.
- Explicit model and regression groups; select only plastic-enclosure-pi
  on the work branch; retain process:false on DEV.
- Regression and full verification pass at S128 before governed merge.
  Check permanent DEV gates and record the retrospective.
- No publication, MAIN, EXP or shared infrastructure changes.
