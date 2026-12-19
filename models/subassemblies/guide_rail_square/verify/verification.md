# Guide Rail Square — Verification specification

The square has a white printed base with two rounded dovetail grooves and a grey printed jaw with two matching downward keys. Both plates are 80 mm long and align at both ends in the nominal closed pose. The two constant-section guides run at 3° to the rail. A support-friendly locator spans the entire base length and bears against the inner vertical wall of the existing underside rail slot. The jaw closes on the non-cutting edge. The assembly uses the existing Festool CAD profile as a dimensional reference for Festool/Makita-style rails; neither brand's physical fit has been verified.

## Design checks

| Check | Expected value | Method and limit |
| --- | --- | --- |
| Base envelope | 190 × 80 × 19.8 mm; workpiece datum at Y=0 | CAD bounds ±0.01 mm; datum perpendicular to rail |
| Base grooves | Two through grooves, stations 38 mm apart in X at Y=-40; 12.7 mm straight neck, theoretical floor width 17.98 mm at Z=-5.4 | Inspect end sections; dimensions ±0.01 mm, angle 3° ±0.1° |
| Rounded section | R0.6 shoulders, R0.8 feet, R0.5 socket entrance | Inspect profile transitions; nominal design radii |
| Base volume | 155902.34349 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw envelope | 86 × 80 × 17.25 mm overall; upper block 12 mm thick | CAD bounds ±0.01 mm |
| Jaw keys | 74 mm along Y, end faces parallel to plate edges at Y=-77 and -3; 1.5 mm × 45° foot lead-ins; 12 mm straight neck to Z=-1, 16.8 mm theoretical foot at Z=-5 | Inspect section and end faces; horizontal clearance 0.35 mm per side; floor clearance 0.4 mm |
| Jaw volume | 88064.40626 mm³ | CAD solid ±0.05 mm³ against calculation below |
| Jaw opening | 20 mm along guide; X -1.046719 mm, Y -19.972591 mm | CAD edited occurrence origin and bounds ±0.01 mm |
| Rail locator | 80 mm long; 7.75 mm neck, 9.906 mm bearing section, 7.8 mm height | 0.25 mm loaded-lip clearance, 0.428 mm opposite lip clearance, 45° ramp from Z=2.1 to 4.256, 0.8 mm roof clearance; inner wall X=50.063 before rail shift |
| XY corners | Four 1 mm chamfers on each plate and locator | Inspect plan view; preserve straight central contact faces |
| Reinforcement | Both plates: 5 mm height, 5 mm nominal foot, 3 mm crest, pitch 10 mm, R1 root, 0.5 mm crest bevel | Underside of both plates only; seven recesses per span, six internal transverse ribs and two end walls, crossed diagonal ribs in each plate's central span; preserve 7 mm upper web and full-depth functional lands |
| Assembly | Three separate closed solids, two printable parts, nominal zero lateral gap | Inspect the same assembly in both configurations; require no positive-volume interference |
| Persistence | Save and reopen nominal and edited states | Existing CAD verification; same dimensions, placement and solid count |

The single saved assembly starts in Closed (0 mm). Open selects 20 mm travel. Both positions and the return to nominal are checked by the existing saved-model edit contract. The additional open.png image is captured from the named Open configuration; the renderer restores Closed before continuing.

## Independent calculation

For a polygon corner with turn magnitude t in radians, rounding by radius r changes area by r²(tan(t/2) - t/2). Subtract at convex feet and add at concave shoulders. Here the shoulder turn is atan(0.6) and the foot turn is pi/2 + atan(0.6). The combined correction for both shoulders and feet is -0.9046681211 mm².

The key section below the upper plate is 12 × 5.25 + 0.6 × 4² plus the rounding correction = 71.6953318789 mm². The groove section is 12.7 × 5.4 + 0.6 × 4.4² plus the rounding correction and two entrance reliefs of 0.5² × (1 - pi/4) = 79.3986327972 mm².

Base: (190 × 80 - 2) × 12, minus two grooves each of section area above times 80/cos(3°), plus the three locator section volumes: (80 × 7.75 - 2) × 2.1 + (80 × (7.75 + 9.906)/2 - 2) × 2.156 + (80 × 9.906 - 2) × 3.544 = 5617.60256 mm³. Each rectangular XY outline loses four 0.5 mm² corner triangles.

The rib recess is 5 mm wide at its theoretical root, 6 mm at height 4.5 mm and 7 mm at the crest. Let h be the height above the web towards the open face. The right half-width p(h) is 2.5+h/9 from the root tangent to h=4.5, then 3+(h-4.5). For 0≤h<1-1/sqrt(82), R1 rounding gives p(h)=2.5-tan(atan(9)/2)+sqrt(1-(h-1)^2). The diagonal rib half-width is 5-p(h), measured normal to its centre line. The crossing strips are counted as a union, not twice.

For each h, form seven rectangles per X span with Y centres -70,-60,...,-10 and half-width p(h). Subtract the union of two finite diagonal strips in the relevant span, centred on lines joining (left,-76) to (right,-4) and (left,-4) to (right,-76). Integrate the remaining area from h=0 to 5. Independent planar polygon intersection and numerical quadrature yield 19370.0438433 mm³ removed from the base (four spans; crossed ribs in -14..46) and 5028.4434337 mm³ from the jaw (three spans -81.75..-75, -55..-37, -17..-7.75; crossed ribs in -55..-37). Base before recesses: 175272.3873291 mm³; jaw before recesses: (86 × 80 - 2) × 12 plus two 74 mm keys = 93146.9091181 mm³. The cuts do not intersect the guides, key roots or rail locator. The jaw retains two 20 mm wide full-depth key lands and an uninterrupted top surface. The resulting volumes are 155902.3434858 and 88118.4656844 mm³ respectively before the key end revision. Square end faces increase each key's axial length from 74 mm to 74/cos(3°) mm. The two 1.5 mm foot bevels per key remove 34.310629367 mm³, evaluated by integrating the rounded section width over the bevel depth. The final jaw volume is 88064.4062643 mm³. Stiffness is not established by this check.

Rail: half the existing 600 mm Festool reference volume of 268064.22 mm³. Its section is unchanged.

## Physical verification before use

Measure the actual rail slot, fit both printed parts without tools, and check that the jaw closes without binding. Check square against a trusted square and test removal, axial sliding and lift with the saw disconnected. Print base-down on the rib crests, with the 45° shoulder growing towards the inner channel wall. Print the jaw with its flat top on the bed and its ribs and keys growing upwards. The base recess pattern has a theoretical 5 mm roof span before root rounding. Inspect actual base bridge paths, jaw key shoulder overhangs and bed adhesion in the slicer. Do not rely on ordinary sparse infill to replace the explicit ribs. Slide the locator into the open end of the rail; verify fit, removal and the printed transition before use. Friction, stiffness and long-term retention are unknown. This accessory is a positioning reference, not a substitute for the regular rail clamps.
