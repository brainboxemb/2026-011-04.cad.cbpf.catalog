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
    rib_pitch_mm = 10  # Provisional until the remaining dimensions are supplied.

    def build(self):
        """Extrude the open profile, then add the top pad and side ribs."""
        body = self._build_block()
        body = body + self._build_top_pad()
        body = body + self._build_side_ribs()
        return body.with_appearance("#A0A8AC")

    def _build_block(self):
        """Draw the complete front profile without trimming individual curves."""
        with Sketch("Open clamp profile", plane=Plane.XZ) as profile:
            RoundedRectangle2D(
                self.width_mm, self.height_mm, radius=self.corner_radius_mm,
            ).move(y=self.height_mm / 2)
            Circle2D(d=self.bore_diameter_mm).move(y=self.height_mm / 2)
            Rectangle2D(self.split_width_mm, self.height_mm / 2).move(
                y=self.height_mm / 4,
            )
        return profile.extrude(
            self.depth_mm, dir=Direction.BOTH, profiles=[(55, 70)],
        )

    def _build_top_pad(self):
        """Raise the centered slot-shaped pad on the top surface."""
        with Sketch("Top pad", plane=Plane.XY, offset=self.height_mm) as pad:
            SlotCenterPoint2D(
                (0, 0), ((self.pad_length_mm - self.pad_width_mm) / 2, 0),
                self.pad_width_mm,
            )
        return pad.extrude(self.pad_height_mm)

    def _build_side_ribs(self):
        """Draw three half-embedded circles and join their 40 mm extrusion."""
        lower_z = self.height_mm - self.lower_rib_from_top_mm
        with Sketch(
            "Side ribs", plane=Plane.XZ, offset=-self.rib_length_mm / 2,
        ) as ribs:
            for index in range(3):
                Circle2D(d=self.rib_diameter_mm).move(
                    x=-self.width_mm / 2,
                    y=lower_z + index * self.rib_pitch_mm,
                )
        # Join the three regions directly to the existing body.
        end = Plane.XZ.move(y=-self.rib_length_mm / 2)
        return ribs.extrude((0, ToObject(end)))
