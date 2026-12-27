# Change 0259 — Isolate and lower the rotary latch

| Field | Value |
| --- | --- |
| Status | CAD passed; rejected by owner; superseded by Change 0260 |
| Decision | Owner rejected the previous mechanism as incomprehensible |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `c5968f63192a70eb36a7d9dc79a6939f16a97083` |

## Requirements

- R1: Show one latch on a small, clearly identified section of the outer handle rim. Do not use the full frame to obscure the operating parts.
- R2: The broad orange lower tongue rotates horizontally under the outer rim; the central carrying grip remains untouched.
- R3: A separate broad T-Loc-inspired rotary paddle prevents the orange control rotating back. Show locked, unlocked and released states.
- R4: Lower both control surfaces to the nominal handle-surround height. No raised towers, and no small miniature controls in a broad blue pocket.
- R5: Show the actual lower tongue and shaft from beneath and in an exploded view. Use the same geometry in all states.

## Design

A 68 mm wide stepped carrier drops into the finger opening. A 30 mm round orange knob operates a 40 mm long retaining tongue. The 36 × 26 mm green paddle engages its swept notch. Recessed fastener envelopes illustrate the intended axial assembly. This is a new, independent test mechanism, not a replica of the Systainer hardware. The previous full-frame design is preserved in Git history but is no longer an active review target. The original open perimeter requirement is unchanged and will be addressed when the mechanism is accepted.

## Verification

The model-local verification specification records independent dimensions, volumes, sampled motion checks, and physical limitations. Build the four study poses and the unchanged CT 15 reference. Review the underside and exploded images, not just the overall top view.

## Open work

Actual rim and grip measurements, real underside access, positive retention of the green paddle, end stops, preload, and validated hardware remain open. No print or load qualification. Do not merge as a finished accessory.

The owner requested a recognisable Systainer lock shape and vertical rotation rather than the horizontal paddle. See [Change 0260](0260-festool-ct15-vertical-t-loc.md). The earlier study passed five native CAD targets in CI 52141238619.
