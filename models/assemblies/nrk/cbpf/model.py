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
        REFERENCE_HALF_WIDTH_MM = 200
        half_width = self.panel_width_mm / 2
        side_shift = half_width - REFERENCE_HALF_WIDTH_MM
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
        # Copy at the identity pose, then place each linked support once.
        support_right = SupportPanel(self.panel_thickness_mm)
        support_left = support_right.copy(name="Left support")
        support_right.at(x=half_width - 35, y=28.25, z=183, rotation=(90, 0, 0))
        support_left.at(x=35 - half_width, y=28.25, z=183, rotation=(90, 180, 0))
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
        # The side groups follow the transverse panel edge. Their measured
        # offsets and fixed local angles are retained; the central block
        # and central recesses remain at their reference stations.
        #
        #    left side        cabinet center        right side
        #        |<------ panel_width_mm ------>|
        #       -half_width                    +half_width
        cover_insert = RightCoverInsert().at(
            x=161.6570945882 + side_shift, y=111.25, z=153.4163429470,
            rotation=(0, 30, 0),
        )
        # The side panel centers are 2 mm beyond the transverse panel edges.
        left_side = LeftSidePanel(self.panel_thickness_mm).at(
            x=-half_width - 2, rotation=(90, 0, 90)
        )
        right_side = RightSidePanel(self.panel_thickness_mm).at(
            x=half_width + 2, rotation=(90, 0, 90)
        )
        left_cover = LeftSteppedCover().at(
            x=-159.1570945903 - side_shift, y=111.5, z=149.0862159323,
            rotation=(0, -30, 0),
        )
        right_handle_upper = RightUpperHandlePanel().at(
            x=158.4817517651 + side_shift, y=111.25, z=230.016487846,
            rotation=(120, 0, 90),
        )
        left_handle_upper = LeftUpperHandlePanel().at(
            x=-158.4817517649 - side_shift, y=111.5, z=230.0164878461,
            rotation=(60, 0, 90),
        )
        right_cover = RightRecessedCover().at(
            x=158.1570945898 + side_shift, y=111.25, z=147.3541651239,
            rotation=(0, 30, 0),
        )
        # The bracket profiles use the original cabinet X/Z local datums.
        right_front = RightFrontHandleBracket(self.panel_thickness_mm).at(
            x=side_shift, y=40, rotation=(90, 0, 0)
        )
        left_front = LeftFrontHandleBracket(self.panel_thickness_mm).at(
            x=-side_shift, y=40.25, rotation=(90, 0, 0)
        )
        right_rear = RightRearHandleBracket(self.panel_thickness_mm).at(
            x=side_shift, y=182.5, rotation=(90, 0, 0)
        )
        left_rear = LeftRearHandleBracket(self.panel_thickness_mm).at(
            x=-side_shift, y=182.75, rotation=(90, 0, 0)
        )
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
