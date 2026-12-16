# Change 0192 — Support the MFT rails below the guide cutting side

| Field | Value |
| --- | --- |
| Status | Corrected external support accepted on DEV and MAIN; physical review open |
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


## Maintainer correction — outside support, 19:15 UTC

The first candidate 62d22467 passed full CI 49612371463 (73.14 s CAD build and verification, 86.04 s pipeline) and TEST publication. It supported the lower rails from inside, not the rear face of the lowered fence. The maintainer rejected that placement. Replace both extra inner brackets with one external back support; retain both original seam supports.

### Corrected requirements (replace R1–R4 above)

| ID | Requirement | Independent test |
| --- | --- | --- |
| C1 | Support the lowered steel fence from outside, using the same rail-opening interface as the tall hooks. | One 100 mm wide, 12 mm thick plate; X=396.1..496.1, Y=275..289.5, Z=-25..24 at 18 mm thickness. Top follows the worktop+6 mm datum. Three 14.5 mm tall ridge segments, 2.5 mm engagement, 0.6 mm leads; two 18 mm nut reliefs and two 8.5 mm bores 50 mm apart. |
| C2 | Leave the cap and guide clear. | End of bracket 5 mm before steel end, 10 mm before modeled guide right edge and top 2.5 mm below guide bottom. Positive steel contact witness when moved inward 0.01 mm, no nominal overlap. |
| C3 | Preserve all other geometry and poses. | 24 closed solids, 276 unordered pairs clear, exact comparison of all 23 original bodies to accepted 930a867c STEP. New bracket independently matches 59719.719585 mm³ at 18 mm and 62119.719585 at 20 mm. Retain all four root edits and exploded restoration. |
| C4 | Describe the actual reinforcement without adding detailed data to the public story. | One short sentence and one external view; update prototype notes and parts list. |

The bracket's width, 5 mm end gap, two fixed bolt positions and simple 12 mm web are provisional design choices. The existing tall hooks are unchanged. The back support has no upper return or axial end stop and does not obstruct the cap. Use the same public Path2D, sketch extrusion, circle cut, component placement and parameter-binding contracts as the already qualified tall hook. No new CBPF capability or dependency change.

Independent local CadQuery 2.8.0 study: actual 930a867c exported assembly plus reconstructed plate gives 24 valid solids and 276 clear pairs. An inward 0.01 mm displacement intersects the steel by 3.642582 mm³, confirming contact. The 20 mm worktop state adds 2400 mm³. Neither support strength, fastening preload nor actual blade path is established. Review the corrected candidate before DEV integration. MAIN #500 was merged and its ordinary build succeeded; this separate candidate is not included.


### Sliding nut clearance review

The initial straight 18 mm corridor did not reproduce the tapered relief of
the original tall hook. A nominal 21 × 14 × 4 mm rail nut would overlap the
straight ridge. Increase the two back-support corridors to 24 mm; this is
a local mounting-interface correction, not a change to the original hook.
The 3 mm total length clearance permits ±1.5 mm nut displacement along X
at the nominal vertical and depth positions. The three ridge segments are
13, 26 and 13 mm wide. Revised independent plate volumes are
59289.039585 mm³ at 18 mm and 61689.039585 mm³ at 20 mm. These supersede the
first C1/C3 dimensions and volumes. Actual baseline STEP plus the corrected
plate: 24 valid solids, 276 pairs clear, both nominal rail nut envelopes
clear steel and plate. Contact witness remains 3.642582 mm³. Physical
hardware and load verification are still open.


## Corrected candidate verification

Source 0eec3549 passed full CI 49625681101, artifact 16918839459.
CAD build and verification: 97.15 s; total pipeline: 114.00 s.
All four model-specific parameter edits and exploded restoration passed.
Independent comparison of the actual exported STEP against the preceding
23 bodies and reconstructed support produced zero measured Boolean delta
in both directions for every body. All 24 solids are valid; all 276 pairs
have zero positive-volume overlap. Rear steel contact witness: 3.642582 mm³.
The locator clears at ±0.25 mm and intersects at ±0.26 mm (0.65 mm³).
Both nuts clear at nominal and ±1.5 mm longitudinal positions.

Reuse the existing hook hardware as a provisional choice: M8 × 20 bolts,
16 mm outside-diameter washers of 1.4–1.8 mm thickness and nominal
21 × 14 × 4 mm rail nuts. All four sampled mounting stacks and simplified
outward driver envelopes clear the actual STEP. Nominal bolt extension
beyond the nut is 0.95–1.35 mm. No thread, tightening torque, combined
manufacturing tolerance or strength qualification is claimed. The
independent reference script now retains these additional checks.
The public geometry and design story are unchanged.


Renumbered from the unmerged Change 0184 because DEV assigned that number to the independent release workstream. Historical commit messages retain the old number.

DEV assigned 0186 to the independent manual-release workflow after the earlier collision. Reserve 0188 for this unmerged design change; original commits and evidence remain immutable.

DEV subsequently assigned 0188 to release ZIP distribution. Reserve 0192 for this unmerged MFT change; the original evidence and commit identities remain unchanged. The work branch is refreshed from DEV 4fa8af3c without changing CAD source or verification inputs.

## Catalog integration decision — 2026-12-16

The maintainer requested DEV and MAIN publication of the existing MFT concept at 10:06 UTC. The prior visual review hold is released for catalog integration only. The physical risks above remain open; no manufacturing or safe cutting claim. Exact TEST source `c48ed995fd0e88d2110a0954ab4f30e4db688381` passed full CI 49738910781. Refresh on accepted DEV `44b3dadaae56d10586d401e8df6d4536ed41e239` with the entire qualified model tree unchanged. Repeat full MFT checks, ordinary and independent DEV gates, then normal MAIN promotion.

## Delivery result

The corrected external support, not the rejected two inner supports, reached
DEV and MAIN in #502 and #528. The final model contains 24 bodies and keeps
both original seam supports. Full MFT verification passed 20 of 20 targets
on DEV in run 49772341663. MAIN promotion passed 79 of 79 catalog cases.
The detailed delivery record is in [Change 0193](0193-mft-family-parts.md).
The physical acceptance items remain open.
