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
have 40 openings each. The two left corners use handed open-frame brackets with 75/145 mm arms,
12.5 and 62.5 mm fixing stations on both arms and upward M8 fixing axes
at the existing inserts. The upper bracket is mirrored and rotated −90°
about Z. The two handed seam supports reach the other two existing inserts. There is no right cross rail or right corner set.

## Current fence components

| Part | Quantity | Material or dimensions |
| --- | ---: | --- |
| Rear board | 1 | Wood, 800 × 18 × 65 mm |
| Low bearing board | 2 | Wood, 200 × 18 × 45 mm |
| Guide stop | 2 | Handed PETG, three countersunk screw holes each |
| Sliding stop | 1 | PETG, 40 mm wide |
| Clamp screw | 1 | M6, provisional |
| Rail bolts and nuts | 7 pairs | M8, provisional |

The original guide X datum and work surface are retained; all four brackets are replaced by the M8 supports. See [current verification](verification.md) for the independent requirements. The [superseded prototype notes](https://github.com/brainboxemb/2026-011-04.cad.cbpf.catalog/blob/f7933e2e8fd523768b0aafe89740f2a3379dbe14/models/assemblies/simple_mft_assembly/verify/prototype-notes.md) retain the old fence design and historical hardware discussion. Real hardware, printed fit, strength and blade clearance remain open.
