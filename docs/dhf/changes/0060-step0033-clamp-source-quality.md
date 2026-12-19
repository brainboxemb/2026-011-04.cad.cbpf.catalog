# Change 0060 — Free tube clamp source quality

Step0033, #302, #133 A03/A11. Resumed after step0034 and the M8 experiment. The M8 automatic suppression qualification remains separate (#305); CBPF #803 was withdrawn.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Make Free clamp source follow physical construction steps.

## Previous situation and problem

Receiving slot, chamfer, dovetail and corrections were difficult to follow; public API limitations prevented some simpler alternatives.

## Implemented changes

Separated female ring, slide back, stopped receiving slot and entry chamfer; separated male dovetail and flank corrections. Preserved feature order, expressions, names, selection points and two public inputs; retained four-arc ring and numeric entry-edge picks.

## Verification method

Reviewed equivalent expressions and sequence; ran both Free variants, four saved edits each and original STEP, plus all five declared frame cases including patterned qualification entries.

## Verification results

Exact full passed seven cases and eight clamp edits; permanent build, impacted qualification and cleanup passed with no automatic parked-owner CAD selection.

## Deviations and limitations

No adoption of unresolved ring or semantic edge alternatives. Later local slot and contour follow-ups have separate evidence. No physical fit proof or controlled performance claim.

## Conclusion and acceptance

Accepted on DEV at `85590db2fe0513e90e39fed978037a814a7e980e` through [PR #308](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/308). Independent reference and verification files unchanged.

## Remaining work

Keep CBPF #791 and #752 separate; check public construction and selection capabilities before additional refactoring.

## Evidence

Historical runs: [48337787988](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48337787988), [48338389841](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48338389841), [48338418189](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48338418189), [48338394273](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48338394273). See the [accepted delivery review](../history/reviews/step0033-clamp-source-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/b2437a0fca83d9dcddab47ef646480becc3dd70a/docs/dhf/changes/0060-step0033-clamp-source-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and limits

Make the female receiving slot and male dovetail construction readable at the build entry point. Extract model-local methods for the rounded back, slot cut, entry chamfer, dovetail and flank corrections. Preserve all dimensions, expression dependencies, feature order, names, selection points and public parameters. No new generic helper, geometry change, pin update, tolerance change, activation or publication.

The four-arc ring remains unchanged pending CBPF #791; the three numeric entry-edge picks remain unchanged pending CBPF #752. Do not bypass these public API limitations.

### Checkpoints

1. Read the actual current component sources, model verification and declared consumer cases.
2. Refactor only the two component classes; keep independent reference and verification files byte-identical.
3. Review the diff for equivalent expressions and operation sequence.
4. Full exact-head qualification of both Free clamps and all five declared two-panel Display Frame cases (including both patterned qualification entries).
5. Integrate only through /merge after all required checks; inspect permanent DEV gates before retrospective.

### Acceptance

Both existing independent STEP contracts, all eight clamp saved edits and cap checks, and all five existing consumer cases pass unchanged. No altered reference blobs, limits, parameters or native operation counts. Record exact-head and permanent evidence before marking accepted.
