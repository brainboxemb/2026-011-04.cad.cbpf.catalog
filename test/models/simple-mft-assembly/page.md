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
| Rear fence | 1 | Steel, 700 mm |
| Guide rail | 1 | Aluminium, 800 mm |
| Left corner bracket | 2 | PETG |
| Left corner retaining insert | 2 | PETG |
| Worktop seam support | 2 | PETG |
| Left rail coupler | 1 | PETG, 120 × 24 × 12 mm |
| Rear fence hook | 3 | PETG, 50 mm wide |
| Sliding stop block | 1 | PETG, 60 mm wide |
| Installed bench dog | 1 | Reusable FlexBenchDog |
| Square nut | 1 | DIN 557 M8, provisional envelope |
| Thumb screw | 1 | M8 × 16, provisional envelope |

The 22 solid parts in the CAD assembly include the two stop fastener
envelopes, but not the other installation fasteners. The cut rail lengths
total 3219 mm, excluding saw kerf and stock needed to align the hole patterns.
Do not cut stock solely by overall length; retain the required standard
opening origins at the outside corners.

### Candidate fastening hardware

These are sizes to check on a physical prototype, not a released purchasing
list. No tightening torque or load rating has been established.

| Location | Candidate hardware |
| --- | --- |
| Left joint, outer stations ±47 mm | 2 × M8 × 25 low-profile button-head bolts, 2 nuts, 4 plain M8 washers |
| Left joint, inner stations ±22 mm | 2 × M6 × 25 low-profile button-head bolts, 2 nuts, 4 plain M6 washers |
| Rear hooks | 3 × M8 × 20 bolts, 3 plain M8 washers, 3 compatible 21 × 14 × 4 mm M8 rail nuts |
| Sliding stop | 1 × M8 × 16 thumb screw and 1 × DIN 557 M8 square nut, flat bearing face towards the rail |

Corner, seam-support and wood-fastening hardware is not finalised.
Check actual head heights, washer thicknesses, thread engagement and tool
access before ordering or fitting all parts.

## Left rail joint

The PETG coupler locates against the steel back webs. Its 24 mm width
leaves 0.5 mm total nominal vertical play inside the 24.5 mm internal
straight span. Four 2 mm deep pockets receive metal washers. The M8
pockets are Ø16.4 mm and the M6 pockets are Ø12.4 mm.

Place the coupler's broad back-web face on the print bed so the holes
are vertical and the washer pockets face up.

1. Deburr both cut rail ends and check the printed coupler slides into each.
2. With the channel opening facing up, place the outer M8 washers in their
   pockets before inserting the coupler. The 16 mm washers cannot pass
   through the 15 mm channel opening.
3. Slide the two rail pieces onto the coupler until their ends meet at its
   centre. Install the candidate hardware while the web-side nuts remain
   accessible.
4. Align both rail sections against a straightedge before tightening.
   Verify that the bolt heads sit below the outer lips and the channel
   remains available for sliding fittings. Assemble the corners only
   after the joint is accessible and aligned.

## Removable fence and sliding stop

The 700 mm steel fence rests directly on the MDF, with its outer face flush
with the rear table edge. Three PETG hooks retain the rear lip; the front lip
remains available to the sliding stop. The hooks' locating tabs are 14.5 mm
high in a nominal 15 mm opening, leaving 0.5 mm total vertical play.
The central relief lets the lower rail nut bear on steel instead of PETG.

Print each hook on its local X = −25 mm side, and the sliding stop on its cap.
Check the actual slicer preview and printed fit before installation.

1. Feed the three hooks and the loosely assembled stop into the fence from
   an open end. Orient the square nut's flat bearing face towards the front
   lip.
2. Insert the three sliding nuts in the rear support rail before restricting
   access to its ends. Locate the hooks at 112.5, 362.5 and 612.5 mm from
   the left end of the fence.
3. Bring the fence and hooks towards the table from behind. Seat the fence
   on the MDF and locate the tabs in the lower rail opening.
4. Attach the hooks loosely, then check fence alignment and stop travel.
   Check the actual square nut bears on the front lip before applying
   clamping force. A chamfered nut may have substantially less bearing
   area than the nominal CAD envelope.

This sequence describes the nominal assembly concept. The CAD geometry is
not proof of physical driver access, squareness, resistance to slip or
safe clamping force.

## Prototype checks before use

- Measure both rail openings, the internal straight span and the actual
  printed registers. The 0.5 mm nominal play is not a guaranteed print fit.
- Confirm the coupler seats without forcing the rail apart; measure the
  joint step and rail straightness before and after tightening.
- Confirm the square nut is captive, runs freely when released and contacts
  the lip on a flat face. Check that the screw engages without bottoming.
- Check every fastener for access, adequate thread engagement and seating.
- Measure fence squareness, deflection, slip and repeatability under the
  intended loads. Recheck the PETG joint and hooks after sustained preload.
- Do not use the prototype as a safety-critical machine restraint until
  its physical performance and attachment method have been established.
