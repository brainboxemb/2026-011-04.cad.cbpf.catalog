# BusPrint Mount installed assembly — verification

The assembled document retains the three printable component definitions
and the original non-printing reference envelopes. The base and clamps
are owned by [BusPrint Mount](../../../components/busprint_mount/verify/verification.md).
The physical origin is the wood top at the PCB center. The clamps carry recessed L/R identification; final visual review remains open.

## Installed inventory and geometry

| Component | Count | Independent nominal geometry |
|---|---:|---|
| Base | 1 | 82 × 25 × 4 mm; six mounting holes |
| Left and right clamps | 2 | 18 × 31 × 11 mm each; X origins ±32 |
| PCB | 1 | 64 × 25 × 1.65 mm; underside Z=4 |
| RJ45 envelopes | 2 | 18 × 14 × 13 mm; X=±14; Z=−9..4 |
| Wood | 1 | 104 × 55 × 12 mm; recess depth 7 mm |
| Screw envelopes | 6 | Ø3.2 × 20 shaft and Ø6.5 × 2.5 head |
| Washer envelopes | 6 | Ø8 × 1 mm solid disks |

Measure 19 closed bodies in the installed document. Verify exact
occurrence ownership, identity of linked fastener and connector
definitions, world coordinates, bounds and independent body volumes.
Use 0.0001 mm and 0.01 mm³ CAD measurement tolerances.

## Original reference interferences

The source did not contain an interference-free set of references.
The following positive volumes are expected; all other positive
intersections must be absent. These are comparison requirements,
not permission to manufacture an interfering design.

| Pair | Count | Volume per pair (mm³) |
|---|---:|---:|
| RJ45 / wood | 2 | 504 |
| Screw / wood | 6 | 64.339817546 |
| Screw / solid washer envelope | 6 | 8.042477193 |
| PCB screw / solid PCB envelope | 2 | 13.270087369 |

The RJ45 extends 2 mm deeper than the source recess. The wood has no
pilot holes; the PCB and washer references contain no mounting holes.
Do not infer physical fit from these known reference collisions.

## Presentation

Store one named view `Exploded` on the installed assembly. Preserve the
source Z displacements: base 12.5 mm, PCB and RJ45 37.5 mm, clamps
62.5 mm, washers 100 mm and screws 150 mm. Keep the wood stationary.
Generate the exploded snapshot from that named view, not a duplicate
assembly. The default saved document remains assembled.

The original source uses translucent PCB and wood colors; the selected
public API has opaque RGB appearances only. The saved installed reference has no editable inputs. Independently reopen it, check every physical placement and reference collision, and confirm the named view's moves and displayed bounds without changing physical transforms. Factory dimensions remain configurable when generating from Python. Visual review remains open.
