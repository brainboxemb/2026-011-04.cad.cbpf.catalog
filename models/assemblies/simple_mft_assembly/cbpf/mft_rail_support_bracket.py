"""Open M8 worktop support; local Z=0 is the print-bed datum."""

from cbpf import *
from mounting_rail_m8 import (
    PROFILE_WIDTH_MM as RAIL_HEIGHT_MM,
    PROFILE_HEIGHT_MM as RAIL_DEPTH_MM,
)

RIB_START_MM = 20


@component
class MFTRailSupportBracket:
    """Connect a measured worktop insert to a rail spanning the board seam."""

    length_mm = 125
    wall_thickness_mm = 5
    foot_thickness_mm = 6
    rail_bolt_diameter_mm = 8.5
    rail_bolt_end_offset_mm = 12.5
    fixing_x_mm = 35
    fixing_y_mm = 118
    pad_width_mm = 30
    rib_width_mm = 6
    mft_screw_diameter_mm = 8.5
    screwdriver_clearance_diameter_mm = 18
    screw_seat_thickness_mm = 5

    def build(self):
        height = RAIL_HEIGHT_MM + self.foot_thickness_mm
        body = self._open_frame(height) + self._foot()
        body = self._rail_holes(body)
        return self._worktop_fixing(body, height)

    def _open_frame(self, height):
        """Join a square fixing pad to the rail wall by two full-height webs."""
        length = self.length_mm
        wall = self.wall_thickness_mm
        pad = self.pad_width_mm
        left = self.fixing_x_mm - half(pad)
        right = self.fixing_x_mm + half(pad)
        near = self.fixing_y_mm - half(pad)
        far = self.fixing_y_mm + half(pad)
        rib_left = RIB_START_MM
        rib_right = length - RIB_START_MM
        rib = self.rib_width_mm

        # The rail wall lies on Y=0. The webs leave both end bolt paths clear.
        with Sketch("Rail wall and M8 pad outline", plane=Plane.XY) as outline:
            Path2D([
                Start(0, 0), Right(length), Up(wall),
                LineTo(rib_right, wall), LineTo(right, near),
                LineTo(right, far), Left(pad),
                LineTo(left, near), LineTo(rib_left, wall),
                LineTo(0, wall), Close(),
            ])
        body = outline.extrude(height)

        with Sketch("Open space between webs", plane=Plane.XY) as opening:
            Path2D([
                Start(rib_left + rib, wall),
                LineTo(rib_right - rib, wall),
                LineTo(right - rib, near),
                LineTo(left + rib, near),
                Close(),
            ])
        return body - opening.extrude(height)

    def _foot(self):
        """Keep the original rail-depth bearing surface and 6 mm foot."""
        with Sketch("Rail seat", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0), Right(self.length_mm),
                Down(RAIL_DEPTH_MM), Left(self.length_mm), Close(),
            ])
        return sketch.extrude(self.foot_thickness_mm)

    def _rail_holes(self, body):
        """Use two round rail openings 100 mm apart at nominal length."""
        first = self.rail_bolt_end_offset_mm
        hole = Hole(
            d=self.rail_bolt_diameter_mm,
            depth=self.wall_thickness_mm,
            direction=Axis.Y,
        ).at(first, 0, self.foot_thickness_mm + half(RAIL_HEIGHT_MM))
        body = body + hole
        return body.linear_pattern(
            hole, count=2, spacing=self.length_mm - 2*first,
            direction=Axis.X,
        )

    def _worktop_fixing(self, body, height):
        """Drill from below, leaving a flat 5 mm seat beneath the board."""
        return body + CounterboreHole(
            d=self.mft_screw_diameter_mm,
            counterbore_d=self.screwdriver_clearance_diameter_mm,
            counterbore_depth=height-self.screw_seat_thickness_mm,
            through_all=True, direction=Axis.Z,
        ).at(self.fixing_x_mm, self.fixing_y_mm, 0)
