# Change 0184 — Support the MFT rails below the guide cutting side

| Field | Value |
| --- | --- |
| Status | Approved concept direction; exact CAD verification pending |
| Decision | Maintainer, 2026-12-15 |
| Issue | #501 |
| Base | DEV 3e43c057 |
| Dependencies | Change 0178, CBPF S159 (4f2e2dd7), SolidCraft 0.61.0 |

## Summary

Add two copies of the existing straight PETG rail support below the intended cutting side of the guide. The brackets support the front and rear rails without new printed geometry or a modified steel hole pattern.

## Problem and behaviour

| Current | Proposed |
| --- | --- |
| Two brackets support the worktop seam at X=402.5 mm. | Retain these and add two identical brackets centred at X=503 mm. |
| No dedicated rail support at the guide cutting side. | Both rails have an additional supported 75 mm section beneath that side. |

## Requirements and verification

| ID | Requirement | Method and acceptance |
| --- | --- | --- |
| R1 | Reuse the same 75 mm straight support on both rails. | Four linked occurrences of MFTRailSupportBracket. New bounds X=465.5..540.5, Z=-33..0, Y=-277.5..-224.5 and 224.5..277.5 mm. Each volume 56659.983158 mm³, existing 0.01 mm and 0.05 mm³ limits. |
| R2 | Use existing round hole stations. | Independent rail-local axes 862.5 and 912.5 mm at world X=478 and 528 mm. No rail changes. |
| R3 | Preserve all existing parts and poses. | Exact preceding STEP artifact 16910186585 contains 23 bodies. New export must contain 25 valid solids; all 300 unordered pairs clear and the 23 old bodies unchanged. Preserve all four root edits, original profile comparison and restored exploded view. |
| R4 | Keep the concise public design story. | Add a short explanation, one detail view, and update the parts list in prototype notes. No duplicate detailed technical information in the public page. |

## Out of scope

Change to the saw guide, fence, MDF, steel rail profile, bracket geometry, or production hardware. No claim of physical strength or safe cutting depth.

## Rollout

1. Create a separate branch from DEV without changing the pending promotion.
2. Reuse the existing support through the documented component copy/placement contract; extend the independent assembly checks.
3. Run focused full CAD qualification, including existing dependencies and Pages tests, and publish TEST.
4. Integrate only after visual review.

## Risks and rollback

The bracket centre is near the nominal guide edge, not a measured blade path. Optional upward wood screw axes are X=490.5 and 515.5 mm. Keep metal fasteners outside the actual blade envelope and check cutting depth, workpiece support and rail clearance before use. The two rail bolt axes are X=478 and 528 mm. Removing the two new occurrences restores the previous geometry; use a reviewed revert if integrated.

## Evidence and open questions

The independent local CadQuery study translated both accepted seam supports +100 mm along X using the actual 930a867c STEP. All 25 solids are valid, all 300 pairs have zero positive-volume interference. This is not yet a CBPF result. The public S159 component decorator, authoring guide and assembly_context example were checked; no new API is needed.

- [ ] Full CAD verification and exact exported geometry comparison.
- [ ] Actual saw blade path, safe depth, hardware and physical support strength.
