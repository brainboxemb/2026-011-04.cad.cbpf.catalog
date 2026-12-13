"""Full drill template and symmetric end templates in the mounting XY frame."""
from enum import Enum

from cbpf import *
import busprint_dimensions as dimensions


class TemplatePart(Enum):
    FULL = "full"
    LEFT = "left"
    RIGHT = "right"


@component
class BusPrintDrillTemplate:
    part = TemplatePart.FULL

    pcb_length_mm = dimensions.PCB_LENGTH_MM
    pcb_width_mm = dimensions.PCB_WIDTH_MM
    pcb_thickness_mm = dimensions.PCB_THICKNESS_MM
    base_thickness_mm = dimensions.BASE_THICKNESS_MM
    end_extension_mm = dimensions.END_EXTENSION_MM
    pcb_hole_inset_mm = dimensions.PCB_HOLE_INSET_MM
    hole_y_offset_mm = dimensions.HOLE_Y_OFFSET_MM
    outer_hole_offset_mm = dimensions.OUTER_HOLE_OFFSET_MM
    outer_hole_pitch_mm = dimensions.OUTER_HOLE_PITCH_MM
    guide_diameter_mm = 8
    guide_extra_height_mm = 3
    drill_bush_height_mm = 10
    mounting_bore_mm = dimensions.MOUNTING_BORE_MM
    drill_bit_mm = 2.3
    relief_depth_mm = 0.5
    inner_relief_diameter_mm = 5
    outer_relief_allowance_mm = 1.5
    rj45_length_mm = dimensions.RJ45_LENGTH_MM
    rj45_width_mm = dimensions.RJ45_WIDTH_MM
    rj45_gap_mm = dimensions.RJ45_GAP_MM
    rj45_y_offset_mm = dimensions.RJ45_Y_OFFSET_MM
    diamond_side_mm = 1.5
    underside_diamond_side_mm = 2.5
    underside_diamond_depth_mm = 0.4
    round_mark_diameter_mm = 1.5
    round_relief_diameter_mm = 2
    diamond_inset_mm = 12
    round_inset_mm = 6
    crop_boundary_mm = 18

    @property
    def _half_length(self):
        return self.pcb_length_mm / 2 + self.end_extension_mm

    @property
    def _inner_guide_height(self):
        return self.base_thickness_mm + self.guide_extra_height_mm + self.pcb_thickness_mm

    def build(self):
        # X: -41                 0                 +41
        #    | left crop |       |       | right crop |
        #                -18             +18
        # Mark stations at +/-29 (diamond), +/-35 (round).
        # The original mount fixing coordinates are retained.
        with Sketch("Template plate", plane=Plane.XY) as sketch:
            Rectangle2D(2 * self._half_length, self.pcb_width_mm)
        plate = sketch.extrude(self.base_thickness_mm)
        body = self._add_guides(plate)
        body = self._drill_guides(body)
        body = self._cut_connector_openings(body, plate)
        body = self._cut_alignment_marks(body, plate)
        body = self._relieve_round_marks(body)
        return self._crop(body)

    def _add_guides(self, plate):
        # Both sets of guides start on the original plate top.
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        with Sketch("PCB fixing guides", plane=plate.top) as sketch:
            seed = Circle2D(d=self.guide_diameter_mm).move(
                x=-inner_x, y=self.hole_y_offset_mm,
            )
            sketch.mirror(seed, Axis.Y)
        body = plate + sketch.extrude(
            self._inner_guide_height - self.base_thickness_mm,
        )

        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        with Sketch("Wood drilling guides", plane=plate.top) as sketch:
            seed = Circle2D(d=self.guide_diameter_mm).move(
                x=-outer_x, y=-self.outer_hole_pitch_mm / 2,
            )
            sketch.rectangular_pattern(
                seed, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
            )
        return body + sketch.extrude(self.drill_bush_height_mm - self.base_thickness_mm)

    def _drill_guides(self, body):
        # Counterbores enter from the underside, so the guide remains
        # narrow over the rest of its height.
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        inner = CounterboreHole(
            d=self.mounting_bore_mm, counterbore_d=self.inner_relief_diameter_mm,
            counterbore_depth=self.relief_depth_mm, through_all=True,
        ).at(-inner_x, self.hole_y_offset_mm, 0)
        body = body + inner
        body = body.rectangular_pattern(
            inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
        )

        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        outer = CounterboreHole(
            d=self.drill_bit_mm,
            counterbore_d=self.drill_bit_mm + self.outer_relief_allowance_mm,
            counterbore_depth=self.relief_depth_mm, through_all=True,
        ).at(-outer_x, -self.outer_hole_pitch_mm / 2, 0)
        body = body + outer
        return body.rectangular_pattern(
            outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
        )

    def _cut_connector_openings(self, body, plate):
        with Sketch("RJ45 openings", plane=plate.top) as sketch:
            seed = Rectangle2D(self.rj45_length_mm, self.rj45_width_mm).move(
                x=(self.rj45_gap_mm + self.rj45_length_mm) / 2,
                y=self.rj45_y_offset_mm,
            )
            sketch.mirror(seed, Axis.Y)
        return body - sketch.extrude(self.base_thickness_mm, dir=Direction.NEGATIVE)

    def _cut_alignment_marks(self, body, plate):
        diamond_x = self._half_length - self.diamond_inset_mm
        round_x = self._half_length - self.round_inset_mm
        edge_y = self.pcb_width_mm / 2

        # A square turned 45 degrees: four corners on the local axes.
        r = self.diamond_side_mm * 0.7071067811865476
        with Sketch("Edge alignment marks", plane=plate.top) as sketch:
            diamond = Polygon2D([(r, 0), (0, r), (-r, 0), (0, -r)]).move(
                x=diamond_x, y=edge_y,
            )
            reflected = sketch.mirror(diamond, Axis.Y)
            sketch.mirror(diamond, Axis.X)
            sketch.mirror(reflected, Axis.X)
            circle = Circle2D(d=self.round_mark_diameter_mm).move(
                x=round_x, y=edge_y,
            )
            reflected = sketch.mirror(circle, Axis.Y)
            sketch.mirror(circle, Axis.X)
            sketch.mirror(reflected, Axis.X)
        body = body - sketch.extrude(self.base_thickness_mm, dir=Direction.NEGATIVE)

        r = self.underside_diamond_side_mm * 0.7071067811865476
        with Sketch("Underside diamond reliefs", plane=plate.bottom) as sketch:
            diamond = Polygon2D([(r, 0), (0, r), (-r, 0), (0, -r)]).move(
                x=diamond_x, y=edge_y,
            )
            reflected = sketch.mirror(diamond, Axis.Y)
            sketch.mirror(diamond, Axis.X)
            sketch.mirror(reflected, Axis.X)
        return body - sketch.extrude(self.underside_diamond_depth_mm, dir=Direction.NEGATIVE)

    def _relieve_round_marks(self, body):
        # The original uses a shallow spherical relief with its center
        # 0.1 mm below the plate. The four fixed cuts preserve that shape.
        # S146 cannot repeat symbolically moved primitive tools as features.
        x = self._half_length - self.round_inset_mm
        y = self.pcb_width_mm / 2
        for sign_x in (-1, 1):
            for sign_y in (-1, 1):
                body = body - Sphere(d=self.round_relief_diameter_mm).move(
                    x=sign_x * x, y=sign_y * y, z=-0.1,
                )
        return body

    def _crop(self, body):
        if self.part is TemplatePart.FULL:
            return body
        width = self._half_length - self.crop_boundary_mm
        # Retain exactly one end; both crop stations are 18 mm from X=0.
        if self.part is TemplatePart.RIGHT:
            crop = Box(width, self.pcb_width_mm + 2,
                       self.drill_bush_height_mm + 2,
                       anchor=Anchor.BOTTOM_LEFT).move(
                x=self.crop_boundary_mm, z=-1,
            )
        else:
            crop = Box(width, self.pcb_width_mm + 2,
                       self.drill_bush_height_mm + 2,
                       anchor=Anchor.BOTTOM_RIGHT).move(
                x=-self.crop_boundary_mm, z=-1,
            )
        return body & crop
