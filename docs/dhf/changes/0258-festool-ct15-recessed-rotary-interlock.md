# Change 0258 — Recessed rotary retaining dog and T-Loc-inspired interlock

| Field | Value |
| --- | --- |
| Status | CAD passed; rejected by owner; superseded by Change 0259 |
| Decision | Owner requested a part that rotates under the outer handle rim, secured with a low-profile T-Loc |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `d962ae052010871ab7e96e40a8447b8a79478202` |
| Dependency | Existing CT 15 reference; CBPF step0159 |

## Requirements

- R1: Rotate the lower retaining dog in the horizontal plane by 90 degrees. Engage only the outer rim of the handle opening; keep the central grip free.
- R2: Use a separate, recessed rotary lock that enters a notch in the dog actuator and prevents it from rotating back. No flip-up levers or raised bearing towers.
- R3: Show closed, interlock open with dog still engaged, and fully released states. Prevent closing the interlock when the dog is fully released.
- R4: Retain the open perimeter frame, side lips and original elastic paths. Local arms may reach the two latch stations but must not cross the central grip.
- R5: Show the underside without the vacuum, and the individual frame, lower dog, actuator and interlock. Keep the candidate out of permanent builds.

## Design

The flat dog has its own vertical shaft and keyed actuator. The secondary T-Loc-inspired paddle rotates in a separate plane-parallel recess. Its tongue enters the actuator notch in the closed position. A fixed stop blocks rotation in the opposite direction. Both controls finish flush with the frame top. The design is independent of the original Systainer hardware; the supplied pictures and EP2313321B1 establish the in-plane rotary principle, not the dimensions.

The current dog captures the rim with a nominal vertical gap, not clamping preload. A captive axle/fastener and the secondary paddle's spring detent still need engineering. Two detent-seat positions and a plunger bore are included to make this work visible. Do not treat this as a secure production latch.

## Verification

- Independent bounds/volumes for each body and all poses.
- Sample the in-plane actuator and secondary paddle geometry at 0.1-degree increments. Check correct sequencing, interference when an attempt is made to close the interlock in the fully released pose, and the fixed stop.
- Check lower dog insertion/retention analytically against the nominal opening. The real underside ribs and rim profile are not modeled.
- Inspect top and underside renders; no physical strength, spring behavior, preload or axial retention claim.

## Rollback

Change 0257 is retained in Git history, not as an active hinge variant. The vacuum reference remains unchanged.

The owner rejected the visual and mechanical clarity of this design. See [Change 0259](0259-festool-ct15-latch-study.md). The full frame and its previous controls remain in Git history.
