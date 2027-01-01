"""Reusable C-shaped bracket with a counterbored opening."""

from cbpf import *


@component
class CounterboredCBracket:
    """Open-sided bracket with two rounded mounting ears."""

    # Central body and opening.
    width_mm = 116
    depth_mm = 144
    height_mm = 120
    slot_depth_mm = 96
    lower_jaw_height_mm = 48
    upper_jaw_thickness_mm = 32

    # Mounting ears and holes.
    ear_radius_mm = 42
    mount_pitch_mm = 200
    mount_from_rear_mm = 72
    ear_thickness_mm = 32
    mount_diameter_mm = 42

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
        """Extrude the C section and add the symmetric and coaxial features."""
        body = self._build_section()

        ear = self._build_mounting_ear()
        body = body + ear
        mount_hole = self._build_mounting_hole()
        body = body - mount_hole
        body = body.mirror(Plane.YZ, source=[ear, mount_hole])

        bevel = self._build_front_bevel()
        body = body - bevel
        body = body.mirror(Plane.YZ, source=bevel)

        body = body - self._build_bore()
        return body - self._build_counterbore()

    def _build_section(self):
        """Extrude the dimensioned side section symmetrically across X."""
        rear = -self.depth_mm / 2
        front = self.depth_mm / 2
        upper_bottom = self.height_mm - self.upper_jaw_thickness_mm
        with Sketch("C section", plane=Plane.YZ) as section:
            Path2D([
                Start(rear, 0),
                LineTo(front, 0),
                LineTo(front, self.lower_jaw_height_mm),
                LineTo(front - self.slot_depth_mm, self.lower_jaw_height_mm),
                LineTo(front - self.slot_depth_mm, upper_bottom),
                LineTo(front, upper_bottom),
                LineTo(front, self.height_mm),
                LineTo(rear + self.rear_bevel_depth_mm, self.height_mm),
                LineTo(rear, self.height_mm - self.rear_bevel_height_mm),
                Close(),
            ])
        return section.extrude(self.width_mm, dir=Direction.BOTH)

    def _build_mounting_ear(self):
        """Build the right-hand ear from a straight-sided semicircular profile."""
        side = self.width_mm / 2
        center_x = self.mount_pitch_mm / 2
        center_y = self.mount_from_rear_mm - self.depth_mm / 2
        radius = self.ear_radius_mm
        with Sketch("Mounting ear", plane=Plane.XY) as ear:
            Path2D([
                Start(side, center_y - radius),
                LineTo(center_x, center_y - radius),
                ArcTo(
                    through=(center_x + radius, center_y),
                    end=(center_x, center_y + radius),
                ),
                LineTo(side, center_y + radius),
                Close(),
            ])
        return ear.extrude(self.ear_thickness_mm)

    def _build_mounting_hole(self):
        """Cut the first mounting hole before mirroring both operations."""
        with Sketch("Mounting hole", plane=Plane.XY) as hole:
            Circle2D(d=self.mount_diameter_mm).move(
                x=self.mount_pitch_mm / 2,
                y=self.mount_from_rear_mm - self.depth_mm / 2,
            )
        return hole.extrude(self.ear_thickness_mm)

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
