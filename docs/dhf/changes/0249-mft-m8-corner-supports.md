# Change 0249 — Anchor the two left MFT corner brackets to the existing inserts

| Field | Value |
| --- | --- |
| Status | Approved for prototype implementation; combined MFT correction |
| Date | 2026-12-21 |
| Author | ChatGPT, at maintainer request |
| Decision | Extend the M8 support redesign to both left corners |
| Issue | [#535](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/535) |
| Base | `d7c38507a68d542fc9ad6de199e4f1bb4147afa4` (draft #649, Change 0243) |
| Dependencies | Changes 0237, 0243; CBPF step0159 |

The original draft number 0244 collided with an accepted unrelated change. This request is now 0249; source history remains in PR #649.

## Summary

Replace the 75 mm closed triangular corner brackets with asymmetric open frames reaching the measured left-hand M8 inserts. Retain the steel rail and clip-in corner interfaces. Provide front and rear handed configurations of one component, with the same edge finish as the seam supports.

## Current and intended construction

| Current | Intended |
| --- | --- |
| Two 75 mm arms, triangular closed core | Short 75 mm arm, long 145 mm arm, open rib frame |
| Optional wood screw at (20,20) | Existing M8 insert at (34,118) on front, (118,34) on rear |
| Ø5.5 countersunk hole | Ø8.5 through bore, Ø18 underside access, flat 5 mm seat |
| Four rail bores at 12.5 and 62.5 on both arms | Same four axes, same 6 mm rail feet and R18 corner |
| Identical rotated parts | Mirrored complete body; rear rotated −90° during installation |

The front rail corner datum is (−384.5,−259.5) and the existing insert is (−350.5,−141.5). The rear corner has the mirrored local configuration so the world insert is (−350.5,141.5). The diagonal web reaches the 30 mm square pad from the short arm; a second 6 mm web connects the pad to the long wall. Following the maintainer's annotated visual review, add another full-height cross web between the lower side of the M8 pad and the long rail wall. Use the existing 6 mm rib dimension (measured in Y), with the wall end 8 mm lower than the pad end. At nominal dimensions the lower edge runs from (5,95) to (19,103). Round both windows R2 and finish their rims like the original frame. This retains both tool access and two open spaces. Apply R2 profile rounds, 0.8 mm exposed rim chamfers and 0.4 mm bore-mouth chamfers. Leave the two rail-side mating edges square.

## Requirements and verification

| ID | Requirement and independent check |
| --- | --- |
| R1 | Both installed M8 axes match measured insert centers within 0.01 mm. Verify local bores and installed transforms. |
| R2 | Retain four Ø8.5 rail axes, 12.5/62.5 stations, 5 mm walls, 6 mm feet and 33 mm installed height. Preserve original rail/insert reference checks. |
| R3 | One closed PETG body with open frame; front bounds (−18,−18,0)..(75,145,33), rear swapped X/Y. Independent CadQuery construction and edit volumes at existing limits. |
| R4 | Ø18 access, Ø8.5 shaft, flat 5 mm seat; verify access and chamfer dimensions using geometry and rays. |
| R5 | Build both standalone variants, corner assembly, support frame and complete assembly. Preserve all unchanged parts, complete interference checks, material, parameter edit and reopen evidence. |
| R6 | The standalone corner assembly uses linked 150 mm rails; exercise 145,175,150 mm lengths. The former 85 mm short-stock case cannot support the new 145 mm arm. Preserve rail opening verification and edited reopen at 145 mm; zero-count suppression remains covered in the rail owner's independent tests. |
| R7 | Keep the prior bracket and STEP reference immutable. Document intentional geometry difference rather than requiring identical old bounds. |

## Out of scope

Steel rail, corner insert, coupler, worktop, fence and guide redesign; physical load rating; additional drilling. No CI changes.

## Rollout

1. Reserve this request on the existing draft MFT branch.
2. Implement the front and mirrored rear model with the pinned public Path2D, chamfer, revolve and mirror operations.
3. Independently construct and measure the reference; update the affected contracts and consumer placements.
4. Verify the changed targets, retaining Change 0243 checks and resolving its outstanding parameter edit failure before merge.
5. Present the finished TEST geometry for visual approval.

## Risks and rollback

Longer plastic frames change the load path and are not load-rated. Check physical rail bolt tools, screw length, washer fit, printed strength and creep. The original source remains on DEV until review and all required checks pass.

## Open questions

- [ ] Physical fasteners, tool access and strength.
- [x] Main corner shape visually approved; extra slanted cross web requested.
- [ ] Review the added web and complete exact CBPF geometry verification.

## Geometry robustness correction

Exact STEP from failed run 50763629776 and independent CadQuery reconstruction have 137 faces each, but differ in the top/bottom bevel junction at the almost-collinear outer right edge (49,103). Remove that unnecessary kink: connect the pad's right edge vertically to the rail wall, with the inner window's corresponding right edge vertical. At nominal geometry the rail-web root moves 2 mm. Keep all fastener centers, pad, cross web, clearances and bevel radii. Recompute the full independent nominal/edit volumes from the updated reference geometry, not from observed SolidCraft values. No tolerance changes.

## Local rail bore and reference acceptance

The full 24-target run 50803178120 passed 21 variants, including both seam supports and the complete MFT assembly. The corner standalone bore test incorrectly requires an unbounded line of sight across the entire open frame. A distant rib may intercept that ray after the bolt has passed through the 5 mm wall. Replace that test only for the four rail bores with a finite clearance requirement: the Ø8.5 shaft passage must remain clear from axial -1 to 25 mm (20 mm beyond the wall), with the original cylindrical surface checks, both directions, and explicit local access rays at the center and 4 mm radial offsets. Independent CadQuery solid intersection with each Ø8.5 × 26 mm test cylinder gives zero volume for all four front axes; the rear is its reflection. Retain the M8 worktop bore's complete through check. Recalculate the original corner STEP volume difference using the updated independent nominal volume; keep the original STEP and tolerance. No product geometry or tolerance change in this correction. The 20 mm access depth is an explicit CAD requirement, not proof of actual driver/fastener fit.

## Robust bore recomputation

Run 50804433339 passed 22/24 variants, including the complete assembly, support frame, corner assembly and both seam brackets. The two standalone corners failed a saved 5→6 mm wall-thickness edit: SolidCraft reported a zero-material Boolean classification error in the two rail revolutions. Extend their cutting tools 1 mm beyond each wall face without extending the conical bevel into the material. This avoids coincident tool caps while keeping the four intended shaft axes, local clearances and bevel dimensions. Independent CadQuery intersection of the extra tool lengths with the current finished stock gives zero added removal at nominal and all existing edit states except wall=6 (less than 0.001 mm³). Include the extensions in the independent reference reconstruction and recompute that value. Keep all edit states, original tolerances, fixed handed geometry and assembly checks.
