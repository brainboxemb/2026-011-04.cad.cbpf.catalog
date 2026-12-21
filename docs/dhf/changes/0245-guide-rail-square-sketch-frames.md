# Change 0245 — Position Guide Rail Square sketches directly

| Item | Value |
| --- | --- |
| Status | Approved for implementation |
| Date | 2026-12-21 |
| Issue | [#652](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/652) |
| Baseline | DEV; CBPF S159 |
| Related change | #650 / Change 0244 |

## Summary
Use direct sketch frames for translated and fixed-angle sections of the
Guide Rail Square. Keep construction planes for the parameter-dependent
diagonal rib angles.

## Problem and behaviour
The key end envelope, dovetail prism and rounded rib recess use construction
planes solely as sketch positions. The pinned Sketch API accepts a symbolic
origin and a fixed rotation. Replace these three one-use definitions with
the equivalent direct frame. The diagonal reinforcing ribs derive their
angles from the editable plate dimensions; direct Sketch rotation accepts
only fixed angles, so retain their existing construction.

## Requirements and verification

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | Preserve all section origins and axes. | Compare the SolidCraft replay before and after; direct frames have identical origin and basis. |
| R2 | Remove only the redundant construction planes. | Inspect each changed sketch in the replay; keep the two symbolic rib-angle paths. |
| R3 | Preserve geometry, fit, configuration and saved edit behaviour. | Run the three existing Guide Rail Square targets with full verification and unchanged limits. |

## Out of scope
No dimensions, fits, reference geometry, print orientation, parameter
exposure, upstream pin or CI policy changes.

## Rollout
1. Change the three sketch sites.
2. Run full checks for the assembly, base and jaw.
3. Inspect the emitted commands and integrate through the existing policy.

## Risks and rollback
Incorrect frame orientation could alter the dovetail, key ends or rib cuts.
Retain existing independent checks and revert the affected site if the
direct frame fails. Do not change the geometry oracle to accept a refactor.
Physical fit and printing remain outside this source change.
