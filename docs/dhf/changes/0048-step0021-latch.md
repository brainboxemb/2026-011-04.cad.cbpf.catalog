# Change 0048 — Latch verification specification

Step0021, [issue #266](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/266).

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Describe fixed latch geometry, physical groups, sheets and original reference checks.

## Previous situation and problem

Fixed product does not require editable dimensions; specification needed to explain actual development and group evidence.

## Implemented changes

Documented Base (3 bodies), Handle (2) and Bail (3), world bounds, volumes, frames, material, sheet development and nominal reopen. Original eight-body STEP retained; stale documentation repaired.

## Verification method

Checked eight bodies, three groups and four sheet definitions before and after reopen and compared original production STEP.

## Verification results

Full passed in 10.56 s CAD / 25.32 s pipeline (33 s job); creation 5.08 s and reference comparison 2.65 s.

## Deviations and limitations

Developed-feature counts for Handle/Bail do not prove all cutout coordinates. No joint motion, fatigue, load, physical fit or adjustable-input proof.

## Conclusion and acceptance

Accepted on DEV through [PR #267](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/267). Fixed source-pose product retained without artificial edits or extra roots.

## Remaining work

Require independent requirements for motion, fatigue and strength. Address CI overhead separately from construction.

## Evidence

Historical runs: [48287888461](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287888461), [48288100428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288100428), [48288116949](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48288116949). See the [accepted delivery review](../history/reviews/step0021-latch.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0048-step0021-latch.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Describe the fixed eight-body source-pose product and three rigid
  functional groups, their exact placement, independent body geometry,
  material, sheet development and nominal saved-document reopen.
- Preserve all current independent expectations, reference blobs, CAD,
  variant identity, material, tolerance and no-interference requirements.
  Document actual inspection limits, not untested motion or load claims.
- Verify all four sheet definition bodies and the complete eight-body
  production STEP comparison; no artificial user parameters or duplicate
  retired part/linked-instance diagnostics.
- Repair stale model README and reference descriptions, link retained
  assets, distinguish historical qualification and current product scope.
- Select only owner latch in full verification; exact head and permanent
  DEV gates before review. No activation, dependency, infrastructure,
  geometry or publication change.
