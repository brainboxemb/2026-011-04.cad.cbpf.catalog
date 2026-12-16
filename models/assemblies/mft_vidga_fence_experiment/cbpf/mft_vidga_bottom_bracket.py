"""Screwless lower-slot support with a continuous reinforced load path."""
from cbpf import *

# X along fence, Y rearwards from board edge, Z upwards.
# Worktop is Y<0. Both VIDGA lips seat at worktop height: front on MDF,
# rear on the bracket. The T-head slides in from the extrusion end.
BRACKET_WIDTH_MM = 60
RAIL_CENTER_MM = -0.5
SPINE_MM = 12
RIB_MM = 8
RIB_PROJECTION_MM = 10
REAR_LIP_MM = 7
REGISTER_MM = 5
HEAD_LEFT_MM = -6.6
HEAD_RIGHT_MM = 5.6
NECK_RIGHT_MM = 2.6
HEAD_BOTTOM_MM = 1.2
HEAD_TOP_MM = 6.8
M8_CENTER_Z_MM = -13.5
KEY_PASSAGE_WIDTH_MM = 20.5
KEY_PASSAGE_HEIGHT_MM = 10.5


@component
class MFTVidgaBottomBracket:
    """Integral VIDGA T-head and a seat level with the unmodified board."""

    worktop_thickness_mm = 18

    def build(self):
        h = self.worktop_thickness_mm
        body = self._section(h)
        body = self._ribs(body, h)
        return self._key_passage(body)

    def _section(self, h):
        # T-head above both lower lips, narrow neck outside MDF.
        #   front       rear
        #       +--- T ---+     inside VIDGA
        # h+1.2 +---------+
        # h  MDF ____| |_______ rear lip seat
        #            |          | spine
        # z=0   MDF  |          |
        #     C-rail |          |
        with Sketch("Captured lower-slot section", plane=Plane.YZ) as section:
            Path2D([
                Start(0, -25),
                Right(SPINE_MM),
                LineTo(SPINE_MM, h+REGISTER_MM),
                Left(SPINE_MM-REAR_LIP_MM),
                Down(REGISTER_MM),
                Left(REAR_LIP_MM-NECK_RIGHT_MM),
                Up(HEAD_BOTTOM_MM),
                Right(HEAD_RIGHT_MM-NECK_RIGHT_MM),
                Up(HEAD_TOP_MM-HEAD_BOTTOM_MM),
                Left(HEAD_RIGHT_MM-HEAD_LEFT_MM),
                Down(HEAD_TOP_MM-HEAD_BOTTOM_MM),
                Right(-HEAD_LEFT_MM),
                Close(),
            ])
        return section.extrude(BRACKET_WIDTH_MM, dir=Direction.BOTH)

    def _ribs(self, body, h):
        """Keep two full-depth rear gussets and a free central lock corridor."""
        for x, name in ((-BRACKET_WIDTH_MM/2, "Left"),
                        (BRACKET_WIDTH_MM/2-RIB_MM, "Right")):
            with Sketch(f"{name} gusset", plane=Plane.YZ, offset=x) as rib:
                Path2D([
                    Start(SPINE_MM-1, -25),
                    Right(RIB_PROJECTION_MM+1),
                    LineTo(SPINE_MM, h),
                    Left(1),
                    Close(),
                ])
            body = body + rib.extrude(RIB_MM)
        return body

    def _key_passage(self, body):
        """Horizontal opening admits the unlocked 20 x 10 mm T-key head."""
        with Sketch("Quarter-turn key insertion", plane=Plane.XZ,
                    offset=-SPINE_MM) as passage:
            Rectangle2D(KEY_PASSAGE_WIDTH_MM, KEY_PASSAGE_HEIGHT_MM).move(
                y=M8_CENTER_Z_MM,
            )
        return body - passage.extrude(SPINE_MM)
