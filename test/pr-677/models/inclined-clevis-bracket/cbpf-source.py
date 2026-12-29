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
mount_spacing_mm = 45
mount_diameter_mm = 9

base_start = pin_to_front_mm - base_depth_mm
base_center = base_start + base_depth_mm / 2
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
    Rectangle2D(base_width_mm, base_depth_mm).move(y=base_center)

body = plate.extrude(base_height_mm)

# YZ profile: two straight sides tangent to the R10 head.
# The pin axis is at Y=0, Z=27. The plate extends from Y=12 to Y=36.
lower = tangent_point(base_start, base_height_mm, -1)
upper = tangent_point(pin_to_front_mm, shoulder_height_mm, 1)

for index, x in enumerate((-ear_center, ear_center), start=1):
    with Sketch(
        f"Ear {index}", plane=Plane.YZ, offset=x - ear_width / 2
    ) as ear:
        Path2D([
            Start(base_start, base_height_mm),
            LineTo(*lower),
            ArcTo(through=(-head_radius_mm, pin_height_mm), end=upper),
            LineTo(pin_to_front_mm, shoulder_height_mm),
            LineTo(pin_to_front_mm, base_height_mm),
            Close(),
        ])
    body = body + ear.extrude(ear_width)

    # The XZ normal points toward negative Y, into the ear.
    with Sketch(f"Boss {index}", plane=Plane.XZ, offset=-boss_end_mm) as boss:
        Circle2D(d=boss_diameter_mm).move(x=x, y=pin_height_mm)
    body = body + boss.extrude(boss_end_mm)

# One coaxial cut passes through both ears.
with Sketch("Pin bore", plane=Plane.YZ, offset=-fork_width_mm / 2) as pin:
    Circle2D(d=pin_diameter_mm).move(y=pin_height_mm)
body = body - pin.extrude(fork_width_mm)

for index, x in enumerate((-ear_center, ear_center), start=1):
    with Sketch(
        f"Small bore {index}", plane=Plane.XZ, offset=-boss_end_mm
    ) as small:
        Circle2D(d=small_bore_mm).move(x=x, y=pin_height_mm)
    body = body - small.extrude(boss_end_mm)

for index, x in enumerate((-mount_spacing_mm / 2, mount_spacing_mm / 2), start=1):
    with Sketch(f"Mounting hole {index}", plane=Plane.XY) as mount:
        Circle2D(d=mount_diameter_mm).move(x=x, y=base_center)
    body = body - mount.extrude(base_height_mm)

body = body.with_appearance("#FFD21A")
