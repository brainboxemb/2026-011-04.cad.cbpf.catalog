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

Add a separate straight-rail support across the transition between the two worktop planks. Use the same part at both long rails without a transverse rail. Two provisional screw access passages provide a choice of underside fastening on either side of the seam. The final joint is not decided.

## Problem and behaviour

The left corners support the main worktop and connect two rails. The right end has only two long rails and a separate 195 mm plank. A corner bracket would introduce an unused transverse arm.

| Current | Proposed |
|---|---|
| No separate right support | Two identical straight supports, installed with opposite orientation |
| No dedicated screw access at the right | Two optional upward countersunk screw passages per support, one on each side of the seam |
| No decided plank joint | Leave the seam and final fixation method open |

## Requirements and verification

| ID | Requirement | Check |
|---|---|---|
| R1 | Fit existing rail section and round stations. | 75 mm span; 6 mm foot beneath the 18 mm rail depth; 33 mm total height; nominal 8.5 mm bores at 12.5 and 62.5 mm. |
| R2 | Provide underside screw access. | Ø14 entry, 90-degree conical seat for Ø10.5 head, Ø5.5 through bore at local (25,22) and (50,22). Check tool and head access plus a complete seat witness. |
| R3 | Print flat in PETG without intended supports. | Closed tapered block, 45-degree access roofs, 0.8 mm exterior bevels, 0.4 mm circular entry bevels. Slicer and actual print still required. |
| R4 | Support both worktop planks across the seam and clear existing assembly components. | Place at rail station 750 mm; both brackets lie within X=365.5..440.5 and below Z=0. The seam at X=402.5 splits the span into 37 and 38 mm. Check positive-volume interference against the exported assembly. |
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

## Placement correction — 2026-12-15

The maintainer clarified that the support belongs at the transition between the two planks, not at the far end of the extension. The seam is at rail station 787 mm. Rail stations 762.5 and 812.5 are existing round holes. The 75 mm bracket begins at station 750 and ends at 825; its centre is 0.5 mm beyond the seam. Do not retain the old central screw, which would intersect the seam. The initial proposed replacement has two accessible countersunk screw passages at local X=25 and 50, 12 and 13 mm from the seam on the lower bracket (reversed on the upper bracket). They are optional fixing provisions, not a decision on how the planks will be joined.

Independent CadQuery concept: nominal volume 56659.442713 mm³ before kernel-specific miter reconciliation. The nominal and seven edited states are valid, retain the two clear tool sweeps and both screw seats, and add no material to unfinished stock. Both relocated instances have zero positive-volume interference against the eleven existing exported assembly bodies. Physical screw edge distance and load capacity remain to be confirmed. SolidCraft generation and verification of the revised design remain open; the previous TEST candidate is obsolete for placement review.

## Assembly preview

The revised standalone part is published on TEST from 5c53d2ab. Its CAD generation succeeded, but the independent volume gate remains red (56659.983158 versus 56659.442713 mm³). The maintainer expects the installed design on the catalog website, not a local STEP download. Add both linked occurrences to the draft assembly and select both owners for TEST. Keep the independent volume expectations and all original seven-body reference checks. The draft must not enter DEV until qualified. A separate underside snapshot shows both supports across the seam. No final screw or seam joint selection is implied.

## Chamfer plane verification

Run 49529765938 generated both the standalone and installed assembly. Its nominal gate rejected the +0.540444 mm³ difference. The exported standalone STEP from artifact 16873790638 was compared to the unmodified independent reference. The eight positive-volume differences are exclusively the three-way stock and foot chamfer corners; no missing material. Four are right-angle tetrahedra and four have nonorthogonal plan angles. A new independent reference cuts each bevel plane separately using dimension-derived prisms, rather than adding measured candidate material or changing a tolerance. Both directional Boolean differences against the exported standalone are zero. The nominal and seven edited references are valid solids. Expected nominal volume is 56659.983158 mm³. Full component and assembly checks must pass before integration. Actual TEST HTML for both models shows source ed7c472a and the underside assembly snapshot.
