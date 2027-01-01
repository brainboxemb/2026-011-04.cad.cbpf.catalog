# Change 0255 — Add the Inclined Clevis Bracket basic tutorial

| Field | Value |
| --- | --- |
| Status | Draft |
| Author | ChatGPT, at maintainer request, 2026-12-29 |
| Issue | [#676](https://github.com/brainboxemb/catalog.cad.cbpf/issues/676) |
| Dependency | S0191 diagnostic pin `a83e4ca6f822621cd4f6f1822def143cdcf9b485`, SolidCraft 0.79.0; requires accepted catalog upgrade #684 |
| Reference | [Original tutorial](https://www.youtube.com/watch?v=DmOzxG_VibE), supplied dimensioned drawing and screenshot |

## Summary

Add one basic CAD example with a rectangular mounting plate, two inclined
clevis ears, transverse pin bores and two small communicating bores.
Use the existing catalog presentation and yellow appearance.

## Behaviour and requirements

| ID | Requirement | Verification |
| --- | --- | --- |
| R1 | Base 62 × 24 × 8 mm; two Ø9 holes, 45 mm center spacing | Nominal native dimensions and bore checks |
| R2 | Two 6 mm ears, gap 16 mm, outer width 28 mm | Native bounds and pin bore geometry |
| R3 | R10 rounded heads at Z27; front shoulder Z14; plate spans Y12–36 from pin axis | Independent tangent construction, bounds and volume |
| R4 | Ø8 transverse bores; Ø6 bosses ending at Y23, with Ø3 communicating bores | Native bore, access and profile inspection; independent volume |
| R5 | Editable independent dimensions and one closed solid | Native parameter verification; edited-state checks |
| R6 | Yellow #FFD21A, local tutorial thumbnail linked to original video | Native appearance check and Pages review |
| R7 | Candidate only until qualified | Explicit selection, process:false |

## Design decisions

X is across the fork, Y points toward the front of the mounting plate,
and Z is upward. The plate is centered on XY; the pin axis is Y=-24, Z=27. The two straight sloping sides
are inferred to be tangent to the R10 head. The small Ø3 holes are interpreted
as connecting to the Ø8 pin bores, based on the dashed lines in the side
view. The drawing does not explicitly dimension the tangent angles or the
exact internal termination of the small bores.

## Rollout

1. Build the owner-local sketches, extrusions, joins and cuts.
2. Run independent geometry checks and review the native result.
3. Add a locally stored thumbnail through the established downloader.
4. Review the final catalog page and qualify before activation.

## Out of scope

No load rating, new website features, intermediate-stage renders, dependency
changes or release.

## Risks and rollback

Tangent construction and communicating bores are geometric interpretations
of the drawing. Inspect these features against the reference before acceptance.
No physical strength or fit claim. Revert the candidate through the normal PR
process if it does not meet the requirements.

## Candidate evidence

[CI 52567964948](https://github.com/brainboxemb/catalog.cad.cbpf/actions/runs/52567964948),
source `e98d55d02f0cc0ae6d9c9e50b926e86b7975de01`: the first CAD build
passed full configured nominal geometry, parameters, appearance and two
edit checks. CAD build and verification time 2.35 s, one variant.
The local thumbnail has since been committed using the private image
downloader. Additional independent volume checks for the two intersecting
bore diameter changes have been added; the new head must be verified.
Direct access, boundary and changed-state save/reopen checks remain open.

## Maintainer construction sequence — 2027-01-01

Use one centered 62 × 24 mm rectangle, one Ø9 circle at X=22.5 mm,
a native sketch mirror about Y, and one 8 mm extrusion of the surrounding
plate region. Remove the two separate mounting-hole cuts. The remaining
geometry is unchanged except for the coordinate origin. Add a mirror edit
check and verify the full candidate. The original drawing's relative
measurements and nominal volume remain unchanged.

### First ear, boss and mirror

The maintainer clarified the remaining tutorial steps: sketch the first ear
on the center plane, with the Ø8 circle in the same profile. The two-sided
extrusion distances 14 and -8 create the ear between X=8 and X=14. On the
front plane sketch a Ø6 circle centered on that ear at Z=27. The two-sided
distances 24 and -13 create an 11 mm boss, entirely behind the front plane.
Make the Ø3 bore reach the Ø8 opening before mirroring; the nominal cut
ends at the pin center. Mirror all three applied operations as one feature
selection over Plane.YZ.

The S0189 snapshot uses the documented start_offset argument: the ear
starts at X=8 from its center-plane sketch; the boss and bore start 13 mm
behind their front-plane sketches. The earlier shifted-sketch candidate
is retained in Git history. Test the intended construction on the exact
archived S0189 source. This draft temporarily carries the dependency pin
only to test the model independently of the two assembly regressions.
Do not merge or activate it before dependency PR #684 is accepted.
Mixed-profile extrusion and the exact selected feature mirror require
verification; do not silently substitute a different construction.

Recheck the unchanged complete model on the accepted S0191 snapshot and released runtime v0.3.21. Keep the existing mirror group, original independent geometry and edit checks, and process:false. No rolling TEST publication for this focused compatibility check.

## Class-based authoring — 2027-01-01

The maintainer requests a reusable physical component class. Move the
16 independent dimensions and existing construction into
`InclinedClevisBracket` using the public `@component` decorator. Keep
`model.py` as a short entry point and apply the yellow appearance there.
Use separate methods for the mounting plate, ear, boss and communicating
bore; keep the three applied sources together in build() for the final
mirror. Preserve all dimensions, sketch planes, offsets, feature order,
parameter names and independent verification criteria. The single solid
will be owned by a named component rather than be a loose root body.

Read the upstream model-authoring guide and public component decorator,
sketch, extrusion and mirror records at S0193 candidate
`3d95ca4464c562d75219dde6dac15ce894dfe9a3`. Re-run nominal geometry,
appearance and all five saved-parameter tests before activation. Do not
merge this draft dependency pin before the catalog upgrade is accepted.

Follow the maintainer's tutorial walkthrough in both the parameter declaration
order and the side sketch. Start the ear profile at the front of the plate,
reach the 14 mm shoulder first, then follow the tangent and round head back
to the plate. This reverses the traversal of the previous closed path without
changing the intended profile. The plate, ear, boss, bore and feature mirror
remain in the same feature order; cut the communicating bore before mirror.
Confirm the reversed sketch path in full model verification.

## Primary preview — 2027-01-01

The maintainer supplied the current preview and original video thumbnail.
The default view looks along the ears from the wrong side, hiding one
mounting hole and foreshortening the inclined arms. Use an owner-local
primary camera facing the positive Y side, with a moderate elevation and
both mounting holes and bosses visible. Do not rotate CAD geometry or
change any verification dimensions. The proposed camera must be checked
against the generated preview. Merge current DEV into the draft to use
its accepted immutable S0193 dependency, preserving the model source.

## Authored orientation correction — 2027-01-01

The maintainer clarified that the model orientation, not the camera,
should match the tutorial. The previous explicit camera is removed.
Choose negative Y as the front and build the ears toward positive Y.
Reverse the side-profile coordinates and the front-plane extrusion signs
for the boss and communicating bore. Keep the same centered XY base,
first ear extent, feature mirror sequence, tangent construction, dimensions
and volume. Update the independent oriented bounds to [-31,-12,0] and
[31,34,37]. This is a front/back interpretation of the supplied thumbnail;
no exact video coordinate triad is available. Verify the default preview
and all original saved-parameter tests before activation.
