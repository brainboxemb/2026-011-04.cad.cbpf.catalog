"""MFT-specific MFTFenceBackSupport geometry shared by the assembly and standalone target."""
from cbpf import *
import mft_dimensions as d

@component
class MFTFenceBackSupport:
    """Short external support for the rear face of the lowered steel fence."""

    worktop_thickness_mm = 18

    def build(self):
        body = self._back_plate()
        body = self._rail_register(body)
        return self._mounting_holes(body)

    def _back_plate(self):
        """Stop at the steel cut height; leave the cap and guide free."""
        edge = half(d.FENCE_BACK_SUPPORT_WIDTH_MM)
        c = d.FENCE_CHAMFER_MM
        top = self.worktop_thickness_mm+d.LOW_END_HEIGHT_MM
        # Side section: lower rail at Z=-27..0, MDF at Z=0..18,
        # shortened steel fence at Z=18..24. No hook over the cap.
        with Sketch("Low fence back plate", plane=Plane.XZ,
                    offset=-d.FENCE_SADDLE_WALL_MM) as plate:
            Path2D([
                Start(-edge+c, -25),
                Right(2*(edge-c)),
                LineBy(c, c),
                Up(top+25-2*c),
                LineBy(-c, c),
                Left(2*(edge-c)),
                LineBy(-c, -c),
                Down(top+25-2*c),
                Close(),
            ])
        return plate.extrude(d.FENCE_SADDLE_WALL_MM)

    def _rail_register(self, body):
        """Three locating segments leave both sliding nuts unobstructed."""
        edge = half(d.FENCE_BACK_SUPPORT_WIDTH_MM)
        station = half(d.FENCE_BACK_SUPPORT_BOLT_SPACING_MM)
        relief = half(d.FENCE_BACK_SUPPORT_NUT_RELIEF_MM)
        lower = d.RAIL_CENTER_Z_MM-half(d.FENCE_GUIDE_HEIGHT_MM)
        upper = d.RAIL_CENTER_Z_MM+half(d.FENCE_GUIDE_HEIGHT_MM)
        depth = d.FENCE_GUIDE_DEPTH_MM
        lead = d.FENCE_GUIDE_LEAD_MM
        # Keep the existing 0.5 mm total nominal vertical play.
        # X: | tab | M8 nut | middle tab | M8 nut | tab |
        for start, end, name in (
            (-edge, -station-relief, "Left"),
            (-station+relief, station-relief, "Middle"),
            (station+relief, edge, "Right"),
        ):
            with Sketch(f"{name} back support register", plane=Plane.YZ,
                        offset=start) as section:
                Path2D([
                    Start(0, lower),
                    Left(depth-lead),
                    LineTo(-depth, lower+lead),
                    Up(d.FENCE_GUIDE_HEIGHT_MM-2*lead),
                    LineTo(-depth+lead, upper),
                    Right(depth-lead),
                    Close(),
                ])
            body = body + section.extrude(end-start)
        return body

    def _mounting_holes(self, body):
        """Two ordinary M8 clearances; print with the outer face down."""
        station = half(d.FENCE_BACK_SUPPORT_BOLT_SPACING_MM)
        with Sketch("Back support M8 fixings", plane=Plane.XZ,
                    offset=-d.FENCE_SADDLE_WALL_MM) as holes:
            for x in (-station, station):
                Circle2D(d=8.5).move(x=x, y=d.RAIL_CENTER_Z_MM)
        return body - holes.extrude(d.FENCE_SADDLE_WALL_MM)


