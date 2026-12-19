# Change 0192 — Support the MFT rails below the guide cutting side

| Field | Value |
| --- | --- |
| Status | Accepted corrected external support on DEV and MAIN |

## Objective

Reinforce the lowered rear steel fence from outside while preserving guide clearance.

## Previous situation and problem

Initial extra supports under both inner rails did not address the intended lowered fence and were rejected by the maintainer despite passing CAD.

## Implemented changes

Replaced the two extra inner supports with one external back support, retaining both original seam supports. 100 mm wide, 12 mm web, top follows worktop+6 mm, three 14.5 mm ridge segments, corrected 24 mm nut relief corridors and two 8.5 mm bores. Existing tall hooks unchanged.

## Verification method

Independent actual STEP comparison against prior 23 bodies plus reconstructed plate, full assembly geometry, pair interference, rail contact, nut clearance and four root edits/exploded restoration.

## Verification results

Rejected inside candidate 49612371463 passed 73.14 s CAD / 86.04 s pipeline. Corrected 0eec3549 passed 49625681101 (97.15 / 114.00 s), 24 valid solids, 276 clear pairs, zero measured directional Boolean differences. Plate volume 59289.039585 mm³ at 18 mm and 61689.039585 at 20 mm; inward 0.01 mm contact 3.642582 mm³; nut clear ±1.5 mm. Final DEV 20/20 and MAIN promotion 79/79 passed under 0193.

## Deviations and limitations

Dimensions and hardware are prototype choices; contact and clearance witnesses do not prove preload, combined tolerances, load or blade safety. Initial numbering collided with independent release work. No production release.

## Conclusion and acceptance

Accepted in #502 and #528 after maintainer catalog integration request; final geometry includes the corrected external support only.

## Remaining work

Confirm actual hardware and physical safety; maintain complete independent assembly evidence.

## Evidence

Historical runs: [49612371463](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49612371463), [49625681101](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49625681101), [49738910781](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49738910781), [49771484695](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49771484695), [49772341663](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49772341663), [49772433877](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49772433877).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0192-mft-cut-line-support.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Decision | Maintainer, 2026-12-15 |
| Issue | #501 |
| Base | DEV 3e43c057 |
| Dependencies | Change 0178, CBPF S159 (4f2e2dd7), SolidCraft 0.61.0 |

### Summary

Add two copies of the existing straight PETG rail support below the intended cutting side of the guide. The brackets support the front and rear rails without new printed geometry or a modified steel hole pattern.

### Problem and behaviour

| Current | Proposed |
| --- | --- |
| Two brackets support the worktop seam at X=402.5 mm. | Retain these and add two identical brackets centred at X=503 mm. |
| No dedicated rail support at the guide cutting side. | Both rails have an additional supported 75 mm section beneath that side. |

### Requirements and verification

| ID | Requirement | Method and acceptance |
| --- | --- | --- |
| R1 | Reuse the same 75 mm straight support on both rails. | Four linked occurrences of MFTRailSupportBracket. New bounds X=465.5..540.5, Z=-33..0, Y=-277.5..-224.5 and 224.5..277.5 mm. Each volume 56659.983158 mm³, existing 0.01 mm and 0.05 mm³ limits. |
| R2 | Use existing round hole stations. | Independent rail-local axes 862.5 and 912.5 mm at world X=478 and 528 mm. No rail changes. |
| R3 | Preserve all existing parts and poses. | Exact preceding STEP artifact 16910186585 contains 23 bodies. New export must contain 25 valid solids; all 300 unordered pairs clear and the 23 old bodies unchanged. Preserve all four root edits, original profile comparison and restored exploded view. |
| R4 | Keep the concise public design story. | Add a short explanation, one detail view, and update the parts list in prototype notes. No duplicate detailed technical information in the public page. |

### Out of scope

Change to the saw guide, fence, MDF, steel rail profile, bracket geometry, or production hardware. No claim of physical strength or safe cutting depth.

### Rollout

1. Create a separate branch from DEV without changing the pending promotion.
2. Reuse the existing support through the documented component copy/placement contract; extend the independent assembly checks.
3. Run focused full CAD qualification, including existing dependencies and Pages tests, and publish TEST.
4. Integrate only after visual review.

### Risks and rollback

The bracket centre is near the nominal guide edge, not a measured blade path. Optional upward wood screw axes are X=490.5 and 515.5 mm. Keep metal fasteners outside the actual blade envelope and check cutting depth, workpiece support and rail clearance before use. The two rail bolt axes are X=478 and 528 mm. Removing the two new occurrences restores the previous geometry; use a reviewed revert if integrated.

### Corrected requirements (replace R1–R4 above)

| ID | Requirement | Independent test |
| --- | --- | --- |
| C1 | Support the lowered steel fence from outside, using the same rail-opening interface as the tall hooks. | One 100 mm wide, 12 mm thick plate; X=396.1..496.1, Y=275..289.5, Z=-25..24 at 18 mm thickness. Top follows the worktop+6 mm datum. Three 14.5 mm tall ridge segments, 2.5 mm engagement, 0.6 mm leads; two 18 mm nut reliefs and two 8.5 mm bores 50 mm apart. |
| C2 | Leave the cap and guide clear. | End of bracket 5 mm before steel end, 10 mm before modeled guide right edge and top 2.5 mm below guide bottom. Positive steel contact witness when moved inward 0.01 mm, no nominal overlap. |
| C3 | Preserve all other geometry and poses. | 24 closed solids, 276 unordered pairs clear, exact comparison of all 23 original bodies to accepted 930a867c STEP. New bracket independently matches 59719.719585 mm³ at 18 mm and 62119.719585 at 20 mm. Retain all four root edits and exploded restoration. |
| C4 | Describe the actual reinforcement without adding detailed data to the public story. | One short sentence and one external view; update prototype notes and parts list. |
