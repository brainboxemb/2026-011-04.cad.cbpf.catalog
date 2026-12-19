# Change 0043 — HUB75 Frame Tube verification specification

Catalog step0017, [issue #248](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/248).

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Document and verify the purchased 10 mm frame tube without changing construction.

## Previous situation and problem

Retained source note described an earlier construction; active model uses one annular sketch and extrusion.

## Implemented changes

Documented 10 mm outside diameter, 8 mm bore, 360 mm nominal length, area 9π mm² and original SOURCE.md provenance. Test reads independent YAML dimensions and limits; same test selected in both profiles.

## Verification method

Independently calculated annular volume for three length edits and checked wall, bore and presentation.

## Verification results

Regression 1.51 s CAD / 12.66 s pipeline; full 1.19 / 15.11 s; both passed all three edits. Parameter-change calls 0.05 / 0.04 s. Ten relative links resolve.

## Deviations and limitations

No edited reopen, independent STEP or physical material/fit check. Equal coverage with runner timing variation is not a speedup.

## Conclusion and acceptance

Accepted on DEV at `82310d1dd9152ce826bd095802e43d5475ac833c` through [PR #249](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/249). Existing extrusion retained.

## Remaining work

Evaluate any Tube primitive separately against independent geometry and measured cost; later step0032 does so.

## Evidence

Historical runs: [48278829391](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278829391), [48278998894](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48278998894), [48279207099](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279207099), [48279225211](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48279225211). See the [accepted delivery review](../history/reviews/step0017-hub75-frame-tube.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0043-step0017-hub75-frame-tube.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Preserve the one-extrusion annular cross section, all three length edits, independent volume and wall/bore checks, presentation and tolerances.
- Read nominal dimensions, wall geometry and limits from the existing YAML, calculate the annular area independently and check each changed length. Explicitly select the existing test for full and regression.
- Document SOURCE.md in a reference README. Preserve the historical note and identify the current one-extrusion sketch separately. No fabricated parent document or STEP reference.
- Keep CAD, expected YAML, dependencies and activation unchanged. Qualify regression and full, measure actual costs and follow normal DEV integration and final review.
