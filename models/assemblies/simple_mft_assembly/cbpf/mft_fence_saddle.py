"""MFT-specific MFTFenceSaddle geometry shared by the assembly and standalone target."""
from cbpf import *
import mft_dimensions as d

@component
class MFTFenceSaddle:
    """Rear-lip hook; print on its side with the slot roof pointing up."""

    worktop_thickness_mm = 18

    def build(self):
        wall = d.FENCE_SADDLE_WALL_MM
        top = self.worktop_thickness_mm + d.PROFILE_HEIGHT_MM
        # The return enters the opening and reaches beneath the rear lip.
        # Slide the hook onto the rail from an end before installing it.
        with Sketch("Rear lip hook section", plane=Plane.YZ) as section:
            Path2D([
                Start(0, -25),
                Right(wall),
                Up(top + d.FENCE_HOOK_TOP_MM + 25),
                Left(wall + d.FENCE_HOOK_REACH_MM - d.FENCE_CHAMFER_MM),
                LineBy(-d.FENCE_CHAMFER_MM, -d.FENCE_CHAMFER_MM),
                Down(d.FENCE_HOOK_TOP_MM + d.FENCE_HOOK_DEPTH_MM - d.FENCE_CHAMFER_MM),
                Right(d.FENCE_HOOK_REACH_MM - d.FENCE_HOOK_RETURN_MM),
                Up(d.FENCE_HOOK_DEPTH_MM - d.FENCE_HOOK_UNDER_MM),
                Left(d.FENCE_HOOK_INNER_MM - d.FENCE_HOOK_RETURN_MM),
                Up(d.FENCE_HOOK_UNDER_MM + d.FENCE_HOOK_UPPER_GAP_MM),
                Right(d.FENCE_HOOK_INNER_MM),
                Close(),
            ])
        body = section.extrude(d.FENCE_SADDLE_WIDTH_MM, dir=Direction.BOTH)
        body = self._stiffening_ribs(body, wall, top + d.FENCE_HOOK_TOP_MM + 25)
        body = self._rail_register(body)
        body = self._side_slot(body, wall)
        body = self._rail_nut_relief(body)
        return self._upper_end_bevels(body, top + d.FENCE_HOOK_TOP_MM)

    def _rail_register(self, body):
        """Locate the mount inside the 15 mm opening of the lower rail."""
        lower = d.RAIL_CENTER_Z_MM - half(d.FENCE_GUIDE_HEIGHT_MM)
        upper = d.RAIL_CENTER_Z_MM + half(d.FENCE_GUIDE_HEIGHT_MM)
        depth = d.FENCE_GUIDE_DEPTH_MM
        lead = d.FENCE_GUIDE_LEAD_MM
        with Sketch("Lower rail locating ridge", plane=Plane.YZ) as register:
            Path2D([
                Start(0, lower),
                Left(depth - lead),
                LineTo(-depth, lower + lead),
                Up(d.FENCE_GUIDE_HEIGHT_MM - 2*lead),
                LineTo(-depth + lead, upper),
                Right(depth - lead),
                Close(),
            ])
        return body + register.extrude(d.FENCE_SADDLE_WIDTH_MM, dir=Direction.BOTH)

    def _rail_nut_relief(self, body):
        """Clear the rail nut behind the lips; leave two locating tabs."""
        half_width = half(d.FENCE_NUT_RELIEF_WIDTH_MM)
        depth = d.FENCE_GUIDE_DEPTH_MM + .5
        height = d.FENCE_GUIDE_HEIGHT_MM + 1.5
        # The central gap lets the nut bear on steel, not the PETG ridge.
        # Its tapered ends preserve the +X side-down print direction.
        with Sketch("Sliding nut relief", plane=Plane.XY,
                    offset=d.RAIL_CENTER_Z_MM-half(height)) as relief:
            Path2D([
                Start(-half_width, 0),
                Right(d.FENCE_NUT_RELIEF_WIDTH_MM),
                LineTo(half_width+depth, -depth),
                Left(d.FENCE_NUT_RELIEF_WIDTH_MM+2*depth),
                Close(),
            ])
        return body - relief.extrude(height)

    def _upper_end_bevels(self, body, top):
        """Finish the exposed upper ends while preserving the rail datums."""
        edge = half(d.FENCE_SADDLE_WIDTH_MM)
        c = d.FENCE_CHAMFER_MM
        outside = d.FENCE_SADDLE_WALL_MM + d.FENCE_RIB_PROJECTION_MM + 1
        inside = d.FENCE_HOOK_REACH_MM + .5
        for sign, name in ((-1, "Left"), (1, "Right")):
            with Sketch(f"{name} hook end bevel", plane=Plane.XZ, offset=-outside) as bevel:
                Path2D([
                    Start(sign*(edge-c), top),
                    LineTo(sign*edge, top-c),
                    Up(c),
                    Close(),
                ])
            body = body - bevel.extrude(outside + inside)
        return body

    def _stiffening_ribs(self, body, wall, height):
        """Two outer ribs leave the central washer and tool corridor open."""
        edge = half(d.FENCE_SADDLE_WIDTH_MM)
        rib = d.FENCE_RIB_PROJECTION_MM
        land = d.FENCE_RIB_LAND_MM
        # XY cross-section, viewed down the upright:
        #      ___                       ___
        #     |   \\_____________________/   |  outside
        #     |_____________________________|  rail-facing web
        #     The diagonal is 45 degrees in the +X print direction.
        # Overlap the web by 1 mm to make the joined construction explicit.
        for sign, name in ((-1, "Left"), (1, "Right")):
            with Sketch(f"{name} reinforcing rib", plane=Plane.XY, offset=-25) as rib_section:
                Path2D([
                    Start(sign * edge, wall - 1),
                    LineTo(sign * edge, wall + rib - d.FENCE_CHAMFER_MM),
                    LineTo(sign * (edge - d.FENCE_CHAMFER_MM), wall + rib),
                    LineTo(sign * (edge - land), wall + rib),
                    LineTo(sign * (edge - land - rib), wall),
                    Down(1),
                    Close(),
                ])
            body = body + rib_section.extrude(height)
        return body

    def _side_slot(self, body, wall):
        # The round slot ends retain the M8 clearance. Two tangent
        # 45-degree lines form a peaked roof for printing along +X.
        radius = d.FENCE_SLOT_RADIUS_MM
        travel = half(d.FENCE_ADJUST_TRAVEL_MM)
        tangent = radius / cadmath.sqrt(2)
        center = d.RAIL_CENTER_Z_MM
        with Sketch("Support-free clamp adjustment", plane=Plane.XZ, offset=-wall) as side:
            Path2D([
                Start(-radius, center-travel),
                ArcTo(through=(0, center-travel-radius),
                      end=(tangent, center-travel-tangent)),
                LineTo(travel+2*tangent, center),
                LineTo(tangent, center+travel+tangent),
                ArcTo(through=(0, center+travel+radius),
                      end=(-radius, center+travel)),
                Close(),
            ])
        return body - side.extrude(wall + d.FENCE_GUIDE_DEPTH_MM)


