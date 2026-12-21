# Change 0248 — Restore the original Simple MFT cutting datum

| Field | Value |
| --- | --- |
| Status | Maintainer requested correction, 2026-12-21 |
| Issue | #660; related #535 |
| Baseline | DEV 0fccbdc62e34d9fa3330812c1e2246004404f83f |
| Dependency | CBPF S159 (4f2e2dd7), SolidCraft 0.61.0 |
| Prior design | Change 0224, commit 1a189aa2; original retained STEP |

## Summary
Change 0225 displaced the guide by 114.4 mm to achieve a nominal one-metre stop range. The maintainer rejected this displacement. Restore the original guide datum and adapt the wooden fence to it instead.

## Requirements

| ID | Before | Proposed |
| --- | --- | --- |
| R1 | Guide X=436.3..620.5 mm | X=321.9..506.1 mm, original nominal edge restored; Y and Z unchanged |
| R2 | Rear board X=-419.5..380.5 mm | X=-533.9..266.1 mm, retain 800 × 18 × 65 mm and nominal 1000 mm from the right face of a 40 mm stop at the left end |
| R3 | Low boards X=415.3..615.3 mm | X=300.9..500.9 mm, retain 200 × 18 × 45 mm and guide-stop registration; 5.2 mm nominal edge margin |
| R4 | Mounting holes and corner relief positioned for previous layout | Rear bolt axes X=-289.5, -133.9, 166.1 mm; low board axes X=375.9, 480.9 mm; corner relief stays at world X=-382.5 mm |
| R5 | Guide historical comparison offsets X by 114.4 mm | Compare at original X directly; retain stock height, 36-body inventory, volume limits and five saved edits |

## Verification
Check independent world bounds and frame origins in assembly and fence contracts, nominal stop distance and board end margin, all current interference checks and original STEP profiles. Standalone wood parts retain dimensions and volume; holes move but do not change shape. Keep 0.01 mm and 0.05 mm³ limits and all other reference checks. Select existing MFT owner for full TEST candidate; verify affected permanent DEV outputs after merge. Review top and guide details.

## Scope and risks
No change to the work surface, support rail lengths, guide profile or CBPF pin. Combine the pending M8 brackets from #649 (Changes 0243 and 0249); do not merge an assembly still using the obsolete four supports. The low-board bolts avoid the new rail fixing stations at X=328 and 428 mm. The independent bracket reference discrepancies remain open; do not substitute observed volumes or relax limits. A 131.4 mm left board overhang follows from the existing 800 mm board and requested nominal 1000 mm range. The nominal cut line again crosses both steel support rails below the worktop; this geometry is not proof of safe blade depth or physical workpiece support. The leftmost stop lies outside the board surface. Loaded stiffness and actual cutting clearance require physical assessment. Do not claim a usable one-metre physical capacity merely from the datum distance.

## Candidate evidence

Exact source `895de7f348a9c51e1e8249cc8e080d0694f41562`, run [50805052180](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/50805052180): all 24 full variants passed (163.15 s pipeline, 149.62 s CAD, three workers, six SolidCraft starts). The complete assembly passed its five saved edits and original STEP comparison. Each corner bracket passed 20 saved edits, each seam bracket 16, and the corner assembly three. TEST publication receipt binds the exact source. Physical blade clearance and unsupported fence overhang remain unresolved prototype considerations, not CAD certification.

## Rollout
Implement on an issue branch, qualify the existing MFT targets, publish TEST, review the corrected layout, then integrate through the existing policy. MAIN promotion is separate. A reviewed revert restores the preceding geometry.
