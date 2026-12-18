# Change 0212 — Verify fixed products without artificial parameter edits

| Field | Value |
| --- | --- |
| Status | Implemented on candidate branch; full CI pending |
| Author | ChatGPT, at maintainer request |
| Decision | Make the fixed MFT worktop a pilot |
| Issue | [#559](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/559) |
| Base revision | `7590a396d82e98548ee1abc05e690a269634ece5` |
| Dependencies | Existing model probe and exact promotion evidence; CBPF S159 |

## Summary

A fixed worktop does not need adjustable dimensions in the saved SolidCraft
document. The current model test runner nevertheless requires each Python test
to change a parameter. Allow an explicit saved nominal observation for a fixed
product, and use it to retain the complete independent worktop geometry and
historical reference checks.

## Problem and behaviour

| Current | Proposed |
| --- | --- |
| Every named model check must change a parameter | A fixed model may observe its saved nominal geometry without a mutation |
| Promotion rejects a named test without an edit | Promotion accepts explicit, complete nominal evidence only for a fixed contract |
| Seven worktop inputs and eight parameter transactions | No editable worktop inputs; fixed design in the Python generation |
| Historical reference attached to an unrelated edit | Reference boundary proof attached to the nominal observation |

The standalone worktop and its separately exported assembly worktop use
the same reusable component. Preserve its existing factory inputs for
assembly generation. The pinned CBPF model-authoring guide and component
decorator describe root-only automatic binding; an unassigned factory call
retains fixed numeric inputs. The pinned component decorator example shows
automatic collection of an unassigned component. Verify this in the real
saved models; do not assume syntax alone proves the absence of user inputs.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | A fixed contract with an explicit empty parameter map must support a model-owned nominal check on the reopened saved document. |
| R2 | A successful named test must record a real edit or, for a fixed independent test, a real nominal observation. Empty tests must still fail. |
| R3 | Promotion must reject missing or malformed nominal evidence, unexpected user inputs, failed tests and incomplete selection. Existing edit evidence and shared assembly evidence retain their rules. |
| R4 | Both standalone worktop targets must expose zero user inputs. Their 805 × 555 × 18 mm geometry, 46 dog holes on the 76 mm grid, eight slots, top lead-ins, corner bevels, material and independent historical boundary checks must remain unchanged. |
| R5 | Reusable component configuration and all consuming assemblies must retain their current geometry, behavior, test selection and parameter contracts. |
| R6 | Record the actual transaction count and timing without treating summed worker durations as wall-clock gains. |

## Out of scope

No removal of useful cabinet inputs, assembly-level thickness edits or
rail length thresholds in this pilot. No changed product geometry, dimensional
limits, pin, scheduler, workers, CI gates, historical reference or new test
framework. Physical saw clearance remains unverified.

## Verification

| Covers | Method | Expected result |
| --- | --- | --- |
| R1, R2 | Existing probe tests plus fixed nominal single-body and assembly tests, unexpected parameter and empty-test negatives | Saved document reopened, real geometry and parameter table recorded, zero parameter changes; negatives fail |
| R3 | Existing promotion bundle tests plus nominal evidence and malformed evidence controls | Exact selected names and passing evidence required; fixed nominal only; prior edit evidence accepted |
| R4 | Both actual worktop targets and nominal independent profile/reference proof | Zero public inputs; nominal dimensions within 0.01 mm, analytical volume within 0.05 mm³; existing opening, seam and historical limits unchanged |
| R5 | All build and CI tests and full 82-case catalog candidate, permanent independent DEV and MAIN gates | Existing consumers and test selection pass; no missing evidence |
| R6 | Exact candidate and permanent performance reports | Worktop transactions 8 → 0; actual elapsed time recorded separately |

## Rollout

1. Reserve this record and add explicit nominal observation to the existing probe.
2. Keep the existing edit path and exact promotion gate; add negative tests.
3. Convert the two fixed worktop entrypoints and revise the standalone contract.
4. Run full candidate CI (CI module has full impact). Review before integration.
5. Require normal permanent DEV, independent full and MAIN acceptance.

## Risks and rollback

Automatic root parameter binding may differ from the documented expectation.
The explicit empty parameter contract detects any published input. Do not hide
inputs using unqualified API workarounds. The nominal evidence must contain a
measured saved body inventory and exact parameter table; an empty test remains
a failure. Restore the prior source and contracts through the normal merge
procedure if any physical expectation or existing evidence fails.

## Initial functional audit

Exact full run 50242487602 covers 34 owners and 82 cases. It recorded 427
parameter-change calls (278.14 s aggregate direct mutation time) and 32
edited assembly reopens. These are not elapsed-time savings.

| Model | Current inputs / transactions | Initial recommendation |
| --- | --- | --- |
| Simple MFT worktop | 7 / 8 | Fixed Python design; retain nominal and historical proof |
| Complete MFT | 2 / 4 | Review thickness and guide length at assembly level separately; retain fit, hierarchy and presentation |
| Wood V1 | 12 / 24 per Basic or Detailed | Keep practical wood thickness, cabinet depth, panel recess; review openings and other details |
| Wood V2 | 14 / 28 per Basic or Detailed | Also retain side-panel depth; lower compartment height is a useful candidate |
| Mounting Rail M8 | 1 / 28 main case | Keep length; complete opening thresholds are a genuine length-dependent requirement |

Wood V1 and V2 use a fixed 840 × 360 × 4 mm window and five panels.
Opening width/height changes therefore need a fit rationale, not a claim
of arbitrary display resizing. Roof overhangs, corner radius, bracket width
and glazing strip dimensions are candidates for fixed or generation-time
configuration, not yet approved removals. Do not change their contracts
until reviewed with the maintainer's practical requirements.

## Open questions

- [ ] Candidate results and exact nominal evidence.
- [ ] Remaining owner-by-owner parameter classification.
- [ ] Review complete MFT root parameters and Wood V1/V2 details before altering those contracts.

## Implementation checkpoint

Both worktop entrypoints collect the reusable fixed component without selected-root binding. Their contracts explicitly require an empty user parameter table. The standalone model uses one nominal test for the independent board geometry, material and historical boundary proof. The existing probe and promotion validator record and check nominal evidence for fixed products only. Added focused regression and malformed-evidence controls; existing editable-product tests remain unchanged. Candidate and permanent results are pending.
