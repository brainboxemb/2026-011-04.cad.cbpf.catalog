# Change 0246 — Position HUB75 coupler radial sections directly

| Item | Value |
| --- | --- |
| Status | Approved for implementation |
| Date | 2026-12-21 |
| Issue | [#654](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/654) |
| Baseline | DEV; CBPF S159 |
| Related work | #650, #652 |

## Summary
Use explicit sketch origins for the three shared HUB75 coupler radial
sections rather than creating a separate construction plane for each bore
or locator.

## Problem and behaviour
The mounting seat, stepped locator and reference blind hole use translated
XY planes only to place one sketch each. The pinned Sketch and revolve
contracts support an explicit owner-local origin with scalar expressions.
The section retains its XY basis, and Axis.Y passes through that origin.
The direct revolve join or cut remains the pattern source.

## Requirements and verification

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | Replace only the redundant plane definitions. | Compare replay: each affected sketch uses its direct component-local frame and the corresponding construction-plane command is absent. |
| R2 | Preserve section origin, axis, shape and operation history. | Existing independent coupler and display-frame geometry, STEP and pattern checks must pass. |
| R3 | Preserve parameter expressions and saved edits. | Full existing owner checks for hub75-frame-coupler and hub75-display-frame-2panel, including selected qualification cases; do not change expectations. |

## Out of scope
No model dimensions, manufacturing features, material, configuration,
references, tolerances, upstream pin or CI policy changes.

## Rollout
1. Change the three shared sketch sites.
2. Run full checks of both affected owners.
3. Inspect the emitted replays and integrate through the normal policy.

## Risks and rollback
An incorrect axis or basis could change the stepped recess or blind-hole
floor. Existing independent geometry and edit checks must detect it.
If the direct frame fails, retain that original construction and report
the upstream limitation rather than weakening verification.
