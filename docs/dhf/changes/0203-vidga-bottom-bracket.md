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

## Owner rejection of compact bracket — 16 December 2026

The owner identified three issues: insufficient stiffness, the fence
still hanging off the rear edge, and no positive clamp in the rails.
Reject the compact design as a mechanical solution; retain its history.
The earlier CAD checks establish geometric consistency, not suitability.

### Revised prototype: supported top seat and two positive clamps

The lower VIDGA slot cannot accept a screw from below if the entire rail
sits flush on an unmodified board. A local recess or through-hole in the
MDF would be needed. Do not change the existing worktop without approval.
Instead test a removable, 8 mm high seat on top of the board. The fence
is wholly inboard of the rear edge and has a continuous lower reference
face formed by the seat pieces. The owner has not yet accepted the
8 mm height increase. The rail itself remains the aluminium reference.

- Use a 60 mm wide bracket, 12 mm solid spine and two 8 mm gussets.
- Seat the bracket on the board, not on a cantilevered shelf outside it.
- Reuse the known 15 mm lower M8 channel; locate with two 14 mm high
  tabs and clamp its inner lips with a separate metal sliding nut.
- Model a representative M8 flanged screw and sliding nut, plus the
  M4 lower-channel nut and low-head screw with a flush head recess.
  Threads are represented by nominal cylindrical envelopes, not modeled
  thread engagement or a qualified purchased item.
- Fill the gaps between the three top seats with removable aluminium
  spacers. All have a 15 x 8 mm cross-section, with their front faces
  aligned with the fence. No MDF cutting and no wooden fence.
- Preassemble the rail and its lower fasteners before setting it on the
  board; attach the M8 clamps from the rear.
- Keep the original three attachment stations and the existing MFT
  owner unchanged. Verify placement and all interference; check
  worktop height edits, and inspect actual rendered views.

The new fence height is provisional. The full-height rail may conflict
with the saw guide. Stiffness, clamp force, real rail dimensions, hardware
availability, tightening access and saw clearance still require physical
verification. Do not use for cutting before those checks.

## Owner rejection of screw fixings — 16 December 2026

The owner rejected the M4 and M8 screw fixings. Remove both screws,
both nuts and the 8 mm raised seat. No threaded fixing is permitted
in the fence attachment. Preserve the existing MFT and the VIDGA model.

### Screwless edge-seat candidate

The lower channel must remain accessible without raising the rail or
cutting the MDF. The rear lip therefore needs a flush bracket support
outside the board. Place the front 8 mm of the 15 mm section over the
board; the remaining 7 mm is outside the edge. The entire front bearing
lip rests directly on the MDF and the rear bearing lip rests on the
bracket at the same Z datum. This is a new provisional design decision,
not an assertion that the entire rail width is above the board.
Full-width direct seating and three bottom-channel attachments would
require local recesses or another change to the worktop or extrusion.

Use a 60 mm wide bracket, a 12 mm solid spine and two 8 mm reinforcing
ribs. An integral T-head enters the lower VIDGA slot from an end.
Its 2.6 mm neck is outside the board and its 12.2 mm head captures
both aluminium lips. A separate tapered shim between the head and
the inner web is the proposed longitudinal lock. Fit it while the
fence is off the table.

Use a separate quarter-turn steel T-key in the lower M8 channel.
The head is 20 x 10 mm: insert its narrow orientation through the
15 mm mouth and rotate it 90 degrees inside the nominal 24.5 mm
cavity. A forked wedge between the outer shoulder and the bracket
pulls the head against the inner lips. This avoids end access to
the lower rail. Neither fixing contains a thread or screw.
The wedge seats are nominal contact geometry; preload, retention,
rotation path in actual stock, removal and wear require tests.

Verification: rail base at board height, no spacers, all parts closed,
independent bounds and volumes, all assembly interference checks and
the 18 to 22 to 18 mm height edit. Check the T-head, lip overlap,
key insertion envelope and wedge dimensions separately. Confirm
the installed render and keep the original MFT tree unchanged.
The rail's unmeasured section and physical strength remain blockers
to approval. Do not use for cutting before physical retention and
saw-guide clearance are established.
