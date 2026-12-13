# Change 0170 — Compare side-mounted dovetail guides on the acrylic clamp

| Field | Value |
| --- | --- |
| Status | Research prototype; not an integration candidate |
| Author | ChatGPT |
| Decision | Maintainer requested a second variant on 2026-12-13 |
| Issue | #455 |
| Base | Top-guide integration candidate 0ce3869e698e605f6b02e6173d27d80166f5eeb7 |
| Dependencies | Change 0168, CBPF S157 |

## Summary
Keep the existing transverse top-guide model. Add a second design with one continuous guide entirely outside each side of the wooden slat. Compare the larger side rails and simpler jaw construction before selecting a design.

## Problem
The top guides interrupt the X-braced support and require multiple drafted features. A side guide can leave the top intact, but increases the overall width and changes the insertion direction.

## Behaviour
| Top guide | Side guide |
| --- | --- |
| 66.4 mm assembled width | 80.8 mm assembled width |
| Two or three transverse keys per jaw | One continuous longitudinal key per jaw |
| Jaw moves across X | Jaw slides along Y |
| Draft and feature repetitions | Constant-section extrusions |

## Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve the first variant. | Its existing ID, independent expectations and six saved edits must remain unchanged after the shared-source move. |
| R2 | Retain the wood, acrylic, X and hook dimensions. | Both variants use the 60 x 100 x 10 mm slat, 56 mm frame and 54 mm jaws. |
| R3 | Keep the guide entirely outside the wood. | At nominal extension 4 mm, the groove spans X34.2 to X37.2 on the right, with a 4.8 mm root height and 2.8 mm opening. The left side is mirrored. |
| R4 | Build five closed parts with no positive-volume intersections. | Independent frame volume 8680.601458765601 mm³, each jaw 3056.4 mm³; existing 0.0001 mm bounds and 0.05 mm³ volume limits. |
| R5 | Edit rail extension from 4 to 5 mm and restore it. | Frame 9352.532786180556 mm³, each jaw 3164.4 mm³ at 5 mm, correct bounds and both saved reopens. |
| R6 | Sample longitudinal insertion. | At Y offsets 56,48,40,32,24,16,8,1,0 mm, the moving jaw must not intersect frame, wood, letter or opposite jaw. |

## Out of scope
Automatic selection of a preferred variant, production approval, longitudinal locking, material strength and all-edge rounding.

## Rollout
1. Keep this prototype separate while Change 0168 passes catalog-wide checks.
2. After top-guide acceptance, rebase or transfer the prototype to current DEV with its unique change record.
3. Review source, run both variants and publish a TEST preview only after the maintainer requests comparison.
4. Integrate the second variant only when its required checks pass.

## Risks and rollback
The rail adds mass and width. A constant-section key needs a separate longitudinal stop or lock. Independent nominal geometry does not prove a continuous collision-free sweep, printed fit or strength. Discard this branch if the design is rejected; it must not block the first variant.

## Open questions
- [ ] Owner: preferred insertion direction and locking method.
- [ ] SolidCraft: verify both variants and rail extension edits.
- [ ] Review duplicated construction methods before accepting the source.

## Independent result
Local CadQuery 2.8.0 execution reproduced both extension states. Each has five valid single solids, all ten pairwise intersections zero and all nine sampled longitudinal insertion positions free of interference against the frame, wood, letter and opposite jaw. At extension 4 mm the printed volume is 14793.4014587656 mm³ compared with 9207.689071357 mm³ for the three-key top guide (approximately 61% more). The figures are geometric volume, not print time or strength. The source prototype was previously prepared at af752ed16262b7afaef6f75aa899142b9850a8b1. No SolidCraft result for the side variant is claimed.


### Compact extension diagnostics
The same local CadQuery 2.8.0 reference also passed closure, ten pairwise intersections and nine insertion positions at extensions 2 and 3 mm. At 2 mm the assembled width is 76.8 mm, frame 7336.738803935678 mm³, each jaw 2840.4 mm³. At 3 mm the assembled width is 78.8 mm, frame 8008.67013135064 mm³, each jaw 2948.4 mm³. These are diagnostic geometry states only; retain 4 mm as the candidate default and 5 mm as the specified saved edit until rail thickness and locking are reviewed. At 4 mm the nominal material above and below the groove root is 0.6 mm. No mechanical load claim. The top-guide model is unchanged in design but moves to the shared module, so its parameter exposure and six edits must be reverified. The side-specific independent reference is stored under verify/reference. No review PR or publication is started on this branch while the first variant is undergoing full catalog checks.
