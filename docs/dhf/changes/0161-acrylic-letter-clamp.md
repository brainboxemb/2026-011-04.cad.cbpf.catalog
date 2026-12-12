# 0161 — Review a flat acrylic letter clamp

| Field | Value |
|---|---|
| Status | Draft design |
| Author | ChatGPT |
| Decision | Owner review pending |
| Issue | #455 |
| Base | DEV, CBPF S146 |
| Dependencies | CBPF dddcf95ac88626672de7df427291d2bd9f04e147; SolidCraft 0.61.0 |

## Summary
Add a three-part clamp to hold acrylic flat on a wooden slat. Publish a first CAD design for review before accepting the fit.

## Problem
The owner needs removable acrylic lettering without fastening directly through the letter.

## Behaviour
| Current | Intended |
|---|---|
| No model | Open U bracket and two sliding jaws with a flat acrylic fit witness |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Fit nominal 60 x 10 mm wood with 0.2 mm clearance per side. |
| R2 | Two separate jaws slide along dovetail channels parallel to the slat. |
| R3 | Hold a flat 3 mm acrylic witness between opposing lips. |

## Out of scope
Production retention force, print compensation, permanent integration and other models.

## Verification
| ID | Method | Expected |
|---|---|---|
| R1 | Measure section | 60.4 mm internal width; 10 mm wood thickness; open top centre |
| R2 | Inspect assembled section and interference | Separate components; 0.2 mm nominal clearance per horizontal rail flank; no positive-volume overlap |
| R3 | Measure slot and witness | 3.2 mm slot, 3 mm witness, parallel to XY |

## Rollout
1. Author model using pinned public sketch, extrusion and assembly API.
2. Build only the new owner on the draft branch and request TEST preview.
3. Review physical geometry with owner before production checks and integration.

## Risks and rollback
Sliding friction and retention remain unknown until a printed fit test. Keep permanent branches unchanged; close or revise the draft if rejected.

## Open questions
- [ ] Owner: actual letter thickness and edge shape.
- [ ] Owner: clamp length, required retention and print material.
- [ ] Confirm CAD measurements and physical fit.

API contracts read: Path2D, Sketch.extrude, Plane, component, assembly, occurrence placement, parameters and Box; executable path_mixed, assembly_decorator and component_parameter_model examples. All at S146.
