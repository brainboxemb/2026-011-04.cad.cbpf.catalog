"""Reusable inclined clevis bracket with two mirrored ears."""

from cbpf import *


@component
class InclinedClevisBracket:
    """Mounting plate, inclined ears and communicating pin bores."""

    # Mounting plate and its two mounting holes.
    base_width_mm = 62
    base_depth_mm = 24
    mount_offset_mm = 22.5
    mount_diameter_mm = 9
    base_height_mm = 8

    # Side sketch: front shoulder, round head and pin opening.
    shoulder_height_mm = 14
    pin_to_front_mm = 36
    pin_height_mm = 27
    head_radius_mm = 10
    pin_diameter_mm = 8

    # First ear: extrude between the inner and outer fork faces.
    fork_gap_mm = 16
    fork_width_mm = 28

    # Front sketch and offset extrusion of the cylindrical boss.
    boss_diameter_mm = 6
    boss_start_mm = 13
    boss_end_mm = 24

    # Drill into the pin opening before reflecting the first arm.
    small_bore_mm = 3

    def build(self):
        """Build one arm on the plate and mirror its three applied features."""
        body = self._build_mounting_plate()

        ear = self._build_ear()
        body = body + ear

        boss = self._build_boss()
        body = body + boss

        bore = self._build_communicating_bore()
        body = body - bore

        return body.mirror(Plane.YZ, source=[ear, boss, bore])

    def _build_mounting_plate(self):
        """Extrude a centered plate with two mirrored mounting holes."""
        with Sketch("Mounting plate", plane=Plane.XY) as plate:
            Rectangle2D(self.base_width_mm, self.base_depth_mm)
            hole = Circle2D(d=self.mount_diameter_mm).move(
                x=self.mount_offset_mm,
            )
            plate.mirror(hole, Axis.Y)

        return plate.extrude(self.base_height_mm, profiles=[(0, 0)])

    def _build_ear(self):
        """Extrude the first inclined ear from the inner to outer fork face."""
        pin_y = self.pin_to_front_mm - self.base_depth_mm / 2
        base_start = self.pin_to_front_mm - self.base_depth_mm
        ear_width = (self.fork_width_mm - self.fork_gap_mm) / 2

        # The two straight sides meet the circular head tangentially.
        # The tangent calculation measures toward the front (-Y).
        lower = self._tangent_point(base_start, self.base_height_mm, -1)
        upper = self._tangent_point(
            self.pin_to_front_mm, self.shoulder_height_mm, 1,
        )

        with Sketch("Ear profile", plane=Plane.YZ) as ear:
            Path2D([
                Start(pin_y - self.pin_to_front_mm, self.base_height_mm),
                LineTo(pin_y - self.pin_to_front_mm, self.shoulder_height_mm),
                LineTo(pin_y - upper[0], upper[1]),
                ArcTo(
                    through=(pin_y + self.head_radius_mm, self.pin_height_mm),
                    end=(pin_y - lower[0], lower[1]),
                ),
                LineTo(pin_y - base_start, self.base_height_mm),
                Close(),
            ])
            Circle2D(d=self.pin_diameter_mm).move(
                x=pin_y, y=self.pin_height_mm,
            )

        return ear.extrude(
            ear_width, start_offset=self.fork_gap_mm / 2, profiles=[(0, 10)],
        )

    def _build_boss(self):
        """Extrude the first boss between its two offsets from the front."""
        ear_center = (self.fork_width_mm + self.fork_gap_mm) / 4

        # The front is at negative Y; extrude against the XZ normal.
        with Sketch("Boss", plane=Plane.XZ, offset=self.base_depth_mm / 2) as boss:
            Circle2D(d=self.boss_diameter_mm).move(
                x=ear_center, y=self.pin_height_mm,
            )

        return boss.extrude(
            self.boss_start_mm - self.boss_end_mm,
            start_offset=-self.boss_start_mm,
        )

    def _build_communicating_bore(self):
        """Create a cutting tool from the boss end to the pin center."""
        ear_center = (self.fork_width_mm + self.fork_gap_mm) / 4

        with Sketch(
            "Communicating bore", plane=Plane.XZ, offset=self.base_depth_mm / 2,
        ) as bore:
            Circle2D(d=self.small_bore_mm).move(
                x=ear_center, y=self.pin_height_mm,
            )

        return bore.extrude(
            self.boss_start_mm - self.pin_to_front_mm,
            start_offset=-self.boss_start_mm,
        )

    def _tangent_point(self, y, z, side):
        """Locate a tangent from a shoulder point to the circular ear head."""
        u = y / self.head_radius_mm
        v = (z - self.pin_height_mm) / self.head_radius_mm
        length_squared = u * u + v * v
        tangent = cadmath.sqrt(length_squared - 1)
        return (
            self.head_radius_mm * (u - side * v * tangent) / length_squared,
            self.pin_height_mm
            + self.head_radius_mm * (v + side * u * tangent) / length_squared,
        )
