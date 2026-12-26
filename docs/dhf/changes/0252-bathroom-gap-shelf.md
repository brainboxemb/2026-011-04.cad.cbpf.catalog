# Change 0252 — Design a removable bathroom gap shelf

| Field | Value |
| --- | --- |
| Status | Adjustable 140 mm CAD prototype accepted for catalog publication; final cleanup verification pending; physical acceptance open |
| Author | ChatGPT, at maintainer request, 2026-12-25 |
| Decision | Retain only the adjustable 140 mm design; supersede the fixed screw-mounted prototype |
| Issue | [#670](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/670) |
| Base | `b175d39c1395005dc8daaeb0f20e1f1febe922d1` |
| Dependency | CBPF step0159, `4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f` |

## Summary

A small shelf bridges the approximately 100 mm gap between a wall and vanity. Two identical square brackets replace the initial full-width C-section prototype at the maintainer's request. Each bracket has four rounded-square openings and stays within the gap. Only the tray extends over the vanity. A printed tray with a shallow raised rim attaches with four countersunk screws directly into pilot holes; the wall and vanity remain unmodified.

## Problem and behaviour

| Earlier proposal | Revised design |
| --- | --- |
| One full-width printed C-section | Two identical open square frames |
| Integrated shelf surface | Removable thin printed tray with raised rim and underside ribs |
| Continuous wall-side support | Recessed lower wall edge, upper wall contact, lower vanity contact; no projecting bracket lip |

## Requirements

| ID | Requirement |
| --- | --- |
| R1 | Nominal gap 100 mm, overlap 20 mm and lower side clearance 1 mm, all editable trial dimensions. |
| R2 | Two identical closed brackets with nominal 99 × 18 × 100 mm envelopes and four R4 rounded-square openings. No projection over the vanity. |
| R3 | Separate 119 × 180 mm printed tray, 4 mm floor, 3 mm rim, 2.5 mm rim width, four 5 mm deep underside ribs and four countersunk holes aligned to direct screw pilots at Y=±65 mm. Only the tray overlaps the vanity by 20 mm. No inserts. |
| R4 | Under downward load up to 2 kg the installed shelf must remain supported without slipping or excessive rotation, subject to physical qualification. |
| R5 | Keep the prototype outside permanent builds until accepted. |

## Out of scope

No upstream library changes, other models, furniture modifications, production release or certified load capacity.

## Verification

| Check | Covers | Expected result |
| --- | --- | --- |
| Native dimensions and volumes | R1–R3 | Three closed assembly bodies, independent bounds and analytical volumes in owner-local YAML. |
| Edit gap to 110 mm, rim to 5 mm, rib depth to 7 mm, restore | R1–R3 | Bracket and board bounds and volumes match independently derived changed states. |
| Native interface inspection and save/reopen | R1–R3 | Four openings, two direct screw pilots per bracket, four aligned countersunk holes, unobstructed flat support seats, four underside ribs and matching geometry after reopen. Pending. |
| Installed trial and load test | R4 | Actual contacts fit; incremental eccentric and sustained load up to 2 kg without loss of support or damage; duration/deflection limit pending. |
| Configuration inspection | R5 | process: false; explicit candidate selection only. |

## Rollout

1. Retain the reserved change and revise the unmerged prototype owner into a subassembly.
2. Build the three named targets with the documented pinned CBPF API. Four separate finite cuts are used because patterned multi-region cut support is not established by the pinned sketch contract.
3. Inspect native preview, dimensions, edit and reopen behavior.
4. Confirm measurements, hardware and physical load results before permanent activation.

## Risks and rollback

Wall irregularity, cabinet overhang, creep, printed strength, surface marking and water can invalidate assumptions. The lower wall relief and trial screw geometry require physical fit testing. Do not rely on the prototype for valuable or hazardous objects. Revert the candidate through the usual PR policy.

## Open questions

- [ ] Confirm exact wall-to-vanity gap, countertop overhang and available drop.
- [ ] Confirm tray length, floor and rim dimensions, material and bracket spacing.
- [ ] Confirm appearance, contact pads, direct screw specifications, permissible deflection, test duration and print settings.
- [ ] Candidate native build, preview, edit/reopen and physical load evidence remain open.

## Candidate evidence and revision

- Prior square-bracket and flat-board revision: [CI 51759423802](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51759423802), head `f77c2b3baf21eb63100557cbf37c3442f316dcfd`. Three variants passed; CAD build and verification time 3.15 s. Both part targets passed two parameter edits. Pages review passed. This does not qualify the revised tray or direct screw pilots.
- Maintainer requested a printed board with a small rim and no heat-set inserts. The revised trial uses a 6 mm floor, 3 mm raised perimeter, 2.5 mm rim width, R5 external corners and Ø2.8 × 12 mm direct screw pilots for trial 3.5 × 16 mm fasteners. Board STL export is enabled. Revised native and physical acceptance are pending.

- Printed tray revision: [CI 51759880091](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51759880091), head `bdaeb2f8c365ec0b63286fff3c0930732fb20cd5`. CAD build and verification time 3.90 s, failed on the bracket gap edit. Observed volume exceeded the independent expectation by 12.315043 mm³ (two Ø2.8 × 1 mm pilot segments). The prior height followed the opening width, so a 10 mm gap increase moved the upper opening 5 mm upward and intersected the 12 mm pilots. The new design separates opening height from width, fixes the nominal top border at 14 mm, and shortens the pilots to 10 mm; it retains the independent volume check instead of relaxing the limit. Pages review passed, not evidence of CAD acceptance.
- Maintainer requested no projecting bracket lip and a thinner reinforced tray. The trial now has a flat 20 mm tray-only vanity overlap, 4 mm floor and four 3 × 5 mm ribs spanning 111 mm between bracket seats. The entire underside overlap stays flat. Trial fastener length is reduced to 12 mm. Support-free tray printing and the 2 kg load remain unverified.

- Thin ribbed tray candidate [CI 51760538697](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51760538697), head `98554fe5818bccb8eef33caf9d4c29636f8a4de6`: all three variants passed full CAD checks, including six part parameter edits, in 6.49 s CAD build and verification time. TEST publication receipt identifies the same source. Physical and print qualification remain open.

## Adjustable support concept and catalog presentation

The maintainer requested an alternative using two inclined parts to allow
small gap variations and explore load-driven lateral clamping. Retain the
accepted candidate geometry as a separate fixed-bracket option. Add three
experimental targets: the complete alternative assembly and both wedge
parts. The existing tray and its fastener pattern remain unchanged.
The wedge interface has a 0.4 horizontal-to-vertical slope; the corrected design widens as the cabinet wedge descends. Independent
verification specifies both wedge volumes and the assembly placements at
0, 8 and 10 mm travel. The geometry is not a captive or self-locking
mechanism; a guide, stop, pads and a physical test of friction, preload
and retention remain required before loaded use. Keep process:false.

The maintainer also requested readable website language and bullet points.
Use short variant descriptions and the existing owner-local page.md
Markdown resource for practical explanations, assembly and prototype warnings.
No shared site template changes are needed.

### Adjustable candidate — native placement counters

[CI 51778529819](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51778529819), head `877cd1145ef8fac30105ffbf8ce30caf06c16125`: five targets passed; adjustable assembly built and its nominal placement was recorded, but the first travel edit returned zero recomputed/restored counters. CAD build and verification time 5.19 s; total build pipeline time 18.18 s. The TEST publication includes the current experimental assembly and both wedge parts, with the failed verification banner. The existing model-specific exception for [CBPF #494](https://github.com/brainboxemb/lib.py.cad.cbpf/issues/494) is applied to the three rigid placement edits only. The verifier still requires changed physical geometry matching independent assembly bounds, volume and placement expectations. If geometry fails to move, the test must still fail. No tolerance or expected geometry is changed. The new candidate must demonstrate the result; physical retention is still unqualified.

### Reverse wedge direction

The earlier concept widened as the cabinet wedge rose. The maintainer correctly identified that a free cabinet wedge could descend and loosen the support. Reverse the inclined face and translate the cabinet wedge down and outward. Retain the tray screw stations with a 14 mm stepped top seat and a 2 mm entry clearance. Independent expectations now require combined widths 96.8, 100 and 100.8 mm at downward travel 0, 8 and 10 mm respectively. The prior candidate [CI 51779544907](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51779544907) passed all six CAD targets (4.63 s CAD, 24.89 s pipeline), including three independently observed wedge placement edits with the tracked zero-counter discrepancy. This does not qualify the reversed geometry. The moving wedge's own weight can assist tightening; shelf load on the fixed wedge does not guarantee increased preload. Captive guide, stop, contact pads and physical tests remain open.

### Overlapping A/B plate study

The maintainer provided a sketch with the fixed plate A on the cabinet side and the moving plate B on the wall side, joined by two screws in a shared inclined slot. Replace the previous experimental face-to-face wedges with adjacent overlapping plates, 12 and 6 mm thick, with 40 mm vertical travel and 10 mm horizontal adjustment. Retain the fixed square-bracket version unchanged. The separate adjustable tray is shortened by 5 mm at the wall side to fit the narrowest gap. A/B guidance, fastener geometry, physical retention and load remain open. Previous reversed-wedge candidate CI 51783686645 passed; it is not evidence for the new geometry.

### Guide slot comparison with the drawing

The prior A/B CAD candidate [CI 51784590771](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51784590771) passed, but used only 16 mm vertical screw separation and did not display guide hardware or end positions. The drawing shows approximately 30 mm vertical screw spacing and 40 mm stroke. Revise A height to 120 mm, B height to 93 mm, pin spacing to 30 mm vertically and closed-slot cap spacing to 70 mm vertically. The 95–105 mm width range and 0.25 slope stay unchanged. Add simplified guide screw envelopes and named narrow, nominal and wide configurations; capture both end positions from B's exposed side. Independent dimensions and volumes are updated. The guide geometry is not a real fastener specification and retention remains physically unverified.

### Symmetric sandwich support

The maintainer requested that B enclose A on both sides, with the enclosing part split for printing. Retain the successful prior A/B candidate (CI 51785745388) as historical evidence only. Move the guide slot to A and connect two separate B cheeks using two through bolts and integral spacing sleeves on B1. This keeps the moving parts centered and prevents tightening the bolts from squeezing A at the nominal dimensions. Trial stack: 6 + 0.3 + 12 + 0.3 + 6 = 24.6 mm, Ø8 sleeves in 8.5 mm slot, Ø4.5 bores, M4 bolt reference. Add B2 as a separate STL target; fixed square bracket unchanged. The change to standard bolts and nuts, rather than inserts, is a trial design decision. Native and physical verification pending.

### Interlocking housing and original guide arrangement

The previous sandwich candidate passed CI 51786299979. The maintainer requested a mechanically joined two-piece B housing and questioned the guide direction. Restore the original drawing's fixed bolts in A and matching inclined slots in both moving B cheeks. The fixed A remains on the cabinet side, B moves down and towards the wall; its X/Z translation is (0,0),(-5,-20),(-10,-40) for 95,100,105 mm support widths. Guide bolts remain fixed in all three independently checked states. Add a continuous wall-side bridge, longitudinal male/female dovetail and two separate housing screw positions. A trial Ø8 shoulder spacer envelope keeps guide tightening separate from housing fastening. B1/B2 remain separately printable. No physical load qualification or actual fastener compatibility is claimed. Native verification pending.

### Open frames and stopped, rounded dovetails

The prior housing passed CI 51792227326 (eight targets, 12.58 s CAD verification). The maintainer requested less solid parts, rounded dovetails, no extra housing screws if possible and flat print orientation. Add three rounded windows to A and two to both B cheeks. Replace the full-length key and housing screws with two aligned key segments, a blind upper groove stop and a small trial snap detent. The upper key segment uses the same insertion direction; a transverse upper key would obstruct assembly or A's swept space. Maintain the 95–105 mm sliding positions, guide bolts and tray geometry. Pin unchanged; documented Path2D corner radii, finite sketch extrusion, Box and Sphere used. Independent analytical volumes include rounded polygons and spherical caps. The snap fit, slicer orientation, insertion path and physical 2 kg load are unverified. No permanent activation.

### True upper dovetail and edge finishing

The prior candidate [CI 51793763407](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/51793763407) passed. The maintainer pointed out that the top lacked its own dovetail and raised print overhang concerns; also requested more fillets and chamfers. Replace vertical assembly with three horizontal dovetails, including a real cross-wall at the top. All three join in one lateral motion; each raised wall has its footprint on B1. Recess A and resize the upper cutouts for clearance throughout the nominal travel. Add R1–R3 contour rounding, a native chamfer on A and clipped/beveled B corners. Maintain the guide direction, 95–105 mm width and existing tray. The trial joint has no separate housing screws. Use documented Plane.YZ, Path2D radii and named chamfer edges. The updated independent geometry expectations and a close-up view are provided. Slicer, real assembly and 2 kg qualification remain open.

### Full upper edge, body identification and source cleanup

CI 51795231133 failed three adjustable targets at model load: drop_mm was incorrectly required to be unitless by the mixed-unit shoulder formula. CAD verification took 7.55 s and the build pipeline 24.95 s. TEST published the previous geometry for those targets as a stale preview. The published command trace identifies Body18 as the shelf tray; no extra body or explicit visibility operation was established. This revision removes the mixed-unit formula, makes the whole shorter horizontal upper edge a connected dovetail wall, moves the guide holes lower to preserve clearance, and gives final bodies meaningful names. The original tray mounting locations remain. Public build methods precede private helpers; use native linear feature patterns for repeated guide and mounting bores. General undrafted additive dovetail patterns are outside the pinned API contract and are kept as explicit joins. The separate snap bump is removed; installed guide hardware retains the halves, subject to physical verification. The actual desktop visibility defect and slicer suitability remain unverified. No permanent activation.

### Restore the full upper edge and common assembly direction

The maintainer rejected the short top and side pads of b40633d8 despite successful CAD build 51800547785. The mechanical review is recorded in PR #671 (comments 8070612904 and 8070732168). This candidate restores B's full 71 mm upper edge, follows the outer slope with its bridge, and uses one continuous upper dovetail plus three short parallel keys inside the continuous wall bridge. B2 slides from the cabinet side along X. Route A's load path around the bridge using a 13 mm full shelf flange and a cabinet-side spine, while retaining both mounting pilots and guide centers. Maintain the 95–105 mm width, tray and fixed bracket variant. Use a linear cut pattern for the side grooves; the three additive joins stay explicit at the existing CBPF pin. Analytical section volumes and bounds are independent of CAD results. Full interference, assembly insertion, desktop tray visibility, slicer and physical load are still open. Keep `process: false`; do not merge until the design is accepted.

### Restore longitudinal side dovetails and a straight upper engagement

The maintainer rejected the transverse side tabs and horizontal upper rail in the published b768891b candidate (CI 51812505084, eight variants passed, 17.72 s). Restore two vertical side dovetail segments; replace the upper rail with a wide, straight key that also slides vertically. B2 now approaches from below. Both grooves open at the top and terminate at blind lower stops. This retains the full 71 mm upper bridge and the A outline, guide slots, tray and travel. The broad upper key is a design choice to avoid incompatible insertion directions; it is not a conventional narrow rail across X. Updated analytical volumes use the unchanged rounded trapezoid section plus the extra rectangular width for the upper key. Actual insertion, guide retention, slicer support and load are not qualified. The previous published .sc is demonstrably different from the earlier revision (Git blobs 80315c90168f68752bdbc4843d45ffb3538138c4 vs ce652bb5dd99702a6edcbf7dde0a459ddc1e8527); the reported local display problem is not established as browser caching. Keep the owner inactive and do not merge.

### Screw-free adjustable tray attachment and flat print layout

The maintainer rejected the remaining screw-mounted tray, bottom ribs and A outline after e2e7946 passed CI 51813681612. Keep B1/B2 geometry and guide positions. Use a distinct adjustable board component with 7 mm floor, no downward ribs or countersinks, and two recessed underside dovetails. Integral rails on A replace its two screw pilots. The grooves have an inward-sloping roof ending in a 9 mm bridge; the actual slicer and print must be checked. Change A's spine to a sloped load path following the upper bridge clearance and use a tapered upper opening. Remove obsolete pilot, clearance and rib parameters from the adjustable entry points and expectations; fixed variant untouched. Guide bolt references are retained for the moving mechanism only. Existing 95/100/105 mm states and 20 mm overlap stay unchanged. Volumes are analytical, not copied from CAD. No acceptance, merge or permanent activation.

Print-layout refinement: retain a 1 mm straight head on the tray rail before rounding the two upper corners. This creates 0.65 mm flat bed contact on either side instead of a rounded isolated first layer. Match the groove with a constant-width head section and keep the 9 mm roof bridge. Nominal remaining roof thickness is 2.4 mm. The prior candidate run 51815415496 was still running when this refinement was committed. Neither rail first-layer adhesion nor bridge quality is proven by CAD verification.

### Simple dovetail and short model names

The maintainer rejected the complex tray groove section and long or unclear model names. CI 51815546497 passed for 715749c; its predecessor 51815415496 was cancelled when superseded. Replace the roof slopes and wide cavity with a directly matched symmetric 45-degree dovetail, 7 mm root, 12 mm tip, 3.1 mm height including a short 0.6 mm print land, R0.2 tip corners. Female width 7.6..12.6 mm and roof depth 3.4 mm. The resulting 12.6 mm roof bridge and 0.4 mm rail bed-contact land require slicer and physical testing; no support-free claim. Keep the remaining geometry and fixed version unchanged. Shorten all CAD definition and occurrence names, body and sketch names, local project targets and variant titles. Update exact independent identity expectations; preserve public model IDs, source entry paths, configuration names and dimensions. No permanent activation or merge.

### Adjustable tray width

Set the default adjustable tray length along Y (parallel to the wall) from 180 to 220 mm, as requested. Keep the two support centers at ±65 mm, the 20 mm cabinet overlap, depth, rim, dovetails and fixed version unchanged. The tray grows symmetrically by 20 mm on each end; the nominal support-center-to-edge distance becomes 45 mm. Update the independent bounds, volume (173820.06330114 mm³), default parameter contract and model descriptions. This is a geometric change, not physical load or print qualification. Previous CI 51829583891 passed. No merge or activation.

### Smaller tesa pads and regular side openings

The maintainer selected tesa Protect 57898 Ø8 mm, 28 pieces instead of the earlier Hettich Ø13 mm proposal. No Hettich geometry was committed. Add fifteen Ø8.4×1 mm seats on the adjustable tray overlap and both opposing support contact faces. Use native linear cut patterns. No contact strip required for the smaller diameter. Keep a nominal 1 mm exposed pad height for the clearance layout; actual thickness and compression are unknown, so effective gap range is conditional. The manufacturer's product page lists no moisture resistance; check suitability in the actual bathroom. Replace irregular triangular openings with repeated rounded rectangles, and A's openings with matching rounded shapes. Preserve dovetails, 220 mm tray, guide centers and fixed variant. Update independent volumes and B placement edits. Previous CI 51830564394 passed. No merge or activation.

### Restore the triangular inner support

The maintainer rejected the hooked A silhouette and approved restoring the original tapered wedge. CI 51831387555 passed for 94a5276. Restore the straight diagonal, full seat and regular three-opening cut pattern. Remove the transverse B bridge and wide upper key rather than cutting away A; retain full cheek outlines and the continuous wall-side bridge with three equal vertical key segments, including the upper region. B2 retains the common side groove. Existing 220 mm tray, tray dovetails, 15 tesa seats, guide motion and fixed variant unchanged. Nominal minimum bridge clearance 0.933 mm at travel 0 before edge finishing; update independent volumes and rounded bounds. Full transverse upper connection is intentionally omitted to clear A. No change to guide reference or physical qualification. No merge or activation.

### Five-opening support and separate guide hardware

The maintainer requested more openings in A and clarification of the round guide parts. Baseline 3970e28 passed CI 51832637366. Add two matching rounded openings to A. Replace four combined guide references with separate screws, sleeves, washers and nuts; add a print-ready sleeve target. The sleeves are 6.6 mm long so the washers do not squeeze the moving cheeks. Use purchased M4×35 socket head screws, large washers and M4 locknuts; simplify threads and nylon insert in CAD. Update exact independent placement and volume expectations for 31 bodies. The 220 mm tray, B geometry, pad seats and 95–105 mm travel are unchanged. The actual purchased hardware and physical load are not qualified. No merge or activation.

Guide hardware verification correction: CI 51834223584 failed the adjustable assembly at the shared component definition check (CAD 8.39 s, pipeline 22.74 s). The prior implementation created a separate definition of each fastener type for every station, whereas the contract requires one shared definition per type. Use linked copies from one definition of each of the four hardware types, before applying parameter-dependent occurrence placements. Preserve all independent geometry, placement and shared-identity expectations. The failed TEST review is not evidence that the adjustable assembly was rebuilt successfully.

### Resize for the measured 140 mm gap

The maintainer measured the opening at 140 mm. Baseline d034ffd passed all nine targets in CI 51834724905 (13.09 s CAD, 27.44 s pipeline). Update the adjustable default only; the fixed 100 mm variant remains unchanged. Extend A's top seat by 40 mm while keeping the 55 mm lower width and straight diagonal. Extend both B cheeks and their slot locations, both tray dovetails and the tray depth by 40 mm. Add a sixth opening to A and a second three-opening column to B using a rectangular cut pattern. The tray is 220×154 mm with 20 mm cabinet overlap; support height and spacing remain 120 and 130 mm. The three travel states now represent 135/140/145 mm with nominal pad projection. Update independent bounds, volumes, hardware placements and cameras. The unchanged hardware and pad seats still require physical testing; the longer unsupported span requires renewed load testing. No merge or activation.

### Final model selection and public description — 2026-12-26

The maintainer requested removal of the earlier fixed model and integration of the current adjustable design. The 140 mm candidate 5653ef2 passed all nine targets in CI 51836713393 (21.20 s CAD, 38.83 s pipeline). Remove the fixed assembly, fixed tray and fixed bracket sources, project entries, targets and verification contracts. Retain the six adjustable targets and their exact independent geometry checks. Rewrite the public introduction, features, print quantities, hardware and assembly instructions in plain English; remove superseded descriptions. Enable permanent builds of the accepted CAD prototype. Physical fit, support-free printing and the 2 kg load goal are not accepted or rated. The earlier requirements and experiments in this change record are historical; the current specification is the owner's verification.md. Run final six-target CI before normal /merge. No geometry or dependency change.

Cleanup correction: CI 51922719884 stopped before CAD execution because the project descriptor requires a local import directory only when there are multiple root Python files or declared dependencies. Promote the sole adjustable assembly entry to the conventional cbpf/model.py and move its unchanged independent contract to verify/model.expected.yml. The old fixed model remains deleted; public IDs, geometry, test expectations and the portable local import path remain unchanged.
