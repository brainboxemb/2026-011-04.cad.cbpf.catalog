# Change 0264 — Split clamp block tutorial

| Field | Value |
| --- | --- |
| Status | Draft, initial tutorial steps |
| Issue | [#692](https://github.com/brainboxemb/catalog.cad.cbpf/issues/692) |
| Decision | Maintainer supplied dimensions and sequence on 2027-01-01 |
| Base | ad57954245f0e3678e62e1175448f7359f0a61e3 |
| Dependencies | CBPF S0194 (`b94b8531faebe01301f0883dd7144c870e6484e2`), SolidCraft 0.79.0 (unchanged) |

## Summary

Add a class-based split clamp block following the initial tutorial instructions. Publish a focused TEST preview for review. Do not activate the incomplete model.

## Problem and intended behavior

There is no catalog model of this tutorial. The new draft reproduces the specified rounded profile, opening, raised top slot and side ribs.

## Requirements and verification

| ID | Requirement | Independent check |
| --- | --- | --- |
| R1 | 140 × 140 profile, R20, central Ø90 and 8 mm opening to bottom; extrusion 100 | Closed solid, independently calculated volume and bounds |
| R2 | Center-point slot 48 × 16, raised 2 | Volume increment and axial bounds |
| R3 | Three Ø4 side ribs, lowest center 62 below top, 40 mm length | Nominal volume and outer bounds; rib diameter edit |
| R4 | Retain editable dimensions and requested modeling order | Source review and saved parameter edits |
| R5 | Focused draft TEST publication | Exact source receipt and preview |

## Out of scope

Exterior front/back edge rounding and remaining finishing are not specified yet. Front bores now have the specified diameter, pitch and cut depth; the grid is centered. Do not activate the model. No camera changes. The accepted S0194 dependency is required for the symmetric join.

## Rollout

1. Reserve change and branch from DEV.
2. Add model owner, independent checks and focused TEST request.
3. Review actual geometry and pending dimensions before proceeding with the rest of the tutorial.

## Risks and rollback

General intersecting sketch regions and multi-region joining require native verification at the pinned revision. Keep failures visible and preserve the original requirements. Revert the candidate on the draft branch if needed.

## Open questions

- [TO CONFIRM] Rib pitch (initial 10 mm), side and centered depth placement.
- [TO CONFIRM] 48 mm interpreted as total slot length rather than end-center spacing.
- [TO CONFIRM] Remaining tutorial construction and dimensions.

## Initial verification evidence

Run 53172069386 on 7abc1f98 passed nominal volume 1271623.836135 mm³,
bounds [-72,-50,0] to [70,50,142] and all three saved edit tests.
The three ribs use one sketch and a reference-ended extrusion to join
all three regions directly to the body; the end is 40 mm from the sketch.
The initial preview still needs visual review. Retained local thumbnail
in the following revision. Pending user dimensions remain open.

## Appearance correction

The maintainer noted that this video uses a neutral gray model, not the
previous channel's yellow. Apply the display color only to the finished
body after the last join, rather than setting a component-wide default.
Use a neutral gray (#A0A8AC), estimated from the supplied image. Do not
assign a physical material or density without a material specification.
Geometry and independent acceptance criteria remain unchanged. Inspect the
native operation history to check when the appearance is assigned; a final
render alone cannot prove its placement in the timeline.

## Symmetric rib extrusion

At the maintainer's request, use the central XZ sketch and a symmetric
40 mm extrusion instead of two offset planes and a reference end.
The geometry must remain unchanged, including the 20 mm extent on each
side of Y=0. Retain all independent checks. Native multi-region symmetric
join support must be demonstrated by the focused build; do not reinstate
a construction plane silently if this exposes a library limitation.

## Source presentation and extrusion failure

The TEST page displayed only the entry point because the model metadata
omitted the existing source_files field. Add the actual class file to
that field, using the existing Star Knob convention. No shared Pages
changes are needed. Run 53173271402 failed with Expected exactly one new
body after changing the multi-region join to a symmetric extrusion.
Keep the requested direct construction and report the limitation upstream;
no geometry or test tolerance change is authorized.

## Resume on accepted S0194

Upstream PR #1201 merged at `184f318ad9bf47b8ae961cd575efcee31b3a67c2`.
Permanent run 53178484443, Extended 53179925349 and archive 53179922775 passed.
The immutable snapshot tag `snapshot/step0194` resolves to
`b94b8531faebe01301f0883dd7144c870e6484e2`. Use it for this draft's focused
TEST preview with the existing symmetric extrusion and gray finish. The
full active catalog and module regression remains mandatory before integrating
the root dependency change. Do not activate the incomplete tutorial or change
its expected geometry.

## Native sketch pattern

The maintainer clarified that the side circles are made using a linear
pattern in the original tutorial. Use one circle at the lowest station,
then Sketch.linear_pattern with count 3, local Axis.Y and the existing
provisional 10 mm pitch. Keep one symmetric extrusion of the entire sketch.
No geometry or acceptance tolerance change. S0194's detached join planner
currently excludes sketch patterns; verify the exact public construction
and report any remaining limitation upstream rather than adding a helper plane.

## Front holes

Maintainer supplied a Ø12 lower front circle and requested the remaining
holes as a pattern. Use one seed and a 2 × 2 rectangular sketch pattern
on the original front cap. Provisional 20 mm edge inset and full depth
are explicit assumptions pending the next dimensions. Add independent
four-hole volume and diameter edit checks. The side sketch-pattern join
still fails with Expected exactly one new body (run 53180800942); do not
replace the pattern or loosen the checks.

## Confirmed front and rear holes

Maintainer specified a 100 × 100 mm pitch, Ø12 holes 3 mm deep, then
mirror the applied cut across the middle XZ plane. Retain the centered
layout (X ±50, Z 20 and 120). Use one pattern and one front cut; do not
substitute through holes or redraw rear circles. Add independent eight-hole
volume, diameter and depth checks. The side-rib blocker is now tracked in
CBPF #1203 / S0195, PR #1204. No finishing dimensions inferred.

## Local verification of patterns and mirror

Add independent cylindrical wall and blind-floor checks at the eight
front/rear locations and three rib stations. Test editable pitch on both
patterns without changing the nominal geometry or tolerances. The extra
checks use the existing shared verifier; no infrastructure change.

## Resume on accepted S0195

CBPF PR #1204 merged on DEV `ea1969e10e9b1f842f2fb8b08a6f0df76257216c`.
Permanent run 53264044816, Extended 53265149212 and archive 53265146744
passed. Immutable snapshot `70a480d8665de1a043962edbd824f617bea98704`
matches the accepted source tree. Use it for the focused Split Clamp Block
TEST build, preserving the native sketch patterns and feature mirror.
Full active-catalog regression is required before integrating the root pin.


## Side groove — next tutorial operation (2027-01-02)

The maintainer supplied two tutorial screenshots and the following dimensions.
Draw the next sketch on the rib-bearing side of the block. Use two centered
rectangles, one inside the other. The outer rectangle is 56 mm wide along
the depth of the block. Its lower edge is 70 mm below the original top
(Z=70 in the current model). The inner rectangle is specified as 1 mm
smaller than the outer rectangle. The screenshots show the rectangles
extending above the block and the finished groove following the rounded
upper surface.

- [TO CONFIRM] Whether the 1 mm difference is the total dimension change
  or a 1 mm offset at each edge.
- [TO CONFIRM] Upper extent of the rectangles and the cut method, direction
  and depth. Do not infer the final groove geometry from a screenshot.
- Preserve the existing ribs, pad and front/rear bores. Use the existing
  side face as the sketch reference where the pinned public API permits it.
  Do not introduce a guessed machining operation or helper plane.

The previous focused run 53267638782 passed. No CAD source or geometry
expectation is changed for this incomplete next operation.

## Housing seams and subsequent finishing

The maintainer clarified R7 inner and R8 outer lower corners and 3 mm cut depth. Interpret the 1 mm difference as a 1 mm offset at each edge, consistent with the concentric radii. Use two closed Path2D contours with square upper corners outside the housing. The YZ sketch sits directly at the original left wall, derived from the width, because the multi-contour base has no qualified cardinal side datum. No separate construction plane. The second XZ sketch uses one custom outline with R17 inner upper corners, starting at Y=28 and cutting 1 mm toward the center. Mirror that applied cut across XZ. Assume the left overlap starts at Z=78 and the right leg extends below the housing, as shown in the tutorial; the extra outline margin is outside the material. The depth and R17 floor radius derive from the same 3 mm groove depth. Verify analytic volume and saved width/depth edits without changing existing tolerances.

Requested finishing in tutorial order: outer front and rear perimeter R8; lower slit R2; bore rims R2; raised pad R1.5; three rib ends R2 (test exact half diameter before considering 1.99); front and rear shallow hole rims R1; narrow seam edges R1 (test actual feasibility). Finish only after the seam construction is verified. Record any rejected edge operation rather than substituting a smaller radius silently.

The offset-sketch implementation was refused before CAD execution in run 53274851513 (Feature mirror requires supported applied feature sources). The tutorial explicitly defines a start object at the side groove. Use the supported from_object start datum at that exact groove edge, tied to the same span parameter. This preserves the intended reference-start extrusion and feature mirror, rather than constructing a second independent cutting sketch. Record the single-profile detached mirror limitation separately if the reference-start construction passes. The previously calculated geometry is unchanged.

The seam construction passed run 53275225463, including all nine saved edits. Apply the requested seven groups of fillets in the original order. Test R2 rib ends and R1 narrow groove lips directly in SolidCraft. The separate CadQuery model verifies the other blends, with R1.99 accepted for the rib ends; its exact R2 limit is calculated from the half-cylinder cross-section. The draft's expected volumes use that limit until the SolidCraft result is known. The fixed edge picks describe the initial design only; test all nine existing edits to ensure they remain associated. No library change or dependency change is included.

Exact R2 rib rounding was attempted in run 53275887255. SolidCraft refused it at (-72,-20,78), explicitly reporting a geometric limiting-radius degeneracy, not a CBPF translation error. Use the tutorial's R1.99 value; independent CadQuery results are available for this radius. Update expected volumes and remaining straight rib intervals to that actual design. The preceding four fillets reached the CAD engine without a refusal. The last two groups and complete saved-model geometry still require the new build.
