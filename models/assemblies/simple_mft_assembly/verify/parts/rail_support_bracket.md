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

The independent nominal volume is 94152.32520618026 mm³. The finished reference is calculated independently using CadQuery 2.8.
R2 rounds the window corners, rail shoulders, pad end corners and foot
outer corners. The almost collinear pad-to-web side junctions and the
rail wall/foot joint are retained as functional straight datums.
A 0.8 mm bevel finishes the upper and lower open-frame rims and the
exposed foot rim; 0.4 mm bevels finish both ends of all fastener bores.
The geometry contract checks closed body, limits, material and bore axes.
The Python checks use independent reference volumes for eight parameter
edits and restores, and check the open frame and accessible washer seat
with targeted rays. The installed model checks both world fixing axes,
rail alignment, existing assembly clearance and saved-model edit states.

The previous tapered support reference remains unchanged in history and
in its original reference source. It is not the reference for this new
shape. See `rail_support_bracket/reference/finished_support_reference.py` for the
new rounded reference and edit values. Fastener fit, printability and
loaded strength remain open.
