"""Printable MFT rail corner bracket; support-foot underside at local Z=0."""

from cbpf import (
    FRONT, LEFT, Axis, Close, Down, Hole, Left, LineTo,
    Path2D, Plane, Right, Sketch, Start, Up, Vector, component, half,
)

# The rail's local X becomes vertical in the installed corner; its local
# Z becomes the horizontal depth. Reuse its fixed section interface.
from mounting_rail_m8 import (
    PROFILE_WIDTH_MM as RAIL_HEIGHT_MM,
    PROFILE_HEIGHT_MM as RAIL_DEPTH_MM,
)


# A 14 mm wide tool passage with a 45-degree roof clears a 13 mm socket head.
BOLT_ACCESS_HALF_MM = 7
BOLT_ACCESS_SHOULDER_MM = 3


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
    # None preserves the standard symmetric hole layout.
    rail_hole_first_x_mm = None
    rail_hole_second_x_mm = None

    mft_screw_diameter_mm = 5.5
    mft_screw_head_diameter_mm = 10.5
    screwdriver_clearance_diameter_mm = 14
    mft_screw_x_mm = 20
    mft_screw_y_mm = 20

    def build(self):
        """Close the corner, retain the rail seats and provide fastener access."""
        arm_height_mm = RAIL_HEIGHT_MM + self.foot_thickness_mm
        core = self._corner_block(arm_height_mm)
        core = self._bolt_access(core)
        body = self._walls(arm_height_mm) + core + self._support_foot()
        body = self._rail_holes(body)
        return self._worktop_screw_access(body, arm_height_mm)

    def _corner_block(self, arm_height_mm):
        """Extrude a continuous triangular block from the print-bed datum."""
        with Sketch("Closed corner", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(self.corner_leg_mm),
                LineTo(0, self.corner_leg_mm),
                Close(),
            ])
        return sketch.extrude(arm_height_mm)

    def _x_stations(self):
        """Use the installed X-arm bolt stations when they differ."""
        return (
            self.rail_hole_first_mm if self.rail_hole_first_x_mm is None
            else self.rail_hole_first_x_mm,
            self.rail_hole_second_mm if self.rail_hole_second_x_mm is None
            else self.rail_hole_second_x_mm,
        )

    def _bolt_access(self, core):
        # Cut the core before joining the fixing walls so the bolt seats
        # stay intact. The passage roofs rise at 45 degrees from each side.
        core = self._access_passages(
            core, Plane.XZ, -self.wall_thickness_mm,
            -self.arm_length_mm, self._x_stations(),
        )
        return self._access_passages(
            core, Plane.YZ, self.wall_thickness_mm, self.arm_length_mm,
            (self.rail_hole_first_mm, self.rail_hole_second_mm),
        )

    def _access_passages(self, core, plane, offset, distance, stations):
        center_z = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        half_width = BOLT_ACCESS_HALF_MM
        shoulder = BOLT_ACCESS_SHOULDER_MM
        #          /\
        #         /  \   45 degree roof
        #        |    |
        #        |____|  14 mm wide
        with Sketch("Bolt tool passages", plane=plane, offset=offset) as sketch:
            for station in stations:
                Path2D([
                    Start(station - half_width, center_z - half_width),
                    Right(2 * half_width),
                    Up(half_width + shoulder),
                    LineTo(station, center_z + shoulder + half_width),
                    LineTo(station - half_width, center_z + shoulder),
                    Close(),
                ])
        return core - sketch.extrude(distance)

    def _worktop_screw_access(self, body, arm_height_mm):
        """Open the driver passage from below with a continuous 45-degree seat."""
        radius = half(self.screwdriver_clearance_diameter_mm)
        head = half(self.mft_screw_head_diameter_mm)
        bore = half(self.mft_screw_diameter_mm)
        seat_z = arm_height_mm - self.screw_seat_thickness_mm
        lower = seat_z - (radius - head)
        upper = seat_z + head - bore
        with Sketch("Driver and screw seat", plane=Plane.XZ,
                    origin=(self.mft_screw_x_mm, self.mft_screw_y_mm, 0)) as section:
            Path2D([
                Start(0, 0),
                Right(radius),
                Up(lower),
                LineTo(bore, upper),
                Up(arm_height_mm + 1 - upper),
                Left(bore),
                Close(),
            ])
        return body - section.revolve(axis=Axis.Z)

    def _walls(self, arm_height_mm):
        """Extrude the continuous L-shaped rail fixing walls from Z=0."""
        arm_length_mm = self.arm_length_mm
        wall_mm = self.wall_thickness_mm

        # Vertical walls, XY profile, extruded up from the support-foot underside.
        # F <--- E
        # |      ^
        # |      |
        # |      D <---------------- C
        # |                          ^
        # A -----------------------> B
        # (0,0)
        with Sketch("Walls", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(arm_length_mm),
                Up(wall_mm),
                Left(arm_length_mm - wall_mm),
                Up(arm_length_mm - wall_mm),
                Left(wall_mm),
                Close(),
            ])

        return sketch.extrude(arm_height_mm)

    def _support_foot(self):
        """Make the continuous rail seat with an R18 outside corner."""
        arm_length_mm = self.arm_length_mm

        # Continuous support foot; round only the outside corner D.
        # E -----> F
        # ^        |
        # |        |
        # |        A ---------------------> B
        # |      (0,0)                       |
        # D <------------------------------ C
        # R18 at D, tangent to both outer edges.
        with Sketch("Support feet", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(arm_length_mm),
                Down(RAIL_DEPTH_MM),
                Left(arm_length_mm + RAIL_DEPTH_MM),
                Up(arm_length_mm + RAIL_DEPTH_MM),
                Right(RAIL_DEPTH_MM),
                Close(),
            ])

        foot = sketch.extrude(self.foot_thickness_mm)
        return foot.fillet(
            RAIL_DEPTH_MM,
            edges=FRONT + LEFT,
        )

    def _rail_holes(self, body):
        """Drill the perpendicular walls at the rail's center height."""
        wall_mm = self.wall_thickness_mm
        # Place the first bore, then pattern to the second station on each arm.
        # X-arm station overrides are used at the opposite end of a cut rail.
        hole_z_mm = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        hole_spacing_mm = self.rail_hole_second_mm - self.rail_hole_first_mm
        first_x_mm, second_x_mm = self._x_stations()

        hole = Hole(
            d=self.rail_bolt_diameter_mm,
            depth=wall_mm,
            direction=Vector(0, -1, 0),
        ).at(first_x_mm, wall_mm, hole_z_mm)
        body = body + hole
        body = body.linear_pattern(
            hole, count=2, spacing=second_x_mm - first_x_mm, direction=Axis.X
        )

        hole = Hole(
            d=self.rail_bolt_diameter_mm,
            depth=wall_mm,
            direction=Vector(-1, 0, 0),
        ).at(wall_mm, self.rail_hole_first_mm, hole_z_mm)
        body = body + hole
        body = body.linear_pattern(
            hole, count=2, spacing=hole_spacing_mm, direction=Axis.Y
        )

        return body

