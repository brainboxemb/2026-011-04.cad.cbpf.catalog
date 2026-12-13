# 0168 — Review a flat acrylic letter clamp

| Field | Value |
|---|---|
| Status | Top-guide preview published on MAIN; design remains WIP |
| Author | ChatGPT |
| Decision | Maintainer requests catalog publication as WIP, 2026-12-13 |
| Issue | #455 |
| Pull request | #457 |
| Base | DEV 7abb61ff0304ad73e386a261d4ec8d4a1fb208b4; existing draft 899d89a6f67189856a3fb0586698849819853919 |
| Dependencies | CBPF S159 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f; SolidCraft 0.61.0 |

## Summary
Use a top-mounted open frame and two double dovetail jaws. Remove the lower
jaw shelves, add small wood grip pads and round the printed-part edges.
Include the wooden slat as a separate reference component.

## Problem
The former lower jaw shelves obstructed the central opening. The owner
requested a more compact clamp and rounded corners.

## Behaviour
| Previous | Intended |
|---|---|
| Lower jaw shelf supports acrylic | Frame crossbars support the flat acrylic |
| Straight wood-facing legs | Short inward grip pads at the vertical legs |
| Sharp printed-part edges | R0.2 fillet on all printed-part edges |
| No wood reference | Separate 60 x 100 x 10 mm slat |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Fit 60 x 10 mm wood with 4 mm local underlap per side and no continuous lower crossbar. |
| R2 | Provide a connected frame with open center and two through double dovetail guides. |
| R3 | Two opposing jaws retain flat 60 mm wide acrylic with 3.2 mm nominal clearance height; no lower shelf. |
| R4 | Provide a 0.2 mm inward grip pad on each vertical leg and an R0.2 fillet on all printed-part edges. |
| R5 | Include the slat and all CAD component definitions in one model.py. |

## Out of scope
Actual letter outline, print compensation, outward retention, permanent integration.

## Verification
| ID | Method | Expected |
|---|---|---|
| R1 | Bounds and section | Slat Z0–10; frame Z−3.2 to 13; 52 mm open gap; nominal grip width 60 mm |
| R2 | Closed solids, section and independent volume | Frame 5407.25774 mm³; sockets open outward |
| R3 | Bounds, section and independent volume | Two linked jaws, 602.83168 mm³ each; lip underside Z16.2; support Z13 |
| R4 | Source and reference geometry | 1.5 mm high grip pads with ramps; target all-edge R0.2 fillet; diagnostic has sharp guide edges |
| R5 | Assembly inventory and source | Four physical components in one model.py; no positive-volume intersections |

## Rollout
1. Build on the draft branch, selecting only this owner.
2. Publish TEST preview and review with the owner.
3. Check printed fit and parameter edits before accepting the design.

## Risks and rollback
The pads have nominal contact without preload. Outward jaw retention remains
open. Fillet success in CadQuery does not prove SolidCraft success. Keep
permanent branches unchanged and revert the draft if needed.

## Open questions
- [ ] Owner: confirm the interpretation of the small vertical grip pads.
- [ ] Owner: actual acrylic thickness and required outward retention.
- [ ] SolidCraft: verify all fillets, volumes and fit at the exact revision.

## Evidence
The draft was renumbered from 0161 to 0163 because DEV has assigned 0161 and
0162 to TEST publication changes. The feature branch includes current DEV;
no permanent branch was written.
CI 49016008990 and the owner's Run #12 reject the R0.2 all-edge fillet. The R0.1 diagnostic also failed (CI 49016442532). Independent CadQuery volumes for R0.1: frame 2722.49001445 mm³ and jaw 483.34093875 mm³; valid closed solids and zero pairwise intersections. The R0.2 target remains open.
Read S146 Path2D, Sketch.extrude, Plane, component, assembly, occurrence
placement, Loft, Box, fillet and Edges contracts.

## Diagnostic after Run #12
SolidCraft also rejected the R0.1 all-edge operation in CI 49016442532. Restore R0.2 and round the frame blank and retaining arm before introducing the lofted guides. Round the central opening in its sketch. This is an explicitly incomplete diagnostic, not acceptance of R4: the double dovetail and newly created intersection edges remain sharp. The independent CadQuery 2.8.0 reference was executed with relative volume tolerance 1e-7: valid closed solids, frame 2720.83012019 mm³, jaw 483.03769948 mm³, and zero pairwise intersection volumes. No verification tolerance was changed. SolidCraft CI 49016753835 passed nominal geometry, parameter values and assembly checks at f7d11000fa7a6331c7da7c3a071921df67bea1eb (CAD build and verification 3.89 s, no parameter edits). Upstream issue brainboxemb/lib.py.cad.cbpf#982 records the remaining all-edge fillet failure.

## Retaining-hook revision
The owner clarified that the clip may reach 4 mm beneath each wood edge but must not span the underside. Replace the former leg-depth input with `underlap_mm=4`. The hook top has 0.2 mm nominal clearance below the wood; the hooks are 3 mm thick with 1 × 1.5 mm insertion ramps. Increase the clip length along Y from 20 to 30 mm and jaw length from 12 to 18 mm (provisional design choices). Preserve the wood width, guide and lip interface. Independent CadQuery 2.8.0 run: frame 5407.257741831836 mm³, jaw 602.8316817200234 mm³, all four solids valid, all six pairwise intersection volumes zero. SolidCraft build pending. Top-down insertion requires approximately 4 mm outward deflection per leg; snap fit and material remain untested. All-edge rounding remains open under CBPF #982.

## Reverse the dovetail taper in plan
Owner screenshot shows the plan-view taper was reversed. Both socket and matching key now widen towards the central opening and narrow towards the exterior. Preserve the downward flare in Z, the 4 mm hooks and all other fit dimensions. The socket remains open through the outer edge. Nominal top widths: 10 mm at X24 and 5.4 mm at X33.2. The jaw inserts from the center towards the outside; a separate inward retention feature is not included. Independent CadQuery execution: frame 5407.179535313216 mm³, each jaw 607.4284604648475 mm³; four valid closed solids and six zero pairwise intersection volumes. SolidCraft build pending for this revision. Prior hook revision CI 49017471877 passed. All-edge rounding remains open under CBPF #982.

## Character geometry
Owner requested a selectable character. Add an independent Text2D extrusion
inside the assembly with default H, 3 mm thickness and nominal 60 mm width
linked to the wooden slat. Use the fixed DejaVu Sans Bold outline metrics
in the single model.py to preserve glyph proportions and center the glyph.
Character selection is a source string because the S146 and current DEV
public Parameter APIs accept scalar numeric values, not strings; no numeric
ASCII-code workaround is introduced. Character_offset_mm is a numeric CAD
input along Y. The H nominal independent reference is the font outline
polygon (area 1,314,898 units², width 1338 units, cap height 1493 units),
scaled to 60 mm and extruded 3 mm: volume 7932.381507772125 mm³. Its
nominal bounds are X ±30, Y ±33.47533632286995, Z13–16. Actual SolidCraft
text placement, full nominal assembly and physical fit need confirmation.
Other characters are selectable but not yet checked for jaw engagement.

## TEST publication repair
CI 49018558184 refused component presentation on independent text (INVALID_BODY_COPY). Remove the unsupported appearance call; the glyph uses its default appearance. Pages 49018650144 rejected the unregistered `small-projects` catalog group. Place the draft directly under Components / Other until a trusted MAIN catalog group is available. The current TEST design is a single rolling review; PR #464 replaced PR #457 in build/test. This revision requests TEST again without changing shared publication policy. Build and rendered page are to be checked separately.

## Wider clamp and source review
The owner requested a 90 degree character rotation, a wider frame, two or three guides per jaw, and adherence to the CBPF coding rules. The default frame length is 70 mm, jaw length 54 mm, pitch 20 mm, and count three. Trim the inboard key tops flush with the support plane to remove the previous letter interference. Preserve hooks, nominal fit and verification tolerances.

Source review: read catalog AGENTS, Forge model-authoring skill, shared Python coding style, S146 authoring guide and public component, Text2D, loft, parameter, placement and pattern contracts. Replace every constructor with declared class fields, put the assembly first and private shared helpers last, use unit-bearing names and keep geometry construction in meaningful methods. Remove the hard-coded glyph bounds table. Use Text2D capital height and an explicit longitudinal adjustment; default H is centered, other glyph fit remains open. Count is a source choice, not a saved CAD parameter: S146 does not support a linear applied additive loft pattern. The short fixed layout is an explicit temporary draft, not a replacement for the missing pattern API.

Independent CadQuery check executed for both counts: five valid solids and ten zero pairwise intersection volumes per count. Three-key frame 10746.832330369005 mm³, jaw 1750.432253652193 mm³, H 6370.832763209781 mm³; two-key frame 11254.57847193849 mm³ and jaw 1526.222303770804 mm³. SolidCraft build and saved-parameter tests remain pending. Remove explicit TEST publication request in build.yml to avoid replacing the owner's other active review (#465); full model CI remains selected. No permanent integration requested.

## Reflect the frame section
The owner requested one half of the symmetric frame profile instead of manually authored left and right contours. Use `section.mirror(half, Axis.Y)` within the XZ sketch and extrude the complete section once. The local Y axis is the global Z centerline. This follows the S146 Sketch.mirror contract and the existing HUB75 Center Coupler construction, which extrudes adjacent mirrored quadrants. Keep all physical dimensions, the closed body, existing expected bounds and volumes, and the original verification tolerances unchanged. The mirror must not leave a material seam or a second body. CAD build and saved-parameter evidence remain to be checked. TEST output remains disabled; the separate drafted-extrusion research in CBPF #990 is not introduced into this catalog revision.

## X-braced base frame
Owner requested replacing the parallel crossbars with an X. Preserve the 70 mm envelope, side rails, hooks, jaw fit and current letter placement. Replace opening_end_margin_mm with brace_width_mm=6 and brace_end_mm=5. Cut two rounded profiles and their sketch mirrors in the top plane. A full-span straight X interferes with inward jaw insertion: independent CadQuery measured up to 177.096221 mm³ frame/jaw overlap for the three-key arrangement at 10 mm inward travel. Use a narrowed central X with four short corner connections instead. Independent CadQuery 2.8.0 reference for the revised design: two-key frame 13172.76270430827 mm³; three-key frame 12665.016562738892 mm³; other component volumes unchanged. Both counts yield five valid single solids, zero pairwise overlap and zero overlap at eight sampled inward travel positions. Continuous insertion, strength and SolidCraft saved edits are not yet established. Prior mirrored U revision passed full CAD CI 49022816060 in 10.85 s, with no parameter edits. TEST remains explicitly requested by the owner. The taper migration is separate.

## X-brace TEST build repair
CI 49023811867 failed before cutting the X openings: AMBIGUOUS_FACE, TOP on Body1: 3 planar matches. TEST publication 49023873426 and Pages 49023929812 succeeded but did not have new geometry to show. Use the authored XY plane at the wood top instead of selecting a face on the rounded frame. Mirror copies of the two closed contours in that sketch, retaining their symbolic coordinates, and cut them together with a finite extrusion through the top wall. This uses the existing detached multi-region cut contract without requiring a patterned through-all feature. No change to nominal geometry, expected volumes or tolerances. The new CAD run must establish the result.

## Compact X and four retaining pads
Owner requested the X ends between the guide stations rather than at the outside ends, and two local clip parts on either side. Use the existing three guide stations Y -20, 0, +20 and put the X connections and 8 mm pads at Y ±10. Shorten the frame from 70 to 56 mm; retain the 54 mm jaws, wood and acrylic, and nominal fit. Retain the upper 3 mm support rail below the sockets so the separate pads and sockets form one base part. For two keys, omit the middle station rather than shifting both keys onto the X (actual key spacing 40 mm). Independent CadQuery 2.8.0 run: three-key frame 5747.019884828764 mm³, two-key frame 6254.76602639791 mm³, both five valid single solids, all ten pair intersections zero, all eight sampled jaw travel intersections zero. Preserve existing tolerances. The frame mass at constant density falls about 55%. Strength, snap fit, continuous swept volume and parameter edits remain unproven. New pad-cut edges are not rounded yet. Prior X revision passed CI 49024138270. Keep TEST output requested; tapered extrusion migration remains separate.

## Replace the lofts with tapered extrusions
The owner requested the tested CBPF taper and feature-pattern approach in the actual clamp. Use one common trapezoid sketch, one inward tapered extrusion, one applied linear pattern for each jaw/socket row, and one applied feature mirror for the other socket row. Remove both modeling loops and the fixed count helper. Count is a class field linked to the assembly. At count two and three the outer stations remain Y ±20; spacing is derived from count. A true draft offsets every profile edge, including the top and bottom; adjust the narrow-end profiles and trim the key tops to retain the support plane. Choose an 8-degree draft for the first candidate. Do not treat arbitrary angle or count values as validated physical designs.

| Check | Expected result |
|---|---|
| Source | No Loft, guide loop or fixed count helper; one shared drafted section. |
| Geometry | Five closed parts; bounds and independent volumes in model.expected.yml; all pairwise intersection volumes zero. |
| Two/three positions | Exact outer stations Y ±20, with center station only for count three. |
| Insertion | Zero frame/jaw overlap at inward offsets 10, 8, 6, 4, 2, 1, 0.5 and 0 mm. |
| Parameter edits | Save and reopen, edit count from three to two and back, check all five solids and expected geometry. |

Independent CadQuery 2.8.0 reference executed with parallel-offset endpoint geometry and ruled interpolation solely in the verification script: count three frame 6251.955834078966 mm³, jaw 1510.4650506126977 mm³; count two frame 6591.389992573361 mm³, jaw 1366.244168415677 mm³. Both counts produced five valid solids, ten zero pairwise intersections and all eight sampled insertion positions free of interference. No tolerance changed. Strength and continuous insertion remain open. The jaw minimum Z is now 10.307024220738 mm. Read the CBPF S153-based candidate source and public authoring, extrusion, pattern and mirror contracts. The exact upstream draft PR #991 revision 0fb26387ba27b64b4881562b45a42492c1b56c9d passed CI 49022099431 (1713 unit, seven selected SolidCraft checks). Its focused tests cover tapered contour, cut and join patterns; the combined consumer and feature mirror remain to be checked. For this one-owner TEST experiment only, pin that exact candidate revision with S153 as its base step. Do not merge this dependency or model into DEV until the upstream change is accepted and normal dependency regression is complete. Roll back to acd58f6b644b251148dab4760084557464b40628 if this candidate cannot build. No shared publication or verification rules are changed.

### Drafted clamp build checkpoint
CI 49026017854 passed generation, full nominal assembly verification and initial saved parameter values on catalog source 12f39ffb2ec1b8b588ea80b2bdada6ed7d4ce32d. CAD build and verification took 12.41 s. The actual draft, applied cut and join patterns and reflected cut row generated five bodies matching independent expectations; no count edits were run in that build. Add two compact assembly edit checks: change dovetail_count to two and reopen, then restore three and reopen. Only the independently calculated frame and jaw volumes differ; all other nominal requirements remain. Publication is still requested for the single model.

## Preserve material and blunt the dovetail lips
The owner observed a sharp thin region in the drafted socket screenshot and requested at least 0.5 mm of remaining material. Interpret this as a minimum floor above the wood top and a short vertical land on the upper socket edge. The earlier floor at X24 was about 0.1165 mm above the datum. Use a 1:10 inward draft (5.7106 degrees) instead of 8 degrees. Expose dovetail_draft_ratio and dovetail_min_wall_mm; derive the starting floor height from the full cutter depth, so the draft cannot reduce it below the requested floor. Add a 0.5 mm deep straight opening at the top, aligned with the flank at that depth. Keep the 0.2 mm vertical clearance between key and socket. At nominal dimensions the floor at X24 is 0.7 mm above the wood, and the conservative full-depth lower bound is 0.5 mm. The upper edge has a vertical land 0.5 mm high. The mating key bottom is raised to Z10.9 at X24. Preserve all patterns, symmetry, overall envelope, four pads and X. No Loft or repeated Python geometry in the model. The two relief profiles are reflected in the sketch and cut together, then repeated with a feature pattern.

Independent CadQuery 2.8.0 run: two keys frame 6759.573960712263 mm³, each jaw 1288.198063926682 mm³; three keys frame 6504.2317862935615 mm³, each jaw 1393.3958938834535 mm³. Both counts yield five valid single solids, all ten pair intersections zero and all eight sampled jaw travel intersections zero. The floor and land calculations are independent of SolidCraft. Preserve volume/bounds tolerances and count edit/reopen checks. Prior draft CI 49026145655 passed both count edits. The revised CAD build, actual edge appearance and strength remain to be checked. TEST remains requested.

## Open the socket onto the wood
The owner clarified that no printed socket floor is needed: the base sits on the wooden slat. Remove the minimum floor constraint, extend the existing tapered cut 0.1 mm below the wood datum at its starting plane, and retain the upper edge relief of 0.5 mm as `dovetail_edge_land_mm`. Lower the key while keeping 0.2 mm nominal clearance to the wood at its deepest end. Keep the 1:10 draft, feature patterns, mirror and all outside dimensions. The cut also removes some material below the wood datum in the side rail; strength remains to be tested. Independent CadQuery 2.8.0 execution: three-key frame 5889.655022091637 mm³, each jaw 1548.31507727252 mm³; two-key frame 6349.8561179191565 mm³, each jaw 1391.477519516417 mm³. Five valid single solids, all ten pair intersections zero and all eight sampled jaw travel intersections zero for each count. Maintain existing acceptance tolerances and both saved count edits. The previous edge-land revision passed CI 49027343849. The new revision requires SolidCraft and TEST verification.

## Match the male key to the open socket
The owner observed a gap beneath the key and an unmatched upper shoulder. The previous draft gave the key bottom Z11.12 at the outer edge and Z10.2 at its inner tip, despite the flat wood at Z10. Replace the male trapezoid by a closed six-sided profile with a vertical neck, retain the tapered extrusion and applied linear pattern, then trim the patterned keys at Z10.2. The socket remains unchanged. At the nominal 1:10 draft, the neck clears the female vertical opening by at least 0.2118 mm per side; the male shoulder remains at or below Z12.5 throughout the insertion depth. The bottom has constant 0.2 mm wood clearance. The male neck allowance of 0.1 mm at the seed is a design choice accounting for the different draft start planes. No loft or Python geometry loop in the model. The independent CadQuery 2.8.0 run on the revised geometry gave two-key jaw 1451.6636664247958 mm³ and three-key jaw 1638.5942976330045 mm³; frame unchanged. For both counts all five solids valid, all ten pair intersections zero, and all eight sampled jaw insertion intersections zero. Retain the exact previous bounds, volume tolerances, and count edit/reopen checks. Mechanical retention, actual print fit and other draft/land settings remain untested. Prior open-socket CI 49027780251 passed. New SolidCraft build and TEST publication remain pending.

## WIP label and DEV synchronization (2026-12-13)
The owner requested a visible WIP label. The catalog tagline and opening description now state that this is a design preview, not a finished production design. The existing model source, geometry, verification expectations and TEST-only CBPF candidate are unchanged. DEV assigned change 0163 to the class build Stepdown refactor; move this unaccepted draft record to the next unused change 0164. Keep its prior record in Git history. Synchronize the review branch with DEV 740bc701143fbdeeebc62a7a743d685d4fde2de6 while preserving the explicit single-owner TEST build selection. Verify the exact review build and rendered WIP label; no permanent activation or dependency promotion is requested.


## S157 selected-face Draft review (2026-12-13)
The maintainer requested continuing the Acrylic Letter Clamp with the new accepted step. Reserve Change 0168 against the latest DEV index; the old draft number 0164 is already used by the catalog classification. Preserve the earlier record in Git history. Synchronize only the draft with current DEV. Replace the unaccepted tapered-extrusion dependency with immutable S157 (7cde17ecd24600ff372ee3808ff864babefd1994), whose accepted source and independent tool-row checks are recorded in CBPF #1010 and step0157 review. Use the documented named original profile segments, a one-sided straight extrusion, a translated YZ neutral plane and negative X pull. Apply outward Draft to the two inclined socket flanks and four key flank/neck faces; keep horizontal faces at their original Z. Keep the 0.5 mm socket relief, the 0.2 mm key-to-wood clearance and the same count pattern and reflected cut row. Remove the now-unnecessary key underside trim. Retain the upper trim because it clears the acrylic support. No change to other components or all-edge fillet acceptance (#982).

Acceptance: five closed assembly components and the existing 0.0001 mm bounds / 0.05 mm³ volume limits; no positive-volume intersections; 2 and 3 guides at the existing stations and saved count edit/reopen; independent nominal geometry from the existing reference script updated for fixed top and bottom faces. Check the actual model, not just the library's representative receiver. Keep WIP and Low maturity. No permanent dependency promotion. The current TEST scope is a separate rolling review; retain the focused build and do not replace TEST until the new geometry is verified.


### Independent selected-face reference result
Executed CadQuery 2.8.0 with the existing reference profile and independent ruled sections at fixed Z. Three-key frame: 5930.500476294751 mm³; two-key frame: 6377.086420708442 mm³. Relative to the all-face tapered predecessor, the frame retains 40.845454203114 / 27.230302789286 mm³. The jaw volumes remain unchanged within 4e-9 mm³ (three: 1638.5942976297847; two: 1451.66366642275). Five valid single solids in both states; all ten pair intersections and eight sampled insertion overlaps exactly zero in the independent computation. Bounds and tolerances unchanged. This establishes the expected geometry, not a SolidCraft result. The selected-face implementation replaces all-face taper and bottom trim with accepted S157 Draft, applied row and mirror. New exact-head CAD run pending.


### S157 complete assembly and additional edit checks
Exact source 23eeaefc03553d4f8527956793b2739bc5991dec passed [CI 49093594686](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093594686): nominal assembly, both count edits, both edited reopens; CAD build and verification 16.71 s; total build pipeline 31.09 s. This verifies the actual catalog consumer on accepted S157. Repeat the independent reference in CadQuery 2.8.0 and extend it to two additional individually edited configurations. Use ratio 0.11 at land 0.5 mm and land 0.6 mm at ratio 0.1; these deliberately retain the 0.2 mm minimum per-side neck clearance and the shoulder below the relief. Both cases passed closure, ten pairwise intersection checks and eight sampled insertion positions in the independent computation. Add four saved edits (two edits and restores) to the existing count sequence, using the independent volumes in AC-10/11. Do not infer safety of arbitrary ratio/land combinations. All dimensional and volume limits remain unchanged. No model geometry change beyond a comment correction. Request the rolling TEST preview after the earlier exact assembly has passed; the previous BusPrint review has already been integrated on DEV. The new CI attempt must establish the additional edits and TEST publication independently. No permanent integration requested.


## Integrate the verified top-guide model as WIP (2026-12-13)
The maintainer requested the Acrylic Letter Clamp on MAIN. The current top-guide model at bee3c20c036b5b6a2a3fd3cf41b9d8b6f8bda16d passed CI 49093968474 with all six parameter edits and all six saved reopens (30.74 s CAD build and verification, 46.27 s pipeline). Retain every model source, expected value and test limit unchanged. Synchronize with DEV c50ac0a5088ec9cc8f72dfde8a67e91937abf239; preserve the immutable S157 pin 7cde17ecd24600ff372ee3808ff864babefd1994 because it is the exact accepted dependency already tested by this model. S158 and S159 exist but are not needed for this delivery. The previous TEST publication 49094066055 failed because the rolling inventory did not describe all active public models after BusPrint integration. Select all modules and all models with full verification, including the complete active public inventory for TEST publication. A global dependency upgrade requires all catalog cases, not only the clamp. Require ordinary and independent DEV checks, a normal MAIN promotion and actual published HTML before declaring delivery complete.

The product remains WIP/Low, not a finished production design. The existing all-edge rounding request, mechanical retention and printed fit remain explicitly open. The separate longitudinal side-guide idea is not part of this acceptance candidate; do not activate unverified geometry. This is a decision to publish a verified design preview, not acceptance of final manufacturing readiness. No changes to the verification or publication gates.


## Upgrade to the latest accepted CBPF step (2026-12-13)
The maintainer explicitly requests the latest accepted step and integration of the Acrylic Letter Clamp. The preceding S157 candidate 0ce3869e698e605f6b02e6173d27d80166f5eeb7 passed the complete 64-case catalog run 49137456428 (443.49 s CAD; 461.26 s pipeline). TEST publication 49138375048, Pages 49138450754 and deployment 49138540671 succeeded; the published TEST plan records a passed build and passed verification for the clamp.

Replace only the dependency pin with S159, immutable snapshot 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f. The upstream S159 full Ready run 49100184357, permanent primary 49100675450 and independent Extended 49101138563 passed. No S160 snapshot exists at the time of this decision. S159 adds bounded attached extrusion pattern tools; the clamp retains its proven S157 selected-face Draft construction. SolidCraft 0.61.0 and every CAD source, expectation, tolerance and CI selection remain unchanged. Repeat all module tests and all 64 catalog cases on the new exact head; do not reuse S157 test results as S159 evidence. After acceptance, use the normal DEV merge, permanent checks and MAIN promotion, then inspect the published clamp and its WIP/Low labels. The experimental side-guide branch remains outside this integration.


## Delivery result
The top guide is accepted for catalog publication as WIP/Low, not for manufacture. PR #457 merged to DEV at 6c92a0cd4047f73980dadda2e08f66db3a7409d5; PR #475 merged to MAIN at 288b801ad4ec0bdd48eabb28bc004b646cd51992. All 64 cases passed on S159 in the exact PR, permanent DEV ordinary and independent checks, promotion, and permanent MAIN. The published MAIN plan and actual card confirm S159, green generation, WIP and Low. The [delivery review](../history/reviews/step0047-acrylic-letter-clamp.md) records the exact runs and remaining requirements. The all-edge R0.2 target, physical snap fit and longitudinal retention of the alternative side design are not accepted by this publication. Change 0170 remains separate.
