"""First construction stage of the tutorial star knob: the turned blank."""
from cbpf import *


@component
class StarKnob:
    overall_height_mm = 35
    head_diameter_mm = 44
    stem_diameter_mm = 28
    head_rim_height_mm = 16
    crown_radius_mm = 130

    def build(self):
        head_r = self.head_diameter_mm / 2
        stem_r = self.stem_diameter_mm / 2
        radius = self.crown_radius_mm
        ratio = head_r / radius

        # The crown is a circular arc centered on the rotation axis.
        rim_z = self.overall_height_mm - radius * (
            1 - cadmath.sqrt(1 - ratio * ratio)
        )
        mid_z = self.overall_height_mm - radius * (
            1 - cadmath.sqrt(1 - ratio * ratio / 4)
        )
        shoulder_z = rim_z - self.head_rim_height_mm

        # XZ radial section (before scallops, bore and edge finishing).
        #   Z=35  +---------.
        #         |          `---+  R130 crown
        #         |              |  16 mm rim height
        #         |       +------+
        #         |       |         stem radius 14
        #   Z=0   +-------+
        #         axis             head radius 22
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


model = StarKnob()
