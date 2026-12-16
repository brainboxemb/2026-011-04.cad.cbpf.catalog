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

## First candidate results — 16 December 2026

Candidate `ca37b1f35679211aa42f35e25d5addd792e06c9d` passed all three full CAD cases in run 49802011619.
The rail length and standalone bracket thickness edits passed. The nominal
fence contains four closed bodies; placement and assembly checks passed.
CAD build and verification took 3.81 s; total build pipeline 20.91 s.
The existing Simple MFT owner tree is identical to DEV.

The Pages review failed because the new assembly metadata omitted the
required parameters text. Add that description without changing CAD
geometry. The subsequent publication must pass before the TEST links
are reported as available. Physical fit, hardware, strength and guide
clearance remain open.

## Installed-context review

The maintainer found the isolated fence view difficult to interpret. It
shows only the rail and three brackets, without the worktop or the
lower mounting rail. Add a separate installed review using the accepted
MFT work surface and support frame, with the same experimental fence.
Use the original MFT coordinate system, independent existing placement
contracts, and check all 17 bodies and their interference. Provide a
full-length overview and close views from front and rear. Retain the
isolated assembly and bracket targets. The geometry is not approved by
the maintainer; these views are to support that decision.

The previous fence location places its front at the rear edge, rather
than on the top surface as in the original MFT. This is a provisional
design choice to permit underside fastener access without cutting the
worktop. The installed review must make it explicit. Do not include
the saw guide in the installed preview as if its clearance were proven.

## Compact revision — owner feedback

Reduce the bracket from 50 x 25 x 55 mm to 40 x 18 x 48 mm. Move the
rail 3 mm towards the worktop so its front lip rests on the board.
The rail centre is 4.5 mm outside the edge; the lower channel remains
accessible from outside. Reduce the shelf to 6 mm and the rear register
to 5 mm. Use two 4 mm gussets and retain the M8 side slot and M4 bore.
The nominal analytic volume is 18454.613984703 mm³. Verify the new
geometry and thickness edits using the independent dimensions. Check
both fence-only and installed assemblies against the revised placements.
This is a candidate for visual review, not an approved structural design.
The M4 screw head and short tool clearance remain physical checks.

## Compact revision — first verified installed delivery

Candidate `8b08de22108be033ce5661ecdb8e69ab19b422e7` passed all four full CAD cases in run 49811491150.
The installed MFT contains 17 closed bodies and passed its placement
and interference checks. The bracket thickness edits passed. CAD build
and verification took 27.02 s, including 23.21 s for the installed
review. Total CAD pipeline time was 40.57 s.
Renderer, publisher 49811914503 and deployment 49812044545 passed.
The installed overview and detail images were inspected directly.
The fence is clearly visible on the complete MFT. The close views were
still looking mostly along the rail, so rotate them to show the mounting
face and the workpiece face.

The installed review initially failed its project descriptor validation
(runs 49806532493, 49811225408 and 49811328093). The descriptor omitted
a transitive import directory and did not follow the required order.
The final correction matched the existing descriptor contract; no
framework changes were made.

Add changed-thickness checks to both assemblies, including actual
fastener-axis observations, shared definition identity and complete
interference checks. This closes a gap in the previous standalone-only
edit coverage. The compact tool pocket has only 11 mm height and a
solid bridge below it. A straight axial driver is blocked from below.
Preassemble the rail and brackets before mounting to the MFT.
Physical screw, nut and tool fit remain open. No geometry change or
physical approval is implied by these additional checks.
