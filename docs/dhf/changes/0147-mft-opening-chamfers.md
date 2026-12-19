# Change 0147 — Chamfer one MFT slot and repeat the finished opening

| Field | Value |
| --- | --- |
| Status | Accepted on DEV |

## Objective

Apply one repeated finished slot opening and shared 1 mm top lead-in to all holes and slots.

## Previous situation and problem

The S139 slot cut lacked the requested chamfer; newer CBPF grouped feature operations and semantic rim selection required actual MFT consumer proof.

## Implemented changes

Pinned accepted S146 `dddcf95ac88626672de7df427291d2bd9f04e147` on unchanged SolidCraft 0.61.0. Used one slot sketch/cut/top-rim chamfer, one linear feature pattern and two applied mirrors, no sketch mirrors. Kept 46 bores, eight slots and 17 omissions. After owner decision changed MFT-only product dimensional limit to ±0.01 mm; independent numerical checks retained.

## Verification method

Analytical current boundary and volume 7423358.7888347665 mm³ ±0.05, 46 full cones, 16 half-cones and 16 sloping planes. Eight worktop edits/four assembly edits, reference and interference checks. Full catalog/module candidate and permanent gates.

## Verification results

Initial worktop passed, assembly failed rounded cone-key comparison after guide edit. Corrected exact station matching within original 0.0001 mm limit; both passed stricter checks in 48986501321 (60.85 s CAD / 76.71 s pipeline), TEST deployed. Owner subsequently approved 0.01 mm dimensions. Final all-active full candidate CI and permanent ordinary/independent DEV gates passed.

## Deviations and limitations

Tolerance decision was not a workaround for failing CAD: both models already passed strict original limits. Retained 0.05 mm³ analytical diagnostic, separate 0.02 mm sampled centroid, angles, areas, full historical boundaries and exact topology. No physical manufacturing limit inferred. Final catalog timings not recovered in this rewrite.

## Conclusion and acceptance

Accepted via [#435](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/pull/435) at `e874754b46aee903c97bef418b51160d995736d3`. Original pending status superseded. No MAIN promotion by this change.

## Remaining work

Use the existing verification guide distinction between product dimensions and numerical diagnostics. Keep original historical STEP and separate geometry changes.

## Evidence

Historical runs: [48986201833](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48986201833), [48986501321](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48986501321), [48986645271](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48986645271), [48986711642](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48986711642), [48986780359](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48986780359), [48989936428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48989936428), [48991095908](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48991095908), [48991106475](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48991106475), [48991097562](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/48991097562).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/3ba41aebe0c90442702320116b93ecaabdafd243/docs/dhf/changes/0147-mft-opening-chamfers.md) preserves the complete original decisions, requirements, measurements and detailed evidence, including subsequent decisions that superseded the initial proposal. Integration and diagnostic disposition were checked against historical PR and available CI metadata. No historical tests were rerun.

## Original acceptance contract

The following original scope and requirements are retained as historical conditions, not new implementation instructions. Where later maintainer decisions changed the initial contract, the review above identifies that disposition and the original record retains the full chronology.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer requests adoption of the new CBPF step, 2026-12-12 |
| Tracking | #433, draft #435; CBPF #946 and #956 |
| Base (DEV) | `3acb37173c5cca0e516cf672051679f444198c14` |
| Dependency | Accepted CBPF S146 snapshot `dddcf95ac88626672de7df427291d2bd9f04e147`; SolidCraft 0.61.0 unchanged |

### Summary

The worktop will use one chamfered clamp slot and repeat the finished opening.
Two feature mirrors create the other quadrants. All 46 dog holes and eight
slots share the existing 1 mm top chamfer. The new library version supports
this construction without duplicate slot sketches.

### Problem

The earlier S139 candidate cut all eight slots before trying to chamfer their
rims. The required grouped feature repetition and semantic cut rim selection
are now supported by S142–S145. S146 verifies the complete sequence on a
compact plate and a linked occurrence, but the actual MFT still needs proof.

### Behaviour

| Before | Intended |
| --- | --- |
| Sketch pattern and three sketch mirrors; cut eight slots together | Cut one slot, chamfer its four top edges |
| Slot lead-in missing on accepted worktop | Repeat cut and chamfer as a group, then mirror both pairs |
| CBPF S139 | Exact accepted S146; unchanged SolidCraft image |

### Requirements

| ID | Requirement |
| --- | --- |
| R1 | Preserve 805 × 555 × 18 mm stock, 20 mm corner cuts, 46 Ø20 holes, eight 24 mm slots with 80 mm center distance, and 17 grid omissions. |
| R2 | Apply the shared editable 1 mm × 45° top lead-in to every hole and slot. The underside stays sharp. |
| R3 | Use one slot sketch, one through-all cut, one semantic top-rim chamfer, one linear feature pattern and two applied feature mirrors. |
| R4 | Retain existing independent boundary, volume, parameter, reopen, historical reference and assembly checks; use the approved product dimensional limit. |
| R5 | Qualify all catalog cases on the exact new dependency before DEV integration. |

### Out of scope

No new model dimensions, private CAD commands, infrastructure change, new test
framework, historical STEP replacement, or MAIN promotion.

### Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Geometry | R1, R2, R4 | Existing independent model expectations and complete boundary comparison | 7423358.7888347665 mm³ ±0.05; 46 full cones, 16 half-cones, 16 sloping planes; product dimensions ±0.01 mm; numerical reference checks unchanged |
| Construction | R3 | Public source review and command counts | One box, stock chamfer, revolved cut, dog-hole pattern, slot cut, slot chamfer, slot pattern, two feature mirrors; zero sketch mirrors |
| Edit and reopen | R1, R2, R4 | Existing seven parameter edits, independent pitch edit and reopened saved state | All original checks pass |
| Assembly | R1, R2, R4 | Existing eleven-placement checks, four root edits, interference and historical comparison | All original checks pass |
| Catalog | R5 | Full candidate CI and permanent DEV checks | All required cases and module tests pass |

The analytical extra removal at a slot of straight length L=80 and radius R=12
is (L+πR)c²+πc³/3. At a round hole it is πc²(r+c/3). The existing verification
code independently derives these values.

S146 merged source `a83d22e711fe6c396de14fe66989fc1622db099e` and snapshot
have identical tree `27667ff6c65ba33b6c0e0de403bc5baf051f72c0`.
Permanent run 48984438736 and Extended run 48984946575 passed.
The public combined-worktop test demonstrates grouped pattern/mirror and
saved edits; it is not acceptance of this larger catalog model.

### Rollout

1. Reconcile existing #435 with current DEV. Reserve this revised design before changing the model.
2. Pin S146 and adopt its public source chain. Retain all independent geometry expectations; update construction counts, presentation text and approved dimensional limits.
3. Build the worktop and assembly with full verification. Publish the exact successful candidate to rolling TEST, replacing the previous review.
4. After focused acceptance, require full catalog and module checks before normal DEV integration and permanent gates. Do not promote MAIN.

### Risks and rollback

Feature replication may fail on the full worktop or its assembly even though
the smaller upstream case passed. Diagnose the actual failure; never reduce
the verification criteria. The current DEV and MAIN models remain unchanged
until normal integration. Revert the candidate if it cannot be qualified.

### Open questions

- [x] Both models passed on the stricter earlier limits (run 48986501321).
- [ ] Do both models pass with the approved product limits in the full catalog run?
- [x] Two-model run: 60.85 s CAD build and verification, 76.71 s total pipeline.
- [ ] Does the complete catalog pass with S146?
