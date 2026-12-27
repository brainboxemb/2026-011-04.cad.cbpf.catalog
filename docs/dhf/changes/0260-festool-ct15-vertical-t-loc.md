# Change 0260 — Vertical Systainer-style T-Loc

| Field | Value |
| --- | --- |
| Status | CAD concept; native verification pending |
| Decision | Owner rejected the horizontal flat paddle and requested recognisable Festool T-Loc shape and Z-direction movement |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `80a7398bf3a71f3540d894ccc57c873cebe832a5` |

## Requirements

- R1: The green lock has a broad rounded upper edge, tapered rounded lower lobe, central rear hub and curved locking profile, inspired by the supplied Systainer lock photos.
- R2: Interpret the requested Z-direction movement as rotation in the vertical XZ plane about a horizontal Y axis, rather than a second horizontal rotation about Z. The lower dog retains its horizontal quarter-turn under the outside rim.
- R3: The green rear rib engages the orange control's edge notch, and moves down to release it. Show locked, unlocked, released and exploded views and the separate T-Loc front/back.
- R4: Maintain the open centre and low installed profile. Do not introduce a high hinge tower or clamp the middle grip.
- R5: Preserve the full frame and rejected designs in Git history; build only the latch study and existing reference.

## Design

The scaled green front is 36 × 27 mm, made with circular corner radii. Its rear hub and curved rib are modeled in the same part. The orange knob has a simpler edge recess. A shoulder screw and bearing block support the green part horizontally. Closed front height is near the rim height. The open sweep extends below the lid, where the actual clearance remains unmeasured.

This is an independent visual and geometric prototype, not an exact reproduction of the commercial T-Loc. See the owner-local verification specification for dimensions, section calculations and nominal expectations. The actual original CAD was not retrieved.

## Open work

Actual rim and underside measurements, real fasteners, detent, end stops, preload and strength. No physical or print qualification. Do not lift the vacuum using the mount.
