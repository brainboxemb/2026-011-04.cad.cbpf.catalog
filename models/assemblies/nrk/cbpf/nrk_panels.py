"""Reusable NRK panel definitions in their machining frames."""

from cbpf import *


@component
class BasePanel:
    def __init__(self, width_mm, depth_mm, thickness_mm):
        self.width_mm = width_mm
        self.depth_mm = depth_mm
        self.thickness_mm = thickness_mm

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.thickness_mm).fillet(
            1, edges=Edges.VERTICAL
        )


@component
class DetachedPanel:
    """Panel supplied separately from the main group, with one access bore."""

    def __init__(self, width_mm, thickness_mm):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        HEIGHT_MM = 540
        BORE_EDGE_DISTANCE_MM = 31
        body = Box(self.width_mm, HEIGHT_MM, self.thickness_mm).fillet(
            2, edges=Edges.VERTICAL
        )
        return body + Hole(d=5.5, through_all=True).on(
            body.top, y=-HEIGHT_MM / 2 + BORE_EDGE_DISTANCE_MM
        )


@component
class RearPanel:
    """Rounded panel with a full-width recess for the bottom interface."""

    def __init__(self, width_mm, thickness_mm):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        HEIGHT_MM = 272
        GROOVE_WIDTH_MM = 12.5
        GROOVE_DEPTH_MM = 4
        GROOVE_OFFSET_MM = 14.25
        body = Box(self.width_mm, HEIGHT_MM, self.thickness_mm).fillet(
            1, edges=Edges.VERTICAL
        )
        # Cut from the local upper face; the recess opens at both X ends.
        groove = Box(
            self.width_mm + 2, GROOVE_WIDTH_MM, GROOVE_DEPTH_MM + 1
        ).move(
            y=-HEIGHT_MM / 2 + GROOVE_OFFSET_MM,
            z=(self.thickness_mm - GROOVE_DEPTH_MM + 1) / 2,
        )
        return body - groove


@component
class InclinedSheet:
    def __init__(self, width_mm):
        self.width_mm = width_mm

    def build(self):
        return Box(self.width_mm, 426, 5)


@component
class UpperPanel:
    """Inclined rounded panel with a full-width groove on its underside."""

    def __init__(self, width_mm, thickness_mm):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        DEPTH_MM = 108
        GROOVE_WIDTH_MM = 8.5
        GROOVE_DEPTH_MM = 4
        GROOVE_END_DISTANCE_MM = 9.25
        body = Box(self.width_mm, DEPTH_MM, self.thickness_mm).fillet(
            1, edges=Edges.VERTICAL
        )
        # The local lower face opens toward the interior of the assembly.
        groove = Box(
            self.width_mm + 2, GROOVE_WIDTH_MM, GROOVE_DEPTH_MM + 1
        ).move(
            y=DEPTH_MM / 2 - GROOVE_END_DISTANCE_MM,
            z=-(self.thickness_mm - GROOVE_DEPTH_MM + 1) / 2,
        )
        return body - groove
