# Change 0263 — Add the Counterbored C-Bracket tutorial

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | ChatGPT, at maintainer request, 2027-01-01 |
| Issue | [#690](https://github.com/brainboxemb/catalog.cad.cbpf/issues/690) |
| Base | `16ec95de9df356af94655469d2dc62c67be18546` |
| Dependency | S0193 `5569896531dc3f8aaf96ba83e9eeef25723c6e47`, SolidCraft 0.79.0 |
| Reference | [Original video](https://www.youtube.com/watch?v=pPI4t7Eyhlk), dimensioned drawing and isometric image supplied in chat |

## Summary

Add a reusable C-shaped bracket with two rounded mounting ears and a
coaxial counterbored opening. The example uses the dimensions in the
supplied drawing and the existing basic tutorial presentation.

## Problem and behaviour

There is no catalog owner for this tutorial. Add a class-based model with
editable drawing dimensions and independent geometry checks. Preserve the
existing catalog and its dependency pin.

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Central body 116 × 144 × 120 mm; front opening 96 deep, lower jaw 48 high and upper jaw 32 thick. |
| R2 | Two R42 mounting ears, 32 thick, Ø42 bores on a 200 pitch, 72 from rear. |
| R3 | Rear upper bevel 20 × 30; upper front width 66, with 35 mm long bevels. |
| R4 | Coaxial Ø32 bore and Ø54 counterbore, depth 22, center 42 behind front. |
| R5 | One closed solid; independent dimensions and representative saved parameter changes. |
| R6 | Reusable component, yellow appearance, local linked video thumbnail and no intermediate images. |

## Verification

| Requirement | Method and expected result |
| --- | --- |
| R1–R4 | Drawing-based dimensions, sections and bore intervals; nominal envelope 284 × 144 × 120 mm. |
| R1–R5 | Independent analytic volume 1713669.080356144 mm³ (see owner verification specification); closed solid. |
| R5 | Change mounting diameter, central bore diameter, counterbore diameter and depth; check independently calculated volume deltas. |
| R6 | Source review, appearance test and local thumbnail review. |

## Construction and decisions

X is across the bracket, Y points toward the open front, and Z is up.
The center of the plan is the XY origin. Interpret the front diagonals as
upper-jaw bevels only, consistent with the supplied isometric view.
The video itself cannot currently be inspected, so the exact sequence and
official part title remain unconfirmed. The draft uses a side-profile
extrusion, mounting ears, upper front bevels, coaxial bore and counterbore.

Public API records read at S0193: model-authoring guide, component
decorator, sketch extrusion and sketch mirror. The existing clevis
tutorial provides a comparable mixed-profile extrusion and class example.

## Rollout

1. Add draft owner with process disabled and focused full verification.
2. Check nominal geometry and saved edits; review source and rendered result.
3. Add a locally stored thumbnail linked to the video.
4. Confirm the construction order and activate through the normal merge policy.

## Scope, risks and rollback

No runtime change, physical load claim, intermediate renders or unrelated
models. Verify the upper-jaw interpretation before accepting the model.
Keep the draft unmerged until its requirements pass. Revert any accepted
change through the normal PR process.

## Open questions

- [ ] Confirm the video title and feature sequence.
- [ ] Confirm upper-only front bevels against the video.
- [ ] Obtain the local thumbnail and verify CAD output.

## Maintainer walkthrough — 2027-01-01

Use a center-point slot on XY, one mounting circle and its sketch mirror,
then extrude the selected plate region by 32 mm. Draw an outer 144 × 120
rectangle and a second 96 × 40 rectangle in one central side sketch.
The opening reaches the front edge, with the bottom at Z=48 and top at
Z=88. Extrude the C-shaped region across the 116 mm width and join the
base. The rear bevel is no longer included in the initial side sketch.
Later feature order is provisional.

Read the public SlotCenterPoint2D, Rectangle2D, Sketch.mirror and
Sketch.extrude contracts at S0193. Shared-edge rectangular profiles and
a slot containing mirrored circles require exact consumer verification.
The initial candidate 53159646785 failed before geometry with
"Feature mirror requires supported applied feature sources".
Do not change the drawing-based geometry or test tolerances.

## Remaining walkthrough — 2027-01-01

Use a native unequal-distance chamfer on the rear upper edge. Sketch one
triangle on the top plane, mirror the sketch about Y, and cut both regions
through the 32 mm upper jaw. Finish with one through CounterboreHole.
Read the pinned chamfer and CounterboreHole contracts. Run 53160569269
failed before geometry because the prior feature mirror was refused.
The requested sketch mirror replaces it. No change to independent geometry
or parameter expectations. Verify setback ordering and all region and hole
operations on the exact candidate.

## TEST preview request

The owner requests a TEST page. Set output.scope to test for this focused
one-model draft build. Integrate current DEV without changing the model or
its independent checks. The local original JPG and WebP are present.
A failed CAD build may yield a status-only preview; do not activate or
merge the model until the full checks pass.

## TEST build failure — 2027-01-01

Run 53162997551 published the status page but failed before generating CAD.
The finite cut of the mirrored triangle sketch is a suspected cause: the
pinned direct multi-region cut excludes sketches with patterns (#440).
Try the documented reference end at the underside of the upper jaw, which
preserves one sketch, one sketch mirror and one cut with the same depth.
No geometry expectation or test tolerance changes. This alternative needs
actual verification; the scalar cut remains a separate upstream concern.

## Authored orientation correction

The maintainer rejected the published preview orientation. Compared the
actual generated PNG against the original locally retained video thumbnail.
The thumbnail presents the long mounting plate from lower left to upper
right, with the opening facing the viewer. Use the XY mounting slot along
Y, the XZ side sketch and the positive X opening. Mirror the mounting circle
and upper triangle about local X. Move the chamfer selector and the central
counterbore into the corresponding coordinates. This is a source-level
change, not a camera override or a final body rotation. The independent XYZ
bounds become [-72,-142,0] to [72,142,120]; the bore is at (30,0) and the
mounting bores are at (0,±100). The size check for the mounting-pitch edit
uses Y. Keep all dimensions, volume, tolerances and the tutorial sequence.
The coordinate assignment is inferred from the thumbnail; the exact video
axis triad is unavailable. The existing split-coaxial-wall verification
failure remains open and is not suppressed by this change.

## Maintainer correction — 180-degree orientation

The maintainer clarified that the original longitudinal axis was correct;
only front and back should be reversed. Supersede the 90-degree trial.
Restore the XY slot along X, the YZ side sketch and the Y-axis sketch
mirrors. Reverse the opening, rear chamfer, corner triangle and coaxial
hole coordinates from the original candidate 7c263b17. The opening faces
negative Y; the rear upper edge is at Y=72. The nominal bore is at
(0,-30). Keep the standard camera, original XYZ bounds, volume and
verification tolerances. No final rotation is applied. Verify the new
preview against the reference; the prior coaxial-wall issue is unchanged.

## Verification correction

The 180-degree candidate built with exact nominal volume and bounds in run 53164278064. Fix the shared wall matcher for multiple disjoint intervals with identical axis, center and radius: assign observed faces uniquely by axial centroid before existing area and centroid checks. Retain the original expectations and tolerances; add positive and negative regression tests. Run build module tests and the focused model before activation.
