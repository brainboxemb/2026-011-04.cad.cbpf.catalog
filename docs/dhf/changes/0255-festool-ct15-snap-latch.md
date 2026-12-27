# Change 0255 — Replace the screw clamps with spring-loaded snap latches

| Field | Value |
| --- | --- |
| Status | CAD passed; superseded by Change 0256 |
| Decision | Owner requested automatic engagement and manual release, without tightening screws |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `a22e27faf29bb5736701c5c8aa50df8a34c7c943` |
| Dependency | Existing CT 15 reference and mounting plate; CBPF step0159 |

## Summary

The plate must click onto the carrying grip when lowered. Two sliding catches have inclined lead-in faces and flat retaining shoulders. Compression springs push the catches inward; thumb tabs move them outward for release. Keep the existing side supports and elastic cord channels.

## Behaviour and requirements

| ID | Previous design | Required design |
| --- | --- | --- |
| R1 | Tighten two hand screws | Lower the plate; the grip pushes the ramped catches outward and the springs return them under the grip |
| R2 | Loosen screws, lower hooks and slide | Slide the two thumb tabs outward and lift; no screw adjustment |
| R3 | Washers retain the hooks | Fixed guide covers retain the sliding catches and house the springs |
| R4 | Side lips and cord channels | Retain their geometry and keep the release controls clear of the cord |
| R5 | Locked and released CAD states | Show both states, separate catch, cover and plate; no permanent activation |

## Verification

- R1/R2: independently check the nominal grip overlap (8 mm), vertical shoulder clearance (0.5 mm), release travel (12 mm) and released plan clearance (4 mm). Inspect the ramp and the two poses; this is a geometric check, not a spring-force test.
- R3: independently check the guide, stop, thumb opening, spring space and mounting bores. Model springs as separate envelopes until real springs are selected. Check installed positions and body volumes.
- R4: preserve the prior plate perimeter, supports and cord channel geometry; guide covers must not intersect the cord channels.
- R5: build the five named targets and existing reference with full CAD verification in TEST only.

## Out of scope

Hose storage walls, production printing, physical spring selection, load rating and validated fit. The existing grip and internal vacuum geometry remain estimates.

## Rollout

Implement the catches and guide covers, build both positions, then review the geometry and measure the real machine. Verify automatic engagement and deliberate release using a small physical test before committing to the full plate.

## Risks and rollback

Spring preload, friction, tolerances, ramp strength, fatigue, underside clearance and accidental release remain untested. Do not lift the vacuum using the mount. The screw-operated concept remains available in Git history, but is no longer an active target.

## Open questions

- [ ] Actual grip underside shape and room for the catch ramp.
- [ ] Spring diameter, free length, solid length, preload and return force.
- [ ] Guide cover attachment, print orientation, materials and test forces.
- [ ] Whether to link the two release tabs into one control after the initial mechanism is tested.

The focused [CI 52132230131](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52132230131) passed all six CAD targets (9.16 s CAD, 24.95 s build pipeline). The owner requested larger rotating catches and a less filled centre. See [Change 0256](0256-festool-ct15-rotary-latch.md).
