# Change 0170 — Compare side-mounted dovetail guides on the acrylic clamp

| Field | Value |
| --- | --- |
| Status | Draft geometry test candidate; not an integration candidate |
| Author | ChatGPT |
| Decision | Maintainer requested a second variant on 2026-12-13 |
| Issue | #455 |
| Base | DEV 6c92a0cd4047f73980dadda2e08f66db3a7409d5 |
| Dependencies | Change 0168, CBPF S159 |

## Summary
Keep the existing transverse top-guide model. Add a second design with one continuous guide entirely outside each side of the wooden slat. Compare the larger side rails and simpler jaw construction before selecting a design.

## Problem
The top guides interrupt the X-braced support and require multiple drafted features. A side guide can leave the top intact, but increases the overall width and changes the insertion direction.

## Behaviour
| Top guide | Side guide |
| --- | --- |
| 66.4 mm assembled width | 80.8 mm assembled width |
| Two or three transverse keys per jaw | One continuous longitudinal key per jaw |
| Jaw moves across X | Jaw slides along Y |
| Draft and feature repetitions | Constant-section extrusions |

## Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve the first variant. | Its existing ID, independent expectations and six saved edits must remain unchanged after the shared-source move. |
| R2 | Retain the wood, acrylic, X and hook dimensions. | Both variants use the 60 x 100 x 10 mm slat, 56 mm frame and 54 mm jaws. |
| R3 | Keep the guide entirely outside the wood. | At nominal extension 4 mm, the groove spans X34.2 to X37.2 on the right, with a 4.8 mm root height and 2.8 mm opening; centered at Z11 in an 8 mm high rail. The left side is mirrored. |
| R4 | Build five closed parts with no positive-volume intersections. | Independent frame volume 9576.470008485096 mm³, each jaw 2894.4 mm³; existing 0.0001 mm bounds and 0.05 mm³ volume limits. |
| R5 | Edit rail extension from 4 to 5 mm and restore it. | Frame 9352.532786180556 mm³, each jaw 3164.4 mm³ at 5 mm, correct bounds and both saved reopens. |
| R6 | Sample longitudinal insertion. | At Y offsets 56,48,40,32,24,16,8,1,0 mm, the moving jaw must not intersect frame, wood, letter or opposite jaw. |

## Out of scope
Automatic selection of a preferred variant, production approval, longitudinal locking, material strength and all-edge rounding.

## Rollout
1. Keep this prototype separate while Change 0168 passes catalog-wide checks.
2. After top-guide acceptance, rebase or transfer the prototype to current DEV with its unique change record.
3. Review source, run both variants and publish a TEST preview only after the maintainer requests comparison.
4. Integrate the second variant only when its required checks pass.

## Risks and rollback
The rail adds mass and width. A constant-section key needs a separate longitudinal stop or lock. Independent nominal geometry does not prove a continuous collision-free sweep, printed fit or strength. Discard this branch if the design is rejected; it must not block the first variant.

## Open questions
- [ ] Owner: preferred insertion direction and locking method.
- [ ] SolidCraft: verify both variants and rail extension edits.
- [ ] Review duplicated construction methods before accepting the source.

## Independent result
Local CadQuery 2.8.0 execution reproduced both extension states. Each has five valid single solids, all ten pairwise intersections zero and all nine sampled longitudinal insertion positions free of interference against the frame, wood, letter and opposite jaw. At extension 4 mm the printed volume is 14793.4014587656 mm³ compared with 9207.689071357 mm³ for the three-key top guide (approximately 61% more). The figures are geometric volume, not print time or strength. The source prototype was previously prepared at af752ed16262b7afaef6f75aa899142b9850a8b1. No SolidCraft result for the side variant is claimed.


### Compact extension diagnostics
The same local CadQuery 2.8.0 reference also passed closure, ten pairwise intersections and nine insertion positions at extensions 2 and 3 mm. At 2 mm the assembled width is 76.8 mm, frame 7336.738803935678 mm³, each jaw 2840.4 mm³. At 3 mm the assembled width is 78.8 mm, frame 8008.67013135064 mm³, each jaw 2948.4 mm³. These are diagnostic geometry states only; retain 4 mm as the candidate default and 5 mm as the specified saved edit until rail thickness and locking are reviewed. At 4 mm the nominal material above and below the groove root is 0.6 mm. No mechanical load claim. The top-guide model is unchanged in design but moves to the shared module, so its parameter exposure and six edits must be reverified. The side-specific independent reference is stored under verify/reference. No review PR or publication is started on this branch while the first variant is undergoing full catalog checks.


## First SolidCraft comparison candidate
The top-guide S159 candidate passed all 64 catalog cases and is merged to DEV. The normal MAIN promotion is independent and remains the priority. Transfer the existing prototype to that DEV tree, retaining the exact S159 pin. Source comparison confirms that AcrylicLetterClamp, BaseClamp, ClampJaw, WoodenSlat, AcrylicCharacter and the drafted socket helper are unchanged apart from the module location and removal of the final selected root. The public top ID and all its six expected edits remain unchanged. S159's public Path2D, sketch extrusion, sketch and contour mirror, fillet and assembly contracts were reviewed. Side guide uses a constant section and straight symmetric extrusion, not a Draft feature. No new library capability is assumed. The family description now distinguishes the two alternatives. Run Pages, project inventory and focused full CAD tests of both variants. No TEST request or integration of the side branch until comparison and source review. The nominal 0.6 mm upper/lower groove-root wall is thin and the guide lacks a longitudinal lock; no strength or print-readiness assertion. Duplicated frame operations remain a source-review item before acceptance; do not refactor the proven geometry during the first comparison.


## Raised rail comparison
Initial exact head cd28d69517313e20dee9868710f7ba36fa585176 passed SolidCraft CI 49148859393: both models, top six edits/reopens and side two edits/reopens. CAD 28.67 s, pipeline 42.03 s. Side case 10.86 s. The owner has not chosen a final rail design. Improve the weak 0.6 mm nominal groove-root caps without adding width: raise only the exterior rail 2 mm and move the guide center up 1 mm. This retains 1.6 mm material above and below the groove root (before fillets), keeps the 4 mm width extension and 80.8 mm total assembled width, and preserves the letter support at Z13. The exterior rail reaches Z15. Local CadQuery 2.8.0 reproduced the earlier flat rail and passed independent closure, all ten pair intersections and nine insertion samples for the 2 mm rise at extensions 4 and 5 mm and for a diagnostic 1.5 mm rise at 4 mm. Nominal printed volume is 15365.270008485096 mm³, up 3.87% from the initial side guide. New SolidCraft result pending. The 2 mm rise is a provisional fixed construction dimension, not a new exposed parameter. Do not claim strength or physical fit. Keep no TEST request until the main delivery completes; no merge of this draft.
Source review caught a shared-datum mistake in the first raised-rail revision: the jaw lip used the raised guide center for its height. Keep the lip tied to the wooden slat and acrylic support instead, matching the independently calculated Z16.2 underside and Z18.2 top. The initial candidate run may be superseded; require the corrected exact-head result.


## Shared construction and TEST comparison
The raised rail candidate 3d6ad8344f97b1cf0a1d892eb3dc01a6d5d3b17b passed both full CAD cases in CI 49149700499, including all six top-guide edits and two side-guide edits, and eight saved reopens. CAD 36.68 s, pipeline 47.91 s. The owner requested continued development. MAIN #475 is integrated and its permanent build passed; the generated MAIN page now includes the top guide. Consolidate only the identical X-brace openings and retaining-pad cuts into shared functions with explicit symbolic dimensions. Keep each variant's distinct stock and dovetail methods local to the component. Top brace station remains pitch/2, side brace station remains its own input. Preserve the existing cut extents and all expected files. Require both variants to pass the same geometry and edit checks after this refactor. Request complete rolling TEST inventory with all module tests and all active models because this adds a new public variant. No change to permanent branches or publication rules. The lock and physical strength remain open; the prototype is for visual comparison.


## Rounded jaw comparison and independent retention research
Exact shared-cut candidate 41259cda8fe4eb26e6912e1380e61dd1610c62ad passed full CI 49150169659, all 65 cases (489.03 s CAD; 500.33 s pipeline) and eight saved edits/reopens across both acrylic variants. The complete rolling TEST artifact published via 49151172004. The independent CAD diagnostics for raised rail widths 4 and 5 mm demonstrated an all-edge R0.2 jaw fillet (2891.225982716869 and 2999.191646422977 mm³; Z minimum 8.944151844011227). Test this simple public fillet on the side jaw only, using the existing assembly radius input; keep all old top-guide expectations and frame geometry. Expose existing top and side snapshot views on the variant pages for comparison. Focused full checks of both variants and Pages/inventory tests, with explicit TEST request; the durable DEV inventory plus both candidate variants describes the complete active set. No integration until this result and review. All-edge frame R0.2 fails independently; R0.1 and selected mouth R0.2 are diagnostic, not accepted replacements. S159's named cut selector does not establish a general symmetric free-sketch cutter rim selection.

Continuous insertion proof: the sharp jaw's constant section swept from Y−56 to Y0 produces a 110 mm extrusion centered at Y−28. At raised widths 2/3/4/5 it intersects neither frame, wood, acrylic nor opposite jaw. The 2 mm raised rail groove root breaches the unraised top, and 3 mm puts the root on the rounded step. Retain 4 mm nominal and 5 mm edit. Measured direct free play is outward X 0.6 mm and inward X/up/down Z 0.2 mm. Two prospective mechanical stops were investigated independently: (a) 48 mm jaw with 3.5 mm fixed end cap and removable diameter 2 mm pin through a 2.1 mm bore; (b) preserve 54 mm jaws, extend only exterior rails by 3 mm at both ends, 62 mm overall length. The latter adds 300.2894311758064 mm³ to the nominal frame, with volume-balanced unions, frame 9876.759439660902 mm³. A fixed end at Y27.5 and removable pin at Y−28.5 leave 0.5 mm axial freedom each way; 0.51 mm motion intersects the appropriate stop. Complete continuous insertion sweep with pins removed is clear. The alternative full-stock join before fillet produced anomalous extra volume and is rejected. Neither locking concept is activated; owner must choose between added length and shorter lip, and physical strength and pin retention are untested. Exact research results are recorded in #476.

## Final all-edge frame experiment
The all-edge side jaw passed SolidCraft CI 49151444716 at 95ac5dad9d98dad3d1af33597bc279b9b8227eb3; both variants, all eight declared edits and saved reopens, 33.73 s CAD / 49.27 s pipeline. The side frame's earlier attempt at adding rounds to already rounded stock failed in CadQuery. Rebuilding the side frame from sharp stock and sharp X/pad/guide cuts, then applying one final R0.2 fillet, independently succeeds. At rail widths 4 and 5, frame 9568.360122086493 / 10464.291449507655 mm³; jaw reference unchanged from rounded candidate. Independent radius 0.15 mm at width 4 also passes, frame 9572.717879222082, jaw 2892.611621971813 mm³. All accepted configurations: five valid single solids, all ten pair overlaps zero, nine sampled insertions clear. Radius 0.25 mm produces positive frame/wood overlap 0.009314654008704194 mm³; explicitly reject that diagnostic, not a supported arbitrary radius. S159's LineTo/Close radius contract allows None for the unrounded shared opening. Keep top guide's earlier staged R0.2 untouched. Move the side frame fillet to the end and add radius 0.15 → 0.2 edit/reopen to the existing side tests. No tolerance changes. This is a new exact-head SolidCraft candidate; retain last successful TEST until checked.

## Final all-edge side result and comparison presentation
Exact head 6f04e9adc2a92833ba3c68a0fa546db0386331e4 passed SolidCraft CI 49151732078 (59.15 s CAD / 71.98 s pipeline). Both variants passed, top six edits/reopens and side four edits/reopens including radius 0.15 and restore 0.2. Thus final R0.2 frame and jaw rounding is demonstrated for the side variant, unlike the top guide. Independent continuous-sweep diagnostic for the final rounded jaw at both widths and the 0.15 radius: construct the same profile with longitudinal edges rounded, confirm the fully rounded jaw is contained in it, then extrude the envelope to 110 mm and translate Y−28. All four fixed-part intersection volumes are zero in all three accepted states. Add this to the reference script. Actual comparison images showed the old side view is longitudinal, and the top view cropped the wood ends. The stable content adapter deliberately does not inherit extra_views into variants; the prior root metadata did not render. Declare views within both variants and add an orthogonal end view (yaw 0); increase top distance to 140 to fit the slat. No renderer change. Consolidate current side verification requirements instead of keeping conflicting historical volumes in the model-local specification; earlier results remain in this change record and #476. No CAD construction or expected geometry change in this presentation revision. Run focused full checks and publish TEST again, then inspect actual rendered views and deployment before owner comparison.

## Transverse side-key alternative (owner clarification)
The maintainer clarified that the side connection was intended to meet in the YZ plane. Retain the successful longitudinal guide as a dovetail exercise, with its existing ID and exact geometry. Add a third WIP variant, Transverse Side Dovetail, for the new interpretation. Preserve the existing top and longitudinal variants and all ten saved-edit checks. The new connection uses three matching trapezoidal YZ sections at Y−20, 0 and +20. The female sockets are blind along X, from X34.2 to 37.2 on the right, and mirrored on the left. The profile is 8 mm wide at Z8.6 and 5.6 mm wide at Z13.4. The corresponding male key spans X34.4 to 37.9 before joining the jaw, with 7.4 mm width at Z8.8 and 5.2 mm at Z13.2. No taper in the insertion direction: the key enters from outside along X. Outward retention still requires a separate solution. The top support stays clear of guides. Use the existing raised rail stock and X/pad construction, keeping 56 mm frame length, 54 mm jaws, 80.8 mm total width and 2 mm lip overlap. The jaw lower edge is Z8, leaving 0.8 mm below the key before rounds. Independent initial Z8.4 trial failed all-edge jaw fillet and is rejected. One final R0.2 on frame and jaw works in the independent geometry with Z8. Verify five closed solids, same wood/letter, linked jaws, zero pairwise intersections, bounds tolerance 0.0001 mm and volume tolerance 0.05 mm³. Nominal frame 10258.579495697182 mm³ and each jaw 2914.124613467679 mm³; extension 5 mm frame 11154.510823111488 mm³ and each jaw 3022.0902771743445 mm³; radius 0.15 at extension 4 frame 10262.533751036704 mm³ and each jaw 2915.413640951632 mm³. Local CadQuery 2.8.0 passed all three states, ten zero pairwise overlaps and eight sampled insertion positions. Require saved edits extension 4→5→4, radius 0.2→0.15→0.2 and actual SolidCraft verification. Use S159 public YZ sketch, linear sketch pattern, directed extrusion, mirrored cut and final fillet. Add only this variant to the existing draft comparison, no permanent merge. The owner has not chosen a final geometry; no physical fit, load or outward locking claim.


First exact candidate 42c4f89bed821091365e26d5b8e620a465f6c6bf failed CI 49154250528 during lowering of an applied pattern source. Both existing variants passed all ten edits/reopens. The ordinary detached straight trapezoid join repeat is outside the S159 public pattern boundary; this consumer is linked to CBPF #475. Do not introduce a zero-angle Draft or private command to disguise that limitation. The third variant has exactly three fixed physical connections, not an editable count. Author three ordinary independent single-profile key joins and one detached finite cut with three unpatterned closed contours per side, as documented in the public extrusion contract. No change to geometry or independent values. This is a fixed-count design preview, not acceptance of feature-pattern support. Separately, an independent conservative continuous swept envelope for 0–10 mm X insertion contains the fully rounded jaw in all three checked configurations and has zero overlap with frame, wood, letter or opposite jaw. Add the reproducible sweep to the reference.