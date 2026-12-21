"""Open M8 worktop support; local Z=0 is the print-bed datum."""

from enum import Enum

from cbpf import *
from mounting_rail_m8 import (
    PROFILE_WIDTH_MM as RAIL_HEIGHT_MM,
    PROFILE_HEIGHT_MM as RAIL_DEPTH_MM,
)

RIB_START_MM = 20
CORNER_RADIUS_MM = 2
EDGE_CHAMFER_MM = 0.8
ENTRY_CHAMFER_MM = 0.4


class SupportSide(Enum):
    FRONT = "front"
    REAR = "rear"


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
    side = SupportSide.FRONT

    def build(self):
        height = RAIL_HEIGHT_MM + self.foot_thickness_mm
        body = self._open_frame(height) + self._foot()
        body = body.chamfer(EDGE_CHAMFER_MM, edges=Edges.from_faces(Faces.BOTTOM))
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
        rear = self.side is SupportSide.REAR
        rib_left = RIB_START_MM if rear else left
        rib_right = right if rear else length - RIB_START_MM
        rib = self.rib_width_mm

        # The rail wall lies on Y=0. The webs leave both end bolt paths clear.
        # The pad-side straight rib has one continuous edge, including
        # after a saved fixing-position edit.
        with Sketch("Rail wall and M8 pad outline", plane=Plane.XY) as outline:
            right_edge = (
                [LineTo(right, far, radius=CORNER_RADIUS_MM)]
                if rear else [
                    LineTo(right, near, radius=CORNER_RADIUS_MM),
                    LineTo(right, far),
                ]
            )
            left_edge = (
                [LineTo(left, near, radius=CORNER_RADIUS_MM),
                 LineTo(rib_left, wall)]
                if rear else [LineTo(rib_left, wall, radius=CORNER_RADIUS_MM)]
            )
            Path2D([
                Start(0, 0), Right(length), Up(wall),
                LineTo(rib_right, wall, radius=CORNER_RADIUS_MM),
                *right_edge,
                Left(pad, radius=CORNER_RADIUS_MM),
                *left_edge,
                LineTo(0, wall, radius=CORNER_RADIUS_MM),
                Close(radius=CORNER_RADIUS_MM),
            ])
        body = outline.extrude(height)

        with Sketch("Open space between webs", plane=Plane.XY) as opening:
            Path2D([
                Start(rib_left + rib, wall, radius=CORNER_RADIUS_MM),
                LineTo(rib_right - rib, wall),
                LineTo(right - rib, near, radius=CORNER_RADIUS_MM),
                LineTo(left + rib, near, radius=CORNER_RADIUS_MM),
                Close(radius=CORNER_RADIUS_MM),
            ])
        body = body - opening.extrude(height)
        return body.chamfer(EDGE_CHAMFER_MM, edges=Edges.from_faces(Faces.TOP))

    def _foot(self):
        """Keep the original rail-depth bearing surface and 6 mm foot."""
        with Sketch("Rail seat", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0), Right(self.length_mm, name="rail_joint"),
                Down(RAIL_DEPTH_MM, name="end_right"),
                Left(self.length_mm, radius=CORNER_RADIUS_MM, name="outer"),
                Close(radius=CORNER_RADIUS_MM, name="end_left"),
            ])
        foot = sketch.extrude(self.foot_thickness_mm)
        return foot.chamfer(
            EDGE_CHAMFER_MM,
            edges=Edges.from_profile("end_right", sides="top")
                  + Edges.from_profile("outer", sides="top")
                  + Edges.from_profile("end_left", sides="top"),
            tangent_chain=True,
        )

    def _rail_holes(self, body):
        """Round-hole clearances with a 0.4 mm bevel at both entries."""
        first = self.rail_bolt_end_offset_mm
        radius = half(self.rail_bolt_diameter_mm)
        wall = self.wall_thickness_mm
        c = ENTRY_CHAMFER_MM
        z = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        with Sketch("Rail bore with entry bevels", plane=Plane.XY,
                    origin=(first, 0, z)) as section:
            Path2D([
                Start(0, 0), Right(radius + c),
                LineTo(radius, c), Up(wall - 2*c),
                LineTo(radius + c, wall), Left(radius + c), Close(),
            ])
        bore = section.revolve(axis=Axis.Y)
        body = body - bore
        return body.linear_pattern(
            bore, count=2, spacing=self.length_mm - 2*first,
            direction=Axis.X,
        )

    def _worktop_fixing(self, body, height):
        """Leave the flat washer seat intact; bevel only the two bore mouths."""
        shaft = half(self.mft_screw_diameter_mm)
        access = half(self.screwdriver_clearance_diameter_mm)
        seat = height - self.screw_seat_thickness_mm
        c = ENTRY_CHAMFER_MM
        with Sketch("M8 access and flat washer seat", plane=Plane.XZ,
                    origin=(self.fixing_x_mm, self.fixing_y_mm, 0)) as section:
            Path2D([
                Start(0, 0), Right(access + c), LineTo(access, c),
                Up(seat - c), Left(access - shaft),
                Up(height - seat - c), LineTo(shaft + c, height),
                Left(shaft + c), Close(),
            ])
        return body - section.revolve(axis=Axis.Z)
