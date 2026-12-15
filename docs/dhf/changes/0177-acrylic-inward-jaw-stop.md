# Change 0177 — Insert the acrylic jaws from inside and retain them

| Field | Value |
|---|---|
| Status | WIP design candidate |
| Author | ChatGPT |
| Decision | Maintainer request, 2026-12-15 |
| Issue | #455 |
| Base | DEV `112b9d725ca2e1ce76f32972611d4a018d4d1202` |
| Dependencies | CBPF S159; Change 0174 vertical X bridge |

## Summary

Open the transverse sockets towards the inside of the frame. Retain each jaw against outward motion with a small lower stop lip. The wood limits inward travel once the assembled clamp is slid over the end of the slat. Keep the existing X bridge and the two other guide variants.

## Problem and behaviour

| Current | Proposed |
|---|---|
| Jaw can withdraw directly outwards | Lower stop lip catches a matching tooth notch |
| Jaw insertion from outside | Insert from inside before installing wood |
| Straight vertical bridge | Unchanged; insert before the jaws |

## Requirements and verification

| ID | Requirement and independent check |
|---|---|
| R1 | Preserve nominal 70.4 mm assembled width, 3 mm bridge, 0.2 mm wood clearance, 0.24 mm Y flank clearance, three teeth and existing all-edge R0.2 finish. Check closure, volume, bounds, seven placements and zero unintended overlap. |
| R2 | Extend sockets to 1 mm inside the deck edge. Retain a 1 mm outer lower lip to Z6.2 and notch teeth to Z6.4, ending 0.2 mm inside the lip. The same relationships follow the side-wall and wood-thickness dimensions. |
| R3 | At nominal and four existing edited configurations, check rounded jaw insertion at offsets −10.1, −8, −6, −4, −2, −1, −0.5, −0.2 and 0 mm with wood and letter absent. Verify complete wood and letter longitudinal envelopes, zero positive-volume intersections (1e-7 mm³). Check complete continuous jaw and bridge sweeps against actual exports before acceptance. |
| R4 | Installed ±0.5 mm X motion must overlap wood or stop, respectively, and +1 mm Z motion must overlap the rail by >0.01 mm³. These are directional checks, not combined-motion locking or force proof. |
| R5 | Retain the existing seven saved edits/reopens and unchanged top and longitudinal side variants. No tolerance changes. |

## Out of scope

Production strength, printed fit, final letter longitudinal locking, a solution for a slat without an accessible end.

## Rollout

1. Check independent rounded geometry and edited states.
2. Implement the existing public sketch cuts and all-edge fillets.
3. Run all three owner variants. Inspect exported actual solids and assembly paths.
4. Publish TEST after the current MFT review permits changing its rolling preview; review before DEV.

## Risks and rollback

The 1 mm lip is a prototype; its print strength remains unknown. End access is required for assembly. Keep the accepted DEV model unchanged until review. Revert the candidate if all-edge rounding or geometric capture fails.

## Initial independent evidence

Five rounded CadQuery 2.8 configurations (nominal, 6 mm wall, R0.15, 0.16 and 0.32 mm flank clearance) passed closure, zero nominal interference between five printed parts and wood, nine sampled inward jaw positions, six sampled bridge positions, full rectangular wood and letter envelopes, and directional capture at ±0.5 mm X and +1 mm Z. Nominal rail/jaw volumes 3268.769188/2392.886040 mm³. Continuous rounded jaw sweep and actual SolidCraft export evidence are not yet established. The earlier unrounded nominal study bounded the full 10.1 mm sweep. The free end of the wood must be accessible [TO CONFIRM].

## DEV integration checkpoint

The maintainer requested DEV integration on 2026-12-15. All three CAD variants passed full CI 49531276098 at 80244cbb6b3c8a83eba039c2cdd0511ab5e14242, including 17 parameter edits, with 107.93 s CAD build and verification and 122.04 s total pipeline. Refresh the branch on DEV a8d0a3cf6c4eb11a0a254717c63d622cbd709169, which includes the accepted MFT seam supports. Preserve all geometry and verification tolerances. The complete continuous rounded insertion sweep, combined-motion capture and physical fit remain open; the model stays WIP/Low. No MAIN promotion.
