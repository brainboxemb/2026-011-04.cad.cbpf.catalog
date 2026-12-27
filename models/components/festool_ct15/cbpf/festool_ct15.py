"""Provisional upper housing of the Festool CT 15 E.

The dimensions come from the supplied OpenSCAD v0.1 reference.
X is left/right, Y is front/rear (negative is front), and Z is up.
This is a clearance study, not a dimensionally verified replacement part.
"""
from cbpf import *

# Frame and lid dimensions from the original config.scad.
FRAME_WIDTH_MM = 405
FRAME_DEPTH_MM = 300
FRAME_HEIGHT_MM = 34
FRAME_RADIUS_MM = 22
FRAME_OPENING_RADIUS_MM = 15
FRAME_FLOOR_MM = 6

LID_WIDTH_MM = 332
LID_DEPTH_MM = 236
LID_RADIUS_MM = 14
LID_BASE_MM = 4.5
RIM_WIDTH_MM = 10
RIM_HEIGHT_MM = 2.8
PANEL_INSET_MM = 11
PANEL_HEIGHT_MM = 1.4
PANEL_RADIUS_MM = 10

# Handle dimensions are fixed reference values, not accessory parameters.
HANDLE_X_MM = -28
HANDLE_Y_MM = -5
OPENING_WIDTH_MM = 142
OPENING_DEPTH_MM = 91
OPENING_RADIUS_MM = 17
SURROUND_WIDTH_MM = 9
SURROUND_HEIGHT_MM = 4.5
GRIP_WIDTH_MM = 124
GRIP_DEPTH_MM = 16
GRIP_HEIGHT_MM = 9
GRIP_RADIUS_MM = 7
PANEL_TOP_MM = LID_BASE_MM + PANEL_HEIGHT_MM
GRIP_BOTTOM_MM = PANEL_TOP_MM + 2.2
LID_CLOSED_Z_MM = FRAME_HEIGHT_MM - LID_BASE_MM - 1
LATCH_X_MM = 52
LATCH_Y_MM = -98


@component
class CT15UpperFrame:
    """Simplified outer frame, including the provisional cavity floor."""

    def build(self):
        frame = RoundedRectangle2D(
            FRAME_WIDTH_MM, FRAME_DEPTH_MM, radius=FRAME_RADIUS_MM,
        ).extrude(FRAME_HEIGHT_MM)
        cavity = RoundedRectangle2D(
            LID_WIDTH_MM, LID_DEPTH_MM, radius=FRAME_OPENING_RADIUS_MM,
        ).extrude(FRAME_HEIGHT_MM + 2).move(z=FRAME_FLOOR_MM)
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
        return self._add_grip(lid)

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
            OPENING_WIDTH_MM + 2 * SURROUND_WIDTH_MM,
            OPENING_DEPTH_MM + 2 * SURROUND_WIDTH_MM,
            radius=OPENING_RADIUS_MM + SURROUND_WIDTH_MM,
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
        """Connect the central grip to the surround at both ends."""
        support_width = (
            OPENING_WIDTH_MM + 2 * SURROUND_WIDTH_MM - GRIP_WIDTH_MM
        ) / 2 + 2
        support_offset = GRIP_WIDTH_MM / 2 + support_width / 2 - 2

        # Join the end blocks to the surround before bridging them.
        for side in (-1, 1):
            support = RoundedRectangle2D(
                support_width, GRIP_DEPTH_MM, radius=GRIP_RADIUS_MM,
            ).extrude(GRIP_HEIGHT_MM).move(
                x=HANDLE_X_MM + side * support_offset,
                y=HANDLE_Y_MM, z=GRIP_BOTTOM_MM,
            )
            lid = lid + support
        grip = RoundedRectangle2D(
            GRIP_WIDTH_MM, GRIP_DEPTH_MM, radius=GRIP_RADIUS_MM,
        ).extrude(GRIP_HEIGHT_MM).move(
            x=HANDLE_X_MM, y=HANDLE_Y_MM, z=GRIP_BOTTOM_MM,
        )
        return lid + grip


@component
class CT15LidLatch:
    """Green latch clearance envelope; thumb recess not yet modeled."""

    def build(self):
        return RoundedRectangle2D(46, 35, radius=3).extrude(5)


@assembly
class FestoolCT15:
    """Upper frame, closed lid and latch in the source coordinate system."""

    def build(self):
        CT15UpperFrame.with_appearance("#212124")(name="Upper frame")
        CT15Lid.with_appearance("#29292B")(name="Lid").at(z=LID_CLOSED_Z_MM)
        CT15LidLatch.with_appearance("#61D105")(name="Green latch").at(
            x=LATCH_X_MM, y=LATCH_Y_MM,
            z=LID_CLOSED_Z_MM + PANEL_TOP_MM + RIM_HEIGHT_MM,
        )
