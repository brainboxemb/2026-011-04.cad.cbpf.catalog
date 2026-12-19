# Change 0177 — Insert the acrylic jaws from inside and retain them

| Field | Value |
| --- | --- |
| Status | Accepted WIP on DEV; later parked |

## Objective

Allow jaw insertion from inside while limiting outward withdrawal in the installed vertical clamp.

## Previous situation and problem

Previous jaws could withdraw outwards; inside insertion can use the installed wood as a travel limit.

## Implemented changes

Opened transverse sockets inward, added 1 mm lower stop lips and matching tooth notches; retained vertical bridge and two other variants, original dimensions and limits.

## Verification method

Five independent rounded configurations, sampled inward insertion, full wood/letter envelopes, directional capture and nominal overlap; full three-variant SolidCraft and saved edits.

## Verification results

Independent nominal rail/jaw volumes 3268.769188/2392.886040 mm³; nine sampled jaw and six bridge positions clear, ±0.5 mm X and +1 mm Z directional stops pass. Full 49531276098 passed 3 variants and 17 edits (107.93 s CAD / 122.04 s pipeline). Refreshed exact #487 CI 49533163722 and permanent DEV passed.

## Deviations and limitations

Continuous rounded insertion sweep, combined-motion capture and physical strength/fit unproven; slat end must be accessible. No final letter longitudinal lock.

## Conclusion and acceptance

Accepted via #487 at 953410c87d84f4149cab4e26a4ed48eadb77fa9d, WIP/Low.

## Remaining work

Later 0179 disables ordinary processing; retain source and independent results for future development.

## Evidence

Historical runs: [49531276098](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49531276098), [49533163722](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49533163722), [49533719962](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49533719962), [49533735250](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/actions/runs/49533735250).

The [original change record](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/7abf4b3fa3f2c64b70378abcccb0f6e6a5fb5069/docs/dhf/changes/0177-acrylic-inward-jaw-stop.md) preserves all initial and revised requirements, owner decisions, detailed measurements, rejected alternatives and chronology. No historical tests were rerun.

## Original acceptance contract

The following initial conditions are historical, not new implementation instructions. Later accepted decisions supersede these where identified above; the immutable record retains every subsequent condition.

| Field | Value |
|---|---|
| Status | Original proposal; see review above for actual acceptance |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #455 |
| Base | DEV `112b9d725ca2e1ce76f32972611d4a018d4d1202` |
| Dependencies | CBPF S159; Change 0174 vertical X bridge |

### Summary

Open the transverse sockets towards the inside of the frame. Retain each jaw against outward motion with a small lower stop lip. The wood limits inward travel once the assembled clamp is slid over the end of the slat. Keep the existing X bridge and the two other guide variants.

### Problem and behaviour

| Current | Proposed |
|---|---|
| Jaw can withdraw directly outwards | Lower stop lip catches a matching tooth notch |
| Jaw insertion from outside | Insert from inside before installing wood |
| Straight vertical bridge | Unchanged; insert before the jaws |

### Requirements and verification

| ID | Requirement and independent check |
|---|---|
| R1 | Preserve nominal 70.4 mm assembled width, 3 mm bridge, 0.2 mm wood clearance, 0.24 mm Y flank clearance, three teeth and existing all-edge R0.2 finish. Check closure, volume, bounds, seven placements and zero unintended overlap. |
| R2 | Extend sockets to 1 mm inside the deck edge. Retain a 1 mm outer lower lip to Z6.2 and notch teeth to Z6.4, ending 0.2 mm inside the lip. The same relationships follow the side-wall and wood-thickness dimensions. |
| R3 | At nominal and four existing edited configurations, check rounded jaw insertion at offsets −10.1, −8, −6, −4, −2, −1, −0.5, −0.2 and 0 mm with wood and letter absent. Verify complete wood and letter longitudinal envelopes, zero positive-volume intersections (1e-7 mm³). Check complete continuous jaw and bridge sweeps against actual exports before acceptance. |
| R4 | Installed ±0.5 mm X motion must overlap wood or stop, respectively, and +1 mm Z motion must overlap the rail by >0.01 mm³. These are directional checks, not combined-motion locking or force proof. |
| R5 | Retain the existing seven saved edits/reopens and unchanged top and longitudinal side variants. No tolerance changes. |

### Out of scope

Production strength, printed fit, final letter longitudinal locking, a solution for a slat without an accessible end.

### Rollout

1. Check independent rounded geometry and edited states.
2. Implement the existing public sketch cuts and all-edge fillets.
3. Run all three owner variants. Inspect exported actual solids and assembly paths.
4. Publish TEST after the current MFT review permits changing its rolling preview; review before DEV.

### Risks and rollback

The 1 mm lip is a prototype; its print strength remains unknown. End access is required for assembly. Keep the accepted DEV model unchanged until review. Revert the candidate if all-edge rounding or geometric capture fails.
