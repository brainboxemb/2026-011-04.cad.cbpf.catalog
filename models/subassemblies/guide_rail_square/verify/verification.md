# Guide Rail Square — Verification specification

The square has a white printed base with two rounded dovetail grooves and a grey printed jaw with two matching downward keys. Both plates are 80 mm long and align at both ends in the nominal closed pose. The two constant-section guides run at 3° to the rail. A support-friendly locator spans the entire base length and bears against the inner vertical wall of the existing underside rail slot. The jaw closes on the non-cutting edge.

## Design checks

| Check | Expected value | Method and limit |
| --- | --- | --- |
| Base envelope | 190 × 80 × 19.8 mm; workpiece datum at Y=0 | CAD bounds ±0.01 mm; datum perpendicular to rail |
| Base grooves | Two through grooves, stations 38 mm apart in X at Y=-40; 12.7 mm straight neck, theoretical floor width 17.98 mm at Z=-5.4 | Inspect end sections; dimensions ±0.01 mm, angle 3° ±0.1° |
| Rounded section | R0.6 shoulders, R0.8 feet, R0.5 socket entrance | Inspect profile transitions; nominal design radii |
| Base volume | 146040.50763 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw envelope | 86 × 80 × 17.25 mm overall; upper block 12 mm thick | CAD bounds ±0.01 mm |
| Jaw keys | 74 mm long; 12 mm straight neck to Z=-1, 16.8 mm theoretical foot at Z=-5 | Inspect section; horizontal clearance 0.35 mm per side; floor clearance 0.4 mm |
| Jaw volume | 93146.90912 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw opening | 20 mm along guide; X -1.046719 mm, Y -19.972591 mm | CAD edited occurrence origin and bounds ±0.01 mm |
| Rail locator | 80 mm long; 7.75 mm neck, 9.906 mm bearing section, 7.8 mm height | 0.25 mm loaded-lip clearance, 0.428 mm opposite lip clearance, 45° ramp from Z=2.1 to 4.256, 0.8 mm roof clearance; inner wall X=50.063 before rail shift |
| XY corners | Four 1 mm chamfers on each plate and locator | Inspect plan view; preserve straight central contact faces |
| Transverse ribs | 5 mm height, 5 mm nominal foot, 3 mm finished crest, pitch 15 mm, R1 root and 0.5 mm crest bevel | Five underside recesses in each of four X spans; continuous 7 mm upper web outside the dovetails; preserve full-thickness guide and locator lands |
| Assembly | Three separate closed solids, two printable parts, nominal zero lateral gap | Inspect closed and open models; require no positive-volume interference |
| Persistence | Save and reopen nominal and edited states | Existing CAD verification; same dimensions, placement and solid count |

## Independent calculation

For a polygon corner with turn magnitude t in radians, rounding by radius r changes area by r²(tan(t/2) - t/2). Subtract at convex feet and add at concave shoulders. Here the shoulder turn is atan(0.6) and the foot turn is pi/2 + atan(0.6). The combined correction for both shoulders and feet is -0.9046681211 mm².

The key section below the upper plate is 12 × 5.25 + 0.6 × 4² plus the rounding correction = 71.6953318789 mm². The groove section is 12.7 × 5.4 + 0.6 × 4.4² plus the rounding correction and two entrance reliefs of 0.5² × (1 - pi/4) = 79.3986327972 mm².

Base: (190 × 80 - 2) × 12, minus two grooves each of section area above times 80/cos(3°), plus the three locator section volumes: (80 × 7.75 - 2) × 2.1 + (80 × (7.75 + 9.906)/2 - 2) × 2.156 + (80 × 9.906 - 2) × 3.544 = 5617.60256 mm³. Each rectangular XY outline loses four 0.5 mm² corner triangles.

The rib recess section has area (10 + 11)/2 × 4.5 + (11 + 12)/2 × 0.5 = 53 mm² before two R1 floor corner fillets. With turn angle atan(9), subtract 2 × (tan(atan(9)/2) - atan(9)/2), yielding 52.6700535194 mm². Five recesses in each span, with total X span 8 + 12 + 60 + 31 = 111 mm, remove 29231.87970325 mm³. The recesses open downwards and are mirrored relative to revision 6; their volume is unchanged. The retained longitudinal lands ensure the recesses do not intersect the guides, locator or exterior chamfers. Stiffness is not established by this geometry check.

Jaw: (86 × 80 - 2) × 12 plus two 74 mm keys of section area above. The keys stop slightly short of each plate end to keep the skewed keys within the nominal upper plate.

Rail: half the existing 600 mm Festool reference volume of 268064.22 mm³. Its section is unchanged.

## Physical verification before use

Measure the actual rail slot, fit both printed parts without tools, and check that the jaw closes without binding. Check square against a trusted square and test removal, axial sliding and lift with the saw disconnected. Print base-down on the rib crests, with the 45° shoulder growing towards the inner channel wall. The underside recess roofs require approximately 10 mm bridges; inspect the slicer preview and validate the print before use. Slide the locator into the open end of the rail; verify fit, removal and the printed transition before use. Friction, stiffness and long-term retention are unknown. This accessory is a positioning reference, not a substitute for the regular rail clamps.
