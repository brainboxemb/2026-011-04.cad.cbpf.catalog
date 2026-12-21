"""Handed open-frame corner support anchored to the measured M8 insert."""
from enum import Enum

from cbpf import *
import mft_dimensions as d

CORNER_RADIUS_MM = 2
EDGE_CHAMFER_MM = 0.8
ENTRY_CHAMFER_MM = 0.4
WEB_START_MM = 47
CROSS_WEB_SLOPE_MM = 8


class CornerSide(Enum):
    FRONT = "front"
    REAR = "rear"


@component
class MFTRailCornerBracket:
    """Two perpendicular rail seats and an open frame reaching the M8 pad."""

    arm_length_mm = 75
    long_arm_mm = 145
    wall_thickness_mm = 5
    foot_thickness_mm = 6
    rail_bolt_diameter_mm = 8.5
    rail_hole_first_mm = 12.5
    rail_hole_second_mm = 62.5
    fixing_x_mm = 34
    fixing_y_mm = 118
    pad_width_mm = 30
    rib_width_mm = 6
    mft_screw_diameter_mm = 8.5
    screwdriver_clearance_diameter_mm = 18
    screw_seat_thickness_mm = 5
    side = CornerSide.FRONT

    def build(self):
        height = d.PROFILE_WIDTH_MM + self.foot_thickness_mm
        body = self._open_frame(height) + self._foot()
        body = body.chamfer(EDGE_CHAMFER_MM, edges=Edges.from_faces(Faces.BOTTOM))
        body = self._rail_holes(body)
        body = self._worktop_fixing(body, height)
        if self.side is CornerSide.REAR:
            # Swap X and Y; retain the original installed -90 degree rotation.
            body = body.mirror(Plane.XZ.rotate(z=45))
        return body

    def _open_frame(self, height):
        """Rounded outline with two windows separated by a diagonal cross web."""
        wall = self.wall_thickness_mm
        arm = self.arm_length_mm
        long = self.long_arm_mm
        pad = self.pad_width_mm
        rib = self.rib_width_mm
        left = self.fixing_x_mm - half(pad)
        right = self.fixing_x_mm + half(pad)
        near = self.fixing_y_mm - half(pad)
        far = self.fixing_y_mm + half(pad)
        r = CORNER_RADIUS_MM

        with Sketch("Corner frame outline", plane=Plane.XY) as outline:
            Path2D([
                Start(0, 0), Right(arm), Up(wall),
                LineTo(WEB_START_MM, wall, radius=r),
                LineTo(right, near, radius=r),
                LineTo(right, far), Left(pad, radius=r),
                LineTo(wall, far+2, radius=r),
                LineTo(wall, long, radius=r),
                LineTo(0, long, radius=r), Close(),
            ])
        body = outline.extrude(height)

        # A second web rises toward the fixing pad. Define the two
        # windows directly so the rib is integral to the finished frame.
        cross = near-CROSS_WEB_SLOPE_MM
        with Sketch("Lower corner window", plane=Plane.XY) as opening:
            Path2D([
                Start(wall, wall, radius=r),
                LineTo(WEB_START_MM-rib, wall),
                LineTo(right-rib, near, radius=r),
                LineTo(left, near, radius=r),
                LineTo(wall, cross, radius=r),
                Close(radius=r),
            ])
        body = body - opening.extrude(height)
        with Sketch("Upper corner window", plane=Plane.XY) as opening:
            Path2D([
                Start(wall, cross+rib, radius=r),
                LineTo(left, near+rib),
                LineTo(left, far-rib, radius=r),
                LineTo(wall, far+2-rib, radius=r),
                Close(radius=r),
            ])
        body = body - opening.extrude(height)
        return body.chamfer(EDGE_CHAMFER_MM, edges=Edges.from_faces(Faces.TOP))

    def _foot(self):
        """Preserve the R18 outside corner and both flat rail seats."""
        arm = self.arm_length_mm
        long = self.long_arm_mm
        depth = d.PROFILE_HEIGHT_MM
        diagonal = -depth / cadmath.sqrt(2)
        with Sketch("Two rail seats", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0), Right(arm, name="seat_x"),
                Down(depth, name="end_x"),
                Left(arm, radius=CORNER_RADIUS_MM, name="outer_x"),
                ArcTo(through=(diagonal, diagonal), end=(-depth, 0), name="round"),
                Up(long, name="outer_y"),
                Right(depth, radius=CORNER_RADIUS_MM, name="end_y"),
                Close(name="seat_y"),
            ])
        foot = sketch.extrude(self.foot_thickness_mm)
        return foot.chamfer(
            EDGE_CHAMFER_MM,
            edges=(Edges.from_profile("end_x", sides="top")
                   + Edges.from_profile("outer_x", sides="top")
                   + Edges.from_profile("round", sides="top")
                   + Edges.from_profile("outer_y", sides="top")
                   + Edges.from_profile("end_y", sides="top")),
            tangent_chain=True,
        )

    def _rail_holes(self, body):
        """Two pairs of beveled rail bores in the original fixing walls."""
        first = self.rail_hole_first_mm
        spacing = self.rail_hole_second_mm-first
        wall = self.wall_thickness_mm
        radius = half(self.rail_bolt_diameter_mm)
        c = ENTRY_CHAMFER_MM
        z = self.foot_thickness_mm + half(d.PROFILE_WIDTH_MM)
        with Sketch("Short rail bore", plane=Plane.XY, origin=(first, 0, z)) as section:
            Path2D([
                Start(0, 0), Right(radius+c), LineTo(radius, c),
                Up(wall-2*c), LineTo(radius+c, wall), Left(radius+c), Close(),
            ])
        bore = section.revolve(axis=Axis.Y)
        body = body - bore
        body = body.linear_pattern(bore, count=2, spacing=spacing, direction=Axis.X)

        with Sketch("Long rail bore", plane=Plane.XY, origin=(0, first, z)) as section:
            Path2D([
                Start(0, 0), Up(radius+c), LineTo(c, radius),
                Right(wall-2*c), LineTo(wall, radius+c), Down(radius+c), Close(),
            ])
        bore = section.revolve(axis=Axis.X)
        body = body - bore
        return body.linear_pattern(bore, count=2, spacing=spacing, direction=Axis.Y)

    def _worktop_fixing(self, body, height):
        """Flat washer seat and the same two entry bevels as the seam support."""
        shaft = half(self.mft_screw_diameter_mm)
        access = half(self.screwdriver_clearance_diameter_mm)
        seat = height-self.screw_seat_thickness_mm
        c = ENTRY_CHAMFER_MM
        with Sketch("M8 access and flat washer seat", plane=Plane.XZ,
                    origin=(self.fixing_x_mm, self.fixing_y_mm, 0)) as section:
            Path2D([
                Start(0, 0), Right(access+c), LineTo(access, c),
                Up(seat-c), Left(access-shaft), Up(height-seat-c),
                LineTo(shaft+c, height), Left(shaft+c), Close(),
            ])
        return body-section.revolve(axis=Axis.Z)
