"""Tutorial star knob with six grip reliefs and lower finishing."""
from cbpf import *


@component
class StarKnob:
    overall_height_mm = 35
    head_diameter_mm = 54
    stem_diameter_mm = 28
    head_rim_height_mm = 16
    crown_radius_mm = 130
    relief_radius_mm = 17
    relief_inner_radius_mm = 22
    relief_extrusion_mm = 40
    bore_diameter_mm = 10
    bore_depth_mm = 20
    shoulder_fillet_mm = 2
    bottom_chamfer_mm = 1

    def build(self):
        knob = self._revolve_blank()
        knob = self._cut_grip_reliefs(knob)
        knob = self._finish_lower_edges(knob)
        return knob + Hole(
            d=self.bore_diameter_mm, depth=self.bore_depth_mm,
        ).at(0, 0, 0)

    def _shoulder_height(self):
        """Height of the stem below the straight head rim."""
        ratio = (self.head_diameter_mm / 2) / self.crown_radius_mm
        return self.overall_height_mm - self.head_rim_height_mm - (
            self.crown_radius_mm * (1 - cadmath.sqrt(1 - ratio * ratio))
        )

    def _revolve_blank(self):
        """Turn the stem, head rim and circular crown from one profile."""
        head_r = self.head_diameter_mm / 2
        stem_r = self.stem_diameter_mm / 2
        radius = self.crown_radius_mm
        ratio = head_r / radius

        # The crown is a circular arc centered on the rotation axis.
        mid_z = self.overall_height_mm - radius * (
            1 - cadmath.sqrt(1 - ratio * ratio / 4)
        )
        shoulder_z = self._shoulder_height()

        # XZ radial section (before scallops, bore and edge finishing).
        #   Z=35  +---------.
        #         |          `---+  R130 crown
        #         |              |  16 mm rim height
        #         |       +------+
        #         |       |         stem radius 14
        #   Z=0   +-------+
        #         axis             head radius 27
        with Sketch("Outer profile", plane=Plane.XZ) as profile:
            Path2D([
                Start(0, 0),
                Right(stem_r),
                Up(shoulder_z),
                Right(head_r - stem_r),
                Up(self.head_rim_height_mm),
                ArcTo(through=(head_r / 2, mid_z),
                      end=(0, self.overall_height_mm)),
                Close(),
            ])

        return profile.revolve(axis=Axis.Z)

    def _cut_grip_reliefs(self, knob):
        """Cut one grip relief and repeat it around the turning axis."""
        # The tutorial replaces the projected arc by a complete circle.
        # R17 and the innermost radius of 22 mm locate the circle center.
        with Sketch("Grip relief", plane=Plane.XY) as relief:
            Circle2D(r=self.relief_radius_mm).move(
                y=self.relief_inner_radius_mm + self.relief_radius_mm
            )

        cutter = relief.extrude(self.relief_extrusion_mm)
        knob = knob - cutter
        return knob.circular_pattern(
            source=cutter, count=6, angle=360, axis=Axis.Z,
        )

    def _finish_lower_edges(self, knob):
        """Round the shoulder and bevel the outer bottom edge."""
        stem_r = self.stem_diameter_mm / 2
        shoulder_z = self._shoulder_height()
        # Draft only: replace fixed picks with semantic edges in CBPF #968.
        knob = knob.fillet(
            self.shoulder_fillet_mm,
            edges=[(num(stem_r), 0, num(shoulder_z))],
        )
        return knob.chamfer(
            self.bottom_chamfer_mm, edges=Edges.from_faces(Faces.BOTTOM),
        )


model = StarKnob().with_appearance("#FFD000")
