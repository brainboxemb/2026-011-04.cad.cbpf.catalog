# Change 0247 — Remove angled construction planes from Guide Rail Square ribs

| Item | Value |
| --- | --- |
| Status | Approved for implementation and verification |
| Date | 2026-12-21 |
| Issue | [#656](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/656) |
| Baseline | DEV `86cf472f2cf327996dfb0f344bb49ed24ca6be56` |
| Dependency | CBPF S159, SolidCraft 0.61.0 |
| Related | #652, brainboxemb/lib.py.cad.cbpf#1153 |

## Summary
Construct each diagonal rib without a separate construction plane. Preserve
its exact rounded and beveled section and all independent model checks.

## Problem and behaviour
The current rib section uses a YZ plane rotated by a parameter expression.
SolidCraft accepts expressions in a sketch origin, but not its direction
vectors. Four construction planes remain in the full assembly.

The proposed horizontal footprint and Draft approach requires reliable
selection of oblique root and crest edges after Draft and joining a flange.
That selection is not established by the pinned public API. The current
section includes concave R1 rounding, a 0.5 mm crest bevel and fixed end
sections, so an arbitrary tapered prism is not equivalent.

First use the simpler exact construction: a standard YZ section, symmetric
extrusion along X, rotation around Z by the derived angle, and placement
at the span center. The rotation and displacement must remain editable.
Join the completed rib to the plate. This replaces reference plane
features with body placement operations; count both in the replay rather
than assuming a reduction in total features.

## Requirements and verification

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | No construction planes in any square target. | Inspect the exact SolidCraft replay for all three square targets; count construction and placement commands. |
| R2 | Preserve each rib's section, finite length and endpoints. | Keep the existing independent expected volumes (±0.05 mm³) and bounds (±0.01 mm); verify both parts and the assembly. |
| R3 | Preserve editable dimensions and configurations. | Existing full saved model checks for width, jaw width, guide spacing and all other exposed inputs; no changed expectations. |

## Out of scope
No design dimensions, tolerances, material, reference geometry, upstream
pin, CI architecture or physical fit changes.

## Rollout
1. Implement the standard section and associative rib placement.
2. Run full checks of the square assembly, base and jaw using the existing plan.
3. Inspect the resulting replay and compare feature counts.
4. Integrate only an accepted exact-head candidate through the existing policy.

## Risks and rollback
An incorrect pivot, translation or frozen parameter could move the rib
or alter its edited-state geometry. Existing independent checks must detect
that. If the construction fails, retain the accepted model and record the
exact failure rather than changing the verification limits.

## Open question
Whether SolidCraft's saved rotation and placement preserve every edited
state is to be established by the candidate checks.
