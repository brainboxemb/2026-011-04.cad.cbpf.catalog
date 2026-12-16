"""Bottom-mounted support for the provisional VIDGA fence, in MFT coordinates."""
from cbpf import *

# X: along fence, Y: rearward from the worktop edge, Z: up from underside.
# The worktop occupies Y<0. The fence front is flush with Y=0.
BRACKET_WIDTH_MM = 50
REAR_FACE_MM = 15
BACK_MM = 25
SHELF_MM = 8
REGISTER_MM = 12
LOWER_WALL_MM = 10
RIB_MM = 5
RIB_REACH_MM = 10
M8_CENTER_Z_MM = -13.5
M8_ADJUST_MM = 4
M8_CLEARANCE_MM = 8.5
M4_CLEARANCE_MM = 4.5


@component
class MFTVidgaBottomBracket:
    """C-shaped support with lower-channel screw access between the ribs."""

    worktop_thickness_mm = 18

    def build(self):
        shelf = self.worktop_thickness_mm
        body = self._support(shelf)
        body = self._ribs(body, shelf)
        body = self._bottom_fixing(body, shelf)
        return self._side_fixing(body)

    def _support(self, shelf):
        # Section viewed along X, with rear to the right:
        #                   rail
        #                |<--15-->|
        #     Z=shelf    +--------+__ rear register
        #                | shelf  |  |
        #                +--------+  |
        #                 tool pocket|
        #       Z=-2     +-----------+
        #                | M8  |_____|
        #                |     |
        #      Z=-25     +-----+
        #               Y=0    10   25
        with Sketch("Bottom support section", plane=Plane.YZ) as section:
            Path2D([
                Start(0, -25),
                Right(LOWER_WALL_MM),
                Up(17),
                Right(BACK_MM - LOWER_WALL_MM),
                LineTo(BACK_MM, shelf + REGISTER_MM),
                Left(BACK_MM - REAR_FACE_MM),
                Down(REGISTER_MM),
                Left(REAR_FACE_MM),
                Down(SHELF_MM),
                Right(REAR_FACE_MM),
                LineTo(REAR_FACE_MM, -2),
                Left(REAR_FACE_MM),
                Close(),
            ])
        return section.extrude(BRACKET_WIDTH_MM, dir=Direction.BOTH)

    def _ribs(self, body, shelf):
        """Brace the shelf at both ends; leave the central tool pocket open."""
        for x, name in ((-BRACKET_WIDTH_MM / 2, "Left"),
                        (BRACKET_WIDTH_MM / 2 - RIB_MM, "Right")):
            with Sketch(f"{name} gusset", plane=Plane.YZ, offset=x) as rib:
                Path2D([
                    Start(REAR_FACE_MM - RIB_REACH_MM, shelf - SHELF_MM),
                    Up(1),
                    Right(RIB_REACH_MM + 1),
                    LineTo(REAR_FACE_MM + 1, -2),
                    Left(1),
                    Close(),
                ])
            body = body + rib.extrude(RIB_MM)
        return body

    def _bottom_fixing(self, body, shelf):
        """M4 clearance bore; the screw head bears on the shelf underside."""
        with Sketch("Lower channel fixing", plane=Plane.XY, offset=shelf) as hole:
            Circle2D(d=M4_CLEARANCE_MM).move(y=REAR_FACE_MM / 2)
        return body - hole.extrude(-SHELF_MM)

    def _side_fixing(self, body):
        """Vertical adjustment slot for the existing MFT side-rail M8 bolt."""
        travel = M8_ADJUST_MM / 2
        with Sketch("M8 side rail adjustment", plane=Plane.XZ,
                    offset=-LOWER_WALL_MM) as slot:
            SlotCenterToCenter2D(
                (0, M8_CENTER_Z_MM - travel),
                (0, M8_CENTER_Z_MM + travel),
                M8_CLEARANCE_MM,
            )
        return body - slot.extrude(LOWER_WALL_MM)
