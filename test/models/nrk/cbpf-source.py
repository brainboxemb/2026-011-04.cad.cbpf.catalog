"""NRK assembly; the parts are built in their own machining frames."""

from cbpf import *
from nrk_cross_panels import LowerCrossPanel, UpperCrossPanel
from nrk_fittings import FastenerRail, SupportPanel
from nrk_handle_cover import LeftSteppedCover, RightCoverInsert, RightRecessedCover
from nrk_handle_brackets import (
    LeftFrontHandleBracket, LeftRearHandleBracket,
    RightFrontHandleBracket, RightRearHandleBracket,
)
from nrk_upper_handle_panels import LeftUpperHandlePanel, RightUpperHandlePanel
from nrk_side_panels import LeftSidePanel, RightSidePanel
from nrk_stepped_block import SteppedBlock
from nrk_panels import BasePanel, DetachedPanel, InclinedSheet, RearPanel, UpperPanel
from nrk_perforated_panel import PerforatedPanel


@assembly
class NRK:
    """Complete nominal reference-state reconstruction; functional datums remain provisional."""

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
        upper_cross = UpperCrossPanel(
            self.panel_width_mm, self.panel_thickness_mm
        ).move(y=25, z=183)
        lower_cross = LowerCrossPanel(
            self.panel_width_mm, self.panel_thickness_mm
        ).move(y=136.25, z=106)
        block = SteppedBlock().move(x=-0.075617781, y=94, z=12)
        cover_insert = RightCoverInsert().rotate(y=30).move(
            x=161.6570945882, y=111.25, z=153.4163429470
        )
        # Machined inside faces point toward the cabinet center.
        left_side = LeftSidePanel(self.panel_thickness_mm).rotate(
            x=90, z=90
        ).move(x=-202)
        right_side = RightSidePanel(self.panel_thickness_mm).rotate(
            x=90, z=90
        ).move(x=202)
        left_cover = LeftSteppedCover().rotate(y=-30).move(
            x=-159.1570945903, y=111.5, z=149.0862159323
        )
        right_handle_upper = RightUpperHandlePanel().rotate(
            x=90, z=90
        ).rotate(y=30).move(x=158.4817517651, y=111.25, z=230.016487846)
        left_handle_upper = LeftUpperHandlePanel().rotate(
            x=90, z=90
        ).rotate(y=-30).move(x=-158.4817517649, y=111.5, z=230.0164878461)
        right_cover = RightRecessedCover().rotate(y=30).move(
            x=158.1570945898, y=111.25, z=147.3541651239
        )
        right_front = RightFrontHandleBracket(self.panel_thickness_mm).rotate(x=90).move(y=40)
        left_front = LeftFrontHandleBracket(self.panel_thickness_mm).rotate(x=90).move(y=40.25)
        right_rear = RightRearHandleBracket(self.panel_thickness_mm).rotate(x=90).move(y=182.5)
        left_rear = LeftRearHandleBracket(self.panel_thickness_mm).rotate(x=90).move(y=182.75)
        return (
            base + rear + inclined + upper + detached
            + support_right + support_left + rail + perforated
            + upper_cross + lower_cross + block + cover_insert
            + left_side + right_side + left_cover
            + right_handle_upper + left_handle_upper + right_cover
            + right_front + left_front + right_rear + left_rear
        )


model = NRK()

# Review presentation only; keep the physical assembly active by default.
model.with_exploded_view("Exploded", scale=1.5).show_assembled()
