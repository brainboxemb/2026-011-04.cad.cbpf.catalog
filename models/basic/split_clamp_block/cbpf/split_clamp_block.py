"""Split clamp block with a raised top pad and side grips."""

from cbpf import *


@component
class SplitClampBlock:
    """Initial construction of the tutorial block."""

    width_mm = 140
    height_mm = 140
    corner_radius_mm = 20
    bore_diameter_mm = 90
    split_width_mm = 8
    depth_mm = 100

    pad_length_mm = 48
    pad_width_mm = 16
    pad_height_mm = 2

    rib_diameter_mm = 4
    rib_length_mm = 40
    lower_rib_from_top_mm = 62
    rib_count = 3
    rib_pitch_mm = 10  # Provisional until the remaining dimensions are supplied.

    front_hole_diameter_mm = 12
    front_hole_inset_mm = 20  # Provisional center distance from the outer edges.

    def build(self):
        """Build the block, raised details and front hole pattern."""
        base = self._build_block()
        body = base + self._build_top_pad()
        body = body + self._build_side_ribs()
        body = body - self._build_front_holes(base)
        return body.with_appearance("#A0A8AC")

    def _build_block(self):
        """Draw the complete front profile without trimming individual curves."""
        with Sketch("Open clamp profile", plane=Plane.XZ) as profile:
            RoundedRectangle2D(
                self.width_mm, self.height_mm, radius=self.corner_radius_mm,
            ).move(y=half(self.height_mm))
            Circle2D(d=self.bore_diameter_mm).move(y=half(self.height_mm))
            Rectangle2D(self.split_width_mm, half(self.height_mm)).move(
                y=half(half(self.height_mm)),
            )
        return profile.extrude(
            self.depth_mm, dir=Direction.BOTH, profiles=[(55, 70)],
        )

    def _build_top_pad(self):
        """Raise the centered slot-shaped pad on the top surface."""
        with Sketch("Top pad", plane=Plane.XY, offset=self.height_mm) as pad:
            SlotCenterPoint2D(
                (0, 0), (half(self.pad_length_mm - self.pad_width_mm), 0),
                self.pad_width_mm,
            )
        return pad.extrude(self.pad_height_mm)

    def _build_side_ribs(self):
        """Pattern one half-embedded circle and extrude the complete row."""
        lower_z = self.height_mm - self.lower_rib_from_top_mm
        with Sketch("Side ribs", plane=Plane.XZ) as ribs:
            seed = Circle2D(d=self.rib_diameter_mm).move(
                x=-half(self.width_mm), y=lower_z,
            )
            ribs.linear_pattern(
                seed,
                count=self.rib_count,
                spacing=self.rib_pitch_mm,
                direction=Axis.Y,
            )
        return ribs.extrude(self.rib_length_mm, dir=Direction.BOTH)

    def _build_front_holes(self, base):
        """Pattern the lower-left hole on the original front cap."""
        with Sketch("Front holes", plane=base.front) as holes:
            seed = Circle2D(d=self.front_hole_diameter_mm).move(
                x=-half(self.width_mm) + self.front_hole_inset_mm,
                y=self.front_hole_inset_mm,
            )
            holes.rectangular_pattern(
                seed,
                count=(2, 2),
                spacing=(
                    self.width_mm - 2 * self.front_hole_inset_mm,
                    self.height_mm - 2 * self.front_hole_inset_mm,
                ),
            )
        # Provisional through depth until the tutorial dimension is supplied.
        return holes.extrude(self.depth_mm, dir=Direction.NEGATIVE)
