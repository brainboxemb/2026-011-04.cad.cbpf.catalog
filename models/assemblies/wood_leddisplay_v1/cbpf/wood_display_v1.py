"""Original five-panel plywood cabinet with mitred glazing retainers."""
from cbpf import *

import hub75_panel
import wood_display_v1_assemblies
import wood_display_v1_materials
import wood_display_v1_parts

GLASS_WIDTH_MM = 840.0
GLASS_HEIGHT_MM = 360.0
GLASS_THICKNESS_MM = 4.0


@assembly
class Hub75DisplayCase:
    """Assemble the V1 cabinet around a fixed window and five panels."""

    render_detail = hub75_panel.RenderDetail.BASIC

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    panel_recess_depth_mm = 25.0
    frame_wood_thickness_mm = 12.0
    panel_wood_thickness_mm = 9.0
    cabinet_depth_mm = 100.0
    roof_front_overhang_mm = 10.0
    roof_rear_overhang_mm = 1.0
    corner_radius_mm = 4.0
    bracket_width_mm = 24.0
    glazing_wood_width_mm = 12.0
    glazing_wood_depth_mm = 12.0

    def build(self):
        opening_bottom = self.frame_wood_thickness_mm
        self._install_panels(opening_bottom)
        self._install_wood_frame()
        self._install_corner_brackets()
        self._install_glazing_frame(opening_bottom)
        self._install_window(opening_bottom)

    def _install_panels(self, opening_bottom):
        wood_display_v1_assemblies.HUB75Panels.instance(
            render_detail=self.render_detail,
            opening_height_mm=self.opening_height_mm,
            opening_bottom_z_mm=opening_bottom,
            panel_recess_depth_mm=self.panel_recess_depth_mm,
        )

    def _install_wood_frame(self):
        wood_display_v1_assemblies.WoodFrame.instance(
            opening_width_mm=self.opening_width_mm,
            opening_height_mm=self.opening_height_mm,
            frame_wood_thickness_mm=self.frame_wood_thickness_mm,
            panel_wood_thickness_mm=self.panel_wood_thickness_mm,
            cabinet_depth_mm=self.cabinet_depth_mm,
            roof_front_overhang_mm=self.roof_front_overhang_mm,
            roof_rear_overhang_mm=self.roof_rear_overhang_mm,
            corner_radius_mm=self.corner_radius_mm,
        )

    def _install_corner_brackets(self):
        wood_display_v1_assemblies.CornerBrackets.instance(
            opening_width_mm=self.opening_width_mm,
            opening_height_mm=self.opening_height_mm,
            frame_wood_thickness_mm=self.frame_wood_thickness_mm,
            cabinet_depth_mm=self.cabinet_depth_mm,
            bracket_width_mm=self.bracket_width_mm,
            corner_radius_mm=self.corner_radius_mm,
        )

    def _install_glazing_frame(self, opening_bottom):
        wood_display_v1_assemblies.GlassFrame.instance(
            opening_width_mm=self.opening_width_mm,
            opening_height_mm=self.opening_height_mm,
            opening_bottom_z_mm=opening_bottom,
            glazing_wood_width_mm=self.glazing_wood_width_mm,
            glazing_wood_depth_mm=self.glazing_wood_depth_mm,
        )

    def _install_window(self, opening_bottom):
        # Window stock remains fixed; center it vertically in the opening
        # and seat its front face against the rear of the glazing retainers.
        wood_display_v1_parts.Board.with_material(wood_display_v1_materials.PLEXIGLASS).instance(
            name="Window", width_mm=GLASS_WIDTH_MM,
            depth_mm=GLASS_THICKNESS_MM, height_mm=GLASS_HEIGHT_MM,
        ).at(y=self.glazing_wood_depth_mm,
             z=opening_bottom + (self.opening_height_mm - GLASS_HEIGHT_MM) / 2)

def add_assembly_review(model):
    """Store the same review presentation for both panel representations."""
    # Separate the display layers along the cabinet depth axis. The wood
    # frame stays at its physical datum; these are view-only world offsets.
    model.with_exploded_view(
        "Assembly review",
        moves=[
            (model.child("GlassFrame"), (0, -960, 0)),
            (model.child("Window"), (0, -640, 0)),
            (model.child("HUB75Panels"), (0, -320, 0)),
            (model.child("CornerBrackets"), (0, 300, 0)),
        ],
    )
