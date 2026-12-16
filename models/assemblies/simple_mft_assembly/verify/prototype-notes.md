# Simple MFT prototype — detailed assembly notes

These are provisional engineering details for a concept, not a released manufacturing or purchasing specification. For the public design story see `../page.md`; the independent requirements are in `verification.md`.

## MFT support layout

The 805 × 555 mm worktop and 195 mm right extension form a 1000 mm wide surface.
Two linked 1000 mm rails and two identical 259.5 mm left cross rails support
the underside at Z=0. The long rails start 18 mm to the right of the original
worktop left edge and extend 18 mm beyond the extension. All four support-rail
openings face outward.

Each rail uses the standard length-driven opening pattern. Both left pieces
start at an outside corner and meet at the centre. Each contains five round
holes, three longitudinal slots and two transverse slots. The long rails
have 40 openings each. The two left corners use identical brackets with
12.5 and 62.5 mm fixing stations on both arms. The upper set is rotated
−90° about Z. There is no right cross rail or right corner set.

## Parts for one prototype

| Part | Quantity | Material or dimensions |
| --- | ---: | --- |
| Perforated worktop | 1 | MDF, 805 × 555 × 18 mm |
| Right extension | 1 | MDF, 195 × 555 × 18 mm |
| Long support rail | 2 | Steel, 1000 mm |
| Left cross rail | 2 | Steel, 259.5 mm, identical punch origins |
| Rear fence | 1 | Steel, 1000 mm; 800 mm full height, final 200 mm trimmed to 6 mm |
| Low fence cap | 1 | PETG, 250 mm including 50 mm insertion; double-sided tape |
| Guide rail | 1 | Aluminium, 800 mm |
| Left corner bracket | 2 | PETG |
| Left corner retaining insert | 2 | PETG |
| Straight rail support | 2 | PETG; worktop seam |
| Low fence back support | 1 | PETG; 100 mm wide, 49 mm high, 12 mm web |
| Left rail coupler | 1 | PETG, 120 × 23 × 33 mm |
| Rear fence hook | 3 | PETG, 50 mm wide |
| Sliding stop block | 1 | PETG, 60 mm wide |
| Installed bench dog | 1 | Reusable FlexBenchDog |
| Square nut | 1 | DIN 557 M8, provisional envelope |
| Thumb screw | 1 | M8 × 16, provisional envelope |

The 24 solid parts in the CAD assembly include the two stop fastener
envelopes, but not the other installation fasteners. The cut rail lengths
total 3519 mm, excluding saw kerf and stock needed to align the hole patterns.
Do not cut stock solely by overall length; retain the required standard
opening origins at the outside corners.

### Candidate fastening hardware

These are sizes to check on a physical prototype, not a released purchasing
list. No tightening torque or load rating has been established.

| Location | Candidate hardware |
| --- | --- |
| Left joint, outer stations ±47 mm | 2 × M8 × 20 low-profile button-head bolts, 2 nuts, 4 plain M8 washers |
| Left joint, inner stations ±22 mm | 2 × M6 × 16 low-profile button-head bolts, 2 nuts, 4 plain M6 washers |
| Rear hooks | 3 × M8 × 20 bolts, 3 plain M8 washers, 3 compatible 21 × 14 × 4 mm M8 rail nuts |
| Low fence back support | 2 × M8 × 20 bolts, 2 plain M8 washers, 2 compatible 21 × 14 × 4 mm M8 rail nuts |
| Sliding stop | 1 × M8 × 16 thumb screw and 1 × DIN 557 M8 square nut, flat bearing face towards the rail |

Corner, seam-support and wood-fastening hardware is not finalised.
Check actual head heights, washer thicknesses, thread engagement and tool
access before ordering or fitting all parts.

## Left rail joint

The PETG coupler uses the same support principle as the corner brackets.
A continuous 6 mm foot supports both rails from below, and a 5 mm inboard
wall bears against their steel back webs. The 120 mm bracket spans the
joint, has the same 33 mm total height as the corner brackets and leaves
the C-channel free of plastic.

Print flat on the foot. The four horizontal clearance holes have
45-degree roofs to reduce the need for support. Check the actual slicer
preview before printing.

1. Deburr both cut rail ends and place them on the common support foot.
   Keep the standard hole pattern origins at the outside corners.
2. Fit the four candidate bolts through the original openings and the
   bracket wall with metal washers and nuts. If using 16 mm washers on
   the channel side, feed them in from an open rail end.
3. Align both rail sections against a straightedge before tightening.
   Verify the rail bottom sits on the foot, the back webs touch the wall,
   and any bolt heads remain inside the channel opening.
4. Fit the corner sets after the joint is aligned and the fasteners are
   accessible.

## Removable fence and sliding stop

The 1000 mm steel fence rests on the MDF, with a 96.4 mm left overhang and its outer face flush with the rear table edge. Three PETG hooks retain the rear lip; the front lip
remains available to the sliding stop. The hooks' locating tabs are 14.5 mm
high in a nominal 15 mm opening, leaving 0.5 mm total vertical play.
The central relief lets the lower rail nut bear on steel instead of PETG.

Print each hook on its local X = −25 mm side, and the sliding stop on its cap.
Check the actual slicer preview and printed fit before installation.

1. Feed the three hooks and the loosely assembled stop into the full-height fence from its open left end. Orient the square nut's flat bearing face towards the front
   lip.
2. Insert the three sliding nuts in the rear support rail before restricting
   access to its ends. Locate the hooks at 208.9, 458.9 and 708.9 mm from
   the left end of the fence.
3. Bring the fence and hooks towards the table from behind. Seat the fence
   on the MDF and locate the tabs in the lower rail opening.
4. Attach the hooks loosely, then check fence alignment and stop travel.
   Check the actual square nut bears on the front lip before applying
   clamping force. A chamfered nut may have substantially less bearing
   area than the nominal CAD envelope.

5. Tighten the three hook connections after alignment. Confirm that the
   fence cannot slip along its length under the intended load. The stop
   remains on the 800 mm full-height section and is removed from the left.
   No separate longitudinal restraint is provided in this concept.

This sequence describes the nominal assembly concept. The CAD geometry is
not proof of physical driver access, squareness, resistance to slip or
safe clamping force.

## Low end cap and guide clearance

The last 200 mm of the standard 1000 mm steel rail has a 6 mm height.
The first 800 mm remains 18 mm high. The 250 mm PETG cap extends 50 mm
inside the high profile and covers the low section at a total height of
8 mm. Its 27 mm width matches the front reference face of the steel.
Print top-down on its flat top surface. The 0.3 mm allowance below the
tongue is for double-sided tape. As a prototype, use two 3 mm wide strips
on the flat web along the 200 mm low section, beside the perforations.
Keep the 50 mm insertion tongue free of tape. With the saw guide removed,
the geometric insertion study permits a 0.15 mm lifted approach before
seating the cap. This small clearance does not establish a practical
bonding process or adhesive strength. Check actual compressed tape
thickness, cut-edge burrs, print fit and the tape application sequence.

The 184.2 mm guide overlaps the low section. The shoulder starts 20.8 mm
before the left guide edge. Steel and cap finish 5 mm before the modeled
right guide edge, rather than extending beyond it. This setback is a
provisional design value, not a measured blade clearance. The guide is shown raised
8.5 mm above the worktop, with 0.5 mm nominal vertical clearance.
The supporting workpiece is not modeled. A guide at table height
cannot pass over the cap. **Do not cut across the cap or remaining
steel rail.** Actual blade clearance and workpiece support must be
checked with the intended saw and guide.

## Prototype checks before use

- Measure the rail depth and height, the actual support foot and the rear
  hook registers. Their 0.5 mm nominal play is not a guaranteed print fit.
- Confirm both rails sit flat on the coupler foot and against its wall; measure the
  joint step and rail straightness before and after tightening.
- Confirm the square nut is captive, runs freely when released and contacts
  the lip on a flat face. Check that the screw engages without bottoming.
- Check every fastener for access, adequate thread engagement and seating.
- Check the fence cannot slide longitudinally relative to the three hooks. The lower rail fixings must also resist slip under the intended load. Do not rely on the nominal right setback as a substitute for verified retention and blade clearance.
- Measure fence squareness, deflection, slip and repeatability under the
  intended loads. Recheck the PETG joint and hooks after sustained preload.
- Do not use the prototype as a safety-critical machine restraint until
  its physical performance and attachment method have been established.

## Low fence back support

The external plate fits on the rear support rail, in the same orientation as the three tall hooks. Its 100 mm width backs the low steel fence; its top finishes at the 6 mm steel cut height rather than covering the cap. The 12 mm web has two M8 clearance holes spaced 50 mm apart. Three locating ridge segments leave two 24 mm sliding-nut corridors. Print on the broad outside face. The proposed M8 × 20 bolts use 16 mm outside-diameter washers, 1.4–1.8 mm thick. Simplified CAD envelopes leave 0.95–1.35 mm beyond each nominal nut and clear an outward driver envelope; actual thread engagement and tool use remain untested. Check actual bolts, washers, sliding nuts, driver access, print fit and the rear contact before use. This is not a longitudinal stop. No metal hardware is modeled at the new bracket; actual blade envelope and retention remain open.
