# 0163 — Review a flat acrylic letter clamp

| Field | Value |
|---|---|
| Status | Draft double dovetail and rounding revision |
| Author | ChatGPT |
| Decision | Owner review pending |
| Issue | #455 |
| Base | DEV d09fd1c5; CBPF S146 |
| Dependencies | CBPF dddcf95ac88626672de7df427291d2bd9f04e147; SolidCraft 0.61.0 |

## Summary
Use a top-mounted frame and two jaws with double dovetails in XY and Z.
Extend each guide through the outer side. Keep all geometry in one model.py.

## Problem
The previous vertical keys could lift out. Material across the outer end of
the pocket prevented horizontal installation.

## Behaviour
| Previous | Intended |
|---|---|
| Drop-in XY dovetail | Side-inserted key with a wider foot and outward flare |
| Pocket stops inside side rail | Pocket reaches through the outside edge |
| Three modeling files | One model.py containing all components |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Fit 60 x 10 mm wood from above; no geometry below its underside. |
| R2 | Provide a connected open frame with two guides through its outside edges. |
| R3 | Wider foot must resist upward withdrawal while allowing insertion from outside. |
| R4 | Opposing jaws must hold flat 60 mm wide acrylic with a nominal 3.2 mm slot. |
| R5 | All CAD geometry must reside in one Python file. |

## Out of scope
Actual letter outline, print compensation, outward retention, permanent integration.

## Verification
| ID | Method | Expected |
|---|---|---|
| R1 | Bounds and section | Frame bottom Z2; 60 mm nominal inside width |
| R2 | CAD bounds and volume | Connected frame; 2697.9 mm³; open guide path |
| R3 | Section and interference review | 1.5 mm lower flare per side; 0.2 mm horizontal clearance at equal Z; each jaw 675.02 mm³ |
| R4 | Section measurement | 60.4 mm edge spacing; 3.2 mm slot |
| R5 | Source review | One modeling entrypoint, model.py |

## Rollout
1. Build the single model on the draft branch.
2. Publish TEST preview and review with the owner.
3. Check physical fit before accepting the design.

## Risks and rollback
The jaw can slide outward until an additional retention feature is provided.
The chosen side-insertion path removes material above the wood locally; the
crossbars remain. No production fit is claimed. Revert this draft revision if
the geometry is rejected.

## Open questions
- [ ] Owner: confirm insertion direction and extent of upper material removal.
- [ ] Owner: actual acrylic thickness and required outward retention.
- [ ] Confirm CAD measurements and physical fit.

API contracts: Path2D, Sketch.extrude, Plane, component, assembly, occurrence
placement and Loft (two parallel principal-plane sketches with signed offset).
Read the S146 loft example and HUB75 seam loft join test. This exact tapered
polygon section cut and join remain to be tested.

## Current revision
Owner requested removal of the lower blue support ledge, addition of the wooden slat, small grip features on the vertical legs, and small fillets on all clamp edges. Renumber this unmerged change from 0161 to 0163 because DEV has assigned 0161 and 0162 to TEST publication work. Retain the prior draft in branch history.
