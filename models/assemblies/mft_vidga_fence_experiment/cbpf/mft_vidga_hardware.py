"""Screwless locking parts, provisional fit geometry rather than rated hardware."""
from cbpf import *


@component
class MFTVidgaTurnKey:
    """Quarter-turn key in its locked orientation, with a round outer shoulder."""

    def build(self):
        # Head bears on the inner steel lips at Y=-1.25.
        head = Box(10, 4, 20).move(y=-3.25)
        stem = Cylinder(d=10, h=17.45, axis=Axis.Y).move(y=7.475)
        shoulder = Cylinder(d=20, h=4, axis=Axis.Y).move(y=18)
        # Flat grip also indicates the orientation of the hidden T-head.
        grip = Box(5, 4, 20).move(y=22)
        return head + stem + shoulder + grip


@component
class MFTVidgaForkWedge:
    """Fork slides around the stem and draws its shoulder against the bracket."""

    def build(self):
        # Wedge thickness increases from 1.5 to 4 mm over the lead-in.
        # The 4 mm land is the nominal seated position, not a preload claim.
        arms = []
        for z, name in ((-9.2, "Lower"), (5.2, "Upper")):
            with Sketch(f"{name} wedge arm", plane=Plane.XY, offset=z) as section:
                Path2D([
                    Start(-18, 0), Right(36), Up(4), Left(25),
                    LineTo(-18, 1.5), Close(),
                ])
            arms.append(section.extrude(4))
        bridge = Box(4, 4, 10.4).move(x=16, y=2)
        return arms[0] + arms[1] + bridge


@component
class MFTVidgaLockShim:
    """End-fed tapered shim between the VIDGA T-head and the channel web."""

    def build(self):
        with Sketch("Tapered lock shim", plane=Plane.XZ, offset=-6) as section:
            Path2D([
                Start(-38, 0), Right(68), Up(1.5), Left(60),
                LineTo(-38, .5), Close(),
            ])
        return section.extrude(12)
