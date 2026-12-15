"""Straight MFT rail support with its print-bed datum at local Z=0."""

from cbpf import *

from mounting_rail_m8 import (
    PROFILE_WIDTH_MM as RAIL_HEIGHT_MM,
    PROFILE_HEIGHT_MM as RAIL_DEPTH_MM,
)

SHOULDER_RATIO = 0.3
ACCESS_HALF_MM = 7
ACCESS_SHOULDER_MM = 3
OUTER_CHAMFER_MM = 0.8
ENTRY_CHAMFER_MM = 0.4
WOOD_SCREW_SPACING_MM = 25


@component
class MFTRailSupportBracket:
    """Support one long rail and provide two optional upward fixings beside the worktop seam."""

    length_mm = 75
    support_depth_mm = 35
    wall_thickness_mm = 5
    foot_thickness_mm = 6
    rail_bolt_diameter_mm = 8.5
    rail_bolt_end_offset_mm = 12.5
    mft_screw_y_mm = 22
    mft_screw_diameter_mm = 5.5
    mft_screw_head_diameter_mm = 10.5
    screwdriver_clearance_diameter_mm = 14
    screw_seat_thickness_mm = 5

    def build(self):
        """Close and finish the support before opening its fastener passages."""
        height = RAIL_HEIGHT_MM + self.foot_thickness_mm
        body = self._stock(height) + self._foot()
        body = body.chamfer(OUTER_CHAMFER_MM, edges=Edges.from_faces(Faces.BOTTOM))
        body = self._bolt_access(body)
        body = self._rail_holes(body)
        return self._wood_screw_access(body, height)

    def _stock(self, height):
        """Make a symmetric tapered support, with the rail on local Y=0."""
        length = self.length_mm
        shoulder = length * SHOULDER_RATIO

        #                 inward +Y
        #            _________
        #           /    o    \\
        #          /           \\
        #         |_____________|
        #         |  rail foot  |
        #         +-------------> +X
        with Sketch("Tapered support", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(length),
                Up(self.wall_thickness_mm),
                LineTo(length - shoulder, self.support_depth_mm),
                Left(length - 2 * shoulder),
                LineTo(0, self.wall_thickness_mm),
                Close(),
            ])
        stock = sketch.extrude(height)
        return stock.chamfer(
            OUTER_CHAMFER_MM,
            edges=Edges.VERTICAL + Edges.from_faces(Faces.TOP),
        )

    def _foot(self):
        """Retain the flat bearing surface beneath the 18 mm rail depth."""
        with Sketch("Rail seat", plane=Plane.XY) as sketch:
            Path2D([
                Start(0, 0),
                Right(self.length_mm, name="rail_joint"),
                Down(RAIL_DEPTH_MM, name="end_right"),
                Left(self.length_mm, name="outer"),
                Close(name="end_left"),
            ])
        foot = sketch.extrude(self.foot_thickness_mm)
        return foot.chamfer(
            OUTER_CHAMFER_MM,
            edges=(Edges.from_profile("end_right", sides="top")
                   + Edges.from_profile("outer", sides="top")
                   + Edges.from_profile("end_left", sides="top")
                   + Edges.at_end("end_right") + Edges.at_start("end_left")),
        )

    def _bolt_access(self, body):
        """Open two tool passages with roofs rising at 45 degrees."""
        z = self.foot_thickness_mm + half(RAIL_HEIGHT_MM)
        first = self.rail_bolt_end_offset_mm
        second = self.length_mm - first
        with Sketch("Bolt access", plane=Plane.XZ, offset=-self.wall_thickness_mm) as sketch:
            for station in (first, second):
                Path2D([
                    Start(station - ACCESS_HALF_MM, z - ACCESS_HALF_MM),
                    Right(2 * ACCESS_HALF_MM),
                    Up(ACCESS_HALF_MM + ACCESS_SHOULDER_MM),
                    LineTo(station, z + ACCESS_SHOULDER_MM + ACCESS_HALF_MM),
                    LineTo(station - ACCESS_HALF_MM, z + ACCESS_SHOULDER_MM),
                    Close(),
                ])
        return body - sketch.extrude(-self.support_depth_mm)

    def _rail_holes(self, body):
        """Pattern the two rail clearance holes with shallow entry bevels."""
        first = self.rail_bolt_end_offset_mm
        hole = CountersinkHole(
            d=self.rail_bolt_diameter_mm,
            countersink_d=self.rail_bolt_diameter_mm + 2 * ENTRY_CHAMFER_MM,
            depth=self.wall_thickness_mm,
            direction=Vector(0, 1, 0),
        ).at(first, 0, self.foot_thickness_mm + half(RAIL_HEIGHT_MM))
        body = body + hole
        return body.linear_pattern(
            hole, count=2, spacing=self.length_mm - 2 * first, direction=Axis.X,
        )

    def _wood_screw_access(self, body, height):
        """Keep a continuous 45-degree seats and accessible driver entries."""
        radius = half(self.screwdriver_clearance_diameter_mm)
        head = half(self.mft_screw_head_diameter_mm)
        bore = half(self.mft_screw_diameter_mm)
        seat = height - self.screw_seat_thickness_mm
        lower = seat - radius + head
        upper = seat + head - bore
        entry = ENTRY_CHAMFER_MM
        # The seam lies at the bracket centre. Keep the two optional
        # wood fixings to either side, not through the seam itself.
        middle = half(self.length_mm)
        half_spacing = half(WOOD_SCREW_SPACING_MM)
        for x in (middle - half_spacing, middle + half_spacing):
            with Sketch("Wood screw and driver", plane=Plane.XZ,
                        origin=(x, self.mft_screw_y_mm, 0)) as section:
                Path2D([
                    Start(0, 0),
                    Right(radius + entry),
                    LineTo(radius, entry),
                    Up(lower - entry),
                    LineTo(bore, upper),
                    Up(height - entry - upper),
                    LineTo(bore + entry, height),
                    Up(1),
                    Left(bore + entry),
                    Close(),
                ])
            body = body - section.revolve(axis=Axis.Z)
        return body
