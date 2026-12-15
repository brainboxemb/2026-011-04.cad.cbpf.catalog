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

# Fence stays clear of the crossing guide, and the seat holes match
# the round fence perforations at 112.5, 362.5 and 612.5 mm.
FENCE_LENGTH_MM = 700
FENCE_START_X_MM = -WORKTOP_WIDTH_MM / 2
FENCE_EDGE_Y_MM = WORKTOP_DEPTH_MM / 2
FENCE_STATIONS_MM = (112.5, 362.5, 612.5)
FENCE_SADDLE_WIDTH_MM = 40
FENCE_SADDLE_WALL_MM = 6
FENCE_LOCATING_LIP_MM = 5
FENCE_LOCATING_HEIGHT_MM = 12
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
    """Side-mounted saddle with a bottom fixing and an outside datum lip."""

    worktop_thickness_mm = 18

    def build(self):
        top = self.worktop_thickness_mm
        wall = FENCE_SADDLE_WALL_MM
        depth = PROFILE_WIDTH_MM
        outside = depth + FENCE_LOCATING_LIP_MM
        # YZ section, looking along the fence:
        #       worktop       C rail (opens up) | locating lip
        # ------------------+===================|
        #                   |___________________|
        # lower steel rail >| o  side mounting
        #                   |
        with Sketch("Fence saddle section", plane=Plane.YZ) as section:
            Path2D([
                Start(0, -25),
                Right(wall),
                LineTo(wall, top - wall),
                Right(outside - wall),
                Up(wall + FENCE_LOCATING_HEIGHT_MM),
                Left(FENCE_LOCATING_LIP_MM),
                Down(FENCE_LOCATING_HEIGHT_MM),
                Left(depth),
                Close(),
            ])
        body = section.extrude(FENCE_SADDLE_WIDTH_MM, dir=Direction.BOTH)
        # Through the side plate into the existing outward C channel.
        with Sketch("Side attachment", plane=Plane.XZ, offset=-wall) as side:
            Circle2D(d=8.5).move(y=RAIL_CENTER_Z_MM)
        body = body - side.extrude(wall)
        # Short screw from below through the seat and fence back web.
        with Sketch("Fence attachment", plane=Plane.XY, offset=top-wall) as seat:
            Circle2D(d=8.5).move(y=half(depth))
        return body - seat.extrude(wall)


@component
class MFTFenceStop:
    """Sliding stop concept; a channel fastener clamps it from above."""

    def build(self):
        # The inner leg extends 20 mm over the usable table surface.
        with Sketch("Stop section", plane=Plane.YZ) as section:
            Path2D([
                Start(-20, 0),
                Right(20),
                Up(PROFILE_HEIGHT_MM),
                Right(21),
                Up(6),
                Left(41),
                Close(),
            ])
        body = section.extrude(30, dir=Direction.BOTH)
        with Sketch("Stop attachment", plane=Plane.XY,
                    offset=PROFILE_HEIGHT_MM) as hole:
            Circle2D(d=8.5).move(y=half(PROFILE_WIDTH_MM))
        return body - hole.extrude(6)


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
        """Install the removable fence outside the rear dog-hole row."""
        MountingRailM8.with_material(STEEL).instance(
            name="Fence rail", length_mm=FENCE_LENGTH_MM,
        ).at(x=FENCE_START_X_MM,
             y=FENCE_EDGE_Y_MM + half(PROFILE_WIDTH_MM),
             z=self.worktop_thickness_mm, rotation=(0, 0, -90))
        saddle = MFTFenceSaddle.with_material(PETG).instance(
            name="Fence saddle 1", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=FENCE_START_X_MM + FENCE_STATIONS_MM[0], y=FENCE_EDGE_Y_MM)
        for index, station in enumerate(FENCE_STATIONS_MM[1:], 2):
            saddle.copy(name=f"Fence saddle {index}").at(
                x=FENCE_START_X_MM + station, y=FENCE_EDGE_Y_MM,
            )
        MFTFenceStop.with_material(STOP_PETG).instance(name="Fence stop").at(
            x=FENCE_STOP_X_MM, y=FENCE_EDGE_Y_MM, z=self.worktop_thickness_mm,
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
    ],
)
