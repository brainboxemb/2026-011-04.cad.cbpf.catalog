# Change 0244 — Position sketches without unnecessary construction planes

| Item | Value |
| --- | --- |
| Status | Approved for implementation |
| Date | 2026-12-21 |
| Issue | [#650](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/650) |
| Baseline | DEV; CBPF S159 `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` |
| Upstream investigation | [CBPF #1153](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/1153) |

## Summary
Use the existing explicit sketch origin and fixed rotation arguments when a
plane only positions one sketch. Start with the Simple MFT dog-hole section.
Keep real reference objects where other features depend on them.

## Problem and behaviour
The dog-hole section uses a translated XZ construction plane once.
The existing CBPF translator creates a separate SolidCraft plane before the
sketch. The pinned Sketch and revolve API also support a direct owner-local
origin, including symbolic lengths. Use that origin and the same principal
revolution axis. The first bore remains at (-304, -228, 0) mm for the default
76 mm pitch. The resulting cut and 46-hole pattern must remain identical.

## Requirements and verification

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | Remove the separate one-use plane without moving the sketch or axis. | Compare generated command traces: the dog-hole sketch has an explicit component frame and the corresponding construct.plane.offset is absent. |
| R2 | Preserve the model geometry, feature order and design inputs. | Existing independent worktop geometry, reference, hole/slot and underside checks on the standalone model and affected assembly targets must pass with unchanged limits. |
| R3 | Preserve saved parameter edits and reopen behaviour. | Run existing worktop and assembly edit/reopen checks without altering expectations. |
| R4 | Retain planes with a functional reference purpose. | Review each other active model candidate before changing it; preserve shared planes, mirrors, extrusion references and symbolic rotations. |

## Out of scope
No upstream pin, geometry design, reference STEP, verification tolerance,
support geometry or CI policy changes. Backend optimization is a separate
upstream investigation.

## Rollout
1. Replace the MFT sketch plane and select the affected model owners.
2. Run existing checks and inspect the generated command trace.
3. Review other catalog candidates and qualify only justified changes.
4. Integrate accepted work through the existing merge policy.

## Risks and rollback
A changed coordinate frame or revolution axis can move the holes; the existing
independent geometry and edit checks must detect this. If direct frame replay
fails, retain the previous construction and report the upstream limitation.
Revert only this change through the usual PR process.

## Open questions
Other one-use planes require source and command review; no blanket replacement.
