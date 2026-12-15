"""MFT-specific MFTFenceCap geometry shared by the assembly and standalone target."""
from cbpf import *
import mft_dimensions as d

@component
class MFTFenceCap:
    """One taped cap for the low fence end, with an internal insertion tongue."""

    def build(self):
        # Local Y follows the fence from the tongue tip to the free end.
        #       50 mm insertion           200 mm exposed cover
        #  |----------------------|------------------------------|
        #  y=0                    y=50                        y=250
        return self._insertion() + self._cover()

    def _insertion(self):
        """Leave clearance to the formed radii and the underside tape gap."""
        b = half(d.FENCE_CAP_BASE_WIDTH_MM)
        w = half(d.FENCE_CAP_TONGUE_WIDTH_MM)
        bottom = d.THICKNESS_MM+d.FENCE_CAP_TAPE_MM
        bend = d.FENCE_CAP_BEND_CLEARANCE_Z_MM
        top = d.FENCE_CAP_HEIGHT_MM
        with Sketch("Internal cap tongue", plane=Plane.XZ,
                    offset=-d.FENCE_CAP_INSERT_MM) as section:
            Path2D([
                Start(-b, bottom), Right(2*b), Up(bend-bottom),
                Right(w-b), Up(top-bend), Left(2*w),
                Down(top-bend), Right(w-b), Close(),
            ])
        return section.extrude(d.FENCE_CAP_INSERT_MM)

    def _cover(self):
        """Cover both trimmed steel edges and retain the original fence width."""
        b = half(d.FENCE_CAP_BASE_WIDTH_MM)
        w = half(d.FENCE_CAP_TONGUE_WIDTH_MM)
        outer = half(d.PROFILE_WIDTH_MM)
        bottom = d.THICKNESS_MM+d.FENCE_CAP_TAPE_MM
        bend = d.FENCE_CAP_BEND_CLEARANCE_Z_MM
        ledge = d.LOW_END_HEIGHT_MM+d.FENCE_CAP_CUT_CLEARANCE_MM
        top = d.FENCE_CAP_HEIGHT_MM
        c = d.FENCE_CAP_EDGE_BEVEL_MM
        #            27 mm outside width
        #           /------------------\   Z=8
        #          |__              __|   Z=6.1
        #             |            |      24.1 mm tongue
        #             |__        __|      Z=2.7
        #                |______|         Z=1.55, tape gap below
        with Sketch("Low end cover section", plane=Plane.XZ,
                    offset=-(d.FENCE_CAP_INSERT_MM+d.LOW_END_LENGTH_MM)) as section:
            Path2D([
                Start(-b, bottom), Right(2*b), Up(bend-bottom),
                Right(w-b), Up(ledge-bend), Right(outer-w),
                Up(top-ledge-c), LineBy(-c,c), Left(2*(outer-c)),
                LineBy(-c,-c), Down(top-ledge-c), Right(outer-w),
                Down(ledge-bend), Right(w-b), Close(),
            ])
        return section.extrude(d.LOW_END_LENGTH_MM)


