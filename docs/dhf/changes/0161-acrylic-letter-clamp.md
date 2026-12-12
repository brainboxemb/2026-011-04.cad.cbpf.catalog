# 0161 — Review a flat acrylic letter clamp

| Field | Value |
|---|---|
| Status | Draft base clip only; revised after owner feedback |
| Author | ChatGPT |
| Decision | Owner review pending |
| Issue | #455 |
| Base | DEV, CBPF S146 |
| Dependencies | CBPF dddcf95ac88626672de7df427291d2bd9f04e147; SolidCraft 0.61.0 |

## Summary
First review the standalone clip fitted from above. No part may pass beneath the wood. The later acrylic letter must have the same 60 mm nominal width as the wood.

## Problem
The owner needs removable acrylic lettering without fastening directly through the letter.

## Behaviour
| Current | Intended |
|---|---|
| No model | Inverted U clip with a central opening; later add the sliding jaws |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Fit nominal 60 x 10 mm wood from above; no geometry below its underside. |
| R2 | The standalone base must have a central opening and remain a single connected solid. |
| R3 | The later flat acrylic letter must match the wood width; defer jaw design. |

## Out of scope
Dovetails, jaws, acrylic geometry, production retention force, print compensation, permanent integration and other models.

## Verification
| ID | Method | Expected |
|---|---|---|
| R1 | Measure section | 60 mm internal width; legs stop at Z2 mm; underside of wood at Z0 mm |
| R2 | Inspect assembled section and interference | 48 x 12 mm opening; one closed solid; volume 3192 mm³ |
| R3 | Review recorded requirement | 60 mm nominal acrylic width; no acrylic or jaws in this first model |

## Rollout
1. Author model using pinned public sketch, extrusion and assembly API.
2. Build only the new owner on the draft branch and request TEST preview.
3. Review physical geometry with owner before production checks and integration.

## Risks and rollback
Fit and retention remain unknown until a printed fit test. The nominal internal width is 60 mm; no interference or clearance is assumed. Keep permanent branches unchanged; close or revise the draft if rejected.

## Open questions
- [ ] Owner: actual letter thickness and edge shape; nominal width equals wood width.
- [ ] Owner: clamp length, required retention and print material.
- [ ] Confirm CAD measurements and physical fit.

API contracts read: Path2D, Sketch.extrude, Plane, component, assembly, occurrence placement, parameters and Box; executable path_mixed, assembly_decorator and component_parameter_model examples. All at S146.
