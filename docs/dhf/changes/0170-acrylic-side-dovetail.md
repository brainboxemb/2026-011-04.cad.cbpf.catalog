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
