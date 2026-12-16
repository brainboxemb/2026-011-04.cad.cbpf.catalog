# Change 0204 — Fit wooden fences to the MFT edges

| Metadata | Value |
|---|---|
| Status | Draft review |
| Author | Catalog development |
| Decision | Owner requested simple wooden fences and a rear screw stop, 2026-12-16 |
| Related | #535, rejected VIDGA candidate #536 |
| Base | d032c3fac1230e75e4e63586760d1674939348af |
| Dependency | CBPF S159 |

## Summary
Replace the experimental aluminium fence with two wooden strips fixed to the existing steel support rails. Lower the right end of the rear strip for the saw guide and fit a sliding stop to its raised section. Keep the existing work surface and support frame.

## Problem
The previous mounting arrangement is unnecessarily complex for the intended use.

## Behaviour
| Current | Intended |
|---|---|
| Aluminium profile and special mounts | Wooden strips bolted to the existing steel rails |
| Special rail stop | U-shaped printed stop with rear M6 screw |

## Requirements and verification
| ID | Requirement | Planned check |
|---|---|---|
| R1 | Rear strip 1000 mm, front strip 200 mm, both 18 mm thick and extend 27 mm below the MDF; rear has a 700 mm high section and 300 mm lowered section | Measure component bounds to 0.01 mm |
| R2 | The high sections project 12 mm above the nominal 18 mm worktop; the rear right end is flush with MDF | Inspect installed bounds and edge contact to 0.01 mm |
| R3 | Stop straddles the rear strip with 0.5 mm total clearance and rear M6 screw | Measure slot and screw clearance; inspect assembly |
| R4 | Retain work surface and support frame | Reuse existing definitions; inspect installed assembly |
| R5 | Publish separate review targets | Check exact TEST build and preview |
| R6 | Include the existing 800 mm Festool guide, with its bottom at worktop height | Guide spans X=321.9 to 506.1 mm, within lowered rear interval X=297.5 to 597.5 mm; no raised fence in the guide footprint |

## Out of scope
Production approval, physical strength, actual blade path verification, permanent integration.

## Rollout
1. Add an isolated, process-disabled review owner on a DEV-based branch.
2. Build the installed review and individual parts.
3. Review TEST with owner before permanent integration.

## Risks and rollback
M8 channel nuts and bolts require physical fit and retention checks. The guide rail must not rock or encounter the stop in its cutting path. Keep the accepted MFT unchanged; discard the review branch if rejected.

## Open questions
- [ ] Confirm front strip length and location; 200 mm at left is provisional.
- [ ] Confirm M8 channel nut fit, physical fastening and actual blade clearance.
- [ ] Confirm actual CAD build and TEST publication.

## Review correction — 2026-12-16
The owner rejected the first review because the guide was omitted and the rear strip was not lowered at the saw. Include the guide in the installed view and shorten the front strip. The 700/300 mm rear split follows the retained guide position; the shorter 200 mm front strip is a provisional choice. Keep the low section at MDF height, not above it. The physical saw and splinterguard path are not modeled.

## Second owner correction
Use the existing outward-facing M8 C-rails rather than screws into the MDF edge. Extend the wood 27 mm downward and drill M8 clearance holes at rail center Z=-13.5 mm. The rear strip is 57 mm high on the left and 45 mm on the right; the front strip is 57 mm high. Nominal mounting points avoid the left corner hardware and the seam support. Use ordinary M8 channel nuts and countersunk bolts; no new printed mounting brackets. Physical nut insertion and fastening remain to be checked.
