# MFT seam supports — Change 0243 prototype

Two handed configurations attach to the measured right-hand worktop inserts.
The rail seat spans stations 700–825; 38 mm extends beyond the board seam.

| Dimension | Nominal |
| --- | --- |
| Rail length / inward reach / height | 125 / 133 / 33 mm |
| Rail wall / foot | 5 / 6 mm |
| Rail bolt positions | 12.5 and 112.5 mm; Ø8.5 |
| Pad / web width in X | 30 × 30 / 6 mm |
| Front / rear fixing centers | (35,118) / (90,118) |
| Shaft / access / seat thickness | Ø8.5 / Ø18 / 5 mm |

The independent nominal volume is 94656.69260207636 mm³. It is the
sum of four disjoint prismatic stock regions (rail wall, two webs,
square pad and foot) less the two rail bores and stepped M8 bore.
The geometry contract checks closed body, limits, material and bore axes.
The Python checks repeat the independent calculation after eight parameter
edits and restores, and check the open frame and accessible washer seat
with targeted rays. The installed model checks both world fixing axes,
rail alignment, existing assembly clearance and saved-model edit states.

The previous tapered support reference remains unchanged in history and
in its original reference source. It is not the reference for this new
shape. Square edges are intentional for the first review; finish bevels,
fastener fit, printability and loaded strength are not yet established.
