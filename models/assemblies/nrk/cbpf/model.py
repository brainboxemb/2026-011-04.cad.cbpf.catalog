"""Initial NRK reference assembly; remaining parts are pending."""

from cbpf import *
from nrk_fittings import FastenerRail, SupportPanel
from nrk_perforated_panel import PerforatedPanel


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


@assembly
class NRK:
    """Partial reference-state reconstruction, with provisional datum centers."""

    def __init__(self, panel_width_mm=400, panel_thickness_mm=12, base_depth_mm=361):
        self.panel_width_mm = panel_width_mm
        self.panel_thickness_mm = panel_thickness_mm
        self.base_depth_mm = base_depth_mm

    def build(self):
        # World X spans the cabinet width. World Z rises from the base.
        # Each panel is made in its local XY plane before assembly placement.
        # Inclined panel centers and angles preserve the supplied STEP pose;
        # their final functional datum relationships still need confirmation.
        base = BasePanel(
            self.panel_width_mm, self.base_depth_mm, self.panel_thickness_mm
        ).move(y=self.base_depth_mm / 2, z=self.panel_thickness_mm / 2)
        rear = RearPanel(self.panel_width_mm, self.panel_thickness_mm).rotate(
            x=90
        ).move(y=363.25, z=127.75)
        inclined = InclinedSheet(self.panel_width_mm - 0.5).rotate(x=-45).move(
            x=0.25, y=224.59879661075, z=412.00681952075
        )
        upper = UpperPanel(self.panel_width_mm, self.panel_thickness_mm).rotate(
            x=15
        ).move(y=31.34231841263634, z=554.7731962751251)
        detached = DetachedPanel(
            self.panel_width_mm - 1, self.panel_thickness_mm
        ).rotate(x=90).move(x=-0.5, y=-7.5, z=-339.831799854)
        support_right = SupportPanel(self.panel_thickness_mm).rotate(x=90).move(
            x=165, y=28.25, z=183
        )
        support_left = support_right.copy(name="Left support").rotate(y=180).move(
            x=-330
        )
        rail = FastenerRail(self.panel_width_mm, self.panel_thickness_mm).rotate(
            x=90
        ).move(y=6, z=27)
        perforated = PerforatedPanel(
            self.panel_width_mm, 400, self.panel_thickness_mm
        ).rotate(x=-45).move(y=159.89574192415674, z=358.26948835834327)
        return (
            base + rear + inclined + upper + detached
            + support_right + support_left + rail + perforated
        )


model = NRK()
