"""MFT-specific MFTRailStraightCoupler geometry shared by the assembly and standalone target."""
from cbpf import *
import mft_dimensions as d

@component
class MFTRailStraightCoupler:
    """Straight support across the seam, with the print-bed datum at Z=0."""

    def build(self):
        body = self._support_section()
        return self._rail_holes(body)

    def _support_section(self):
        """Seat both rails on a foot and against one continuous wall."""
        depth = d.PROFILE_HEIGHT_MM
        height = d.PROFILE_WIDTH_MM + d.BRACKET_FOOT_MM
        wall = d.LEFT_COUPLER_WALL_MM
        c = d.LEFT_COUPLER_BEVEL_MM
        # XZ section: rail lies to the left of the fixing wall.
        #               |##|  Z=33
        #     rail      |##|  5 mm wall
        #   ____________|##|  Z=6, rail seat
        #   |##############|  6 mm foot
        #   +--------------+  Z=0, print bed
        # -18           0  5  local X
        with Sketch("Straight rail support", plane=Plane.XZ) as section:
            Path2D([
                Start(-depth+c, 0),
                Right(depth+wall-2*c),
                LineBy(c, c),
                Up(height-2*c),
                LineBy(-c, c),
                Left(wall-c),
                Down(d.PROFILE_WIDTH_MM),
                Left(depth-c),
                LineBy(-c, -c),
                Down(d.BRACKET_FOOT_MM-2*c),
                Close(),
            ])
        return section.extrude(d.LEFT_COUPLER_LENGTH_MM, dir=Direction.BOTH)

    def _rail_holes(self, body):
        """Keep the original four axes and use self-supporting hole roofs."""
        center = d.BRACKET_FOOT_MM + half(d.PROFILE_WIDTH_MM)
        # 47 mm from the seam meets a round opening; 22 mm meets
        # a longitudinal slot. The flat wall carries the metal washers.
        with Sketch("Joint fastener clearances", plane=Plane.YZ) as holes:
            for station, radius in ((-47,4.25), (47,4.25), (-22,3.3), (22,3.3)):
                tangent = radius / cadmath.sqrt(2)
                Path2D([
                    Start(station-tangent, center+tangent),
                    ArcTo(through=(station, center-radius),
                          end=(station+tangent, center+tangent)),
                    LineTo(station, center+2*tangent),
                    Close(),
                ])
        return body - holes.extrude(d.LEFT_COUPLER_WALL_MM)


