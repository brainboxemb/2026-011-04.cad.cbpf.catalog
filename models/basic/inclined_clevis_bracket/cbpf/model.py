"""Inclined clevis bracket from the dimensioned tutorial drawing."""

from cbpf import *

base_width_mm = 62
base_depth_mm = 24
base_height_mm = 8
pin_to_front_mm = 36
pin_height_mm = 27
head_radius_mm = 10
fork_gap_mm = 16
fork_width_mm = 28
shoulder_height_mm = 14
boss_end_mm = 23
boss_diameter_mm = 6
pin_diameter_mm = 8
small_bore_mm = 3
mount_offset_mm = 22.5
mount_diameter_mm = 9

base_start = pin_to_front_mm - base_depth_mm
pin_y = base_depth_mm / 2 - pin_to_front_mm
ear_width = (fork_width_mm - fork_gap_mm) / 2
ear_center = (fork_width_mm + fork_gap_mm) / 4


def tangent_point(y, z, side):
    """Locate a tangent from a shoulder point to the circular ear head."""
    u = y / head_radius_mm
    v = (z - pin_height_mm) / head_radius_mm
    length_squared = u * u + v * v
    tangent = cadmath.sqrt(length_squared - 1)
    return (
        head_radius_mm * (u - side * v * tangent) / length_squared,
        pin_height_mm
        + head_radius_mm * (v + side * u * tangent) / length_squared,
    )


with Sketch("Mounting plate", plane=Plane.XY) as plate:
    Rectangle2D(base_width_mm, base_depth_mm)
    hole = Circle2D(d=mount_diameter_mm).move(x=mount_offset_mm)
    plate.mirror(hole, Axis.Y)

body = plate.extrude(base_height_mm, profiles=[(0, 0)])

# YZ profile: two straight sides tangent to the R10 head.
# The tangent calculation uses Y measured from the pin axis.
# Translate those coordinates into the centered plate coordinate system.
lower = tangent_point(base_start, base_height_mm, -1)
upper = tangent_point(pin_to_front_mm, shoulder_height_mm, 1)

for index, x in enumerate((-ear_center, ear_center), start=1):
    with Sketch(
        f"Ear {index}", plane=Plane.YZ, offset=x - ear_width / 2
    ) as ear:
        Path2D([
            Start(pin_y + base_start, base_height_mm),
            LineTo(pin_y + lower[0], lower[1]),
            ArcTo(
                through=(pin_y - head_radius_mm, pin_height_mm),
                end=(pin_y + upper[0], upper[1]),
            ),
            LineTo(pin_y + pin_to_front_mm, shoulder_height_mm),
            LineTo(pin_y + pin_to_front_mm, base_height_mm),
            Close(),
        ])
    body = body + ear.extrude(ear_width)

    # The XZ normal points toward negative Y, into the ear.
    with Sketch(f"Boss {index}", plane=Plane.XZ, offset=-(pin_y + boss_end_mm)) as boss:
        Circle2D(d=boss_diameter_mm).move(x=x, y=pin_height_mm)
    body = body + boss.extrude(boss_end_mm)

# One coaxial cut passes through both ears.
with Sketch("Pin bore", plane=Plane.YZ, offset=-fork_width_mm / 2) as pin:
    Circle2D(d=pin_diameter_mm).move(x=pin_y, y=pin_height_mm)
body = body - pin.extrude(fork_width_mm)

for index, x in enumerate((-ear_center, ear_center), start=1):
    with Sketch(
        f"Small bore {index}", plane=Plane.XZ, offset=-(pin_y + boss_end_mm)
    ) as small:
        Circle2D(d=small_bore_mm).move(x=x, y=pin_height_mm)
    body = body - small.extrude(boss_end_mm)


body = body.with_appearance("#FFD21A")
