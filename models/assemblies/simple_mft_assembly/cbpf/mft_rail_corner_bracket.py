"""Printable MFT rail corner bracket; support-foot underside at local Z=0."""

from cbpf import *

# The installed rail turns its local X vertical and its local Z horizontal.
from mounting_rail_m8 import (
    PROFILE_WIDTH_MM as RAIL_HEIGHT_MM,
    PROFILE_HEIGHT_MM as RAIL_DEPTH_MM,
)


BOLT_ACCESS_HALF_MM = 7
BOLT_ACCESS_SHOULDER_MM = 3
OUTER_CHAMFER_MM = 0.8
ENTRY_CHAMFER_MM = 0.4


@component
class MFTRailCornerBracket:
    """Support and fasten two perpendicular M8 rails beneath a worktop."""

    arm_length_mm = 75
    wall_thickness_mm = 5
    corner_leg_mm = 55
    screw_seat_thickness_mm = 5
    foot_thickness_mm = 6

    rail_bolt_diameter_mm = 8.5
    rail_hole_first_mm = 12.5
    rail_hole_second_mm = 62.5

    # Optional independent X-arm centres for a cut-to-length rail end.
    rail_hole_first_x_mm = None
    rail_hole_second_x_mm = None

    mft_screw_diameter_mm = 5.5
    mft_screw_head_diameter_mm = 10.5
    screwdriver_clearance_diameter_mm = 14
    mft_screw_x_mm = 20
    mft_screw_y_mm = 20

    def build(self):
        """Finish the stock before drilling and opening the tool passages."""
        arm_height_mm = RAIL_HEIGHT_MM + self.foot_thickness_mm
        body = self._corner_stock(arm_height_mm) + self._support_foot()
        # One uninterrupted bottom face before the holes are cut. This
        # edge break also keeps first-layer expansion off the outer rim.
        body = body.chamfer(OUTER_CHAMFER_MM, edges=Edges.from_faces(Faces.BOTTOM))
        body = self._bolt_access(body)
        body = self._rail_holes(body)
        return self._worktop_screw_access(body, arm_height_mm)

    def _corner_stock(self, arm_height_mm):
        """Extrude the two fixing arms and the triangular core as one outline."""
        arm = self.arm_length_mm
        wall = self.wall_thickness_mm
        shoulder = self.corner_leg_mm - wall

        # Y
        # ^  ┌──┐
        # |  │  │
        # |  │  ╲  diagonal: X + Y = corner_leg_mm
        # |  │    ╲__________
        # |  └───────────────┘ -> X
        #    (0,0)         arm
        with Sketch("Closed corner stock", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(arm, name="rail_x"),
                Up(wall, name="end_x"),
                Left(arm - shoulder, name="inside_x"),
                LineTo(wall, shoulder, name="diagonal"),
                Up(arm - shoulder, name="inside_y"),
                Left(wall, name="end_y"),
                Close(name="rail_y"),
            ])
        stock = sketch.extrude(arm_height_mm)
        # Bevel the worktop perimeter and four arm-end edges. Leave
        # the inside rail corner and diagonal shoulder junctions sharp.
        return stock.chamfer(
            OUTER_CHAMFER_MM,
            edges=(Edges.from_faces(Faces.TOP)
                   + Edges.at_start("end_x") + Edges.at_end("end_x")
                   + Edges.at_start("end_y") + Edges.at_end("end_y")),
        )

    def _support_foot(self):
        """Build the R18 rail seat and bevel only its exposed outside edges."""
        arm = self.arm_length_mm
        depth = RAIL_DEPTH_MM
        diagonal = -depth / cadmath.sqrt(2)
        with Sketch("Support feet", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(arm, name="seat_x"),
                Down(depth, name="end_x"),
                Left(arm, name="outer_x"),
                ArcTo(through=(diagonal, diagonal), end=(-depth, 0), name="round"),
                Up(arm, name="outer_y"),
                Right(depth, name="end_y"),
                Close(name="seat_y"),
            ])
        foot = sketch.extrude(self.foot_thickness_mm)
        # The edges against the fixing arms must remain square so the
        # joined stock has no groove below the rail.
        return foot.chamfer(
            OUTER_CHAMFER_MM,
            edges=(Edges.from_profile("end_x", sides="top")
                   + Edges.from_profile("outer_x", sides="top")
                   + Edges.from_profile("round", sides="top")
                   + Edges.from_profile("outer_y", sides="top")
                   + Edges.from_profile("end_y", sides="top")
                   + Edges.at_end("end_x") + Edges.at_start("end_y")),
        )

    def _x_stations(self):
        """Use the installed X-arm bolt stations when they differ."""
        return (
            self.rail_hole_first_mm if self.rail_hole_first_x_mm is None
            else self.rail_hole_first_x_mm,
            self.rail_hole_second_mm if self.rail_hole_second_x_mm is None
            else self.rail_hole_second_x_mm,
        )

    def _bolt_access(self, body):
        """Open the two perpendicular rows of support-free tool passages."""
        body = self._access_passages(
            body, Plane.XZ, -self.wall_thickness_mm,
            -self.arm_length_mm, self._x_stations(),
        )
        return self._access_passages(
            body, Plane.YZ, self.wall_thickness_mm, self.arm_length_mm,
            (self.rail_hole_first_mm, self.rail_hole_second_mm),
        )

    def _access_passages(self, body, plane, offset, distance, stations):
        center_z = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        half_width = BOLT_ACCESS_HALF_MM
        shoulder = BOLT_ACCESS_SHOULDER_MM
        #          /\
        #         /  \   45 degree roof
        #        |    |
        #        |____|  14 mm wide
        # Clip the near edge to the adjacent rail wall. This retains
        # both fixing walls even when wall_thickness_mm grows to 6 mm.
        with Sketch("Bolt tool passages", plane=plane, offset=offset) as sketch:
            for station in stations:
                left = cadmath.max(station - half_width, self.wall_thickness_mm)
                with_roof = center_z + shoulder + left - (station - half_width)
                Path2D([
                    Start(left, center_z - half_width),
                    LineTo(station + half_width, center_z - half_width),
                    Up(half_width + shoulder),
                    LineTo(station, center_z + shoulder + half_width),
                    LineTo(left, with_roof),
                    Close(),
                ])
        return body - sketch.extrude(distance)

    def _rail_holes(self, body):
        """Drill the rails' clearance holes with shallow 45-degree entry rims."""
        wall = self.wall_thickness_mm
        hole_z = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        diameter = self.rail_bolt_diameter_mm
        first_x, second_x = self._x_stations()
        first_y = self.rail_hole_first_mm
        # Drill from the rail side: the small relief is not the bolt seat.
        hole = CountersinkHole(
            d=diameter, countersink_d=diameter + 2 * ENTRY_CHAMFER_MM,
            depth=wall, direction=Vector(0, 1, 0),
        ).at(first_x, 0, hole_z)
        body = body + hole
        body = body.linear_pattern(
            hole, count=2, spacing=second_x - first_x, direction=Axis.X,
        )

        hole = CountersinkHole(
            d=diameter, countersink_d=diameter + 2 * ENTRY_CHAMFER_MM,
            depth=wall, direction=Vector(1, 0, 0),
        ).at(0, first_y, hole_z)
        body = body + hole
        return body.linear_pattern(
            hole, count=2, spacing=self.rail_hole_second_mm - first_y, direction=Axis.Y,
        )

    def _worktop_screw_access(self, body, arm_height_mm):
        """Revolve the entry reliefs, driver access and original screw seat."""
        radius = half(self.screwdriver_clearance_diameter_mm)
        head = half(self.mft_screw_head_diameter_mm)
        bore = half(self.mft_screw_diameter_mm)
        seat_z = arm_height_mm - self.screw_seat_thickness_mm
        lower = seat_z - (radius - head)
        upper = seat_z + head - bore
        entry = ENTRY_CHAMFER_MM
        # The lower and upper 0.4 mm bevels are separate from the
        # original 45-degree cone that seats the countersunk screw.
        with Sketch("Driver and screw seat", plane=Plane.XZ,
                    origin=(self.mft_screw_x_mm, self.mft_screw_y_mm, 0)) as section:
            Path2D([
                Start(0, 0),
                Right(radius + entry),
                LineTo(radius, entry),
                Up(lower - entry),
                LineTo(bore, upper),
                Up(arm_height_mm - entry - upper),
                LineTo(bore + entry, arm_height_mm),
                Up(1),
                Left(bore + entry),
                Close(),
            ])
        return body - section.revolve(axis=Axis.Z)
