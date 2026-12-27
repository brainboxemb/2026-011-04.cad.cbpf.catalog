# Festool CT 15 rotating mount — verification

Two wide jaws at the ends of the carrying grip replace the small sliding mechanisms. Raising the orange levers swings the retaining toes outward and downward. Green pull pins stop the levers rotating when closed. The opening between the latches leaves the centre less obstructed. The plate retains the original side supports and elastic cord channels.

The first trial is positive retention with a nominal 0.5 mm gap, not an adjustable force clamp or an over-centre toggle. The real CT 15 dimensions remain unmeasured.

## Nominal dimensions

| Feature | Trial value |
| --- | --- |
| Plate | 415 × 250 × 8 mm, R15 |
| Windows | Left 36 × 174 mm, central 48 × 150 mm, right 65 × 174 mm |
| Jaw width | 36 mm (previously 18 mm) |
| Pivot positions | X=-105 and 0, Y=+25 and -25, Z=56 mm |
| Jaw foot | 27 mm deep, 8 mm thick, nominal grip overlap 8 mm |
| Opening rotation | 40 degrees, lever length 36 mm from pivot |
| Bearings | Two 8 mm cheeks per jaw, 37 mm inner gap, 32 × 16 mm side profile |
| Pivot and lock | Ø8 and Ø6 pins, Ø8.2 and Ø6.2 bores, lock offset 16 mm |
| Lock pin travel | 7 mm outward along the pivot axis, toward the middle of the plate |
| Through-opening | 37 × 30 mm at each jaw |

## Engagement and release

With both levers down, each toe reaches to Y=4 mm (or -4 mm), and the grip extends to Y=12 mm (or -12 mm). The shoulder top is at Z=29.4 mm, 0.5 mm below the provisional grip. The positive locking pin crosses the inner bearing cheek and enters the jaw by 5.5 mm. An upward pull could otherwise rotate the lever open. Pull each pin 7 mm so its end clears the jaw, then lift the lever 40 degrees. The toe swings clear of the grip. Reverse this sequence after lowering the plate over the housing.

The jaws are 36 mm wide and the axle is supported on both sides. The previous narrow stems, springs and separate covers are absent. A central 48 mm opening leaves a clear gap between the fixed bearing stations. The right-hand cord channels stay at X=34 and 70 mm. The levers and pins are accessible from above. The positive pin is a simple concept, not yet a captive spring-return latch. The pivot heads are envelopes of a retained axle, not a specified assembly method.

## Numerical CAD checks

The comparison tolerance is 0.01 mm for bounds and 0.1 mm³ for volumes. Independently calculated volumes:
- Plate: rounded 415 × 250 mm area × 8, plus the four support pads and side lips; minus three windows, two semicircular cord channels and two jaw openings; plus four bearing cheeks minus their bores = 663020.38100173 mm³.
- Jaw: the 12-vertex YZ section has area 1055.2000 mm². Subtract the Ø8.2 and Ø6.2 bore areas, then multiply by 36 mm = 34999.16839532 mm³.
- Pivot axle: Ø8 × 53 shaft plus two Ø12 × 3 heads = 3342.65458342 mm³.
- Lock pin: Ø6 × 14 shaft plus Ø12 × 5 grip = 961.32735200 mm³.
- Released bounds: rotate each independent jaw section vertex by 40 degrees about its pivot in the YZ plane; mirror the second jaw by 180 degrees about Z. The pin translates by 7 mm. Both assemblies contain ten bodies (three vacuum bodies, one plate, two jaws, two axles and two lock pins).

The reference body measurements are retained unchanged. These checks do not prove continuous collision-free motion, elastic deformation, pin retention or physical strength. Inspect the released underside: the jaw swings below the grip and may hit the real internal holders.

## Physical trial

Measure the actual grip cross-section and the opening at both grip ends. Test the swing with a small mechanism before manufacturing the full plate. Confirm a captive pull pin or spring detent, actual axle assembly and retention, contact pads and tolerances. The mechanism requires a deliberate release operation, and does not automatically click closed in this revision. A true eccentric or over-centre clamping lever can be studied after the pivot concept is reviewed. Do not lift the vacuum using this mount.
