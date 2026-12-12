"""Class-based CornerBracket; preserve the production fixing geometry."""

from enum import Enum

from cbpf import (
    Axis, AxisLine, Close, Direction, Down, Edges, Faces, Left,
    Path2D, Plane, Polygon2D, Right, Sketch, Start, Up, component,
)


class CornerType(Enum):
    SHARP = "sharp"
    FILLET = "fillet"
    CHAMFER = "chamfer"


@component
class CornerBracket:
    arm_width_mm = 24
    arm_height_mm = 12
    horizontal_arm_length_mm = 60
    vertical_arm_length_mm = 60

    outer_corner_chamfer_mm = 6
    arm_end_chamfer_mm = 3
    side_edge_chamfer_mm = 2
    elephant_foot_relief_mm = 0.6
    inner_corner_type = CornerType.FILLET
    inner_corner_size_mm = 4

    material_thickness_mm = 12
    bolt_offset_mm = 12
    bolt_spacing_mm = 18
    bolt_y_offset_mm = 0
    bolt_diameter_mm = 5
    bolt_clearance_mm = 0.4
    head_diameter_mm = 10
    head_clearance_mm = 0.4
    head_recess_mm = 1
    bolt_hole_edge_relief_mm = 0.2

    def build(self):
        bracket = self._build_blank()
        bracket = self._finish_inner_corner(bracket)
        bracket = self._chamfer_outer_edges(bracket)
        bracket = self._add_print_relief(bracket)
        return self._cut_mounting_seats(bracket)

    def _build_blank(self):
        wall = self.arm_height_mm
        horizontal = self.horizontal_arm_length_mm
        vertical = self.vertical_arm_length_mm

        # XZ sketch: Up = +Z, Right = +X. SolidCraft features create the bevels.
        # D <---------------- C
        # |                    ^
        # |        A --------> B
        # |        ^
        # E -----> F
        with Sketch("Profile", plane=Plane.XZ) as sketch:
            Path2D([
                Start(0, 0),
                Right(horizontal, name="inner_horizontal"),
                Up(wall, name="horizontal_tip"),
                Left(horizontal + wall, name="outer_horizontal"),
                Down(wall + vertical, name="outer_vertical"),
                Right(wall, name="vertical_tip"),
                Close(name="inner_vertical"),
            ])
        body = sketch.extrude(
            self.arm_width_mm, dir=Direction.BOTH, name="CornerBracket"
        )
        return body

    def _finish_inner_corner(self, body):
        match self.inner_corner_type:
            case CornerType.FILLET:
                body = body.fillet(
                    self.inner_corner_size_mm,
                    edges=Edges.at_start("inner_horizontal"),
                    name="inner_corner",
                )
            case CornerType.CHAMFER:
                body = body.chamfer(
                    self.inner_corner_size_mm,
                    edges=Edges.at_start("inner_horizontal"),
                    name="inner_corner",
                )
            case CornerType.SHARP:
                pass
            case _:
                raise ValueError("Invalid inner corner type")
        return body

    def _chamfer_outer_edges(self, body):
        body = body.chamfer(
            self.outer_corner_chamfer_mm,
            edges=Edges.at_start("outer_vertical"),
            name="outer_corner",
        )
        body = body.chamfer(
            self.arm_end_chamfer_mm,
            edges=Edges.at_end("horizontal_tip") + Edges.at_start("vertical_tip"),
            name="arm_ends",
        )
        # Apply the main structural bevels before the small print relief.
        body = body.chamfer(
            self.side_edge_chamfer_mm,
            edges=(
                Edges.from_profile(
                    "outer_horizontal", "outer_vertical", "horizontal_tip", "vertical_tip"
                )
                + Edges.from_operation("outer_corner", faces=(Faces.FRONT, Faces.BACK))
                + Edges.from_operation("arm_ends", faces=(Faces.FRONT, Faces.BACK))
            ),
            name="side_bevel",
        )
        return body

    def _add_print_relief(self, body):
        # Continuous relief along the exposed perimeter of the mounting
        # faces, including the new edges created by the side bevel.
        # Let the chamfer operation resolve the intersecting corners.
        print_edges = (
            Edges.from_profile("inner_horizontal", "inner_vertical")
            + Edges.at_start("horizontal_tip")
            + Edges.at_end("vertical_tip")
            + Edges.between("side_bevel", "inner_horizontal")
            + Edges.between("side_bevel", "inner_vertical")
        )
        if self.inner_corner_type != CornerType.SHARP:
            print_edges = print_edges + Edges.from_operation(
                "inner_corner", faces=(Faces.FRONT, Faces.BACK)
            )
        body = body.chamfer(
            self.elephant_foot_relief_mm,
            edges=print_edges,
            name="print_relief",
        )
        return body

    def _cut_mounting_seats(self, body):
        wall = self.arm_height_mm
        # One revolved seat and a linear pattern per arm.
        # No separate tool body, overshoot, combine or mirror is intended.
        first = self.material_thickness_mm + self.bolt_offset_mm
        spacing = self.bolt_spacing_mm
        offset = -self.bolt_y_offset_mm
        bore = (self.bolt_diameter_mm + self.bolt_clearance_mm) / 2
        head = (self.head_diameter_mm + self.head_clearance_mm) / 2
        edge = self.bolt_hole_edge_relief_mm
        top = wall - self.head_recess_mm
        lower = top - (head - bore)
        section = (
            (0, 0), (bore + edge, 0), (bore + edge, edge), (bore, edge),
            (bore, lower), (head, top), (head, wall - edge),
            (head + edge, wall - edge), (head + edge, wall), (0, wall),
        )
        with Sketch("Horizontal seat", plane=Plane.XZ, offset=offset) as horizontal_seat:
            Polygon2D([(first + radius, axial) for radius, axial in section])
        horizontal_tool = horizontal_seat.revolve(
            axis=AxisLine(Axis.Z, origin=(first, -offset, 0))
        )
        body = body - horizontal_tool
        body = body.linear_pattern(horizontal_tool, count=2, spacing=spacing, direction=Axis.X)

        with Sketch("Vertical seat", plane=Plane.XZ, offset=offset) as vertical_seat:
            Polygon2D([(-axial, -first + radius) for radius, axial in section])
        # The full turn uses the X-axis direction through the offset seat centre.
        # Reversing the axis direction is unnecessary for a 360-degree cut.
        vertical_tool = vertical_seat.revolve(
            axis=AxisLine(Axis.X, origin=(0, -offset, -first))
        )
        body = body - vertical_tool
        body = body.linear_pattern(vertical_tool, count=2, spacing=spacing,
                                   direction=Axis.Z, reversed=True)

        return body

