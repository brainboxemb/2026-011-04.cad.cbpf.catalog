"""Approximate VIDGA section for layout only; measure real stock before fit design."""
from cbpf import *

# Provisional section in XZ, oriented with the stop channel uppermost.
#
#      +----    8.0    ----+  Z=22
#      |                   |
#      |    stop channel   |  11 mm clear depth
#      +-------------------+  central web 1.5 mm
#      |   mounting track  |  7.1 mm clear depth
#      +-----  6.5  -------+  Z=0
#      |<------ 15 ------->|
#
# Outer envelope is a community measurement. All internal dimensions and
# square corners are placeholders pending a measured extrusion.
WIDTH_MM = 15
HEIGHT_MM = 22
WALL_MM = 1.2
LIP_MM = 1.2
WEB_MM = 1.5
STOP_DEPTH_MM = 11
STOP_OPENING_MM = 8
MOUNT_OPENING_MM = 6.5


@component
class VidgaRail:
    """One aluminium extrusion, centred across X and starting at Y=0."""

    length_mm = 1400

    def build(self):
        outer = WIDTH_MM / 2
        inner = outer - WALL_MM
        stop = STOP_OPENING_MM / 2
        mount = MOUNT_OPENING_MM / 2
        upper_web = HEIGHT_MM - LIP_MM - STOP_DEPTH_MM
        lower_web = upper_web - WEB_MM

        with Sketch("Opposed track section", plane=Plane.XZ) as section:
            Path2D([
                Start(-outer, 0),
                # Lower mounting channel and its retaining lips.
                LineTo(-mount, 0),
                LineTo(-mount, LIP_MM),
                LineTo(-inner, LIP_MM),
                LineTo(-inner, lower_web),
                LineTo(inner, lower_web),
                LineTo(inner, LIP_MM),
                LineTo(mount, LIP_MM),
                LineTo(mount, 0),
                LineTo(outer, 0),
                # Outer wall and upper sliding-stop channel.
                LineTo(outer, HEIGHT_MM),
                LineTo(stop, HEIGHT_MM),
                LineTo(stop, HEIGHT_MM - LIP_MM),
                LineTo(inner, HEIGHT_MM - LIP_MM),
                LineTo(inner, upper_web),
                LineTo(-inner, upper_web),
                LineTo(-inner, HEIGHT_MM - LIP_MM),
                LineTo(-stop, HEIGHT_MM - LIP_MM),
                LineTo(-stop, HEIGHT_MM),
                LineTo(-outer, HEIGHT_MM),
                Close(),
            ])

        return section.extrude(self.length_mm, dir=Direction.NEGATIVE)
