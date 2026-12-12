"""Five upright HUB75 panels on the retained 160 mm grid."""
from cbpf import *

import hub75_panel

PANEL_PITCH_MM = 160
PANEL_CENTER_Z_MM = 160


@assembly
class BasicHub75Screen:
    def build(self):
        # Five panel centers on the X grid; the panel face is upright in XZ.
        #    -2p     -p      0      +p     +2p
        #    [↑]     [↓]    [↑]     [↓]    [↑]
        # Alternate the panel orientation to retain the original layout.
        for index in range(5):
            rotation = (90, 0, 0) if index % 2 == 0 else (-90, 0, 180)
            hub75_panel.Hub75Panel.instance(render_detail=hub75_panel.RenderDetail.DETAILED).at(
                x=(index - 2) * PANEL_PITCH_MM, z=PANEL_CENTER_Z_MM, rotation=rotation)


model = BasicHub75Screen()
