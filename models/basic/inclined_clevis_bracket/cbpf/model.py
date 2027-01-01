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
boss_start_mm = 13
boss_end_mm = 24
boss_diameter_mm = 6
pin_diameter_mm = 8
small_bore_mm = 3
mount_offset_mm = 22.5
mount_diameter_mm = 9

base_start = pin_to_front_mm - base_depth_mm
pin_y = base_depth_mm / 2 - pin_to_front_mm
ear_width = (fork_width_mm - fork_gap_mm) / 2
ear_center = (fork_width_mm + fork_gap_mm) / 4
boss_front_y = base_depth_mm / 2 - boss_start_mm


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

# The tutorial starts on X=0 and extrudes from X=8 to X=14.
# S159 lacks start_offset, so place the sketch at the extrusion start.
with Sketch("Ear profile", plane=Plane.YZ, offset=fork_gap_mm / 2) as ear:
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
    Circle2D(d=pin_diameter_mm).move(x=pin_y, y=pin_height_mm)

ear_join = ear.extrude(ear_width, profiles=[(0, 10)])
body = body + ear_join

# The XZ normal points toward negative Y. The tutorial starts 13 mm
# behind the front plane and ends 24 mm behind it. S159 uses a shifted
# sketch plane instead of the native extrusion start offset.
with Sketch("Boss", plane=Plane.XZ, offset=-boss_front_y) as boss:
    Circle2D(d=boss_diameter_mm).move(x=ear_center, y=pin_height_mm)

boss_join = boss.extrude(boss_end_mm - boss_start_mm)
body = body + boss_join

# Finish the first arm before mirroring. The bore extends to the center
# of the transverse pin opening, rather than only through the boss.
with Sketch("Communicating bore", plane=Plane.XZ, offset=-boss_front_y) as bore:
    Circle2D(d=small_bore_mm).move(x=ear_center, y=pin_height_mm)

bore_cut = bore.extrude(pin_to_front_mm - boss_start_mm)
body = body - bore_cut

body = body.mirror(Plane.YZ, source=[ear_join, boss_join, bore_cut])
body = body.with_appearance("#FFD21A")
