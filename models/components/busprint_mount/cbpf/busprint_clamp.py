"""BusPrint clamp geometry at the corresponding PCB end."""
from cbpf import *
import busprint_dimensions as dimensions


class _ClampGeometry:
    pcb_width_mm = dimensions.PCB_WIDTH_MM
    pcb_thickness_mm = dimensions.PCB_THICKNESS_MM
    base_thickness_mm = dimensions.BASE_THICKNESS_MM
    spacer_height_mm = dimensions.SPACER_HEIGHT_MM
    top_thickness_mm = 5.35
    end_extension_mm = dimensions.END_EXTENSION_MM
    side_wall_mm = 3
    pcb_hole_inset_mm = dimensions.PCB_HOLE_INSET_MM
    hole_y_offset_mm = dimensions.HOLE_Y_OFFSET_MM
    outer_hole_offset_mm = dimensions.OUTER_HOLE_OFFSET_MM
    outer_hole_pitch_mm = dimensions.OUTER_HOLE_PITCH_MM
    outer_boss_diameter_mm = dimensions.OUTER_BOSS_DIAMETER_MM
    clearance_mm = 0.3
    ear_diameter_mm = 10
    pcb_overlap_mm = 10
    clamp_bore_mm = 3.5
    label_size_mm = 5
    engraving_depth_mm = 0.6

    @property
    def _pcb_z(self):
        return self.base_thickness_mm + self.spacer_height_mm

    @property
    def _height(self):
        return self._pcb_z + self.pcb_thickness_mm + self.top_thickness_mm

    def _build_clamp(self, seat_end, *, engrave_right=False):
        # Author the right-hand frame: PCB extends towards -X; outside
        # edge at +X. The left clamp reflects this frame after machining.
        #             PCB edge X=0
        #   ear           | outer block
        #   (-4,-.5)      | (0..9, -15.5..15.5)
        #       O---------+------o  Y=+6
        #                 |      o  Y=-6
        body = self._blank(engrave_right=engrave_right)
        body = self._clear_mounting_spacers(body)
        body = self._cut_seats(body, seat_end)
        return self._drill(body)

    def _blank(self, *, engrave_right):
        body = Box(self.end_extension_mm,
                   self.pcb_width_mm + 2 * self.side_wall_mm,
                   self._height, anchor=Anchor.BOTTOM_LEFT)
        # Mark the right block while its top is still a unique planar face.
        # Subsequent reliefs create other upward-facing faces.
        if engrave_right:
            body = self._engrave(body, "R", self.end_extension_mm / 2, 0.5046495064)
        ear_height = self.pcb_thickness_mm + self.top_thickness_mm
        ear = Cylinder(d=self.ear_diameter_mm, h=ear_height,
                       anchor=Anchor.BOTTOM).move(
            x=-self.pcb_hole_inset_mm, y=self.hole_y_offset_mm, z=self._pcb_z,
        )
        bridge = Box(self.pcb_hole_inset_mm, self.ear_diameter_mm, ear_height,
                     anchor=Anchor.BOTTOM_RIGHT).move(
            y=self.hole_y_offset_mm, z=self._pcb_z,
        )
        # Join the bridge before its ear so each material join is connected.
        return (body + bridge) + ear

    def _clear_mounting_spacers(self, body):
        # Two open-ended circular reliefs, cut upwards from the wood datum.
        diameter = self.outer_boss_diameter_mm + 2 * self.clearance_mm
        with Sketch("Outer spacer clearance", plane=Plane.XY) as sketch:
            Circle2D(d=diameter).move(
                x=self.outer_hole_offset_mm, y=-self.outer_hole_pitch_mm / 2,
            )
            Circle2D(d=diameter).move(
                x=self.outer_hole_offset_mm, y=self.outer_hole_pitch_mm / 2,
            )
        return body - sketch.extrude(self._pcb_z + 0.05)

    def _cut_seats(self, body, seat_end):
        width = self.pcb_width_mm + 2 * self.clearance_mm
        # Source relief extends 0.05 mm above the base and leaves side rails.
        base_relief = Box(self.end_extension_mm + 2, width,
                          self.base_thickness_mm + 0.1,
                          anchor=Anchor.BOTTOM_LEFT).move(x=-1, z=-0.05)
        body = body - base_relief

        # Preserve the source's 0.1 mm left/right seat difference.
        pcb_relief = Box(self.pcb_overlap_mm + 0.1, width,
                         self.pcb_thickness_mm + 0.1,
                         anchor=Anchor.BOTTOM_RIGHT).move(
            x=seat_end, z=self._pcb_z,
        )
        return body - pcb_relief

    def _drill(self, body):
        pcb_hole = Hole(d=self.clamp_bore_mm, through_all=True).at(
            -self.pcb_hole_inset_mm, self.hole_y_offset_mm, self._height,
        )
        body = body + pcb_hole
        outer_hole = Hole(d=self.clamp_bore_mm, through_all=True).at(
            self.outer_hole_offset_mm, -self.outer_hole_pitch_mm / 2, self._height,
        )
        body = body + outer_hole
        return body.rectangular_pattern(
            outer_hole, count=(1, 2), spacing=self.outer_hole_pitch_mm,
        )


    def _engrave(self, body, letter, center_x, baseline_factor):
        # Provisional review font: DejaVu Sans Bold is available in the
        # managed runtime. The source-matched Liberation Sans Bold is
        # blocked by runtime issue #54; do not treat this as font parity.
        with Sketch("Clamp identification", plane=body.face(Faces.TOP)) as sketch:
            Text2D(letter, height=0.955538 * self.label_size_mm,
                   font="DejaVu Sans Bold").move(
                x=center_x - baseline_factor * self.label_size_mm,
                y=-0.466874 * self.label_size_mm,
            )
        return body - sketch.extrude(self.engraving_depth_mm,
                                     dir=Direction.NEGATIVE)


@component
class BusPrintRightClamp(_ClampGeometry):
    def build(self):
        return self._build_clamp(0.1, engrave_right=True)


@component
class BusPrintLeftClamp(_ClampGeometry):
    def build(self):
        body = self._build_clamp(0).mirror(Plane.YZ)
        return self._engrave(body, "L", -self.end_extension_mm / 2, 0.4176078667)
