# Change 0176 — Add a straight support under the MFT right extension

| Field | Value |
| --- | --- |
| Status | Accepted Concept/Low on DEV |

## Objective

Support the seam between worktop planks using identical straight brackets on both rails.

## Previous situation and problem

A corner bracket would add an unused transverse arm; the right plank seam needed separate support.

## Implemented changes

Added two linked 75 mm straight supports at stations 750–825, centered on station 787, with existing round stations 762.5/812.5 and two optional countersunk screw seats each. Retained existing rail interface and final joint undecided.

## Verification method

Independent nominal/edited reference, tool and seat checks, installed STEP comparison and existing seven-body historical reference; full component and 13-body assembly tests.

## Verification results

Initial 49529765938 rejected +0.540444 mm³; eight three-way chamfer-corner differences isolated, independent plane-cut construction matched actual STEP in both directions. Nominal 56659.983158 mm³. Full exact 49530750449 passed component and assembly, 14+4 edits (79.17 s CAD / 94.75 s pipeline); TEST 49531090030 and permanent DEV passed.

## Deviations and limitations

No tolerance change. Optional screw seats are not a final joint decision; edge distance, physical fit, load capacity and printing remain open.

## Conclusion and acceptance

Accepted via #486 at a8d0a3cf6c4eb11a0a254717c63d622cbd709169 after owner review.

## Remaining work

Confirm actual plank joint and hardware, test printed support and load behavior.

## Evidence

Historical runs: [49529765938](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49529765938), [49530750449](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49530750449), [49531090030](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49531090030), [49533075512](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49533075512), [49533100008](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49533100008).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0176-mft-right-support.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #485 |
| Base | DEV `a3c8d958ec8f40179959657b59e5dfc213b8b655` |
| Dependencies | CBPF S159; current 27 × 18 mm M8 rail interface |

### Summary

Add a separate straight-rail support across the transition between the two worktop planks. Use the same part at both long rails without a transverse rail. Two provisional screw access passages provide a choice of underside fastening on either side of the seam. The final joint is not decided.

### Problem and behaviour

The left corners support the main worktop and connect two rails. The right end has only two long rails and a separate 195 mm plank. A corner bracket would introduce an unused transverse arm.

| Current | Proposed |
|---|---|
| No separate right support | Two identical straight supports, installed with opposite orientation |
| No dedicated screw access at the right | Two optional upward countersunk screw passages per support, one on each side of the seam |
| No decided plank joint | Leave the seam and final fixation method open |

### Requirements and verification

| ID | Requirement | Check |
|---|---|---|
| R1 | Fit existing rail section and round stations. | 75 mm span; 6 mm foot beneath the 18 mm rail depth; 33 mm total height; nominal 8.5 mm bores at 12.5 and 62.5 mm. |
| R2 | Provide underside screw access. | Ø14 entry, 90-degree conical seat for Ø10.5 head, Ø5.5 through bore at local (25,22) and (50,22). Check tool and head access plus a complete seat witness. |
| R3 | Print flat in PETG without intended supports. | Closed tapered block, 45-degree access roofs, 0.8 mm exterior bevels, 0.4 mm circular entry bevels. Slicer and actual print still required. |
| R4 | Support both worktop planks across the seam and clear existing assembly components. | Place at rail station 750 mm; both brackets lie within X=365.5..440.5 and below Z=0. The seam at X=402.5 splits the span into 37 and 38 mm. Check positive-volume interference against the exported assembly. |
| R5 | Retain parametric construction using public CBPF features. | Compare nominal and edited closed-solid geometry to independent reference; verify saved SolidCraft edits before accepting. |

### Out of scope

Plank seam joint, final screw length or hardware choice, right cross rail, modifications to existing corner brackets, production strength certification.

### Rollout

1. Establish independent geometry and fit in the exported MFT assembly.
2. Author a standalone CBPF review model and verify its geometry.
3. Review placement and decide the plank attachment with the maintainer.
4. Only then integrate the support into the permanent assembly.

### Risks and rollback

Dimensions are provisional. The round rail hole crowns may need bridging; inspect slicer layers. Chamfer corner miters can differ between CAD kernels; retain the verification tolerance and diagnose actual geometric differences. No permanent model changes before review.
