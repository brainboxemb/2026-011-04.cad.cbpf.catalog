# Change 0047 — HUB75 Tube Clamp verification specification

Step0020, [issue #263](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/263).

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Describe and verify two Free tube clamps by their physical interfaces.

## Previous situation and problem

Existing assertions needed explanation of common ring, seat and dovetail dimensions, provenance and scope.

## Implemented changes

Documented two inputs, eight cumulative edit states and both nominal STEP references; repaired verification reference link and distinguished Free CBPF geometry from historical configurations.

## Verification method

Ran two Free variants, eight edits, two independent nominal STEP comparisons and twenty clear-axis rays with original assertions.

## Verification results

Full passed in 4.30 s CAD / 18.37 s pipeline (38 s job). Creation 0.60 and changes 1.54 cumulative worker seconds.

## Deviations and limitations

Axial rays do not prove full angular opening or every surface. Male SC container not retained locally; no edited reopen, Installed deformation or physical fit. No separate performance improvement established.

## Conclusion and acceptance

Accepted on DEV through [PR #264](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/264). Geometry, tolerances and activation unchanged.

## Remaining work

Keep Free and Installed evidence distinct; avoid regression repeats with no additional evidence.

## Evidence

Historical runs: [48286822972](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48286822972), [48287091217](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287091217), [48287109941](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48287109941). See the [accepted delivery review](../history/reviews/step0020-hub75-tube-clamp.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0047-step0020-hub75-tube-clamp.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and acceptance

- Describe the Female Slot and Male Dovetail Free designs, two editable
  inputs, common ring and interface dimensions, all eight parameter
  transactions, independent volumes, bore and envelope limits.
- Preserve the exact existing independent reference STEP and expected
  YAML/Python checks. Audit whether each stated requirement is actually
  checked. Keep geometry and all pass limits unchanged.
- Repair the moved reference verification link and record actual retained
  SC/JSON/STEP files and Git blobs. Distinguish original authoring source
  configurations and legacy SCPF behavior from current CBPF Free-only
  geometry. No Installed/physical fit claim.
- Use only the selected owner in full verification. Check the existing
  Python edit coverage and available regression selection without adding
  a generic test or repeating identical edit transactions.
- No CAD, toolchain, shared infrastructure, process flags, publication or
  other owner changes. Integrate exact-head evidence through merge policy,
  then document permanent acceptance.
