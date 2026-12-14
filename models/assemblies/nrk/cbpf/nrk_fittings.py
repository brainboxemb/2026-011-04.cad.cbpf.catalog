"""Machined supports and recessed fastener rail in their local XY frames."""

from math import sqrt

from cbpf import *


@component
class SupportPanel:
    """One profiled support; the opposite side uses a linked occurrence."""

    def __init__(self, thickness_mm):
        self.thickness_mm = thickness_mm

    def build(self):
        WIDTH_MM = 70
        OUTER_HEIGHT_MM = 60
        INNER_HEIGHT_MM = 30
        OUTER_LAND_MM = 6
        CORNER_RADIUS_MM = 1
        # The outer edge is full height. Two straight slopes narrow the
        # section toward the inner edge. The slot is centered on that section.
        profile = Path2D([
            Start(-WIDTH_MM / 2, -INNER_HEIGHT_MM / 2, radius=CORNER_RADIUS_MM),
            LineTo(WIDTH_MM / 2 - OUTER_LAND_MM, -OUTER_HEIGHT_MM / 2),
            Right(OUTER_LAND_MM, radius=CORNER_RADIUS_MM),
            Up(OUTER_HEIGHT_MM, radius=CORNER_RADIUS_MM),
            Left(OUTER_LAND_MM, radius=CORNER_RADIUS_MM),
            LineTo(-WIDTH_MM / 2, INNER_HEIGHT_MM / 2, radius=CORNER_RADIUS_MM),
            Close(radius=CORNER_RADIUS_MM),
        ])
        body = profile.extrude(self.thickness_mm, dir=Direction.BOTH)
        GROOVE_WIDTH_MM = 12.5
        GROOVE_DEPTH_MM = 6
        groove = Box(WIDTH_MM + 2, GROOVE_WIDTH_MM, GROOVE_DEPTH_MM + 1).move(
            z=(self.thickness_mm - GROOVE_DEPTH_MM + 1) / 2
        )
        return body - groove


@component
class FastenerRail:
    """Rounded rail with a relieved hexagonal pocket and a through bore."""

    def __init__(self, width_mm, thickness_mm):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = Box(self.width_mm, 30, self.thickness_mm).fillet(
            1, edges=Edges.VERTICAL
        )
        body = body + Hole(d=5.5, through_all=True).on(body.top)
        return self._cut_fastener_recess(body)

    def _cut_fastener_recess(self, body):
        HEX_FLATS_MM = 8
        POCKET_DEPTH_MM = 4
        RELIEF_RADIUS_MM = 1.5
        pocket_floor = self.thickness_mm / 2 - POCKET_DEPTH_MM
        pocket = RegularPolygon2D(sides=6, across_flats=HEX_FLATS_MM).extrude(
            POCKET_DEPTH_MM + 1
        ).move(z=pocket_floor)
        body = body - pocket
        # Six circular cutter reliefs extend across the hexagon corners.
        # These are dogbone reliefs, not fillets of the hexagon.
        relief_offset = HEX_FLATS_MM / sqrt(3) - RELIEF_RADIUS_MM
        relief = Cylinder(
            r=RELIEF_RADIUS_MM, h=POCKET_DEPTH_MM + 1, anchor=Anchor.BOTTOM
        ).move(x=relief_offset, z=pocket_floor)
        body = body - relief
        return body.circular_pattern(relief, count=6, axis=Axis.Z)
