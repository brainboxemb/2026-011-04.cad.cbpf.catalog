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
Replace the experimental aluminium fence with two wooden strips fixed to the worktop edges. Fit a sliding stop to the rear strip. Keep the existing work surface and support frame.

## Problem
The previous mounting arrangement is unnecessarily complex for the intended use.

## Behaviour
| Current | Intended |
|---|---|
| Aluminium profile and special mounts | Wooden edge strips |
| Special rail stop | U-shaped printed stop with rear M6 screw |

## Requirements and verification
| ID | Requirement | Planned check |
|---|---|---|
| R1 | Rear strip 1000 mm, front strip 300 mm, both 18 mm thick and 30 mm high | Measure component bounds to 0.01 mm |
| R2 | Both strips project 12 mm above the nominal 18 mm worktop | Inspect installed bounds and edge contact to 0.01 mm |
| R3 | Stop straddles the rear strip with 0.5 mm total clearance and rear M6 screw | Measure slot and screw clearance; inspect assembly |
| R4 | Retain work surface and support frame | Reuse existing definitions; inspect installed assembly |
| R5 | Publish separate review targets | Check exact TEST build and preview |

## Out of scope
Production approval, physical strength, actual blade path, permanent integration.

## Rollout
1. Add an isolated, process-disabled review owner on a DEV-based branch.
2. Build the installed review and individual parts.
3. Review TEST with owner before permanent integration.

## Risks and rollback
MDF edge screws require physical pull-out and splitting checks. The guide rail must not rock or encounter the stop in its cutting path. Keep the accepted MFT unchanged; discard the review branch if rejected.

## Open questions
- [ ] Confirm front strip length and location; 300 mm at left is provisional.
- [ ] Confirm screw spacing, physical fastening and guide clearance.
- [ ] Confirm actual CAD build and TEST publication.
