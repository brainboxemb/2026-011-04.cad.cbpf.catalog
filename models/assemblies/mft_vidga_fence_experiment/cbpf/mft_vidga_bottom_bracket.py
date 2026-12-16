"""Stiff top-seated fence bracket with positive location in the M8 rail."""
from cbpf import *

# X along the fence, Y rearwards from the board edge, Z upwards.
# Worktop is Y<0, Z=0..h; the 15 mm wide VIDGA rail is fully above it.
BRACKET_WIDTH_MM = 60
RAIL_CENTER_MM = -7.5
SEAT_MM = 8
REGISTER_MM = 6
SPINE_MM = 12
RIB_MM = 8
RIB_PROJECTION_MM = 10
M8_CENTER_Z_MM = -13.5
M8_CLEARANCE_MM = 8.5
M4_CLEARANCE_MM = 4.5
M8_KEY_HEIGHT_MM = 14
M8_KEY_DEPTH_MM = 2
NUT_CORRIDOR_MM = 24


@component
class MFTVidgaBottomBracket:
    """Wide load path from the supported top seat into the steel side rail."""

    worktop_thickness_mm = 18

    def build(self):
        h = self.worktop_thickness_mm
        body = self._seat_and_spine(h)
        body = self._rear_gussets(body, h)
        body = self._rail_keys(body)
        body = self._vidga_fixing(body, h)
        return self._m8_fixing(body)

    def _seat_and_spine(self, h):
        # Cross-section, viewed along X:
        #      VIDGA rail      rear
        #      +---------+     |
        #      |         |   +-+
        # h+8  +---------+---+ |
        # h    | 8 mm seat |   |
        # MDF  +-----------+   | 12 mm spine
        # z=0  | worktop   |   |
        #      | M8 rail  <|   |
        # -25              +---+
        with Sketch("Supported seat and spine", plane=Plane.YZ) as section:
            Path2D([
                Start(0, -25),
                Right(SPINE_MM),
                Up(h + SEAT_MM + REGISTER_MM + 25),
                Left(SPINE_MM),
                Down(REGISTER_MM),
                Left(15),
                Down(SEAT_MM),
                Right(15),
                Close(),
            ])
        return section.extrude(BRACKET_WIDTH_MM, dir=Direction.BOTH)

    def _rear_gussets(self, body, h):
        """Two deep ribs resist bending; leave the central M8 driver clear."""
        for x, name in ((-BRACKET_WIDTH_MM/2, "Left"),
                        (BRACKET_WIDTH_MM/2-RIB_MM, "Right")):
            with Sketch(f"{name} rear gusset", plane=Plane.YZ, offset=x) as rib:
                Path2D([
                    Start(SPINE_MM-1, -25),
                    Right(RIB_PROJECTION_MM+1),
                    LineTo(SPINE_MM, h+SEAT_MM),
                    Left(1),
                    Close(),
                ])
            body = body + rib.extrude(RIB_MM)
        return body

    def _rail_keys(self, body):
        """Two keys enter the 15 mm C-mouth; the steel nut bears on the lips."""
        key_width = (BRACKET_WIDTH_MM-NUT_CORRIDOR_MM)/2
        for sign in (-1, 1):
            key = Box(key_width, M8_KEY_DEPTH_MM+0.1, M8_KEY_HEIGHT_MM)
            body = body + key.move(
                x=sign*(NUT_CORRIDOR_MM+key_width)/2,
                y=(0.1-M8_KEY_DEPTH_MM)/2, z=M8_CENTER_Z_MM,
            )
        return body

    def _vidga_fixing(self, body, h):
        """Recess the low screw head flush with the seat's underside."""
        with Sketch("Lower-channel screw", plane=Plane.XY, offset=h) as bore:
            Circle2D(d=M4_CLEARANCE_MM).move(y=RAIL_CENTER_MM)
        body = body - bore.extrude(SEAT_MM)
        with Sketch("Flush screw head pocket", plane=Plane.XY, offset=h) as recess:
            Circle2D(d=8).move(y=RAIL_CENTER_MM)
        return body - recess.extrude(3)

    def _m8_fixing(self, body):
        """The screw pulls the metal sliding nut against both steel lips."""
        with Sketch("M8 clamp bore", plane=Plane.XZ, offset=-SPINE_MM) as bore:
            Circle2D(d=M8_CLEARANCE_MM).move(y=M8_CENTER_Z_MM)
        return body - bore.extrude(SPINE_MM)
