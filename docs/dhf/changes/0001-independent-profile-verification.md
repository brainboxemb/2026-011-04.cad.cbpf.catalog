# Issue #10 — Verify designed profiles directly, not by dense surface sampling

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Replace dense sampled comparison of explicitly designed glazing profiles with complete independent boundary verification.

## Previous situation and problem

S119 catalog run executed 81 inspect.compare calls. Wood LED Display V1/V2 consumed 246.37 summed compare seconds; simple mitred extrusions did not need dense distance-field sampling.

## Implemented changes

Declared independent world-space polygons and extrusion intervals for ten glazing/window pairs. Verified both current and historic reference bodies against complete planar face and edge inventories, closure, bounds and volume. Retained all other checks and historical correction.

## Verification method

Positive and mutation unit tests; both native full display cases; inspect every physical pair and exact reference/edited-state evidence. Supplementary independent CadQuery/OCCT STEP roundtrip.

## Verification results

Exact #111 47874878747 passed 209/209 tests, both owners, ten profile pairs, 23+26 bodies, 52 edits and 12 edited reopens. Profile phase 0.0991 s; sampled RPCs 21→15 and bidirectional samples 246960528→180913680 (66046848 eliminated). Remaining compare time 166.73 s. Independent OCCT accepted ten solids and rejected a mirrored mitre at equal bounds/volume. Permanent DEV gates passed.

## Deviations and limitations

Different runner and scope prohibit a causal wall-time claim. The proof covers explicit profile topology, not arbitrary B-rep equivalence. No reference or tolerance change.

## Conclusion and acceptance

Accepted #111 at 374db42ae1a2ab84a13a23d428aab6550d84d7ac.

## Remaining work

Extend only when the independent full design boundary is known; retain historical comparison obligations.

## Evidence

Historical runs: [47874878747](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47874878747), [47876181276](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47876181276), [47876204208](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/47876204208).

The [original byte-identical inventory record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/c3e95a6ad453bf5a9f3161b463570ffb0b4f93b3/docs/dhf/changes/0001-independent-profile-verification.md) is preserved in the immutable Git tree. Its historical scope, exact numbers, acceptance conditions and chronology remain available without modification. The current canonical file is a retrospective engineering review. Integration and historical CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following historical conditions are not new implementation instructions. See the immutable original for its complete wording and recorded results.

### Problem
The 2026-12-07 S119 full catalog run executed 81 inspect.compare calls.
Wood LED Display V1/V2 alone consumed 246.37 summed compare seconds. The
glazing strip is not a rectangular bar: it is an independently specified
mitred trapezoidal profile extruded 12 mm. Its 844 mm length and 12 mm
mitres give 119808 mm³. Its six planar faces require no dense distance field.

### Change and scope
- Keep exact historic reference blobs, body mapping, all parameter, reopen,
  assembly, interference, appearance and correction obligations unchanged.
- For each display's four mitred strips and window, explicitly declare
  independent world-space XZ polygons and Y extrusion interval in the model
  expectation. Verify both generated and imported bodies against that
  expectation using closure, bounds, volume, all six analytic planar faces
  with plane normals, positions and area, and the complete twelve-edge
  inventory including length, endpoints and midpoint. No sample tolerance
  relaxation, no candidate-derived expectation, no comparison against itself.
- Record independent-profile evidence separately from direct STEP comparisons
  and linked-definition reuse. Unsupported topology, missing pairs, unexpected
  geometry or missing evidence fail qualification; never silently pass.
- Leave every other model/body on its existing comparison method. No changes
  to SolidCraft, CBPF, scheduling or reference assets.
- This is a first concrete replacement, not a global migration-check removal.
  Broader separation of migration parity and regression design checks remains
  an explicit follow-up based on the risk each check protects.

### Acceptance checklist
- [x] Unit tests: correct profile; same bounds/volume with wrong boundary;
  wrong geometry, topology, placement, missing pair; both independent bodies.
- [x] Full native qualification of both existing display owners at exact pin.
- [x] Inspect independent-profile evidence for all ten physical pairs;
  confirm original historic V2 correction and remaining STEP checks execute.
- [x] Compare measured RPC counts and phase times to prior full S119 evidence;
  do not call independent runner differences controlled speedup.
- [x] Integrate only after exact candidate qualification and policy review.
