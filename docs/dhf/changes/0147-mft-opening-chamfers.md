# Change 0147 — Chamfer one MFT slot and repeat the finished opening

| Field | Value |
| --- | --- |
| Status | Both models passed; maintainer-approved dimensional limits and full catalog retest pending |
| Author | ChatGPT |
| Decision | Maintainer requests adoption of the new CBPF step, 2026-12-12 |
| Tracking | #433, draft #435; CBPF #946 and #956 |
| Base (DEV) | `3acb37173c5cca0e516cf672051679f444198c14` |
| Dependency | Accepted CBPF S146 snapshot `dddcf95ac88626672de7df427291d2bd9f04e147`; SolidCraft 0.61.0 unchanged |

## Summary

The worktop will use one chamfered clamp slot and repeat the finished opening.
Two feature mirrors create the other quadrants. All 46 dog holes and eight
slots share the existing 1 mm top chamfer. The new library version supports
this construction without duplicate slot sketches.

## Problem

The earlier S139 candidate cut all eight slots before trying to chamfer their
rims. The required grouped feature repetition and semantic cut rim selection
are now supported by S142–S145. S146 verifies the complete sequence on a
compact plate and a linked occurrence, but the actual MFT still needs proof.

## Behaviour

| Before | Intended |
| --- | --- |
| Sketch pattern and three sketch mirrors; cut eight slots together | Cut one slot, chamfer its four top edges |
| Slot lead-in missing on accepted worktop | Repeat cut and chamfer as a group, then mirror both pairs |
| CBPF S139 | Exact accepted S146; unchanged SolidCraft image |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Preserve 805 × 555 × 18 mm stock, 20 mm corner cuts, 46 Ø20 holes, eight 24 mm slots with 80 mm center distance, and 17 grid omissions. |
| R2 | Apply the shared editable 1 mm × 45° top lead-in to every hole and slot. The underside stays sharp. |
| R3 | Use one slot sketch, one through-all cut, one semantic top-rim chamfer, one linear feature pattern and two applied feature mirrors. |
| R4 | Retain existing independent boundary, volume, parameter, reopen, historical reference and assembly checks; use the approved product dimensional limit. |
| R5 | Qualify all catalog cases on the exact new dependency before DEV integration. |

## Out of scope

No new model dimensions, private CAD commands, infrastructure change, new test
framework, historical STEP replacement, or MAIN promotion.

## Verification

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

## Rollout

1. Reconcile existing #435 with current DEV. Reserve this revised design before changing the model.
2. Pin S146 and adopt its public source chain. Retain all independent geometry expectations; update construction counts, presentation text and approved dimensional limits.
3. Build the worktop and assembly with full verification. Publish the exact successful candidate to rolling TEST, replacing the previous review.
4. After focused acceptance, require full catalog and module checks before normal DEV integration and permanent gates. Do not promote MAIN.

## Risks and rollback

Feature replication may fail on the full worktop or its assembly even though
the smaller upstream case passed. Diagnose the actual failure; never reduce
the verification criteria. The current DEV and MAIN models remain unchanged
until normal integration. Revert the candidate if it cannot be qualified.

## Open questions

- [x] Both models passed on the stricter earlier limits (run 48986501321).
- [ ] Do both models pass with the approved product limits in the full catalog run?
- [x] Two-model run: 60.85 s CAD build and verification, 76.71 s total pipeline.
- [ ] Does the complete catalog pass with S146?

## First consumer run

CI 48986201833 built both models. Standalone MFT passed all checks, seven cumulative edits, independent pitch edit and historical reference comparison (35.96 s). Assembly passed initial geometry and failed after the guide-length edit because rounded cone apex XY keys differed by one last decimal digit. The expected coordinate is approximately (-132.568542495,-132.568542495); the observed rounded key was (-132.568542,-132.568543). Match each measured cone to exactly one remaining independent station within the existing 0.0001 mm dimensional limit instead of rounded-key equality. Keep all counts, cone geometry, axial, area, volume, boundary, interference and edit checks unchanged. This corrects the test method, not the CAD model or the specified acceptance limits. Both models must pass again.

## Approved dimensional limit — 2026-12-12

The maintainer approved 0.01 mm for product dimensions of the MDF worktop and assembled MFT. The model comes from a photo-based layout; 0.0001 mm is not a justified product acceptance limit. Apply 0.01 mm to the nominal and edited dimensions, opening positions, radii, chamfer positions and assembly envelopes. Use the owner contract for the measured dimension wherever available. The 0.02 mm sampled axial-centroid allowance remains separate. No geometry, nominal values or counts change.

Keep the 0.05 mm³ analytical volume check as a separate CAD arithmetic diagnostic, not a physical manufacturing volume limit. A missing 1 mm slot lead-in removes about 118.75 mm³ less material, and the previous exact two-model run already passed the strict volume check. Do not derive a volume tolerance by cubing a linear tolerance. Keep angular checks, face areas, complete historical boundary and seam checks, reference bytes, exact topology counts and zero-interference checks as numerical/structural evidence. Do not change other catalog owners' tolerances. The catalog verification guide must distinguish product acceptance from numerical diagnostics.

Run 48986501321 passed both models before this decision, including eight standalone edits and four assembly edits, and published TEST through 48986645271, Pages 48986711642 and deployment 48986780359. The tolerance change is therefore not a workaround for a failing build. Run all modules and all active cases with full verification on the final candidate because the root dependency changes; this run is ordinary PR qualification, not a second rolling TEST request. Normal DEV integration and permanent gates remain required.
