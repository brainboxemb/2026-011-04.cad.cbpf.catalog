# Change 0203 — Support the VIDGA fence from its lower channel

| Field | Value |
| --- | --- |
| Status | Draft experiment |
| Author | ChatGPT, at maintainer request, 2026-12-16 |
| Decision | Use the aluminium rail directly as the workpiece fence, without wood |
| Issue | #535 / PR #536 |
| Base | `779b5e0614acaee2f638e2f77103b058ac1352ea` |
| Dependencies | Change 0202, CBPF S159 |

## Summary

Mount the VIDGA rail directly along the rear edge of the MFT. A PETG
bracket supports its bottom and rear faces. A screw through the shelf
engages a sliding nut in the lower channel; the upper channel remains free.
The rail dimensions are still provisional.

## Problem and behaviour

| Current | Intended |
| --- | --- |
| M8 steel fence and top hook | Separate experimental VIDGA fence with a bottom fixing |
| Workpiece fence geometry untested | Rail front flush with the rear worktop edge; bracket stays behind that plane |
| Existing M8 attachment stations | Reuse the three stations and M8 bolt axes without changing the existing MFT |

## Requirements and verification

| ID | Requirement | Independent test |
| --- | --- | --- |
| R1 | Bracket shelf at worktop height, rear register and two reinforcing ribs | One closed PETG solid, 50 x 25 x 55 mm at 18 mm worktop thickness; analytic area/volume and changed thickness check |
| R2 | M4 bottom fastening with tool access; M8 side adjustment | 4.5 mm shelf clearance bore at Y=7.5; 8.5 mm slot with 4 mm adjustment at Z=-13.5. Verify analytic volume and hole geometry |
| R3 | Keep the fence face and upper channel unobstructed | Independent assembly placement, rail face at Y=0, rail underside Z=18, three linked brackets at X=208.9,458.9,708.9; no positive-volume intersections |
| R4 | Provide separate bracket STL and editable assembly | Focused draft TEST targets; actual STL, SC and STEP files and independent checks |

## Out of scope

Current MFT source, upper stop, actual sliding nut and screw selection,
guide-rail cut clearance, print strength, real profile fit and production use.

## Rollout

1. Preserve the rail reference and reserve this change.
2. Build the bracket as a local section, ribs and fastener cuts.
3. Build a three-bracket 1000 mm rail review assembly.
4. Verify and publish on TEST; measure the physical rail and confirm
   clearance, straightness and fastening before integration.

## Risks and rollback

The shelf and nut interface use unmeasured rail dimensions. The rail is
outside the worktop edge, avoiding a raised fence gap. The rear register
does not extend above the rail. The open tool pocket permits sideways
access, but the actual M4 screw and tool must be checked. The full-height
rail can conflict with the saw guide; do not install or use it for cutting
until clearance and retention have been checked. Keep the existing MFT
on DEV and MAIN unchanged.

## Open questions

- [ ] Actual lower channel and nut dimensions, screw length and access.
- [ ] Physical straightness, load and printed bracket stiffness.
- [ ] Guide clearance and possible shorter rail near the saw.
