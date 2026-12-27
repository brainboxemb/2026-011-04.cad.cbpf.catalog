"""Provisional upper housing of the Festool CT 15 E.

The initial dimensions come from OpenSCAD v0.1; the top proportions
are refined from the supplied photographs.
X is left/right, Y is front/rear (negative is front), and Z is up.
This is a clearance study, not a dimensionally verified replacement part.
"""
from cbpf import *

# The overall frame size and vertical dimensions remain provisional.
# The lid width and handle plan dimensions were refined from the top photo.
FRAME_WIDTH_MM = 405
FRAME_DEPTH_MM = 300
FRAME_HEIGHT_MM = 34
FRAME_RADIUS_MM = 22
FRAME_OPENING_RADIUS_MM = 15
FRAME_LID_CLEARANCE_MM = 0.5

LID_WIDTH_MM = 350
LID_DEPTH_MM = 236
LID_RADIUS_MM = 14
LID_BASE_MM = 4.5
RIM_WIDTH_MM = 10
RIM_HEIGHT_MM = 2.8
PANEL_INSET_MM = 11
PANEL_HEIGHT_MM = 1.4
PANEL_RADIUS_MM = 10

# Handle dimensions are fixed reference values, not accessory parameters.
HANDLE_X_MM = -45
HANDLE_Y_MM = 0
OPENING_WIDTH_MM = 165
OPENING_DEPTH_MM = 115
OPENING_RADIUS_MM = 17
SURROUND_OUTER_WIDTH_MM = 200
SURROUND_OUTER_DEPTH_MM = 135
SURROUND_RADIUS_MM = 26
SURROUND_HEIGHT_MM = 4.5
GRIP_WIDTH_MM = 190
GRIP_DEPTH_MM = 24
GRIP_HEIGHT_MM = 9
PANEL_TOP_MM = LID_BASE_MM + PANEL_HEIGHT_MM
# The photograph shows the grip nearly level with the surround.
GRIP_BOTTOM_MM = PANEL_TOP_MM + SURROUND_HEIGHT_MM - GRIP_HEIGHT_MM
LID_CLOSED_Z_MM = FRAME_HEIGHT_MM - LID_BASE_MM - 1

LATCH_WIDTH_MM = 60
LATCH_DEPTH_MM = 40
LATCH_HEIGHT_MM = 5
LATCH_RADIUS_MM = 3
LATCH_X_MM = HANDLE_X_MM
LATCH_Y_MM = -LID_DEPTH_MM / 2 + LATCH_DEPTH_MM / 2
LATCH_BOTTOM_MM = 2.5


@component
class CT15UpperFrame:
    """Outer rim only; the underside tool holders are not modeled."""

    def build(self):
        frame = RoundedRectangle2D(
            FRAME_WIDTH_MM, FRAME_DEPTH_MM, radius=FRAME_RADIUS_MM,
        ).extrude(FRAME_HEIGHT_MM)
        cavity = RoundedRectangle2D(
            LID_WIDTH_MM + 2 * FRAME_LID_CLEARANCE_MM,
            LID_DEPTH_MM + 2 * FRAME_LID_CLEARANCE_MM,
            radius=FRAME_OPENING_RADIUS_MM,
        ).extrude(FRAME_HEIGHT_MM + 2).move(z=-1)
        notch = Box(28, 17, 15).move(
            y=-FRAME_DEPTH_MM / 2 - 1, z=FRAME_HEIGHT_MM - 13,
        )
        return (frame - cavity) - notch


@component
class CT15Lid:
    """Closed lid with its integral carrying handle and raised surround."""

    def build(self):
        lid = self._build_lid_panel()
        lid = self._add_handle_surround(lid)
        lid = self._add_grip(lid)
        return self._cut_latch_seat(lid)

    def _build_lid_panel(self):
        """Form the lid base, central field and raised perimeter rim."""
        base = RoundedRectangle2D(
            LID_WIDTH_MM, LID_DEPTH_MM, radius=LID_RADIUS_MM,
        ).extrude(LID_BASE_MM)
        panel = RoundedRectangle2D(
            LID_WIDTH_MM - 2 * PANEL_INSET_MM,
            LID_DEPTH_MM - 2 * PANEL_INSET_MM,
            radius=PANEL_RADIUS_MM,
        ).extrude(PANEL_HEIGHT_MM).move(z=LID_BASE_MM)
        rim_outer = RoundedRectangle2D(
            LID_WIDTH_MM, LID_DEPTH_MM, radius=LID_RADIUS_MM,
        ).extrude(RIM_HEIGHT_MM).move(z=LID_BASE_MM)
        rim_inner = RoundedRectangle2D(
            LID_WIDTH_MM - 2 * RIM_WIDTH_MM,
            LID_DEPTH_MM - 2 * RIM_WIDTH_MM,
            radius=LID_RADIUS_MM - RIM_WIDTH_MM,
        ).extrude(RIM_HEIGHT_MM + 2).move(z=LID_BASE_MM - 1)
        lid = base + panel + (rim_outer - rim_inner)
        opening = RoundedRectangle2D(
            OPENING_WIDTH_MM, OPENING_DEPTH_MM, radius=OPENING_RADIUS_MM,
        ).extrude(LID_BASE_MM + PANEL_HEIGHT_MM + RIM_HEIGHT_MM + 3).move(
            x=HANDLE_X_MM, y=HANDLE_Y_MM, z=-1,
        )
        return lid - opening

    def _add_handle_surround(self, lid):
        """Raise the rim around the two finger openings."""
        outer = RoundedRectangle2D(
            SURROUND_OUTER_WIDTH_MM, SURROUND_OUTER_DEPTH_MM,
            radius=SURROUND_RADIUS_MM,
        ).extrude(SURROUND_HEIGHT_MM).move(
            x=HANDLE_X_MM, y=HANDLE_Y_MM, z=PANEL_TOP_MM,
        )
        inner = RoundedRectangle2D(
            OPENING_WIDTH_MM, OPENING_DEPTH_MM, radius=OPENING_RADIUS_MM,
        ).extrude(SURROUND_HEIGHT_MM + 2).move(
            x=HANDLE_X_MM, y=HANDLE_Y_MM, z=PANEL_TOP_MM - 1,
        )
        return lid + (outer - inner)

    def _add_grip(self, lid):
        """Bridge the finger openings with a single rounded grip bar."""
        grip = SlotOverall2D(
            (-GRIP_WIDTH_MM / 2, 0), (GRIP_WIDTH_MM / 2, 0),
            GRIP_DEPTH_MM,
        ).extrude(GRIP_HEIGHT_MM).move(
            x=HANDLE_X_MM, y=HANDLE_Y_MM, z=GRIP_BOTTOM_MM,
        )
        return lid + grip

    def _cut_latch_seat(self, lid):
        """Recess the latch into the lid so its top is near the outer rim."""
        seat = RoundedRectangle2D(
            LATCH_WIDTH_MM, LATCH_DEPTH_MM, radius=LATCH_RADIUS_MM,
        ).extrude(LATCH_HEIGHT_MM + 1).move(
            x=LATCH_X_MM, y=LATCH_Y_MM, z=LATCH_BOTTOM_MM,
        )
        return lid - seat


@component
class CT15LidLatch:
    """Green latch clearance envelope; thumb recess not yet modeled."""

    def build(self):
        return RoundedRectangle2D(
            LATCH_WIDTH_MM, LATCH_DEPTH_MM, radius=LATCH_RADIUS_MM,
        ).extrude(LATCH_HEIGHT_MM)


@assembly
class FestoolCT15:
    """Upper frame, closed lid and latch in the source coordinate system."""

    def build(self):
        CT15UpperFrame.with_appearance("#3C4043")(name="Upper frame")
        CT15Lid.with_appearance("#4C5053")(name="Lid").at(z=LID_CLOSED_Z_MM)
        CT15LidLatch.with_appearance("#61D105")(name="Green latch").at(
            x=LATCH_X_MM, y=LATCH_Y_MM,
            z=LID_CLOSED_Z_MM + LATCH_BOTTOM_MM,
        )
