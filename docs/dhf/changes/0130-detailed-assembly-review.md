# Change 0130 — Detailed assembly review verification

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Extend existing observation access to verify the actual displayed bodies of Detailed assemblies.

## Previous situation and problem

Single-body placement access could not resolve the actual eight bodies of each Detailed panel; Basic presentation check alone did not prove Detailed view.

## Implemented changes

Recorded actual matched placement paths/components/body inventories and added strict multi-body access without fabricated aggregate; retained strict part(label). Reused owner-local presentation helpers between Basic/Detailed; added one named Detailed check per owner at existing recess state.

## Verification method

Unit witnesses cover mismatched component/body count, open/missing/duplicate/unowned body. Ran all 104 original edits, 26 Basic checks, two Basic STEP comparisons and two new Detailed checks with all displayed/restored bodies and gap/frame checks, no extra edit.

## Verification results

309 build tests passed; candidate 269.78 s CAD / 285.52 s pipeline. Permanent baseline 54/54 cases 152.98 / 165.02 s; full 54/54 364.37 / 379.41 s. Edited rear gaps V1 59.73/63/55.5 and V2 70.73/74/66.5 mm; front clearance 11 mm. All 16 display PNG/STEP blobs identical to prior build.

## Deviations and limitations

Added observation coverage, not new physical geometry or Detailed production STEP; no electrical mating/access proof. 240 s historical full goal missed; timings from separate profiles cannot establish causal improvement.

## Conclusion and acceptance

Accepted via [#402](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/402) at `5954a9e062d974c7092a69961d5b4a2565651950`; exact build `700cc45c2ea0f7f95ebbcdcc5de419f2651b3390` and Pages manifest bind DEV.

## Remaining work

Investigate costly Detailed assembly verification and scheduling under #10 without weakening independent coverage.

## Evidence

Historical runs: [48596959129](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48596959129), [48598212582](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48598212582), [48598231523](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48598231523).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/9b6d3c98bb052432e6e514c005df94b200d8642d/docs/dhf/changes/0130-detailed-assembly-review.md) preserves the complete original decisions, requirements, measurements and evidence. Results above are drawn from that record. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions.

Issue #39, following permanent acceptance of 0129/#401. DEV `5302b8ecf26af6912b3e64e401d5884389c60c8d`; retain CBPF S128 / SolidCraft 0.57.0.

### Objective and limits

The existing named Basic presentation checks prove the exact four group moves and all displayed body bounds, but the model observation adapter only resolves single-body placements. Extend the existing adapter to expose the actual bodies of an independently matched multi-body placement. Preserve the existing strict single-body `part(label)` access; never return a fabricated aggregate body. Record label/path/component/body count directly during the independent native placement match, not by guessing body names. Keep the existing model-owned tests and runner. Move each cabinet's existing presentation assertion into its own reusable verification helper, so Basic and Detailed check the same design intent without duplication. No CAD source, camera, physical design, parameter, pin, reference, CI or renderer changes.

### Acceptance

- Unit witnesses: labelled multi-body placements resolve through independently matched occurrence paths, reject wrong component, wrong body count, open/missing/duplicate/unowned body; single-body access remains strict. Shared named edit observation retains evidence from every actual body, not an additional edit.
- V1 Basic/Detailed and V2 Basic/Detailed retain all 104 existing edit/restore transactions, 26 Basic named checks and both independent Basic STEP comparisons. Each Detailed variant adds one named assertion on its existing recess=27 state. Check exact five eight-body panel occurrences and independent connector/housing rear limits and gaps: V1 59.73/63/55.5 mm and V2 70.73/74/66.5 mm (data/power/housing-pins). Check signed frames and 11 mm front clearance. Same model-owned four moves, 58/61 actual displayed and restored body bounds/volumes, unchanged physical transforms/BOM and complete restored interference. No extra parameter edit. Original physical checks and reopens remain intact.
- Full selected owners and build-module tests, independent permanent qualification after governed integration. No production Detailed STEP or electrical mating/access proof claimed. Record added cost and preserve all existing evidence.
