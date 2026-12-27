# Change 0257 — Open perimeter frame with outer handle-rim latches

| Field | Value |
| --- | --- |
| Status | CAD passed; superseded by Change 0258 |
| Decision | Owner rejected the filled plate and clamps on the middle grip |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `14cb12fb4a9ad040da55b93f0d8a3664d07c00ab` |
| Dependency | Existing CT 15 reference; CBPF step0159 |

## Requirements

- R1: Replace the plate with a perimeter frame and one large opening. No crossbars over the middle of the lid or central carrying grip. Local arms may reach the outer handle rim only.
- R2: Retain the side locating lips and two elastic cord routes. Keep the existing green lid release unobstructed in plan.
- R3: Both latch toes must engage the underside of the outer rim of the handle opening, not the central grip. In the released position they must clear that rim. The central grip must remain untouched throughout the motion.
- R4: Use wide lifting levers and metal pivot envelopes, without separate pull pins. Locate each pivot outside its retaining toe so the nominal downward reaction on the toe tends to close the lever against its stop.
- R5: Show the locked/released mount, open frame and individual jaw/axle. Do not activate permanent builds.

## Design

The 415 × 290 mm trial frame has a single 365 × 250 mm opening. Two short arms from opposite rails terminate outside the two finger openings. The front arm is at X=-100 and the rear arm at X=0, leaving the original green latch and cord routes clear in nominal plan. Each jaw passes just inside the outer edge of one finger opening and turns outward under the lid material, away from the central grip. Raising the lever swings the toe inward and clear of the rim. A rigid stop limits the closed position.

The supplied images of the Thingiverse latch show a broad rounded lever with a circular hub and reinforced back. They are visual inspiration only; its mating geometry and locking action are not established from the images. The present trial is an independent pivoting jaw, not a reconstruction of the reference latch or a qualified eccentric clamp. The actual rim cross-section, underside access and clamping preload are unknown.

## Verification

- Verify the frame and latch body bounds and volumes independently, then build five targets plus the unchanged vacuum.
- Verify that the central grip is not the contact surface. Calculate the jaw sweep against the nominal reference section at 0.1 degree increments from 0 to 35 degrees. This is a sampled 2D check, not a full native collision test.
- Review top and underside views in both poses. Check the original latch and cord path remain free in plan.
- Confirm actual fit and lever retention with a physical prototype before manufacturing the full frame. The 1.5 mm nominal shoulder gap is intentional for the trial; an eccentric, elastic pad or adjustable contact and a closed-position detent must still be developed. Do not use the frame for lifting the vacuum.

## Rollback

The previous screw, spring slider and central-grip rotary concepts are retained in Git history, not as active catalog variants.

The owner requested an in-plane low-profile T-Loc mechanism instead of a flip-up hinge. See [Change 0258](0258-festool-ct15-recessed-rotary-interlock.md). Previous [CI 52138125841](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52138125841) passed six targets.
