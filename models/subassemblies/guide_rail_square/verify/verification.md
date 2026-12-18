# Guide Rail Square — Verification specification

The square has a white printed base with two recessed dovetail grooves and a grey printed jaw with two downward male keys. The aluminium reference rail is not a printable part. The two tracks are inclined by 3° to the rail axis. A simple rectangular locator bears on one lip of the underside rail slot. The moving jaw closes on the non-cutting edge.

## Design checks

| Check | Expected value | Method and limit |
| --- | --- | --- |
| Base envelope | 190 × 90 × 16 mm; workpiece datum at Y=0 | CAD bounds ±0.01 mm; datum perpendicular to rail |
| Base grooves | Two through grooves, stations 38 mm apart in X at Y=-45; mouth 12.6 mm at Z=0, floor width 18.96 mm at Z=-5.3 | Inspect end sections, dimensions ±0.01 mm, angle 3° ±0.1° |
| Base volume | 191949.22054 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw envelope | 86 × 64 × 17.25 mm overall; upper block 12 mm thick | CAD bounds ±0.01 mm |
| Jaw keys | 60 mm long, constant nominal width 18 mm at bottom, 12 mm at Z=0 | Inspect section; horizontal clearance 0.3 mm per side; floor clearance 0.3 mm |
| Jaw volume | 75307.50000 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw opening | 20 mm along guide; X -1.046719 mm, Y -19.972591 mm | CAD edited occurrence origin and bounds ±0.01 mm |
| Rail locator | 8 × 60 mm rectangular block; height 4 mm above base | Compare against 8.428 mm opening of catalog slot; no hook or vertical capture |
| Assembly | Three separate closed solids, two printable parts, nominal zero lateral gap | Inspect closed and open models; require no positive-volume interference |
| Persistence | Save and reopen nominal and edited states | Existing CAD verification; same dimensions, placement and solid count |

The expectation files specify independent dimensions, volumes and the assembly edit. Inspect the oblique guides in the top, exploded and individual part views. Physical tests are separate from CAD checks.

## Independent calculation

Base: start with a 190 × 90 × 12 mm plate. Four 2 mm vertical corner chamfers remove 96 mm³. Two through grooves remove a trapezoid each, with widths 12.6 and 18.96 mm over 5.3 mm depth, and effective length 90/cos(3°). Add the rectangular locator volume 8 × 60 × 4 mm³.

Jaw: start with an 86 × 64 × 12 mm block. Four 2 mm corner chamfers remove 96 mm³. Each downward key adds a trapezoid with widths 18 and 11.7 mm over 5.25 mm, extruded for 60 mm. The portion within the jaw is already included in the block volume.

Rail: the existing 600 mm Festool reference contract specifies 268064.22 mm³. The 300 mm context has half that volume. Its section is unchanged.

## Physical verification before use

Measure the actual rail slot, fit both printed parts without tools, and check that the jaw closes without binding. Check square against a trusted square and test removal, axial sliding and lift with the saw disconnected. The rectangular locator is not a captive key. Friction, stiffness and long-term retention are unknown. This accessory is a positioning reference, not a substitute for the regular rail clamps.
