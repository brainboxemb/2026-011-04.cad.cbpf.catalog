"""Local subassemblies of Wood LED Display V1."""
from cbpf import *

import wood_display_v1_parts
import wood_display_v1_materials
import corner_bracket
import hub75_panel

PANEL_COUNT = 5
PANEL_PITCH_MM = 160.0


@assembly
class HUB75Panels:
    """Five purchased panels centered in the cabinet opening."""

    render_detail = hub75_panel.RenderDetail.BASIC

    opening_height_mm = 362.0
    opening_bottom_z_mm = 12.0
    panel_recess_depth_mm = 25.0

    def build(self):
        # The LED face (local Z=0) faces the cabinet front (Y=0).
        # Panel depth (+local Z) points into the cabinet (+world Y).
        # Alternate upright/inverted panels as in the five-panel screen:
        # front elevation, world X increasing:
        #       [up] [down] [up] [down] [up]
        panel_center_z = self.opening_bottom_z_mm + self.opening_height_mm / 2
        panel = hub75_panel.Hub75Panel
        if self.render_detail == hub75_panel.RenderDetail.BASIC:
            panel = panel.with_material(wood_display_v1_materials.PANEL_ENVELOPE)
        for column in range(PANEL_COUNT):
            rotation = (90, 0, 180) if column % 2 == 0 else (-90, 0, 0)
            panel.instance(
                name=f"Panel-{column + 1}", render_detail=self.render_detail
            ).at(
                x=(column - PANEL_COUNT // 2) * PANEL_PITCH_MM,
                y=self.panel_recess_depth_mm, z=panel_center_z, rotation=rotation,
            )


@assembly
class CornerBrackets:
    """Eight identical brackets seated at the four outside corners."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    frame_wood_thickness_mm = 12.0
    cabinet_depth_mm = 100.0
    bracket_width_mm = 24.0
    corner_radius_mm = 4.0

    def build(self):
        outer_half = self.opening_width_mm / 2 + self.frame_wood_thickness_mm
        top_z = self.opening_height_mm + 2 * self.frame_wood_thickness_mm
        front_y = self.bracket_width_mm / 2
        rear_y = self.cabinet_depth_mm - self.bracket_width_mm / 2
        # XZ elevation: bracket rotations follow the four outside corners.
        # TopLeft (0) +----------------+ TopRight (90)
        #             |                |
        #             |                |
        # BottomLeft  +----------------+ BottomRight (180)
        # (270)         Z=0
        # Each corner has one front and one rear bracket, inset by half
        # the bracket width so the bracket faces remain flush with the boards.
        for corner, x, z, angle in (
            ("TopLeft", -outer_half, top_z, 0),
            ("TopRight", outer_half, top_z, 90),
            ("BottomRight", outer_half, 0, 180),
            ("BottomLeft", -outer_half, 0, 270),
        ):
            for side, y in (("Front", front_y), ("Rear", rear_y)):
                corner_bracket.CornerBracket.instance(
                    name=f"{corner}-{side}",
                    arm_width_mm=self.bracket_width_mm,
                    inner_corner_size_mm=self.corner_radius_mm,
                    material_thickness_mm=self.frame_wood_thickness_mm,
                ).at(x=x, y=y, z=z, rotation=(0, angle, 0))


@assembly
class GlassFrame:
    """Four mitred retainers surrounding the opening at the front plane."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    opening_bottom_z_mm = 12.0
    glazing_wood_width_mm = 12.0
    glazing_wood_depth_mm = 12.0

    def build(self):
        bottom = self.opening_bottom_z_mm
        top = bottom + self.opening_height_mm
        center = bottom + self.opening_height_mm / 2
        horizontal = wood_display_v1_parts.GlassStrip.with_material(wood_display_v1_materials.GLAZING_HORIZONTAL)
        vertical = wood_display_v1_parts.GlassStrip.with_material(wood_display_v1_materials.GLAZING_VERTICAL)
        # Bottom strip faces up; flip the top strip about X and offset Y
        # by its depth so both still occupy the same front-to-rear span.
        for name, y, z, angle in (
            ("Bottom", 0, bottom, 0),
            ("Top", self.glazing_wood_depth_mm, top, 180),
        ):
            horizontal.instance(
                name=name, length_mm=self.opening_width_mm,
                width_mm=self.glazing_wood_width_mm, depth_mm=self.glazing_wood_depth_mm,
            ).at(y=y, z=z, rotation=(angle, 0, 0))
        # Quarter-turns about Y turn the horizontal profile into the two
        # upright strips, with both mitres directed into the opening.
        for name, x, angle in (
            ("Left", -self.opening_width_mm / 2, 90),
            ("Right", self.opening_width_mm / 2, -90),
        ):
            vertical.instance(
                name=name, length_mm=self.opening_height_mm,
                width_mm=self.glazing_wood_width_mm, depth_mm=self.glazing_wood_depth_mm,
            ).at(x=x, z=center, rotation=(0, angle, 0))


@assembly
class WoodFrame:
    """Bottom, side boards, overhanging roof and rear board."""

    opening_width_mm = 844.0
    opening_height_mm = 362.0
    frame_wood_thickness_mm = 12.0
    panel_wood_thickness_mm = 9.0
    cabinet_depth_mm = 100.0
    roof_front_overhang_mm = 10.0
    roof_rear_overhang_mm = 1.0
    corner_radius_mm = 4.0

    def build(self):
        # YZ section through the center of the cabinet:
        #     +---------------------------+ roof
        #       |                       | rear board
        #       |       opening         |
        #       +-----------------------+ bottom (Z=0)
        #       Y=0                  Y=depth -> +Y
        outer_width = self.opening_width_mm + 2 * self.frame_wood_thickness_mm
        opening_bottom = self.frame_wood_thickness_mm
        opening_top = opening_bottom + self.opening_height_mm
        self._install_bottom_and_sides(outer_width, opening_bottom)
        self._install_roof(outer_width, opening_top)
        self._install_rear(outer_width, opening_top)

    def _install_bottom_and_sides(self, outer_width, opening_bottom):
        side_center = (self.opening_width_mm + self.frame_wood_thickness_mm) / 2

        wood_display_v1_parts.Board.with_material(wood_display_v1_materials.BOTTOM_PLY).instance(
            name="Bottom", width_mm=outer_width, depth_mm=self.cabinet_depth_mm,
            height_mm=self.frame_wood_thickness_mm, corner_radius_mm=self.corner_radius_mm,
            _rounded_edge="bottom",
        )
        side = wood_display_v1_parts.Board.with_material(wood_display_v1_materials.SIDE_PLY)
        for name, x in (("Left", -side_center), ("Right", side_center)):
            side.instance(
                name=name, width_mm=self.frame_wood_thickness_mm,
                depth_mm=self.cabinet_depth_mm, height_mm=self.opening_height_mm,
            ).at(x=x, z=opening_bottom)

    def _install_roof(self, outer_width, opening_top):
        # Roof overhangs are measured from the front and outer rear faces.
        rear_y = self.cabinet_depth_mm
        roof_front = -self.roof_front_overhang_mm
        roof_rear = rear_y + self.panel_wood_thickness_mm + self.roof_rear_overhang_mm

        wood_display_v1_parts.Board.with_material(wood_display_v1_materials.ROOF_PLY).instance(
            name="Roof", width_mm=outer_width, depth_mm=roof_rear - roof_front,
            height_mm=self.frame_wood_thickness_mm, corner_radius_mm=self.corner_radius_mm,
            _rounded_edge="top",
        ).at(y=roof_front, z=opening_top)

    def _install_rear(self, outer_width, opening_top):
        rear_y = self.cabinet_depth_mm
        wood_display_v1_parts.Board.with_material(wood_display_v1_materials.REAR_PLY).instance(
            name="Rear", width_mm=outer_width, depth_mm=self.panel_wood_thickness_mm,
            height_mm=opening_top,
        ).at(y=rear_y)
