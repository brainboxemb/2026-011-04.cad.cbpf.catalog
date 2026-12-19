# Change 0220 — Clamp a guide rail square without screws

| Field | Value |
| --- | --- |
| Status | Prototype revision 3; rounded guides and equal plate lengths under review |
| Author | ChatGPT, at maintainer request |
| Decision | Two parallel oblique dovetails with constant section |
| Issue | [#577](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/577) |
| Base revision | `001036468dafdfe8b889c8f97b770cac51ccdce8` |
| Dependencies | CBPF S159 (`4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f`), existing Festool guide rail |

## Summary
A removable square locates the guide rail at 90 degrees to the workpiece edge. A sliding jaw moves towards the rail because its two dovetail tracks are angled in plan. The dovetails do not taper along their length. The square requires no screw or attachment to the table.

## Problem
Setting a rail square repeatedly takes time. A detachable square should locate on the rail and provide a straight workpiece datum without occupying the cutting side.

## Behaviour
| Current | Intended |
| --- | --- |
| Rail positioned manually | A horizontal base locates against the workpiece edge |
| No screw-free square | Two constant-section guides move a jaw laterally as it slides |
| No model | Separate printable base and jaw, plus a rail fit assembly |

## Design and requirements
X crosses the rail; Y follows it; Z is up. The workpiece starts at Y=0, with its top at Z=0. The base sits outside the workpiece, and the rail extends over it. The base engages the existing underside T-channel near X=56 mm, opposing the jaw on the non-cutting edge. This avoids contact with the splinter strip. The channel is from the catalog's measured section, not a manufacturer drawing.

| ID | Requirement |
| --- | --- |
| R1 | Base has a straight workpiece face at Y=0, perpendicular to the rail axis; no printed material enters Y>0. |
| R2 | Two parallel constant-section guides have a 3 degree angle from Y, with a 76 mm length and 5 mm exposed height. |
| R3 | Moving the jaw 20 mm along the tracks opens the lateral gap by 1.047 mm; the jaw face stays parallel to the rail. |
| R4 | The locked jaw touches the non-cutting rail edge; the fixed T-tongue fits the underside channel without solid interference. |
| R5 | Export two separate closed printable parts, with assembly and open-state review targets. |
| R6 | Use the existing rail definition and pinned public CBPF operations, not a second rail model. |

## Out of scope
Physical force qualification, production release, modifications to the MFT, and alternative rail profiles.

## Verification
| Requirement | Method | Expected |
| --- | --- | --- |
| R1 | Inspect base envelope and datum plane | Y max 0 mm; normal parallel to Y, within 0.1 degrees |
| R2 | Inspect two section cuts and measure track axis | 8 mm neck at Z=0, 18 mm head at Z=5, constant along 76 mm; angle 3 degrees within 0.1 degrees |
| R3 | Compare closed and open assembly placement | X delta -1.047 mm, Y delta -19.973 mm, no rotation; within 0.01 mm |
| R4 | Inspect rail, tongue and jaw sections and interference | No positive-volume overlap; nominal jaw and fixed tongue contact on opposite sides |
| R5 | Build, save/reopen, inspect exports | Two separate watertight printed solids and two review assemblies |
| R6 | Source review and exact-head CAD build | Existing rail definition; public component, assembly, sketch/extrude, rotate, move and Boolean APIs |

## Rollout
1. Reserve this change and keep the new owner disabled on permanent lanes.
2. Implement the base, jaw and two review poses with standalone print targets.
3. Run focused candidate CAD checks; inspect fit and TEST images.
4. Review physical fit and retention before considering activation or integration.

## Risks and rollback
Print clearance and friction are untested. Do not rely on the square to restrain the rail during cutting. Verify the channel on the real rail, and test the connection without power before use. The prototype is isolated on a review branch; abandon it if unsuitable.

## Open questions
- [ ] Maintainer: confirm actual rail channel dimensions and physical clamping.
- [ ] Verify print tolerances and retention against sliding and lift.
- [ ] Confirm third-party design provenance before any production release.

## Implementation checkpoint

The four review targets and independent analytical expectations are committed in PR #579. The candidate branch includes the latest DEV documentation acceptance update; its CAD pin and existing geometry are unchanged. Public API records for construction planes, Sketch, Path2D, finite extrusion, Box, chamfer, occurrence placement and assembly views were reviewed at S159. The new geometry has not yet been executed by SolidCraft. The physical T-channel fit is unverified.

## Candidate diagnostics

- Run 50349273383 stopped before CAD: project import directories were not in catalog order. Corrected the descriptor without changing source geometry.
- Run 50349436728 built both printed parts and verified their independent nominal geometry. The closed assembly passed nominal geometry and the edited pose checks before the edit counter gate rejected a zero recompute/restore response. The open variant was not started. The existing tracked issue [CBPF #494](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/494) describes this telemetry discrepancy. Use the existing explicit exception only for these two placement edits; the verifier still requires measured physical change, complete geometry, pose and interference checks, and edited reopen. No tolerance or generic test change.
- Independent 2D section calculation against the measured catalog rail finds zero overlap for the fixed T-key and closed jaw, and 0.5 mm horizontal clearance per dovetail flank. This calculation is not a physical fit test.

## Candidate results

[Run 50349810809](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50349810809) at `72987fdcbaecd76ed9e6befe37e6f4151b22dd15` passed 354 build-module tests and all four full CAD targets. Both assemblies passed the two placement changes and both edited reopens, including independent interference checks. Both printable parts were exported as STL. CAD build and verification took 3.96 s; total build pipeline 19.50 s. All four pose edits returned the zero counters tracked by CBPF #494, but the measured motion and restored state passed. Request independent TEST publication for visual review. Physical fit and retention remain open.

## Revision 2 — visual review correction

The maintainer rejected the raised male tracks on the base, the oversized dovetail flare and the small upper jaw. The reference photographs show female grooves in the white base and male keys under the grey plate. The rail locator should be a rectangular block, not a close-fitting T profile. Renumber this unmerged change to 0220 because parallel PR #581 also reserved 0219. Retain the first candidate evidence as historical, not acceptance of revision 2.

| Requirement | Revised acceptance |
| --- | --- |
| R1 | Base 190 × 90 × 12 mm; straight workpiece datum at Y=0, 2 mm vertical corner bevels. |
| R2 | Two female through grooves in the base, with male keys on the jaw underside. Constant section at 3° to the rail. Male nominal mouth 12 mm, head 18 mm, depth 5 mm; flank clearance 0.3 mm horizontally and floor clearance 0.3 mm. |
| R3 | Keep 20 mm travel and 1.047 mm lateral opening; both jaw positions remain within the base footprint in Y. |
| R4 | Replace captive T-key with an 8 × 60 mm rectangular locator extending 4 mm into the existing slot. No vertical capture is claimed. Closed jaw contacts rail edge and locator contacts opposite slot wall. |
| R5 | Larger 86 × 64 × 12 mm upper jaw with 2 mm corner bevels, two separately printable parts; all four CAD targets must pass existing full checks. |
| R6 | Preserve rail reuse and S159 pin. No change to existing permanent models. |

Recalculate independent bounds and volumes for all changed parts and both poses before running CI. Inspect source and section; review the new TEST presentation. Physical fit, lifting resistance and friction remain open.

## Revision 3 — rounded dovetails and equal plate lengths

The maintainer rejected the plain trapezoidal section and requested the finish used on the acrylic clamp. Use its straight neck and rounded transitions, without copying its longitudinal taper. Both plates must have the same Y length and align at both ends in the nominal closed position. Extend the plain rectangular rail locator along the entire base length.

| Requirement | Revised acceptance |
| --- | --- |
| R1 | Base 190 × 90 × 12 mm; jaw upper block 86 × 90 × 12 mm. Both Y bounds -90..0 in the closed pose. |
| R2 | Two recessed female grooves, matched male keys with 12 mm straight neck to Z=-1, 0.6:1 flanks to Z=-5, R0.6 shoulder and R0.8 foot. Rounded R0.5 groove entrances, 0.35 mm horizontal clearance and 0.4 mm floor clearance. Constant section at 3° to the rail. |
| R3 | Keep 20 mm stroke and 1.047 mm lateral displacement. Open jaw extends beyond the base end; this is intentional. Keys remain engaged. |
| R4 | Rectangular locator 8 × 90 × 4 mm above the base, flush with both ends. Align the existing rail end with the base end. No vertical capture claimed. |
| R5 | Recalculate independent rounded section areas, volumes and bounds; all four full CAD checks, both edited reopens per assembly and independent interference checks must pass. |
| R6 | Preserve source reuse, separate print targets and S159 pin. No change to existing permanent models. |

Revision 2 passed 354 software tests and four CAD targets in run 50352059814 (CAD 4.91 s); visual rejection supersedes that geometry. Revision 3 remains a prototype pending visual and physical review.

## Revision 4 — 80 mm length and XY corner finish

The maintainer requests 80 mm equal plate length and small chamfers on the plan-view corners, including the locator. Keep the 190/86 mm widths, thicknesses, rounded dovetail section, 3° guide direction and 20 mm stroke unchanged. Reduce both plates and the full-length rectangular locator from 90 to 80 mm. Use a uniform 1 mm chamfer on their four vertical corner edges; the middle rail contact and workpiece datum remain straight. The locator retains its full 80 mm nominal bounding length. The oblique keys retain their 3 mm nominal end relief, becoming 74 mm long. Do not modify the rounded cross-section of the dovetails or bevel their functional flanks. Recompute the independent nominal and edited bounds and analytical volumes; require the existing four full CAD checks and TEST publication. Revision 3 CAD and review package passed in run 50354775457. Physical fit and retention remain open.

## Revision 5 — load the inner rail wall with a printable locator

The maintainer requests that the locator bear against the stronger inner vertical wall of the rail channel, rather than its thin entrance lip, and that the geometry suit the print orientation. Use the existing Festool section, whose loaded wall is at X=50.063 mm and left entrance lip at X=51.969 mm (before rail shift). Keep the 80 mm length, 1 mm plan-view chamfers, both plate sizes and dovetail mechanism from revision 4.

The locator is one integral feature of the base. Its narrow foot leaves 0.25 mm clearance at the loaded entrance lip; the right edge stays at X=59.969 mm. Start widening at Z=2.1 mm, above the 1.9 mm lip, with a 45-degree transition to the inner wall at Z=4.256 mm. End at Z=7.8 mm, leaving 0.8 mm roof clearance. Retain the same 1 mm corner bevels through each section. This gives a 3.544 mm high nominal vertical bearing face over 78 mm of straight length. Insert the locator from the rail end. Printing base-down on the build plate requires no horizontal overhanging shelf on this feature; verify the 45-degree overhang with the selected slicer/material. No physical load qualification is claimed.

Implement as two straight sections connected by one ruled transition between matching chamfered XY outlines. Recalculate the independent base volume by integrating the three section areas. Check all four full CAD variants, both jaw poses and edited reopens for interference. Revision 4 passed 354 software tests and four full CAD targets in run 50357001877; CAD 5.27 s. Physical fit and stiffness remain open.

## Revision 6 — explicit straight transverse ribs

The maintainer approved straight parallel trapezoidal ribs, printed upwards from the flat base, with a 5 mm nominal height, 5 mm foot, 3 mm finished crest, R1 foot transition, 0.5 mm top chamfer and 15 mm pitch. Keep the 12 mm base envelope: machine five upward-open recesses into the top surface, leaving 7 mm of continuous floor. Recess centres are Y=-70,-55,-40,-25,-10 mm. Nominal recess width is 10 mm at the floor, 11 mm at Z=-0.5 and 12 mm at the top. Ribs run in X. Leave the existing dovetail grooves, inner-wall locator, front/rear datum and side walls intact by retaining longitudinal material bands at X=-78..-52, -40..-14 and 46..65; recess spans are X=-86..-78, -52..-40, -14..46, 65..96. This provides explicit walls without introducing unsupported roofs, and keeps the full-length sliding guide surfaces and locator root intact. The four pocket groups are interruptions in otherwise aligned transverse ribs, not diagonal bracing. No changes to the jaw, dovetail dimensions, 80 mm length or slide motion. Recalculate independent removed section area and base volume; verify all four targets, edited poses and interference. Revision 5 CAD and TEST package passed in run 50358375542 and publication receipt confirms its source. Rib geometry is a print-structure experiment; improvement over a solid or a specific infill configuration is not established by CAD verification. The physical bending test remains open.

## Revision 7 — relocate the transverse ribs to the underside

Maintainer correction: the recesses belong on the underside, not the top. Full-width uninterrupted ribs are optional. Mirror the revision 6 recess section through the mid-plane Z=-6 mm, retaining the existing 12 mm envelope and 7 mm upper web. Keep the four existing X spans and the longitudinal lands below the dovetails and locator; otherwise the groove floors would have only 1.6 mm of material beneath them. The workpiece datum, exterior corner bevels and upper contact surfaces remain unchanged. The existing R1 root, 0.5 mm crest bevel and 15 mm pitch remain. No geometry change to the jaw, locator or dovetails. Remove the same analytical volume as revision 6, with no intersection with the functional cuts. CAD verification must pass the existing four full targets and pose/reopen checks.

Print in the existing base-down orientation on the rib crests. The underside pockets are open to the build plate and require approximately 10 mm roof bridging; their rounded corners reduce the final free span. Check bridge settings and preview in the actual slicer rather than claiming support-free printing. Mechanical comparison with the previous base is still pending. Revision 6 passed CAD and review package CI 50360836342 but its top-side rib arrangement was rejected.

## Revision 8 — explain the product to the reader

The catalog description lists construction details without explaining how to use the square. Replace it with a short introduction to the tool, how it fits on the rail and how it helps position the rail at 90 degrees. Keep technical dimensions and checks in the existing verification specification. State that the design has not yet been tested in print and that the rail still needs its usual clamps.

| Requirement | Verification |
| --- | --- |
| R1. Explain purpose and use in plain English, without construction detail. | Read the main description and variant captions as a new user. They must identify the product, its operation and the development limitation. |
| R2. Change presentation only. | Compare the source and verification files against revision 7; geometry, parameters and checks must remain unchanged. |
| R3. Publish through the existing TEST review. | Check the selected model's CI and the exact-source publication receipt before claiming the new text is live. |

Scope: the existing model.yml only. Retain the current review branch, selection and acceptance gates. No other catalog owner changes. Revert the metadata change if the reader-facing wording is rejected. Physical performance and third-party provenance remain open; the source video link is not yet known.

## Revision 9 — make the underside visible in the catalog

The maintainer cannot see the revised rib arrangement in the current preview. The current base image is viewed from above. CI 50363208269 passed and the TEST receipt identifies source 727e9f68dcd4a7cfb8c15d976d83012135b7ff38. The published STEP contains pocket roof geometry at Z=-7 mm and underside edges at Z=-12 mm. Add a dedicated underside view of the base to the existing model page so the reader can inspect the ribs without downloading a CAD file.

| Requirement | Verification |
| --- | --- |
| R1. Show the underside of the base. | Generate a snapshot with negative camera pitch; expose it on the base page with the caption "Ribs on the underside". Verify the generated image and publication receipt. |
| R2. Keep geometry and checks unchanged. | Only snapshot configuration, presentation metadata and this record may change. Existing four CAD targets must pass. |

Use the existing TEST workflow. No additional model or publication mechanism. Rollback by reverting the view metadata and snapshot configuration. The physical print and stiffness tests remain open.

## Revision 10 — closer ribs and crossed reinforcement on both plates

The maintainer approved a 10 mm pitch and diagonal reinforcement, also on the sliding jaw. The purpose is to define printable perimeter walls, not to minimize solid volume. Keep the 12 mm plate thickness and 7 mm continuous web. Seven recesses centred at Y=-70,-60,...,-10 leave six internal transverse ribs and two end walls. The rib profile remains 5 mm high, 5 mm nominal foot, 3 mm crest, R1 root and 0.5 mm crest bevel. The base recesses remain underneath; retain the four previous X spans to protect both dovetail grooves and the locator. Add two diagonal ribs across its 60 mm central span, joined into the end walls. On the jaw, place the recesses on its upper face, from X=-81.75 to -7.75, leaving a 4 mm left rim and an 8 mm continuous gripping edge. Add the same diagonal section across this span. The jaw sliding face and keys remain uninterrupted. Diagonal centres run from Y=-76 to -4 and cross at Y=-40. No increase in plate envelope, no change to motion, contact surfaces or locator. Render the jaw from above as well as below.

Use the existing public CBPF S159 pin 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f: Polygon2D corner radii, finite symmetric sketch extrusion, applied linear cut pattern, rotated/translated planes and connected union (api/modeling/primitives2d/polygon.yml, features/extrude-sketch.yml, features/shape-linear-pattern.yml, transformations/plane-rotate.yml, transformations/plane-move.yml, booleans/union.yml). Reuse one physical rib section and construction for both plates. Independently integrate the pocket area minus the union of the diagonal strips at each height. Expected base volume 155902.3434858 mm³ and jaw volume 81168.6473665 mm³; existing envelope and pose limits remain. Full CAD verification of all four targets, exact TEST receipt and visual review required. Physical bending/torsion, grip and slicer validation remain open. No claim of increased stiffness versus a solid or equivalently printed part without a mechanical comparison.

## Revision 12 — one assembly with open and closed configurations

The maintainer clarified that jaw position is a state of one assembly, not a second product variant. Keep the existing editable slide_travel_mm input. In model.py define named configurations Closed (0 mm) and Open (20 mm) using the pinned CBPF S159 public configure API and explicit Parameter. The saved model defaults to Closed. Generate open.png from the same document using Change 0222; restore Closed after capture. Keep the existing top and exploded images and two printable part targets. Remove variants/open.py, its duplicate expectation, metadata and project target. The remaining assembly verification already exercises both positions and return to nominal, including independent saved-document editing. Do not change part geometry, volumes, clearances or tolerances. Verify three CAD targets, configuration image capture/restoration and TEST publication. A separate public model for a physical configuration is no longer required. The model stays parked on permanent lanes.

## Revision 13 — move jaw reinforcement to the underside

Maintainer correction: the upper sliding jaw must have a flat upper face and its reinforcement on the underside, facing the base. Reuse the existing transverse/diagonal rib construction with outward=-1 and face_z=0.25 mm. Leave the existing 12 mm envelope and 7 mm continuous upper web. Protect both oblique key attachment regions with full-depth longitudinal lands X=-75..-55 and -37..-17. Use recess spans -81.75..-75, -55..-37 and -17..-7.75; cross the central span with the existing diagonal rib pair. Preserve the 4 mm left perimeter, 8 mm gripping edge, Y end walls, sliding lands, keys and all clearances. The 20 mm wide key lands exceed the projected key neck envelope throughout the 74 mm key length. No change to the base or either assembly configuration.

Independent cross-sectional integration using the previous pocket profile and the union of finite diagonal strips gives 5028.4434337 mm³ removed, and jaw volume 88118.4656844 mm³. The same calculation reproduces the previous jaw and base recess volumes to the stated tolerance. Update only the jaw volume expectations in the part and assembly; all bounds, placement, edit and persistence checks remain. Print the jaw with its flat top on the bed and its keys facing upwards. Assess the slicer paths at the dovetail shoulders; no physical print or strength validation has been completed. The primary view must show a flat upper face and the underside view must show the revised recesses and retained key lands. Three full CAD targets and exact TEST publication are required.

## Revision 14 — square key ends and insertion bevels

Maintainer correction: keep the dovetail axes at 3 degrees, but align their two end faces with the transverse plate edges. Retain the previous nominal 3 mm inset at both ends (Y=-77 and -3), now measured along Y instead of the skew extrusion axis. Construct each constant-section key slightly overlength and intersect it with a single YZ end envelope. The envelope clips the end faces parallel to the plate edges and forms a 1.5 mm x 45 degree lead-in at the lower end of each key. The lead-in removes the broadest part of the dovetail foot at insertion; the working flank section and full-depth key lands remain intact elsewhere. Use public CBPF S159 Plane.YZ, Polygon2D, symmetric extrude and solid intersection, not coordinate-picked edge IDs. The bevel is deliberately on the foot/end transition, not a chamfer around the entire end perimeter. No change to female grooves, plate exterior, sliding direction or clearances.

Independent calculation: the original 71.69533187890697 mm² key section below the jaw has Y-clipped axial length 74/cos(3 degrees). For each key, subtract both end bevels: 2/cos(3 degrees) times the integral of the section width w(z) times (-3.5-z), from z=-5 to -3.5. At the rounded foot, half-width is 6.987047696824752 + sqrt(0.8²-(z+4.2)²) up to z=-3.788403395657979; above it, half-width is 8.4-0.6(z+5). Removed volume per key 34.310629366967895 mm³. Relative to revision 13, new jaw volume is 88064.40626433211 mm³. All other expectations unchanged. Verify three full CAD targets and both configurations; inspect the underside image for the aligned end faces and lead-ins. Rev13 CAD and Pages review passed in run 50463847354. Physical sliding fit remains untested.

The original YouTube Short is still unidentified after additional searches. Do not substitute a different video or thumbnail. The existing credit remains; add the original link and thumbnail when the video ID is verified.

## Revision 15 — identify the source video

The maintainer supplied the exact inspiration source: https://www.youtube.com/shorts/_HkDPWZQisI. Replace the unidentified-source wording with a clickable link to that Short. Use the existing private image downloader's public-consumer handoff to retain the original thumbnail and a 320 px WebP derivative; do not add another downloader or workflow to the catalog. The creator and third-party design rights are not yet independently verified. The image is a credited reference, not covered by the catalog design license. No geometry change. Revision 14 CAD and Pages review passed in CI 50464154514.

## Revision 16 — reader-facing copy

Write the catalog page for a woodworker encountering the tool for the first time. Explain the purpose, fitting and clamping in plain English. Give each printable part its own short description rather than repeating the assembly text. Keep the inspiration section to the original idea, the independently developed design, the source link and a concise third-party rights caveat. Keep technical dimensions and detailed acceptance conditions in the verification and change records, not in the product copy. The user-supplied Short is now linked; the original JPEG and 320 px WebP were obtained using the existing private downloader (run 50464811819). No geometry or verification changes. Verify the public copy and image link against the exact TEST publication receipt.

## Revision 17 — review model source and describe intended rail type

The maintainer identified source-style defects and clarified that no Festool rail is available for a physical test. Describe the square as intended for Festool/Makita-style guide rails, not as proven compatible with either brand. Keep the existing Festool reference profile in CAD; it is a geometric reference, not a fit claim.

| Requirement | Check |
| --- | --- |
| R1. Follow the shared Python Stepdown Rule. | Read the assembly and component construction before private profile helpers. Use the catalog wildcard API import and unit-bearing dimension names. |
| R2. Remove obsolete modeling complexity without changing the solid. | Both plates now use underside recesses. Remove the unused outward-direction switch, express solid lands through named design dimensions, and document the datum and rib section with ASCII diagrams. Retain the public feature pattern and existing rounded, point-defined sections. |
| R3. Keep the model behavior and design contract. | Three full CAD targets must pass at the existing pin, with unchanged bounds, volumes, edit/reopen checks and configurations. Only the reference rail occurrence label may change; its exact profile remains unchanged. |
| R4. Avoid a compatibility claim. | Review the assembly and part descriptions and source credit. State that actual fit has not been tested; keep the modeled reference profile explicit in the engineering verification document. |

Scope: model-local source, presentation, reference provenance and corresponding occurrence label in the existing verification. No geometry change, new public input, pin change, new framework or permanent activation. Read the shared Python style, AGENTS.md, both mandatory authoring skills, the catalog plan and development policy, and CBPF S159 model-authoring guide. Relevant API: rounded Polygon2D, Path2D, principal plane placement, applied linear pattern, solid intersection, two-section Loft and configuration. The existing profile operations use the public API; no missing capability is established by this review. Keep the exact existing limits. Rollback by reverting the model-local source and metadata changes together. Physical fit and strength remain open.

The source title and channel were confirmed using the public oEmbed response: “3d 90 degree rail guide”, USSA: Woodworking+3D Printing, @ussadesign ([retrieval](https://github.com/brainboxemb/tool.image.downloader.PRV/actions/runs/50465728672)). Credit the channel by name and link on the page and thumbnail caption. The response identifies the video publisher, not necessarily the rights holder. Record the retained thumbnail provenance in reference/README.md.

## Revision 18 — make the useful fitting dimensions editable

The maintainer noted that the saved model only exposes jaw travel. Introduce a small set of shared, associative design inputs. The assembly and both standalone part entry points must use the same defaults and pass the actual parameters to the owning components. Changing a dimension must update dependent geometry, not only an input label or the Python-generated initial shape.

| Input | Default | Design intent |
| --- | ---: | --- |
| width_mm | 80 | Common dimension along the rail, from the square datum to the rear edge. |
| jaw_width_mm | 86 | Width of the jaw across the rail; base overhang and guide centre follow it. |
| guide_spacing_mm | 38 | Centre-to-centre distance of the two dovetails; both parts share their stations. |
| rail_channel_offset_mm | 50.063 | Distance from the reference rail edge to the inner bearing wall. |
| rail_slot_width_mm | 8.428 | Measured slot opening; the locator neck and bearing width follow it. |
| dovetail_clearance_mm | 0.35 | Horizontal flank clearance per side, applied to the female grooves. |
| slide_travel_mm | 0 | Existing assembly-only position, with Closed and Open rows. |

Keep the original nominal geometry, plate thicknesses, 3 degree guide angle, rib section and pitch, rail profile, material and existing acceptance limits. Derive recess count using cadmath.floor((width_mm - 20)/10)+1, centre the existing applied feature pattern on the changing width, derive diagonal geometry with cadmath.atan and dimensionless cadmath.sqrt. No Python numeric conversion of user input. Derive the locator lands and base edge from the locator geometry. The rail itself is the fixed nominal reference profile, not a simulator of every rail: changes to its channel inputs require measurement of the actual rail, and its displayed fit is only illustrative at non-reference values. Do not claim arbitrary input combinations are valid. Keep the requested additional end-side chamfer separate from this geometry-preserving parameter refactor.

Verification: preserve nominal bounds and analytical volumes. Assembly and each part must accept actual saved-document edits to width=90, jaw_width=90, guide_spacing=40, then restore nominal. Independent cross-sectional integration, using the existing rounded recess profile and union of finite diagonal strips, gives base 178465.51013605 mm³ and jaw 102560.79741074 mm³ in that state; base bounds [-94,-90,-12] to [100,0,7.8], jaw [-89.75,-90,-5] to [0.25,0,12.25]. Rail origin Y=60, bounds Y=-90..210. Eight recesses per span. In the standalone base also edit offset=51.063, slot width=7.928, clearance=0.40 in that state: expected base volume 178350.97812054 mm³ and right edge X=100.5. Restore all defaults. The unchanged nominal analytic calculation reproduces both original expected volumes. Retain the existing slide travel and reopen checks. Do not accept a parameter declaration without geometry-changing edit evidence. The additional chamfer and physical fit are open.

## Revision 19 — aligned installation position with locking travel

The maintainer observed a left-hand overhang and a jaw already contacting the rail at its default position. Combine this correction with revision 18. Remove the arbitrary 4.25 mm base overhang. In the default Ready configuration, align both plates at Y=0 and at the left edge, with the jaw's gripping face set back by 3 sin(3°) = 0.157007868729 mm from the nominal rail edge. Keep both male and female guide axes coincident in that pose. Sliding 3 mm along the existing guide towards the rail brings the jaw into nominal contact; its front key end then stops 0.004111395736 mm short of the end of the base. This uses the existing 3 mm key inset without adding a separate stop or claiming that friction provides reliable locking. The Open configuration remains 20 mm away from Ready. Positive slide_travel_mm opens; negative closes. Ready=0, Closed=-3, Open=20. The closed jaw overhangs the workpiece datum by 2.995888604264 mm above Z=0.25; check actual workpiece clearance before use. At Closed the base left edge is visible by 0.157 mm as an unavoidable consequence of the lateral shift; there is no 4.25 mm ledge.

The revision 18 sizing and independent edit requirements remain, but the volume and envelope numbers are superseded by this alignment change. Independent quadrature of the rounded rib sections and union of finite diagonal strips, reproducing the previous nominal volumes, gives:

| State | Base X min | Base X max | Base volume mm³ | Jaw X min at Ready | Jaw volume mm³ |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nominal | -85.907007868729 | 100 | 152765.84421906 | -85.907007868729 | 88064.40626433 |
| width=90, jaw_width=90, guide_spacing=40 | -89.907007868729 | 100 | 174951.10512489 | -89.907007868729 | 102560.79741074 |
| Same base sizing, offset=51.063, slot=7.928, flank clearance=0.40 | -89.907007868729 | 100.5 | 174836.57310938 | — | — |

Use the existing top snapshot for the named Closed configuration, with an explicit caption; keep the assembly's main image Ready. Retain the Open and Exploded views on that same page. Verify nominal, Closed, Open, resized and restored assembly geometries and standalone resized parts. The separate end-side chamfer is still open; do not silently change the guide profile or physical tolerance in this refactor.

## Revision 20 — restore focused model review

Run 50467744349: 358 build tests passed; both standalone parts passed all sizing edits. The assembly passed nominal and all three travel edits, then failed the telemetry gate after the independently checked 90/90/40 sizing edit: recomputed=0, restored=0, errors=[] (existing upstream issue #494 also covers atomic assembly sizing). Apply the existing explicit zero-counter exception to the two sizing transactions only; require physical change, unchanged strict independent bounds/volumes/ownership and interference checks, and edited save/reopen. No general verifier change or tolerance relaxation. The complete run lasted 106 s; software tests 13.16 s, CAD pipeline 44.75 s (25.02 s native), remaining workflow overhead 48.09 s. Build module tests are not needed again for a model-only verification change on the same accepted DEV infrastructure. Use the existing focused build-only work request, retaining all three full CAD checks and the trusted TEST publisher. The previous failure left the old preview in place. No permanent integration of this model.

## Revision 21 — finish the upright sides of the dovetail ends

The owner requested another edge break in the Z direction on the two
male dovetails, in addition to the existing 1.5 mm lower insertion
bevel. The end faces already align with the plate sides at the fixed
3 mm inset. Retain the 3 degree guide direction and the existing lower
bevel. Add a small chamfer along the two upright side contours of each
end, leaving the central working flank and the key attachment intact.

The provisional 0.5 mm chamfer did not produce a valid closed key in an
independent CadQuery/OCP reconstruction, because it meets the existing
lower bevel. The same reconstruction produces valid keys with a 0.3 mm
chamfer in both specified widths. Use 0.3 mm for this candidate rather
than increasing the size or changing the lower lead-in.

| Requirement | Verification |
| --- | --- |
| R1. Add the side edge break to both ends of each male key. | Use the public vertical edge selector and tangent chain on the clipped key before joining it to the jaw. Independently inspect the resulting solid and rendered underside. |
| R2. Keep the existing 1.5 mm foot lead-in and central dovetail section. | The independent key reconstruction retains the end envelope, creates four local removed regions per key, and adds no material. The removal stays within approximately 0.300 mm of the Y end planes. |
| R3. Preserve all fit, motion and editable dimensions. | Require all three full CAD targets, unchanged bounds and base volumes, independent revised jaw volumes, the existing resizing edits and reopens, and Ready/Closed/Open configuration capture. |
| R4. Publish for visual review. | Check the exact TEST receipt and actual underside rendering. No permanent activation. |

Independent calculation: construct the 16.8 mm foot and 12 mm neck in
the XZ section, round the two feet R0.8 and shoulders R0.6, extrude
symmetrically, rotate by -3 degrees about Z and clip the two ends with
the specified YZ envelope. The section area below the jaw is
71.69533187890697 mm². The original key volume below Z=0.25 reproduces
5278.424849003396 mm³ at width 80 and 5996.362075810203 mm³ at width 90
to less than 0.000001 mm³. Apply equal 0.3 mm chamfers to the four
vertical end-side edges of one key. The independent Boolean difference
is 0.7471499399644 mm³ below the jaw at width 80 and
0.7471843618741 mm³ at width 90. Both reconstructed keys are closed and
valid. The removed material lies in four end-side regions; the lower
bevel and central section remain intact. Two keys therefore reduce the
nominal jaw volume to 88062.91196445218 mm³ and the resized jaw volume
to 102559.30304201928 mm³. Retain the existing 0.05 mm³ limit. This is
independent geometric evidence, not a passed SolidCraft candidate.

Public contracts read at CBPF S159: chamfer, Edges.VERTICAL, tangent
chain and sketch extrusion. The clipped body has four straight vertical
end-side edges; tangent continuation follows the rounded neck-to-flank
section. The exact combined operation must still be verified in
SolidCraft. No new parameter or upstream dependency change. If the
selector or chamfer fails, retain the previous geometry and diagnose
the supported operation rather than weakening verification.

Synchronize this temporary review branch with DEV `c66f595fa91bb17d93b1a72c14cd8ab6c5e706f1`. The
previous exact source `fdc272b3296c96c2833c58ad0ba58891186c0f99` passed the three CAD targets and TEST
publication (run 50468739093). All unrelated DEV files, the focused
work request, reference rail, source credit and parked activation remain
unchanged. No MFT integration or infrastructure work belongs to this
change.

### SolidCraft verification correction

Run [50491769529](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50491769529) accepted the unchanged base, but the assembly and jaw failed during generation. SolidCraft reported a maximum fitting tangent-chain chamfer of 0.2887 mm at the nominal end-side transition. The independent 0.3 mm construction did not predict this backend limit. No CAD acceptance is claimed for that candidate.

Use a 0.25 mm side chamfer, below the reported limit, with the same four selected vertical edges per key and the same tangent chain. The independent reconstruction was repeated at both widths. It produced closed valid keys, no added material and four local removal regions per key. Removal below the jaw is 0.5266620212187 mm³ per key at 80 mm width and 0.5261392962793 mm³ at 90 mm. The affected Y interval is approximately 0.250 mm at each end. Independent final jaw volumes are 88063.35294028967 and 102559.74513215047 mm³. Retain the 0.05 mm³ limit, all unchanged base, placement, sizing and reopen checks, and existing 1.5 mm lower lead-in. Only the provisional side-break dimension changes; no library change or extra mechanism. Verify the exact new candidate and its images before acceptance.
