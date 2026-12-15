# Change 0176 — Add a straight support under the MFT right extension

| Field | Value |
|---|---|
| Status | Concept for visual and engineering review |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #485 |
| Base | DEV `a3c8d958ec8f40179959657b59e5dfc213b8b655` |
| Dependencies | CBPF S159; current 27 × 18 mm M8 rail interface |

## Summary

Add a separate straight-rail support for the right-hand plank. Use the same part at both long rails without a transverse rail. A screw access passage provides a provisional underside fastening point; the joint between the planks is not designed here.

## Problem and behaviour

The left corners support the main worktop and connect two rails. The right end has only two long rails and a separate 195 mm plank. A corner bracket would introduce an unused transverse arm.

| Current | Proposed |
|---|---|
| No separate right support | Two identical straight supports, installed with opposite orientation |
| No dedicated screw access at the right | One upward countersunk screw passage per support |
| No decided plank joint | Leave the seam and final fixation method open |

## Requirements and verification

| ID | Requirement | Check |
|---|---|---|
| R1 | Fit existing rail section and round stations. | 75 mm span; 6 mm foot beneath the 18 mm rail depth; 33 mm total height; nominal 8.5 mm bores at 12.5 and 62.5 mm. |
| R2 | Provide underside screw access. | Ø14 entry, 90-degree conical seat for Ø10.5 head, Ø5.5 through bore at local (37.5,22). Check tool and head access plus a complete seat witness. |
| R3 | Print flat in PETG without intended supports. | Closed tapered block, 45-degree access roofs, 0.8 mm exterior bevels, 0.4 mm circular entry bevels. Slicer and actual print still required. |
| R4 | Remain below the 195 mm extension and clear existing assembly components. | Place at rail station 900 mm; both brackets lie within X=515.5..590.5 and below Z=0. Check positive-volume interference against the exported assembly. |
| R5 | Retain parametric construction using public CBPF features. | Compare nominal and edited closed-solid geometry to independent reference; verify saved SolidCraft edits before accepting. |

## Out of scope

Plank seam joint, final screw length or hardware choice, right cross rail, modifications to existing corner brackets, production strength certification.

## Rollout

1. Establish independent geometry and fit in the exported MFT assembly.
2. Author a standalone CBPF review model and verify its geometry.
3. Review placement and decide the plank attachment with the maintainer.
4. Only then integrate the support into the permanent assembly.

## Risks and rollback

Dimensions are provisional. The round rail hole crowns may need bridging; inspect slicer layers. Chamfer corner miters can differ between CAD kernels; retain the verification tolerance and diagnose actual geometric differences. No permanent model changes before review.

## Initial independent evidence

CadQuery concept: 60914.122024 mm³, one valid closed solid with bounds (0,-18,0)..(75,35,33). Seven additional independent parameter configurations passed solid validity, subtraction-only finishing, two tool sweeps, screw-head insertion and continuous seat witness checks. Two instances were added to the actual 11-solid exported Simple MFT assembly from artifact 16871025114. Both have zero positive-volume interference with every existing component. This is a local assembly review, not a CBPF/SolidCraft or physical qualification.

## Review checkpoint

Initial SolidCraft run 49526349304 generated the support but failed the nominal independent volume check (60914.662469 vs 60914.122024 mm³). No tolerance change. The maintainer requested TEST visibility after the finished corner entered DEV. Refresh the review against DEV 112b9d725ca2e1ce76f32972611d4a018d4d1202, containing merged #484, and retain the independent expectations until the geometric difference is identified. TEST preview is not permanent acceptance.
