"""Reusable C-shaped bracket with a counterbored opening."""

from cbpf import *


@component
class CounterboredCBracket:
    """Open-sided bracket with two rounded mounting ears."""

    # Mounting plate: center-point slot and mirrored holes.
    ear_radius_mm = 42
    mount_pitch_mm = 200
    mount_from_rear_mm = 72
    mount_diameter_mm = 42
    ear_thickness_mm = 32

    # Side sketch: outer rectangle and rectangular opening.
    depth_mm = 144
    height_mm = 120
    slot_depth_mm = 96
    lower_jaw_height_mm = 48
    upper_jaw_thickness_mm = 32
    width_mm = 116

    # Rear and front bevels.
    rear_bevel_depth_mm = 20
    rear_bevel_height_mm = 30
    front_width_mm = 66
    front_bevel_depth_mm = 35

    # Coaxial opening in the two jaws.
    bore_from_front_mm = 42
    bore_diameter_mm = 32
    counterbore_diameter_mm = 54
    counterbore_depth_mm = 22

    def build(self):
        """Start with the slotted base, then add the rectangular C section."""
        body = self._build_mounting_plate()
        body = body + self._build_section()

        body = body - self._build_rear_bevel()
        bevel = self._build_front_bevel()
        body = body - bevel
        body = body.mirror(Plane.YZ, source=bevel)

        body = body - self._build_bore()
        return body - self._build_counterbore()

    def _build_mounting_plate(self):
        """Sketch the center-point slot and both holes before extruding."""
        center_y = self.mount_from_rear_mm - self.depth_mm / 2
        with Sketch("Mounting plate", plane=Plane.XY) as plate:
            SlotCenterPoint2D(
                (0, center_y),
                (self.mount_pitch_mm / 2, center_y),
                2 * self.ear_radius_mm,
            )
            hole = Circle2D(d=self.mount_diameter_mm).move(
                x=self.mount_pitch_mm / 2, y=center_y,
            )
            plate.mirror(hole, Axis.Y)
        return plate.extrude(self.ear_thickness_mm, profiles=[(0, 0)])

    def _build_section(self):
        """Draw the outer rectangle and the open-sided inner rectangle."""
        opening_height = (
            self.height_mm - self.upper_jaw_thickness_mm
            - self.lower_jaw_height_mm
        )
        with Sketch("C section", plane=Plane.YZ) as section:
            Rectangle2D(self.depth_mm, self.height_mm).move(
                y=self.height_mm / 2,
            )
            Rectangle2D(self.slot_depth_mm, opening_height).move(
                x=(self.depth_mm - self.slot_depth_mm) / 2,
                y=self.lower_jaw_height_mm + opening_height / 2,
            )
        return section.extrude(
            self.width_mm, dir=Direction.BOTH, profiles=[(0, 20)],
        )

    def _build_rear_bevel(self):
        """Cut the dimensioned bevel across the upper rear edge."""
        rear = -self.depth_mm / 2
        with Sketch("Rear bevel", plane=Plane.YZ) as bevel:
            Path2D([
                Start(rear, self.height_mm),
                LineTo(rear + self.rear_bevel_depth_mm, self.height_mm),
                LineTo(rear, self.height_mm - self.rear_bevel_height_mm),
                Close(),
            ])
        return bevel.extrude(self.width_mm, dir=Direction.BOTH)

    def _build_front_bevel(self):
        """Remove one front corner of the upper jaw, leaving the base intact."""
        side = self.width_mm / 2
        front = self.depth_mm / 2
        with Sketch(
            "Upper jaw front bevel",
            plane=Plane.XY,
            offset=self.height_mm - self.upper_jaw_thickness_mm,
        ) as bevel:
            Path2D([
                Start(side, front - self.front_bevel_depth_mm),
                LineTo(side, front),
                LineTo(self.front_width_mm / 2, front),
                Close(),
            ])
        return bevel.extrude(self.upper_jaw_thickness_mm)

    def _build_bore(self):
        """Cut the common opening through both jaws."""
        with Sketch("Coaxial bore", plane=Plane.XY) as bore:
            Circle2D(d=self.bore_diameter_mm).move(
                y=self.depth_mm / 2 - self.bore_from_front_mm,
            )
        return bore.extrude(self.height_mm)

    def _build_counterbore(self):
        """Enlarge the upper opening to the specified counterbore depth."""
        with Sketch(
            "Counterbore",
            plane=Plane.XY,
            offset=self.height_mm - self.counterbore_depth_mm,
        ) as bore:
            Circle2D(d=self.counterbore_diameter_mm).move(
                y=self.depth_mm / 2 - self.bore_from_front_mm,
            )
        return bore.extrude(self.counterbore_depth_mm)
