# Change 0147 — Chamfer one MFT slot and repeat the finished opening

| Field | Value |
| --- | --- |
| Status | Standalone passed; assembly station comparison corrected; retest pending |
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
| R4 | Retain existing independent boundary, volume, parameter, reopen, historical reference and assembly checks. |
| R5 | Qualify all catalog cases on the exact new dependency before DEV integration. |

## Out of scope

No new model dimensions, private CAD commands, infrastructure change, new test
framework, historical STEP replacement, or MAIN promotion.

## Verification

| Check | Covers | Method | Expected result |
| --- | --- | --- | --- |
| Geometry | R1, R2, R4 | Existing independent model expectations and complete boundary comparison | 7423358.7888347665 mm³ ±0.05; 46 full cones, 16 half-cones, 16 sloping planes; dimensions ±0.0001 mm; all existing tolerances unchanged |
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
2. Pin S146 and adopt its public source chain. Retain all independent geometry expectations; update only construction counts and presentation text.
3. Build the worktop and assembly with full verification. Publish the exact successful candidate to rolling TEST, replacing the previous review.
4. After focused acceptance, require full catalog and module checks before normal DEV integration and permanent gates. Do not promote MAIN.

## Risks and rollback

Feature replication may fail on the full worktop or its assembly even though
the smaller upstream case passed. Diagnose the actual failure; never reduce
the verification criteria. The current DEV and MAIN models remain unchanged
until normal integration. Revert the candidate if it cannot be qualified.

## Open questions

- [ ] Does the actual worktop and assembly pass every existing check?
- [ ] What is the measured CAD build and verification time?
- [ ] Does the complete catalog pass with S146?

## First consumer run

CI 48986201833 built both models. Standalone MFT passed all checks, seven cumulative edits, independent pitch edit and historical reference comparison (35.96 s). Assembly passed initial geometry and failed after the guide-length edit because rounded cone apex XY keys differed by one last decimal digit. The expected coordinate is approximately (-132.568542495,-132.568542495); the observed rounded key was (-132.568542,-132.568543). Match each measured cone to exactly one remaining independent station within the existing 0.0001 mm dimensional limit instead of rounded-key equality. Keep all counts, cone geometry, axial, area, volume, boundary, interference and edit checks unchanged. This corrects the test method, not the CAD model or the specified acceptance limits. Both models must pass again.
