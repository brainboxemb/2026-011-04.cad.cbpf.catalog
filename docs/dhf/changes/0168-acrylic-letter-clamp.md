# 0168 — Review a flat acrylic letter clamp

| Field | Value |
| --- | --- |
| Status | Accepted WIP top-guide delivery on DEV and MAIN; later parked |

## Objective

Publish the independently verified top-guide Acrylic Letter Clamp as a WIP design preview.

## Previous situation and problem

Original lower shelves obstructed the opening, and successive guide and edge-rounding experiments exposed unsupported or unsuitable construction.

## Implemented changes

Developed open frame and opposing jaws with separate wooden reference; replaced provisional all-face taper with S157 selected-face Draft and applied guide patterns/mirror. Owner later requested exact accepted S159 pin 4f2e2dd7366e5ec91c69a6a9f51372a0ed20874f without altering accepted model geometry or limits. Side-guide experiments excluded.

## Verification method

Independent CadQuery reference, five valid solids, ten zero pairwise intersections and eight sampled insertion positions for tested states; actual SolidCraft count, ratio and land edits with reopens; full catalog requalification for pin changes.

## Verification results

S157 49093594686 passed count edits/reopens (16.71 s CAD / 31.09 s pipeline); 49093968474 passed six edits and six reopens (30.74 / 46.27 s). Full S157 64 cases 49137456428 (443.49 / 461.26 s); TEST deployed. Exact S159 49138723676 passed 64 cases and TEST publication/deployment 49139695198/49139901042. DEV ordinary and independent passed, #475 MAIN promotion merged.

## Deviations and limitations

All-edge R0.2 and R0.1 fillets failed early trials; all-edge rounding, retention, actual printed fit and arbitrary parameter combinations remain unproven. Sampled insertion is not continuous swept-volume proof. Initial TEST inventory failure after BusPrint addition required complete selection. No performance claim across pins.

## Conclusion and acceptance

Accepted WIP via #457 at 6c92a0cd4047f73980dadda2e08f66db3a7409d5, MAIN #475 at 288b801ad4ec0bdd48eabb28bc004b646cd51992. Later parking is a separate decision (0179/0180).

## Remaining work

Retain verified historical design, open fit/rounding limitations and separate side-guide experiments.

## Evidence

Historical runs: [49016008990](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49016008990), [49016442532](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49016442532), [49093594686](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093594686), [49093968474](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49093968474), [49094066055](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49094066055), [49137456428](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49137456428), [49138723676](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49138723676), [49139695198](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49139695198), [49139901042](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49139901042), [49148258448](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49148258448), [49148269032](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49148269032), [49148299424](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49148299424).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/4ffa640766e1cebccb23855ba9b3d8318563b945/docs/dhf/changes/0168-acrylic-letter-clamp.md) preserves the complete initial proposal, later owner decisions, measurements and detailed chronology. Historical PR and CI metadata were checked; no historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions and exceptions are identified above; the immutable record retains every subsequent condition.

| Field | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer requests catalog publication as WIP, 2026-12-13 |
| Issue | #455 |
| Pull request | #457 |
| Base | DEV 7abb61ff0304ad73e386a261d4ec8d4a1fb208b4; existing draft 899d89a6f67189856a3fb0586698849819853919 |
| Dependencies | CBPF S157 7cde17ecd24600ff372ee3808ff864babefd1994; SolidCraft 0.61.0 |

### Summary
Use a top-mounted open frame and two double dovetail jaws. Remove the lower
jaw shelves, add small wood grip pads and round the printed-part edges.
Include the wooden slat as a separate reference component.

### Problem
The former lower jaw shelves obstructed the central opening. The owner
requested a more compact clamp and rounded corners.

### Behaviour
| Previous | Intended |
|---|---|
| Lower jaw shelf supports acrylic | Frame crossbars support the flat acrylic |
| Straight wood-facing legs | Short inward grip pads at the vertical legs |
| Sharp printed-part edges | R0.2 fillet on all printed-part edges |
| No wood reference | Separate 60 x 100 x 10 mm slat |

### Requirements
| ID | Requirement |
|---|---|
| R1 | Fit 60 x 10 mm wood with 4 mm local underlap per side and no continuous lower crossbar. |
| R2 | Provide a connected frame with open center and two through double dovetail guides. |
| R3 | Two opposing jaws retain flat 60 mm wide acrylic with 3.2 mm nominal clearance height; no lower shelf. |
| R4 | Provide a 0.2 mm inward grip pad on each vertical leg and an R0.2 fillet on all printed-part edges. |
| R5 | Include the slat and all CAD component definitions in one model.py. |

### Out of scope
Actual letter outline, print compensation, outward retention, permanent integration.

### Verification
| ID | Method | Expected |
|---|---|---|
| R1 | Bounds and section | Slat Z0–10; frame Z−3.2 to 13; 52 mm open gap; nominal grip width 60 mm |
| R2 | Closed solids, section and independent volume | Frame 5407.25774 mm³; sockets open outward |
| R3 | Bounds, section and independent volume | Two linked jaws, 602.83168 mm³ each; lip underside Z16.2; support Z13 |
| R4 | Source and reference geometry | 1.5 mm high grip pads with ramps; target all-edge R0.2 fillet; diagnostic has sharp guide edges |
| R5 | Assembly inventory and source | Four physical components in one model.py; no positive-volume intersections |

### Rollout
1. Build on the draft branch, selecting only this owner.
2. Publish TEST preview and review with the owner.
3. Check printed fit and parameter edits before accepting the design.

### Risks and rollback
The pads have nominal contact without preload. Outward jaw retention remains
open. Fillet success in CadQuery does not prove SolidCraft success. Keep
permanent branches unchanged and revert the draft if needed.
