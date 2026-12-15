"""Simple MFT work surface, guide and installed left support corners."""

from enum import Enum

from cbpf import *

from flex_bench_dog import FlexBenchDog
from mounting_rail_m8 import (
    MountingRailM8, RailFinish, PROFILE_HEIGHT_MM, PROFILE_WIDTH_MM,
    THICKNESS_MM, LOW_END_LENGTH_MM, LOW_END_HEIGHT_MM,
)
from simple_mft import SimpleMFT
from mft_fence_stop_assembly import MFTFenceStopAssembly
from mft_rail_corner_bracket import MFTRailCornerBracket
from mft_rail_corner_insert import MFTRailCornerInsert
from mft_rail_support_bracket import MFTRailSupportBracket
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM
from models.components.guide_rail.cbpf.profiles import FESTOOL_WIDTH_MM

MDF = Material("MDF", density_g_cm3=0.70, color="#C8A46A")
STEEL = Material("Galvanized steel", density_g_cm3=7.85, color="#9EA6AA")
PETG = Material("PETG prototype", density_g_cm3=1.27, color="#30343B")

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
# Keep the steel and cap inside the nominal guide's right edge.
# The real splinterguard and blade path must be checked separately.
GUIDE_CENTER_X_MM = 414
FENCE_RIGHT_SETBACK_MM = 5
FENCE_LENGTH_MM = 1000
FENCE_START_X_MM = GUIDE_CENTER_X_MM + FESTOOL_WIDTH_MM/2 - FENCE_RIGHT_SETBACK_MM - FENCE_LENGTH_MM
FENCE_OVERHANG_MM = -WORKTOP_WIDTH_MM/2 - FENCE_START_X_MM
FENCE_HIGH_LENGTH_MM = FENCE_LENGTH_MM - LOW_END_LENGTH_MM
FENCE_EDGE_Y_MM = WORKTOP_DEPTH_MM / 2
# Preserve the three existing lower-rail attachment axes.
FENCE_STATIONS_MM = tuple(station+FENCE_OVERHANG_MM for station in (112.5, 362.5, 612.5))
FENCE_CAP_INSERT_MM = 50
FENCE_CAP_HEIGHT_MM = 8
FENCE_CAP_BASE_WIDTH_MM = 21.6
FENCE_CAP_TONGUE_WIDTH_MM = 24.1
FENCE_CAP_TAPE_MM = 0.3
FENCE_CAP_BEND_CLEARANCE_Z_MM = 2.7
FENCE_CAP_CUT_CLEARANCE_MM = 0.1
FENCE_CAP_EDGE_BEVEL_MM = 0.4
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
FENCE_GUIDE_HEIGHT_MM = 14.5
FENCE_GUIDE_DEPTH_MM = 2.5
FENCE_GUIDE_LEAD_MM = 0.6
FENCE_NUT_RELIEF_WIDTH_MM = 18
FENCE_CHAMFER_MM = 0.8
FENCE_ADJUST_TRAVEL_MM = 6
FENCE_STOP_X_MM = -100

# End keepers bear against the rear end face without blocking the stop.
FENCE_KEEPER_LEFT_REACH_MM = 50 + FENCE_OVERHANG_MM
FENCE_KEEPER_RIGHT_REACH_MM = 50
FENCE_KEEPER_HALF_WIDTH_MM = 11
FENCE_KEEPER_WALL_MM = 8
FENCE_KEEPER_NUT_RELIEF_MM = 16
FENCE_KEEPER_END_GAP_MM = 0.25
FENCE_KEEPER_TAB_WIDTH_MM = 5
FENCE_KEEPER_TAB_REACH_MM = 4
FENCE_KEEPER_TOP_MM = 16
FENCE_KEEPER_LEFT_TAB_BOTTOM_MM = 2
FENCE_KEEPER_RIGHT_TAB_BOTTOM_MM = 8.25

class FenceEnd(Enum):
    LEFT = "left"
    RIGHT = "right"

# The guide section starts at its local X=0, not its center.
# Raised review pose: the actual workpiece/support is not modeled.
GUIDE_FENCE_LIFT_MM = 8.5

LEFT_SECTION_LENGTH_MM = CROSS_LENGTH_MM / 2
LEFT_COUPLER_LENGTH_MM = 120
LEFT_COUPLER_WALL_MM = 5
LEFT_COUPLER_BEVEL_MM = 0.8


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
        body = self._rail_nut_relief(body)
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

    def _rail_nut_relief(self, body):
        """Clear the rail nut behind the lips; leave two locating tabs."""
        half_width = half(FENCE_NUT_RELIEF_WIDTH_MM)
        depth = FENCE_GUIDE_DEPTH_MM + .5
        height = FENCE_GUIDE_HEIGHT_MM + 1.5
        # The central gap lets the nut bear on steel, not the PETG ridge.
        # Its tapered ends preserve the +X side-down print direction.
        with Sketch("Sliding nut relief", plane=Plane.XY,
                    offset=RAIL_CENTER_Z_MM-half(height)) as relief:
            Path2D([
                Start(-half_width, 0),
                Right(FENCE_NUT_RELIEF_WIDTH_MM),
                LineTo(half_width+depth, -depth),
                Left(FENCE_NUT_RELIEF_WIDTH_MM+2*depth),
                Close(),
            ])
        return body - relief.extrude(height)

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
class MFTFenceEndKeeper:
    """Rear end locator; print with the broad outside face on the bed."""

    end = FenceEnd.RIGHT
    reach_mm = FENCE_KEEPER_RIGHT_REACH_MM
    tab_bottom_mm = FENCE_KEEPER_LEFT_TAB_BOTTOM_MM
    worktop_thickness_mm = 18

    def build(self):
        body = self._mounting_plate()
        body = body + self._end_tab()
        body = self._rail_register(body)
        # One ordinary M8 rail nut and bolt secure the lower plate.
        with Sketch("End keeper M8 clearance", plane=Plane.XZ,
                    offset=-FENCE_KEEPER_WALL_MM) as hole:
            Circle2D(d=8.5).move(y=RAIL_CENTER_Z_MM)
        body = body - hole.extrude(FENCE_KEEPER_WALL_MM)
        return body.mirror(Plane.YZ) if self.end is FenceEnd.LEFT else body

    def _mounting_plate(self):
        """Keep the load path from the end tab to the lower rail continuous."""
        w = FENCE_KEEPER_HALF_WIDTH_MM
        c = FENCE_CHAMFER_MM
        end = self.reach_mm + FENCE_KEEPER_END_GAP_MM + FENCE_KEEPER_TAB_WIDTH_MM
        tab_bottom = self.worktop_thickness_mm + self.tab_bottom_mm
        top = self.worktop_thickness_mm + FENCE_KEEPER_TOP_MM
        # XZ view, right-hand version:
        #      +-----------------------+ top
        #      |                    ___| tab beyond rail end
        #      |      ______________/
        #      |     |
        #      |  o  | lower rail fixing
        #      +-----+
        with Sketch("End keeper plate", plane=Plane.XZ,
                    offset=-FENCE_KEEPER_WALL_MM) as outline:
            Path2D([
                Start(-w+c, -25),
                Right(2*w-2*c),
                LineBy(c, c),
                Up(31-c),
                LineTo(end, tab_bottom),
                Up(top-tab_bottom-c),
                LineBy(-c, c),
                Left(end+w-2*c),
                LineBy(-c, -c),
                Down(top+25-2*c),
                Close(),
            ])
        return outline.extrude(FENCE_KEEPER_WALL_MM)

    def _rail_register(self, body):
        """Locate the mount without obstructing the sliding nut."""
        w = FENCE_KEEPER_HALF_WIDTH_MM
        half_relief = half(FENCE_KEEPER_NUT_RELIEF_MM)
        lower = RAIL_CENTER_Z_MM-half(FENCE_GUIDE_HEIGHT_MM)
        upper = RAIL_CENTER_Z_MM+half(FENCE_GUIDE_HEIGHT_MM)
        depth = FENCE_GUIDE_DEPTH_MM
        lead = FENCE_GUIDE_LEAD_MM
        for start, name in ((-w, "Left"), (half_relief, "Right")):
            with Sketch(f"{name} keeper locating tab", plane=Plane.YZ,
                        offset=start) as tab:
                Path2D([
                    Start(0, lower),
                    Left(depth-lead),
                    LineTo(-depth, lower+lead),
                    Up(FENCE_GUIDE_HEIGHT_MM-2*lead),
                    LineTo(-depth+lead, upper),
                    Right(depth-lead),
                    Close(),
                ])
            body = body + tab.extrude(w-half_relief)
        return body

    def _end_tab(self):
        """Engage only the rear rail end; keep the front channel open."""
        return Box(FENCE_KEEPER_TAB_WIDTH_MM,
                   FENCE_KEEPER_TAB_REACH_MM+FENCE_CHAMFER_MM,
                   FENCE_KEEPER_TOP_MM-self.tab_bottom_mm-FENCE_CHAMFER_MM, anchor=BOTTOM).at(
            x=self.reach_mm+FENCE_KEEPER_END_GAP_MM+half(FENCE_KEEPER_TAB_WIDTH_MM),
            y=half(FENCE_CHAMFER_MM-FENCE_KEEPER_TAB_REACH_MM),
            z=self.worktop_thickness_mm+self.tab_bottom_mm,
        )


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
        b = half(FENCE_CAP_BASE_WIDTH_MM)
        w = half(FENCE_CAP_TONGUE_WIDTH_MM)
        bottom = THICKNESS_MM+FENCE_CAP_TAPE_MM
        bend = FENCE_CAP_BEND_CLEARANCE_Z_MM
        top = FENCE_CAP_HEIGHT_MM
        with Sketch("Internal cap tongue", plane=Plane.XZ,
                    offset=-FENCE_CAP_INSERT_MM) as section:
            Path2D([
                Start(-b, bottom), Right(2*b), Up(bend-bottom),
                Right(w-b), Up(top-bend), Left(2*w),
                Down(top-bend), Right(w-b), Close(),
            ])
        return section.extrude(FENCE_CAP_INSERT_MM)

    def _cover(self):
        """Cover both trimmed steel edges and retain the original fence width."""
        b = half(FENCE_CAP_BASE_WIDTH_MM)
        w = half(FENCE_CAP_TONGUE_WIDTH_MM)
        outer = half(PROFILE_WIDTH_MM)
        bottom = THICKNESS_MM+FENCE_CAP_TAPE_MM
        bend = FENCE_CAP_BEND_CLEARANCE_Z_MM
        ledge = LOW_END_HEIGHT_MM+FENCE_CAP_CUT_CLEARANCE_MM
        top = FENCE_CAP_HEIGHT_MM
        c = FENCE_CAP_EDGE_BEVEL_MM
        #            27 mm outside width
        #           /------------------\   Z=8
        #          |__              __|   Z=6.1
        #             |            |      24.1 mm tongue
        #             |__        __|      Z=2.7
        #                |______|         Z=1.55, tape gap below
        with Sketch("Low end cover section", plane=Plane.XZ,
                    offset=-(FENCE_CAP_INSERT_MM+LOW_END_LENGTH_MM)) as section:
            Path2D([
                Start(-b, bottom), Right(2*b), Up(bend-bottom),
                Right(w-b), Up(ledge-bend), Right(outer-w),
                Up(top-ledge-c), LineBy(-c,c), Left(2*(outer-c)),
                LineBy(-c,-c), Down(top-ledge-c), Right(outer-w),
                Down(ledge-bend), Right(w-b), Close(),
            ])
        return section.extrude(LOW_END_LENGTH_MM)


@component
class MFTRailStraightCoupler:
    """Straight support across the seam, with the print-bed datum at Z=0."""

    def build(self):
        body = self._support_section()
        return self._rail_holes(body)

    def _support_section(self):
        """Seat both rails on a foot and against one continuous wall."""
        depth = PROFILE_HEIGHT_MM
        height = PROFILE_WIDTH_MM + BRACKET_FOOT_MM
        wall = LEFT_COUPLER_WALL_MM
        c = LEFT_COUPLER_BEVEL_MM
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
                Down(PROFILE_WIDTH_MM),
                Left(depth-c),
                LineBy(-c, -c),
                Down(BRACKET_FOOT_MM-2*c),
                Close(),
            ])
        return section.extrude(LEFT_COUPLER_LENGTH_MM, dir=Direction.BOTH)

    def _rail_holes(self, body):
        """Keep the original four axes and use self-supporting hole roofs."""
        center = BRACKET_FOOT_MM + half(PROFILE_WIDTH_MM)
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
        return body - holes.extrude(LEFT_COUPLER_WALL_MM)


@assembly
class SimpleMFTAssembly:
    """Install a 1 m work surface, four outward-facing rails and guide."""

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
        ).at(x=GUIDE_CENTER_X_MM - FESTOOL_WIDTH_MM / 2,
             z=self.worktop_thickness_mm+GUIDE_FENCE_LIFT_MM)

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
        # Both left sections start at the outer corners. Their equal
        # standard opening patterns meet at the middle, not at a corner.
        cross = rail.instance(
            name="Left rail lower", length_mm=LEFT_SECTION_LENGTH_MM,
        ).at(x=RAIL_START_X_MM, y=-RAIL_SIDE_Y_MM, z=RAIL_CENTER_Z_MM,
             rotation=(0, -90, 0))
        cross.copy(name="Left rail upper").at(
            x=RAIL_START_X_MM, y=RAIL_SIDE_Y_MM, z=RAIL_CENTER_Z_MM,
            rotation=(180, 90, 0),
        )
        MFTRailStraightCoupler.with_material(PETG).instance(name="Left rail coupler").at(
            x=RAIL_START_X_MM, z=BRACKET_Z_MM,
        )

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

        # Both corners now use the same standard hole positions.
        bracket.instance(
            name="Upper left bracket", foot_thickness_mm=BRACKET_FOOT_MM,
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
            name="Fence rail", length_mm=FENCE_LENGTH_MM, finish=RailFinish.LOW_END,
        ).at(x=FENCE_START_X_MM,
             y=FENCE_EDGE_Y_MM - half(PROFILE_WIDTH_MM),
             z=self.worktop_thickness_mm, rotation=(0, 0, -90))
        MFTFenceCap.with_material(PETG).instance(name="Fence cap").at(
            x=FENCE_START_X_MM+FENCE_HIGH_LENGTH_MM-FENCE_CAP_INSERT_MM,
            y=FENCE_EDGE_Y_MM-half(PROFILE_WIDTH_MM),
            z=self.worktop_thickness_mm, rotation=(0, 0, -90),
        )
        saddle = MFTFenceSaddle.with_material(PETG).instance(
            name="Fence saddle 1", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=FENCE_START_X_MM + FENCE_STATIONS_MM[0], y=FENCE_EDGE_Y_MM)
        for index, station in enumerate(FENCE_STATIONS_MM[1:], 2):
            saddle.copy(name=f"Fence saddle {index}").at(
                x=FENCE_START_X_MM + station, y=FENCE_EDGE_Y_MM,
            )
        keeper = MFTFenceEndKeeper.with_material(PETG)
        keeper.instance(
            name="Fence end keeper left", end=FenceEnd.LEFT,
            reach_mm=FENCE_KEEPER_LEFT_REACH_MM,
            tab_bottom_mm=FENCE_KEEPER_LEFT_TAB_BOTTOM_MM,
            worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=FENCE_START_X_MM+FENCE_KEEPER_LEFT_REACH_MM, y=FENCE_EDGE_Y_MM)
        keeper.instance(
            name="Fence end keeper right", end=FenceEnd.RIGHT,
            reach_mm=FENCE_KEEPER_RIGHT_REACH_MM,
            tab_bottom_mm=FENCE_KEEPER_RIGHT_TAB_BOTTOM_MM,
            worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=FENCE_START_X_MM+FENCE_HIGH_LENGTH_MM-FENCE_KEEPER_RIGHT_REACH_MM,
             y=FENCE_EDGE_Y_MM)
        stop_front = FENCE_EDGE_Y_MM - PROFILE_WIDTH_MM
        MFTFenceStopAssembly.instance(name="Fence stop assembly").at(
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
        (model.child("Left rail lower"), (-170, -60, 0)),
        (model.child("Left rail upper"), (-170, 60, 0)),
        (model.child("Left rail coupler"), (-240, 0, -50)),
        (model.child("Lower left bracket"), (-310, -210, -75)),
        (model.child("Upper left bracket"), (-310, 210, -405)),
        (model.child("Lower left insert"), (-230, -145, -30)),
        (model.child("Upper left insert"), (-230, 145, -250)),
        (model.child("Lower seam support"), (0, -180, -100)),
        (model.child("Upper seam support"), (0, 180, -100)),
        (model.child("Fence rail"), (0, 310, 170)),
        (model.child("Fence cap"), (0, 310, 225)),
        (model.child("Fence saddle 1"), (0, 260, -40)),
        (model.child("Fence saddle 2"), (0, 260, -40)),
        (model.child("Fence saddle 3"), (0, 260, -40)),
        (model.child("Fence end keeper left"), (-110, 260, -40)),
        (model.child("Fence end keeper right"), (110, 260, -40)),
        (model.child("Fence stop assembly").child("Fence stop"), (0, 310, 250)),
        (model.child("Fence stop assembly").child("Fence stop nut"), (0, 310, 215)),
        (model.child("Fence stop assembly").child("Fence stop screw"), (0, 310, 295)),
    ],
)
