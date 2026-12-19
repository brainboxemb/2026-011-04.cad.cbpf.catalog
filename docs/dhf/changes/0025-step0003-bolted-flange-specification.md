# Change 0025 — Bolted Flange verification specification

Catalog step0003, issue #189. Maintainer direction 2026-12-08.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Establish an understandable reference verification specification.

## Previous situation and problem

The original text required engineers to reconstruct the test code; nominal inspection and evidence retention were unclear.

## Implemented changes

Adopted the reviewed shorter structure, independent calculations, test procedures and acceptance limits; added explicit BF-07 nominal command-count documentation and distinguished focused from full mode. Executable limits and logic were unchanged.

## Verification method

Checked 16 nominal and edited volume entries independently, verified 20 links, and ran full CAD verification and permanent DEV checks.

## Verification results

Final specification reduced from 324 to 269 lines. Final candidate passed 16 edits in 5.18 s CAD / 24.79 s pipeline; permanent baseline 1.09 / 19.56 s, full 6.37 / 21.11 s.

## Deviations and limitations

The first document needed revision. Observed cylinder values and some structured limits/check IDs were absent from the report; not every local evidence file was retained. Nominal reopen is not edited persistence.

## Conclusion and acceptance

Accepted through [PR #190](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/190) and [PR #191](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/191) at `f0d0120998ae77fa9967177c3014c23ed09a6104`. Reference documentation structure accepted; tolerance redesign not settled.

## Remaining work

Resolve report traceability under #177 and independent tolerance/boundary design under #174.

## Evidence

Historical runs: [48145571876](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48145571876), [48148276479](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148276479), [48148490983](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148490983), [48148510995](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48148510995). See the [accepted delivery review](../history/reviews/step0003-bolted-flange-specification.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/481dfbc31997c1478d32812071e75e9004e3bf42/docs/dhf/changes/0025-step0003-bolted-flange-specification.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective

Establish a readable verification specification for Bolted Flange before
reviewing the other basic models. Begin with the model description, separate
design requirements from procedures and implementation, identify actual test
helpers and native commands, and state limits of the proof.

### Scope and acceptance

- One model-local specification, retaining the existing filename
  verify/verification.md and test-case IDs. Explain the eight inputs,
  independent calculations, all existing checks and acceptance limits.
- Map each check and test case to the actual YAML fields or Python functions.
  Identify the shared verification functions, native operations, execution
  modes and evidence files. Include a verified local command line.
- Distinguish the nominal save/reopen check from edited-state persistence;
  disclose centreline-only clearance and other coverage limitations.
- No changes to geometry, executable assertions, numerical tolerances,
  test selection, pins, publication or the active model inventory.
- Qualify the exact candidate with Bolted Flange full tests; integrate
  via /merge; verify permanent gates and record the final review.
- Wall Hook drawing separation and its specification are deferred until
  this model is accepted. No changes to EXP or MAIN.
