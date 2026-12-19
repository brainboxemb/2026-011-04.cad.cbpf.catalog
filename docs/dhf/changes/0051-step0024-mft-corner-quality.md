# Change 0051 — MFT corner component quality

Step0024, #275; related #133 and #176.

| Field | Value |
| --- | --- |
| Status | Accepted on DEV (historical scope) |

## Objective

Improve bracket/insert construction while preserving rail interfaces and both affected assemblies.

## Previous situation and problem

Bracket duplicated triangle construction; insert used less direct mirrored construction and a legacy move-count witness.

## Implemented changes

Shared triangular gusset builder, retained bracket's operation order and used public diagonal mirror with shared plane for insert. Reused independent YAML inputs and historical volume formulas in tests; no changed geometry or reference.

## Verification method

Checked both parts and both actual consumers, original ten + eight part edits, independent insert STEP, assembly geometry, and command witness. All 20 nominal/edited volume calculations reproduced exactly.

## Verification results

Initial run all physical checks passed but old solid.move witness rejected 4 vs expected 6 (49.61 s CAD / 66.20 s pipeline). Updated witness to four moves and one plane. Final full all four owners, 25 edits passed in 57.79 / 72.96 s.

## Deviations and limitations

Repeated assembly work during initial count-only diagnostic was avoidable. Simple MFT dominated a worker. Reduced move count alone does not prove wall-clock improvement; no physical load/printed fit.

## Conclusion and acceptance

Accepted on DEV at `dd40502509acdd996504ab64fa02fb981cf9fde4` through [PR #276](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/276). Exact final merged tree identical; parked owners not automatically selected.

## Remaining work

Use focused part experiments before final consumer qualification; keep shared rail dimensions rail-owned.

## Evidence

Historical runs: [48307352492](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48307352492), [48307999382](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48307999382), [48308447083](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48308447083), [48308466500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48308466500). See the [accepted delivery review](../history/reviews/step0024-mft-corner-quality.md) for the detailed gate table.

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/67e34ea8a984a54153b3db7a776258fb3e160a9c/docs/dhf/changes/0051-step0024-mft-corner-quality.md) preserves the complete original decisions, requirements and evidence. Results above are drawn from that record and the accepted delivery review. No historical tests were rerun.

## Original acceptance contract

The following historical scope and requirements are retained; they are not new implementation instructions.

### Objective and scope

Review the two separately printable MFT corner parts together because their
interfaces and affected assemblies are shared. Improve source ownership,
plain engineering documentation and public CBPF construction. The bracket
retains its native rail hole patterns and local face-bound gusset machining.
The insert adopts the accepted S128 diagonal mirror API with one shared plane.
No physical design, parameter defaults, material, independent geometry
expectations, reference blobs, toolchain, process flags, shared infrastructure,
publication or Remote descriptor changes.

### Checkpoints

1. Inspect both component sources, existing expectations, historical design
   basis, exact S128 API and both consumer entrypoints.
2. Refactor each build into clear private construction methods, retaining
   operation order and parameter semantics. Correct local datum and stage
   descriptions. Use direct diagonal reflection for the insert. Confirm the
   actual emitted operation counts before accepting count changes.
3. Full selected component and consumer verification: bracket, insert,
   two-rail MFT corner and Simple MFT assembly.
4. Review the four quality aspects; integrate only on exact successful
   evidence via /merge; record the permanent gates and retrospective.

### Acceptance

- Bracket: one closed body, nominal bounds (-18,-18,0)..(75,75,33),
  volume 49683.07342572093 mm³, 15 native inputs, seven cylinder walls,
  countersink cone, PETG presentation and ten cumulative edits at existing
  0.0001 mm/0.01 mm³ limits and specific sampled-centroid allowances.
  Keep optional X-arm overrides and qualify the actual upper-left consumer.
  The historical STEP predates the access hole and bottom-origin revision.
- Insert: one closed body, nominal bounds (-18.25,-18.25,0)..(5.5,5.5,26.6),
  volume 6544.030830062914 mm³, eight inputs, four cylindrical walls,
  eight cap positions, PETG presentation and all eight cumulative edits.
  Compare unchanged independent STEP at existing translation and 0.05 mm/
  0.05 mm³ limits. Two native mirrors share one plane; four joins, one
  named-edge fillet; expected solid.move 6 -> 4 and one construction plane.
- Both actual consumers pass their existing independent geometry, fit,
  ownership and edit checks; no changes to their CAD or acceptance limits.
- Source quality reviewed separately from CI success.
