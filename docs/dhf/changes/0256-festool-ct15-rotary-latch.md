# Change 0256 — Wide rotating handle latches

| Field | Value |
| --- | --- |
| Status | CAD passed; superseded by Change 0257 |
| Decision | Owner requested larger, less fragile latches near the handle ends, a more open middle, and a rotating release lever |
| Issue | [#672](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/issues/672) |
| Base | `b80d4a569e4452c6f462ebb1400d0c2535276602` |
| Dependency | Existing CT 15 reference; CBPF step0159 |

## Summary

Replace the small spring sliders with two wide pivoting jaws near the ends of the carrying grip. Each lever rotates upward to release its jaw. The new plate leaves an opening between the latches and retains the side lips and cord channels. A transverse locking pin prevents the lever from opening under load; the first trial uses positive capture rather than adjustable clamping pressure.

## Behaviour and requirements

| ID | Before | Trial design |
| --- | --- | --- |
| R1 | Two 18 mm wide sliding stems | Two 36 mm wide pivoting jaws near opposite grip ends; flat retaining shoulder |
| R2 | Two small release tabs | Lift each lever 40 degrees after withdrawing its locking pin |
| R3 | Spring sliders | Fixed bearing cheeks, metal pivot and separate positive locking pin |
| R4 | Mostly filled centre of plate | Open centre between the two stations; keep side supports and cord routes |
| R5 | Locked and released views | Show both poses and individual parts; retain existing owner and parked status |

## Verification

- R1/R2: independently check the nominal 8 mm shoulder overlap, 0.5 mm vertical clearance and 40 degree opening rotation. Check the rotated jaw bounds and the intended swept clearance in the simplified opening.
- R3: independently check the two bearing cheeks, pivot and transverse pin bores, jaw thickness and pin positions. A positive pin is needed because an upward pull can produce an opening moment. Pin retention and strength remain physical tests.
- R4: independently check plate area and volume, unchanged cord channel positions and side lip bounds. Provide top and underside views.
- R5: build the focused TEST targets, including the unchanged vacuum reference. No permanent activation.

## Out of scope

Production spring or pin selection, final detent or over-centre geometry, clamping preload, strength qualification, actual fit, hose storage walls and manufacturing segmentation. No change to the vacuum reference.

## Reference

The owner supplied https://www.thingiverse.com/thing:6534132 as an example of a latch. The listing could not be retrieved; its actual geometry and license were not inspected. No third-party model is imported. This trial is based on the owner's written description, not a reconstruction of that file.

## Risks and open questions

The real handle and internal space remain unmeasured. The pivoting jaws extend downward during release. Check the real clearance, contact shape and pin strength. A spring-loaded captive pin, lever detent or over-centre linkage may be preferable after reviewing the trial. Do not lift the vacuum using the mount. The previous slider remains available in Git history.

[CI 52136174540](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/52136174540) passed. The owner rejected the remaining internal plate and contact with the central grip. See [Change 0257](0257-festool-ct15-open-frame.md).
