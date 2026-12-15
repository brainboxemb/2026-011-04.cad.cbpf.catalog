# MFT Rail Corner Bracket

Reusable prototype bracket for joining two `MountingRailM8` profiles at 90°.

## Design intent

The bracket is based on the functional layout visible in the supplied reference
images: two perpendicular vertical fixing faces, a closed triangular corner
block and a separate fixing into the worktop underside. It is not dimensioned
from the reference product.

Inspiration source:

- Etsy — STL Files for DIY MFT Brackets:
  https://www.etsy.com/listing/789200136/stl-files-for-diy-mft-brackets

## Rail-owned dimensions

The current Mounting Rail M8 controls the geometry that is not provisional:

- profile height: 27 mm;
- profile depth: 18 mm;
- first round opening: 12.5 mm from the rail end;
- second round opening: 62.5 mm from the rail end.

The bracket therefore uses 75 mm arms with two M8 clearance holes per arm at
12.5 and 62.5 mm.

## Provisional dimensions

Until the physical MFT underside and intended hardware are measured:

- bracket wall: 5 mm;
- load-bearing under-rail foot: 6 mm;
- lower outside support-foot radius: 18 mm (native source);
- closed triangular corner leg: 55 mm;
- rail clearance: Ø8.5 mm;
- MFT underside screw: Ø5.5 mm;
- countersink: Ø10.5 mm / 90°;
- prototype material: PETG.

The support-foot underside is local Z=0. The triangular corner extends
from Z=0 to the worktop underside at Z=33. Bolt access passages have
14 mm width and 45-degree roofs. The worktop screw is inserted from
below through a nominal Ø14 mm driver passage that narrows at 45 degrees
to the Ø5.5 mm bore. The Ø10.5 mm screw seating diameter is at Z=28.
The assembly places the bracket at Z=-33 mm. Print with Z=0 on the bed;
use perimeters and infill rather than a hollow CAD cavity. Slicer and
actual fastener fit still require confirmation.

The bracket also acts as a load-bearing foot. Two 6 mm-thick plastic shoes run
under the first 75 mm of both rail profiles, so the metal rails genuinely rest
on the printed bracket. This adds 6 mm of foot height below the rail system.

At the outside corner the two structural shoes meet through the exact R18
quarter-round sector from the supplied native `hoek_assembly` source.

The visible outside-corner filler/protection is now a separate physical part:
`MFT Rail Corner Insert`. That PETG part clips into the exposed rail corner
and can be printed or replaced independently of the structural bracket.

Both rail C-openings remain on the outside of the corner so slide-in hardware
is not blocked.
