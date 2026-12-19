# Change 0170 — Compare side-mounted dovetail guides on the acrylic clamp

| Field | Value |
| --- | --- |
| Status | Accepted WIP comparison variants on DEV; later parked |

## Objective

Compare side guides and a separate vertically inserted bridge against the existing top-guide clamp.

## Previous situation and problem

The top guide interrupted the braced support and required multiple drafted features; side guides change width and insertion direction.

## Implemented changes

Retained the existing top-guide variant and added longitudinal and Vertical Side Dovetail variants. The accepted vertical comparison has two linked hooked rails, a separate X bridge and two linked jaws with three integral deep teeth each; nominal width 70.4 mm, 56 mm rails, 54 mm jaws, 0.2 mm wood and 0.24 mm editable Y flank clearance. Provisional geometry experiments are preserved in the original record.

## Verification method

Independent CadQuery five-state studies with seven valid solids, 21 pair intersections, sampled assembly positions and continuous conservative jaw sweep; selected full SolidCraft verification of all three variants with saved edits and reopens.

## Verification results

Preview 49247429829 passed three nominal cases (23.29 s CAD / 39.13 s pipeline); TEST deployed. Full candidate 49249612500 passed 3/3 cases, 17 edits and 17 reopens (150.52 / 167.24 s), 66 Pages and 163 CI unit tests. Later exact head 49493090141 passed and #476 merged; ordinary and independent DEV passed.

## Deviations and limitations

Compound bridge loft and all-edge fillet experiments failed; later straight vertical bridge is a separate change. Independent sweep proof applies only to the stated geometry/configurations. Physical fit, preload, strength and combined-motion retention remain open. No general performance claim.

## Conclusion and acceptance

Accepted via #476 at 271a881f5d0e4058ebb2a4fa51d7aed7581fcf8d, WIP/Low; later changes 0174/0177 modify the vertical design and 0179 parks the owner.

## Remaining work

Retain historical rejected experiments; verify physical prototype and remaining retention before any production claim.

## Evidence

Historical runs: [49247429829](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49247429829), [49247596151](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49247596151), [49247836644](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49247836644), [49249612500](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49249612500), [49253736291](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49253736291), [49254660570](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49254660570), [49493090141](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49493090141), [49493818551](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49493818551), [49493832979](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49493832979).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0170-acrylic-side-dovetail.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
| --- | --- |
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer requested a second variant on 2026-12-13 |
| Issue | #455 |
| Base | DEV 6c92a0cd4047f73980dadda2e08f66db3a7409d5 |
| Dependencies | Change 0168, CBPF S159 |

### Summary
Keep the existing transverse top-guide model. Add a second design with one continuous guide entirely outside each side of the wooden slat. Compare the larger side rails and simpler jaw construction before selecting a design.

### Problem
The top guides interrupt the X-braced support and require multiple drafted features. A side guide can leave the top intact, but increases the overall width and changes the insertion direction.

### Behaviour
| Top guide | Side guide |
| --- | --- |
| 66.4 mm assembled width | 80.8 mm assembled width |
| Two or three transverse keys per jaw | One continuous longitudinal key per jaw |
| Jaw moves across X | Jaw slides along Y |
| Draft and feature repetitions | Constant-section extrusions |

### Requirements and verification
| ID | Requirement | Method and expected result |
| --- | --- | --- |
| R1 | Preserve the first variant. | Its existing ID, independent expectations and six saved edits must remain unchanged after the shared-source move. |
| R2 | Retain the wood, acrylic, X and hook dimensions. | Both variants use the 60 x 100 x 10 mm slat, 56 mm frame and 54 mm jaws. |
| R3 | Keep the guide entirely outside the wood. | At nominal extension 4 mm, the groove spans X34.2 to X37.2 on the right, with a 4.8 mm root height and 2.8 mm opening; centered at Z11 in an 8 mm high rail. The left side is mirrored. |
| R4 | Build five closed parts with no positive-volume intersections. | Independent frame volume 9576.470008485096 mm³, each jaw 2894.4 mm³; existing 0.0001 mm bounds and 0.05 mm³ volume limits. |
| R5 | Edit rail extension from 4 to 5 mm and restore it. | Frame 9352.532786180556 mm³, each jaw 3164.4 mm³ at 5 mm, correct bounds and both saved reopens. |
| R6 | Sample longitudinal insertion. | At Y offsets 56,48,40,32,24,16,8,1,0 mm, the moving jaw must not intersect frame, wood, letter or opposite jaw. |

### Out of scope
Automatic selection of a preferred variant, production approval, longitudinal locking, material strength and all-edge rounding.

### Rollout
1. Keep this prototype separate while Change 0168 passes catalog-wide checks.
2. After top-guide acceptance, rebase or transfer the prototype to current DEV with its unique change record.
3. Review source, run both variants and publish a TEST preview only after the maintainer requests comparison.
4. Integrate the second variant only when its required checks pass.

### Risks and rollback
The rail adds mass and width. A constant-section key needs a separate longitudinal stop or lock. Independent nominal geometry does not prove a continuous collision-free sweep, printed fit or strength. Discard this branch if the design is rejected; it must not block the first variant.
