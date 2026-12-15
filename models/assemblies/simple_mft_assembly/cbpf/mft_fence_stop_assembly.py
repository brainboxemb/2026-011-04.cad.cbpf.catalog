"""Front-lip MFT stop: guided printed block, square nut and thumb screw."""
from cbpf import *
from mounting_rail_m8 import PROFILE_HEIGHT_MM

STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
STOP_PETG = Material("PETG stop prototype", density_g_cm3=1.27, color="#287CBA")
FENCE_CHAMFER_MM = 0.8
STOP_WIDTH_MM = 60
STOP_NUT_WIDTH_MM = 13
STOP_NUT_HEIGHT_MM = 6.5
STOP_NUT_SLOT_MM = 13.4
STOP_GUIDE_WIDTH_MM = (STOP_WIDTH_MM - STOP_NUT_SLOT_MM) / 2
STOP_GUIDE_DEPTH_MM = 7.5
STOP_GUIDE_INNER_MM = 6.4
STOP_GUIDE_OUTER_MM = 14.5
STOP_SCREW_Y_MM = 10.5
STOP_CAP_REACH_MM = 16.5
STOP_CAP_THICKNESS_MM = 6
STOP_NUT_TOP_MM = 16.4


@component
class MFTFenceStop:
    """Wide stop with deep locating tongues and a captive standard square nut."""

    def build(self):
        c = FENCE_CHAMFER_MM
        top = PROFILE_HEIGHT_MM + STOP_CAP_THICKNESS_MM
        with Sketch("Front lip stop section", plane=Plane.YZ) as section:
            Path2D([
                Start(-20, 0),
                Right(20),
                Up(PROFILE_HEIGHT_MM),
                Right(STOP_CAP_REACH_MM),
                Up(STOP_CAP_THICKNESS_MM - c),
                LineBy(-c, c),
                Left(20 + STOP_CAP_REACH_MM - 2*c),
                LineBy(-c, -c),
                Close(),
            ])
        body = section.extrude(STOP_WIDTH_MM, dir=Direction.BOTH)
        body = self._guide_tongues(body)
        body = self._screw_clearance(body)
        return self._upper_end_bevels(body, top)

    def _guide_tongues(self, body):
        """Guide both ends along the free edge of the front lip."""
        c = FENCE_CHAMFER_MM
        top = PROFILE_HEIGHT_MM
        bottom = top - STOP_GUIDE_DEPTH_MM
        edge = half(STOP_WIDTH_MM)
        for start, name in ((-edge, "Left"), (edge-STOP_GUIDE_WIDTH_MM, "Right")):
            with Sketch(f"{name} deep guide", plane=Plane.YZ, offset=start) as guide:
                Path2D([
                    Start(STOP_GUIDE_INNER_MM, top),
                    Right(STOP_GUIDE_OUTER_MM - STOP_GUIDE_INNER_MM),
                    Down(STOP_GUIDE_DEPTH_MM - c),
                    LineTo(STOP_GUIDE_OUTER_MM-c, bottom),
                    Left(STOP_GUIDE_OUTER_MM-STOP_GUIDE_INNER_MM-2*c),
                    LineTo(STOP_GUIDE_INNER_MM, bottom+c),
                    Close(),
                ])
            body = body + guide.extrude(STOP_GUIDE_WIDTH_MM)
        return body

    def _screw_clearance(self, body):
        # The long guide sections leave a 13.4 mm slot for the square
        # nut. The nut slides vertically but cannot turn with the screw.
        with Sketch("M8 stop screw clearance", plane=Plane.XY,
                    offset=PROFILE_HEIGHT_MM) as hole:
            Circle2D(d=8.5).move(y=STOP_SCREW_Y_MM)
        return body - hole.extrude(STOP_CAP_THICKNESS_MM)

    def _upper_end_bevels(self, body, top):
        edge = half(STOP_WIDTH_MM)
        c = FENCE_CHAMFER_MM
        for sign, name in ((-1, "Left"), (1, "Right")):
            with Sketch(f"{name} stop cap bevel", plane=Plane.XZ, offset=-18) as bevel:
                Path2D([
                    Start(sign*(edge-c), top),
                    LineTo(sign*edge, top-c),
                    Up(c),
                    Close(),
                ])
            body = body - bevel.extrude(39)
        return body


@component
class MFTFenceStopNut:
    """DIN 557 M8 square-nut clearance envelope, flat face up."""

    def build(self):
        bottom = STOP_NUT_TOP_MM - STOP_NUT_HEIGHT_MM
        body = Box(STOP_NUT_WIDTH_MM, STOP_NUT_WIDTH_MM,
                   STOP_NUT_HEIGHT_MM, anchor=BOTTOM).at(y=STOP_SCREW_Y_MM, z=bottom)
        # Thread clearance envelope only; buy a standard steel nut.
        with Sketch("M8 thread envelope", plane=Plane.XY, offset=bottom) as hole:
            Circle2D(d=8.2).move(y=STOP_SCREW_Y_MM)
        return body - hole.extrude(STOP_NUT_HEIGHT_MM)


@component
class MFTFenceStopScrew:
    """M8 x 16 thumb screw envelope; threads and grip texture are not modeled."""

    def build(self):
        cap_top = PROFILE_HEIGHT_MM + STOP_CAP_THICKNESS_MM
        shaft = Cylinder(d=8, h=16, anchor=BOTTOM).at(
            y=STOP_SCREW_Y_MM, z=cap_top-16,
        )
        head = Cylinder(d=24, h=8, anchor=BOTTOM).at(
            y=STOP_SCREW_Y_MM, z=cap_top,
        )
        return shaft + head


@assembly
class MFTFenceStopAssembly:
    """Place all three parts relative to the front of the fence rail."""

    def build(self):
        MFTFenceStop.with_material(STOP_PETG).instance(name="Fence stop").at()
        MFTFenceStopNut.with_material(STEEL).instance(name="Fence stop nut").at()
        MFTFenceStopScrew.with_material(STEEL).instance(name="Fence stop screw").at()
