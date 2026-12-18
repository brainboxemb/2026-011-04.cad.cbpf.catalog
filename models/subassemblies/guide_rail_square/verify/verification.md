# Guide Rail Square — Verification specification

The square has a printed base and a printed sliding jaw. The aluminium reference rail is not a printable part. The two tracks are inclined by 3° to the length of the rail. The fixed T-key enters the existing underside rail channel and the moving jaw closes on the non-cutting side.

## Design checks

| Check | Expected value | Method and limit |
| --- | --- | --- |
| Base envelope | 185 × 80 × 13.5 mm; workpiece datum at Y=0 | CAD bounds ±0.01 mm; inspect datum face at 90° to rail |
| Base tracks | 76 mm long, 38 mm apart in X at Y=-40; head 18 mm, neck 8 mm at Z=0, exposed height 5 mm | Inspect both ends of each track; dimensional tolerance 0.01 mm, angle 3° ±0.1° |
| Base volume | 131550.80000 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw envelope | 80 × 48 × 10 mm | CAD bounds ±0.01 mm |
| Jaw volume | 31316.47969 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw opening | 20 mm along guide; X -1.046719 mm, Y -19.972591 mm | CAD edited occurrence origin and bounds ±0.01 mm |
| Fixed rail interface | Stem 7.5 mm, head 11.6 mm, top Z=5.5 mm | Compare section with catalog Festool profile at X=50.063..62.303 mm before rail shift |
| Assembly | Three separate closed solids, two printable parts, nominal zero lateral gap | Inspect closed and open models; require no positive-volume interference |
| Persistence | Save and reopen nominal and edited states | Existing CAD verification; same dimensions, placement and solid count |

The expectation files specify independent dimensions, volumes and the assembly edit. Inspect the oblique track and interface in the top, exploded and part views. Physical tests are separate from CAD checks.

## Independent calculation

Base: start with a 185 × 80 × 8 mm plate. Four 1 mm vertical corner chamfers remove 16 mm³. Two 76 mm trapezoidal tracks add 2 × 76 × (8 + 18) / 2 × 5 mm³ above the plate. The fixed key adds 60 × (7.5 × 2.2 + 11.6 × 3.3) mm³.

Jaw: start with an 80 × 48 × 10 mm block. Four vertical corner chamfers remove 20 mm³. Each through socket removes a trapezoid with widths 9.5 and 19.6 mm and height 5.05 mm, extruded over an effective length 48 / cos(3°). Neither socket intersects the corner chamfers. The nominal vertical gap below the jaw is 0.25 mm.

Rail: the existing 600 mm Festool reference contract specifies 268064.22 mm³. The 300 mm context has half that volume. Its section is unchanged.

## Physical verification before use

Measure the actual rail slot, fit both printed parts without tools, and check that the jaw closes without binding. Check square against a trusted square and test removal, axial sliding and lift with the saw disconnected. Friction, stiffness and long-term retention are unknown. This accessory is a positioning reference, not a substitute for the regular rail clamps.
