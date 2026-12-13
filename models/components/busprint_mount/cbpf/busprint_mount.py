"""BusPrint mounting base, in its installed XY frame."""
from cbpf import *


@component
class BusPrintBase:
    pcb_length_mm = 64
    pcb_width_mm = 25
    base_thickness_mm = 2
    spacer_height_mm = 2
    end_extension_mm = 9
    pcb_hole_inset_mm = 4
    hole_y_offset_mm = -0.5
    outer_hole_offset_mm = 3.5
    outer_hole_pitch_mm = 12
    inner_boss_diameter_mm = 8
    outer_boss_diameter_mm = 7
    mounting_bore_mm = 3.4
    rj45_length_mm = 18
    rj45_width_mm = 14
    rj45_gap_mm = 10
    rj45_y_offset_mm = 0.5
    notch_width_mm = 20
    notch_depth_mm = 14

    def build(self):
        # Top view, nominal dimensions, X along the PCB length.
        #   +Y     o       +--- notch ---+       o
        #          |   [RJ45]        [RJ45]      |
        #     -X   o  O                    O  o  +X
        #          +-----------------------------+
        # Outer stations: X +/-35.5, Y +/-6.
        # PCB stations: X +/-28, Y -0.5; wood top is Z=0.
        length = self.pcb_length_mm + 2 * self.end_extension_mm
        plate = Box(length, self.pcb_width_mm, self.base_thickness_mm,
                    anchor=Anchor.BOTTOM)
        body = self._cut_connector_openings(plate)
        body = self._add_spacers(body)
        return self._drill_mounting_holes(body)

    def _cut_connector_openings(self, body):
        # The connectors are symmetric about the YZ plane.
        connector = Box(self.rj45_length_mm, self.rj45_width_mm,
                        self.base_thickness_mm + 2,
                        anchor=Anchor.BOTTOM).move(
            x=self.rj45_gap_mm / 2 + self.rj45_length_mm / 2,
            y=self.rj45_y_offset_mm, z=-1,
        )
        body = body - connector
        body = body.mirror(Plane.YZ, source=connector)

        # The cable notch opens at the +Y edge of the plate.
        notch = Box(self.notch_width_mm, self.notch_depth_mm + 1,
                    self.base_thickness_mm + 2,
                    anchor=Anchor.FRONT_BOTTOM).move(
            y=self.pcb_width_mm / 2 - self.notch_depth_mm, z=-1,
        )
        return body - notch

    def _add_spacers(self, body):
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        height = self.base_thickness_mm + self.spacer_height_mm

        # Each seed overlaps the plate, as in the original construction.
        inner = Cylinder(d=self.inner_boss_diameter_mm, h=height,
                         anchor=Anchor.BOTTOM).move(
            x=-inner_x, y=self.hole_y_offset_mm,
        )
        body = body + inner
        body = body.rectangular_pattern(
            inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
        )

        outer = Cylinder(d=self.outer_boss_diameter_mm, h=height,
                         anchor=Anchor.BOTTOM).move(
            x=-outer_x, y=-self.outer_hole_pitch_mm / 2,
        )
        body = body + outer
        return body.rectangular_pattern(
            outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
        )

    def _drill_mounting_holes(self, body):
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        height = self.base_thickness_mm + self.spacer_height_mm + 2

        inner = Cylinder(d=self.mounting_bore_mm, h=height,
                         anchor=Anchor.BOTTOM).move(
            x=-inner_x, y=self.hole_y_offset_mm, z=-1,
        )
        body = body - inner
        body = body.rectangular_pattern(
            inner, count=(2, 1), spacing=(2 * inner_x, self.outer_hole_pitch_mm),
        )

        outer = Cylinder(d=self.mounting_bore_mm, h=height,
                         anchor=Anchor.BOTTOM).move(
            x=-outer_x, y=-self.outer_hole_pitch_mm / 2, z=-1,
        )
        body = body - outer
        return body.rectangular_pattern(
            outer, count=(2, 2), spacing=(2 * outer_x, self.outer_hole_pitch_mm),
        )
