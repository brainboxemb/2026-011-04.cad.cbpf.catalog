"""Simple MFT work surface, guide and installed left support corners."""

from cbpf import *

from flex_bench_dog import FlexBenchDog
from mounting_rail_m8 import (
    MountingRailM8, PROFILE_HEIGHT_MM, PROFILE_WIDTH_MM,
)
from simple_mft import SimpleMFT
from mft_rail_corner_bracket import MFTRailCornerBracket
from mft_rail_corner_insert import MFTRailCornerInsert
from mft_rail_support_bracket import MFTRailSupportBracket
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM
from models.components.guide_rail.cbpf.profiles import FESTOOL_WIDTH_MM

MDF = Material("MDF", density_g_cm3=0.70, color="#C8A46A")
STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")
STOP_PETG = Material("PETG stop prototype", density_g_cm3=1.27, color="#287CBA")

# Assembly layout: XY centered on the perforated worktop; underside Z=0.
WORKTOP_WIDTH_MM = 805
WORKTOP_DEPTH_MM = 555
DOG_PITCH_MM = 76
SUPPORT_LENGTH_MM = 1000

# Rail local Z is horizontal depth; local X becomes vertical when installed.
RAIL_START_X_MM = -WORKTOP_WIDTH_MM / 2 + PROFILE_HEIGHT_MM
RAIL_SIDE_Y_MM = WORKTOP_DEPTH_MM / 2 - PROFILE_HEIGHT_MM
RAIL_CENTER_Z_MM = -PROFILE_WIDTH_MM / 2
CROSS_LENGTH_MM = WORKTOP_DEPTH_MM - 2 * PROFILE_HEIGHT_MM

# Retain the accepted corner placements. The bracket has a 6 mm support
# foot below the rail; the insert has 0.2 mm bottom and top clearances.
BRACKET_FOOT_MM = 6
# Round holes 762.5 and 812.5 straddle the seam at rail station 787.
SEAM_SUPPORT_START_MM = 750
SEAM_SUPPORT_LENGTH_MM = 75
INSERT_END_CLEARANCE_MM = 0.2
BRACKET_Z_MM = -PROFILE_WIDTH_MM - BRACKET_FOOT_MM
INSERT_Z_MM = -PROFILE_WIDTH_MM + INSERT_END_CLEARANCE_MM

# Fence rests directly on the MDF. Fixed hooks grip the rear lip;
# the front lip remains available to the sliding stop.
FENCE_LENGTH_MM = 700
FENCE_START_X_MM = -WORKTOP_WIDTH_MM / 2
FENCE_EDGE_Y_MM = WORKTOP_DEPTH_MM / 2
FENCE_STATIONS_MM = (112.5, 362.5, 612.5)
FENCE_SADDLE_WIDTH_MM = 50
FENCE_SADDLE_WALL_MM = 12
FENCE_RIB_PROJECTION_MM = 8
FENCE_RIB_LAND_MM = 3
FENCE_HOOK_TOP_MM = 5
FENCE_HOOK_REACH_MM = 8.5
FENCE_HOOK_RETURN_MM = 4
FENCE_HOOK_DEPTH_MM = 4.5
FENCE_HOOK_UPPER_GAP_MM = 0.3
FENCE_HOOK_UNDER_MM = 1.6
FENCE_HOOK_INNER_MM = 6.4
FENCE_SLOT_RADIUS_MM = 4.25
FENCE_GUIDE_HEIGHT_MM = 8
FENCE_GUIDE_DEPTH_MM = 2.5
FENCE_GUIDE_LEAD_MM = 0.6
FENCE_CHAMFER_MM = 0.8
STOP_WIDTH_MM = 60
STOP_GUIDE_WIDTH_MM = 10
STOP_GUIDE_DEPTH_MM = 7.5
STOP_GUIDE_INNER_MM = 6.4
STOP_GUIDE_OUTER_MM = 14.5
STOP_SHOE_LENGTH_MM = 36
STOP_KEY_LENGTH_MM = 26
STOP_SCREW_Y_MM = 11
STOP_CAP_REACH_MM = 16.5
STOP_CAP_THICKNESS_MM = 6
STOP_SHOE_TOP_MM = 16.4
STOP_SHOE_THICKNESS_MM = 4
STOP_KEY_HEIGHT_MM = 3.1
FENCE_ADJUST_TRAVEL_MM = 6
FENCE_STOP_X_MM = -100

# The guide section starts at its local X=0, not its center.
GUIDE_CENTER_X_MM = 414

# Cross-rail opening stations measured from its lower end, selected for
# the upper bracket's two fixings. Its X arm faces back along world -Y.
UPPER_TRANSVERSE_STATION_MM = 487.5
UPPER_ROUND_STATION_MM = 462.5


@component
class SimpleMFTRightExtension:
    """Plain right-hand extension with its underside at local Z=0."""

    width_mm = 195
    depth_mm = 555
    thickness_mm = 18

    def build(self):
        return Box(self.width_mm, self.depth_mm, self.thickness_mm, anchor=BOTTOM)


@component
class MFTFenceSaddle:
    """Rear-lip hook; print on its side with the slot roof pointing up."""

    worktop_thickness_mm = 18

    def build(self):
        wall = FENCE_SADDLE_WALL_MM
        top = self.worktop_thickness_mm + PROFILE_HEIGHT_MM
        # The return enters the opening and reaches beneath the rear lip.
        # Slide the hook onto the rail from an end before installing it.
        with Sketch("Rear lip hook section", plane=Plane.YZ) as section:
            Path2D([
                Start(0, -25),
                Right(wall),
                Up(top + FENCE_HOOK_TOP_MM + 25),
                Left(wall + FENCE_HOOK_REACH_MM - FENCE_CHAMFER_MM),
                LineBy(-FENCE_CHAMFER_MM, -FENCE_CHAMFER_MM),
                Down(FENCE_HOOK_TOP_MM + FENCE_HOOK_DEPTH_MM - FENCE_CHAMFER_MM),
                Right(FENCE_HOOK_REACH_MM - FENCE_HOOK_RETURN_MM),
                Up(FENCE_HOOK_DEPTH_MM - FENCE_HOOK_UNDER_MM),
                Left(FENCE_HOOK_INNER_MM - FENCE_HOOK_RETURN_MM),
                Up(FENCE_HOOK_UNDER_MM + FENCE_HOOK_UPPER_GAP_MM),
                Right(FENCE_HOOK_INNER_MM),
                Close(),
            ])
        body = section.extrude(FENCE_SADDLE_WIDTH_MM, dir=Direction.BOTH)
        body = self._stiffening_ribs(body, wall, top + FENCE_HOOK_TOP_MM + 25)
        body = self._rail_register(body)
        body = self._side_slot(body, wall)
        return self._upper_end_bevels(body, top + FENCE_HOOK_TOP_MM)

    def _rail_register(self, body):
        """Locate the mount inside the 15 mm opening of the lower rail."""
        lower = RAIL_CENTER_Z_MM - half(FENCE_GUIDE_HEIGHT_MM)
        upper = RAIL_CENTER_Z_MM + half(FENCE_GUIDE_HEIGHT_MM)
        depth = FENCE_GUIDE_DEPTH_MM
        lead = FENCE_GUIDE_LEAD_MM
        with Sketch("Lower rail locating ridge", plane=Plane.YZ) as register:
            Path2D([
                Start(0, lower),
                Left(depth - lead),
                LineTo(-depth, lower + lead),
                Up(FENCE_GUIDE_HEIGHT_MM - 2*lead),
                LineTo(-depth + lead, upper),
                Right(depth - lead),
                Close(),
            ])
        return body + register.extrude(FENCE_SADDLE_WIDTH_MM, dir=Direction.BOTH)

    def _upper_end_bevels(self, body, top):
        """Finish the exposed upper ends while preserving the rail datums."""
        edge = half(FENCE_SADDLE_WIDTH_MM)
        c = FENCE_CHAMFER_MM
        outside = FENCE_SADDLE_WALL_MM + FENCE_RIB_PROJECTION_MM + 1
        inside = FENCE_HOOK_REACH_MM + .5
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
        edge = half(FENCE_SADDLE_WIDTH_MM)
        rib = FENCE_RIB_PROJECTION_MM
        land = FENCE_RIB_LAND_MM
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
                    LineTo(sign * edge, wall + rib - FENCE_CHAMFER_MM),
                    LineTo(sign * (edge - FENCE_CHAMFER_MM), wall + rib),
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
        radius = FENCE_SLOT_RADIUS_MM
        travel = half(FENCE_ADJUST_TRAVEL_MM)
        tangent = radius / cadmath.sqrt(2)
        center = RAIL_CENTER_Z_MM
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
        return body - side.extrude(wall + FENCE_GUIDE_DEPTH_MM)


@component
class MFTFenceStop:
    """Wide stop with deep locating tongues and a separately moving shoe."""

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
        body = self._shoe_and_screw_clearance(body)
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

    def _shoe_and_screw_clearance(self, body):
        # The shoe can move independently between the two deep guides.
        # Its key prevents rotation as the screw pulls it against the lip.
        with Sketch("Shoe key pocket", plane=Plane.XY, offset=PROFILE_HEIGHT_MM) as pocket:
            Rectangle2D(STOP_KEY_LENGTH_MM+.4, 8.4).move(y=STOP_SCREW_Y_MM)
        body = body - pocket.extrude(3)
        with Sketch("M6 stop screw clearance", plane=Plane.XY,
                    offset=PROFILE_HEIGHT_MM) as hole:
            Circle2D(d=6.6).move(y=STOP_SCREW_Y_MM)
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
class MFTFenceStopShoe:
    """Metal shoe with a raised anti-rotation key, below the front lip."""

    def build(self):
        shoe_bottom = STOP_SHOE_TOP_MM - STOP_SHOE_THICKNESS_MM
        shoe = Box(STOP_SHOE_LENGTH_MM, 13, STOP_SHOE_THICKNESS_MM, anchor=BOTTOM).at(
            y=9.5, z=shoe_bottom,
        )
        key = Box(STOP_KEY_LENGTH_MM, 8, STOP_KEY_HEIGHT_MM, anchor=BOTTOM).at(
            y=STOP_SCREW_Y_MM, z=STOP_SHOE_TOP_MM,
        )
        body = shoe + key
        # Simplified clearance cylinder for the intended tapped M6
        # interface. The actual thread and metal fabrication are open.
        with Sketch("M6 thread envelope", plane=Plane.XY, offset=shoe_bottom) as hole:
            Circle2D(d=6.2).move(y=STOP_SCREW_Y_MM)
        return body - hole.extrude(STOP_SHOE_THICKNESS_MM + STOP_KEY_HEIGHT_MM)


@component
class MFTFenceStopScrew:
    """M6 thumb screw envelope; threads and grip texture are not modeled."""

    def build(self):
        cap_top = PROFILE_HEIGHT_MM + STOP_CAP_THICKNESS_MM
        shaft = Cylinder(d=6, h=cap_top-12.6, anchor=BOTTOM).at(
            y=STOP_SCREW_Y_MM, z=12.6,
        )
        head = Cylinder(d=24, h=8, anchor=BOTTOM).at(
            y=STOP_SCREW_Y_MM, z=cap_top,
        )
        return shaft + head


@assembly
class SimpleMFTAssembly:
    """Install a 1 m work surface, three outward-facing rails and guide."""

    worktop_thickness_mm = 18
    guide_rail_length_mm = 800

    def build(self):
        """Install the components in a single assembly coordinate frame."""
        self._work_surface()
        self._guide()
        self._support_rails()
        self._left_corners()
        self._seam_supports()
        self._fence()
        self._bench_dog()

    def _work_surface(self):
        """Keep the original perforated top centered; extend only to the right."""
        SimpleMFT.with_material(MDF).instance(
            name="Worktop",
            width_mm=WORKTOP_WIDTH_MM,
            depth_mm=WORKTOP_DEPTH_MM,
            hole_pitch_mm=DOG_PITCH_MM,
            thickness_mm=self.worktop_thickness_mm,
        ).at()

        extension_width_mm = SUPPORT_LENGTH_MM - WORKTOP_WIDTH_MM
        SimpleMFTRightExtension.with_material(MDF).instance(
            name="Right extension",
            width_mm=extension_width_mm,
            depth_mm=WORKTOP_DEPTH_MM,
            thickness_mm=self.worktop_thickness_mm,
        ).at(x=WORKTOP_WIDTH_MM / 2 + extension_width_mm / 2)

    def _guide(self):
        """Center the guide at X=414 and seat it on the worktop."""
        GuideRail.with_material(ALUMINIUM).instance(
            name="Guide rail",
            profile=GuideRailProfile.FESTOOL,
            length_mm=self.guide_rail_length_mm,
        ).at(x=GUIDE_CENTER_X_MM - FESTOOL_WIDTH_MM / 2, z=self.worktop_thickness_mm)

    def _support_rails(self):
        """Install linked long rails and the separate left cross rail."""
        # Both long rails run along +X, with their C-openings facing out.
        rail = MountingRailM8.with_material(STEEL)
        rail.instance(
            name="Upper rail", length_mm=SUPPORT_LENGTH_MM,
        ).at(x=RAIL_START_X_MM, y=RAIL_SIDE_Y_MM, z=RAIL_CENTER_Z_MM,
             rotation=(0, -90, -90))
        rail.instance(
            name="Lower rail", length_mm=SUPPORT_LENGTH_MM,
        ).at(x=RAIL_START_X_MM, y=-RAIL_SIDE_Y_MM, z=RAIL_CENTER_Z_MM,
             rotation=(0, 90, -90))
        rail.instance(
            name="Left rail", length_mm=CROSS_LENGTH_MM,
        ).at(x=RAIL_START_X_MM, y=-RAIL_SIDE_Y_MM, z=RAIL_CENTER_Z_MM,
             rotation=(0, -90, 0))

    def _left_corners(self):
        """Fit two brackets and two linked inserts at the rail intersections."""
        bracket = MFTRailCornerBracket.with_material(PETG)
        insert = MFTRailCornerInsert.with_material(PETG)
        bracket.instance(name="Lower left bracket", foot_thickness_mm=BRACKET_FOOT_MM).at(
            x=RAIL_START_X_MM, y=-RAIL_SIDE_Y_MM, z=BRACKET_Z_MM,
        )
        insert.instance(name="Lower left insert").at(
            x=RAIL_START_X_MM, y=-RAIL_SIDE_Y_MM, z=INSERT_Z_MM,
        )

        # At the opposite end the opening pattern is not end-symmetric.
        # Only the X arm needs different fixing stations.
        bracket.instance(
            name="Upper left bracket",
            foot_thickness_mm=BRACKET_FOOT_MM,
            rail_hole_first_x_mm=CROSS_LENGTH_MM - UPPER_TRANSVERSE_STATION_MM,
            rail_hole_second_x_mm=CROSS_LENGTH_MM - UPPER_ROUND_STATION_MM,
        ).at(x=RAIL_START_X_MM, y=RAIL_SIDE_Y_MM, z=BRACKET_Z_MM, rotation=(0, 0, -90))
        insert.instance(name="Upper left insert").at(
            x=RAIL_START_X_MM, y=RAIL_SIDE_Y_MM, z=INSERT_Z_MM, rotation=(0, 0, -90),
        )

    def _seam_supports(self):
        """Install two linked supports across the worktop transition."""
        start_x = RAIL_START_X_MM + SEAM_SUPPORT_START_MM
        support = MFTRailSupportBracket.with_material(PETG).instance(
            name="Lower seam support", length_mm=SEAM_SUPPORT_LENGTH_MM,
            foot_thickness_mm=BRACKET_FOOT_MM,
        ).at(x=start_x, y=-RAIL_SIDE_Y_MM, z=BRACKET_Z_MM)
        support.copy(name="Upper seam support").at(
            x=start_x + SEAM_SUPPORT_LENGTH_MM, y=RAIL_SIDE_Y_MM,
            z=BRACKET_Z_MM, rotation=(0, 0, 180),
        )

    def _fence(self):
        """Seat the fence on MDF and keep the two channel lips independent."""
        MountingRailM8.with_material(STEEL).instance(
            name="Fence rail", length_mm=FENCE_LENGTH_MM,
        ).at(x=FENCE_START_X_MM,
             y=FENCE_EDGE_Y_MM - half(PROFILE_WIDTH_MM),
             z=self.worktop_thickness_mm, rotation=(0, 0, -90))
        saddle = MFTFenceSaddle.with_material(PETG).instance(
            name="Fence saddle 1", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=FENCE_START_X_MM + FENCE_STATIONS_MM[0], y=FENCE_EDGE_Y_MM)
        for index, station in enumerate(FENCE_STATIONS_MM[1:], 2):
            saddle.copy(name=f"Fence saddle {index}").at(
                x=FENCE_START_X_MM + station, y=FENCE_EDGE_Y_MM,
            )
        stop_front = FENCE_EDGE_Y_MM - PROFILE_WIDTH_MM
        MFTFenceStop.with_material(STOP_PETG).instance(name="Fence stop").at(
            x=FENCE_STOP_X_MM, y=stop_front, z=self.worktop_thickness_mm,
        )
        MFTFenceStopShoe.with_material(STEEL).instance(name="Fence stop shoe").at(
            x=FENCE_STOP_X_MM, y=stop_front, z=self.worktop_thickness_mm,
        )
        MFTFenceStopScrew.with_material(STEEL).instance(name="Fence stop screw").at(
            x=FENCE_STOP_X_MM, y=stop_front, z=self.worktop_thickness_mm,
        )

    def _bench_dog(self):
        """Seat the installed dog at grid column +4, row -3."""
        # Nominal installed fit, not a simulation of elastic deformation.
        FlexBenchDog.instance(name="Bench dog", installed=1).at(
            x=4 * DOG_PITCH_MM, y=-3 * DOG_PITCH_MM,
            z=self.worktop_thickness_mm,
        )


model = SimpleMFTAssembly()

# Assembly review separates the physical layers without moving the installed
# components. Fixed world-space offsets are presentation distances in mm.
model.with_exploded_view(
    "Assembly review",
    moves=[
        (model.child("Worktop"), (0, 0, 140)),
        (model.child("Right extension"), (150, 0, 140)),
        (model.child("Guide rail"), (300, 0, 530)),
        (model.child("Bench dog"), (0, -180, 550)),
        (model.child("Upper rail"), (0, 500, -470)),
        (model.child("Lower rail"), (0, -220, 0)),
        (model.child("Left rail"), (-170, 0, 0)),
        (model.child("Lower left bracket"), (-310, -210, -75)),
        (model.child("Upper left bracket"), (-310, 210, -405)),
        (model.child("Lower left insert"), (-230, -145, -30)),
        (model.child("Upper left insert"), (-230, 145, -250)),
        (model.child("Lower seam support"), (0, -180, -100)),
        (model.child("Upper seam support"), (0, 180, -100)),
        (model.child("Fence rail"), (0, 310, 170)),
        (model.child("Fence saddle 1"), (0, 260, -40)),
        (model.child("Fence saddle 2"), (0, 260, -40)),
        (model.child("Fence saddle 3"), (0, 260, -40)),
        (model.child("Fence stop"), (0, 310, 250)),
        (model.child("Fence stop shoe"), (0, 310, 215)),
        (model.child("Fence stop screw"), (0, 310, 295)),
    ],
)
