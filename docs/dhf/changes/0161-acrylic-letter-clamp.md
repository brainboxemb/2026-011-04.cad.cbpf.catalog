# 0161 — Review a flat acrylic letter clamp

| Field | Value |
|---|---|
| Status | Draft frame and jaws; revised after owner feedback |
| Author | ChatGPT |
| Decision | Owner review pending |
| Issue | #455 |
| Base | DEV, CBPF S146 |
| Dependencies | CBPF dddcf95ac88626672de7df427291d2bd9f04e147; SolidCraft 0.61.0 |

## Summary
The owner accepted the direction of the standalone top clip. Add two removable jaws inside the frame that rise above it to retain a flat 60 mm wide acrylic letter.

## Problem
The owner needs removable acrylic lettering without fastening directly through the letter.

## Behaviour
| Current | Intended |
|---|---|
| No model | Inverted U clip with a central opening and two drop-in dovetail jaws |

## Requirements
| ID | Requirement |
|---|---|
| R1 | Fit nominal 60 x 10 mm wood from above; no geometry below its underside. |
| R2 | The standalone base must have a central opening and remain a single connected solid. |
| R3 | Two separate jaws must form an upward-facing U with a 60.4 mm opening and a 3.2 mm high acrylic slot. |

## Out of scope
Positive vertical locking, actual letter outline, production retention force, print compensation, permanent integration and other models.

## Verification
| ID | Method | Expected |
|---|---|---|
| R1 | Measure section | 60 mm internal width; legs stop at Z2 mm; underside of wood at Z0 mm |
| R2 | Inspect assembled section and interference | 48 x 12 mm opening plus two dovetail recesses; one closed solid; volume 3026.4 mm³ |
| R3 | Measure jaw assembly | Two separate jaws; 60.4 mm edge opening; 3.2 mm slot; each jaw 477.696 mm³ |

## Rollout
1. Author model using pinned public sketch, extrusion and assembly API.
2. Build only the new owner on the draft branch and request TEST preview.
3. Review physical geometry with owner before production checks and integration.

## Risks and rollback
Fit and retention remain unknown until a printed fit test. The vertically inserted dovetail does not prevent upward withdrawal. The nominal internal width is 60 mm; no interference or clearance is assumed. Keep permanent branches unchanged; close or revise the draft if rejected.

## Open questions
- [ ] Owner: actual letter thickness and edge shape; nominal width equals wood width.
- [ ] Owner: clamp length, required retention and print material.
- [ ] Confirm CAD measurements and physical fit.

API contracts read: Path2D, Sketch.extrude, Plane, component, assembly, occurrence placement, parameters and Box; executable path_mixed, assembly_decorator and component_parameter_model examples. All at S146.
