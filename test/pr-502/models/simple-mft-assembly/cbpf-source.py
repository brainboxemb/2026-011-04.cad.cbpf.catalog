"""Simple MFT work surface, guide and installed left support corners."""

from cbpf import *

from flex_bench_dog import FlexBenchDog
from mounting_rail_m8 import MountingRailM8, RailFinish
from simple_mft import SimpleMFT
from mft_fence_stop_assembly import MFTFenceStopAssembly
from mft_rail_corner_bracket import MFTRailCornerBracket
from mft_rail_corner_insert import MFTRailCornerInsert
from mft_rail_support_bracket import MFTRailSupportBracket
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM

from mft_materials import MDF, STEEL, PETG
import mft_dimensions as d
from mft_right_extension import SimpleMFTRightExtension
from mft_fence_saddle import MFTFenceSaddle
from mft_fence_back_support import MFTFenceBackSupport
from mft_fence_cap import MFTFenceCap
from mft_rail_straight_coupler import MFTRailStraightCoupler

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
            width_mm=d.WORKTOP_WIDTH_MM,
            depth_mm=d.WORKTOP_DEPTH_MM,
            hole_pitch_mm=d.DOG_PITCH_MM,
            thickness_mm=self.worktop_thickness_mm,
        ).at()

        extension_width_mm = d.SUPPORT_LENGTH_MM - d.WORKTOP_WIDTH_MM
        SimpleMFTRightExtension.with_material(MDF).instance(
            name="Right extension",
            width_mm=extension_width_mm,
            depth_mm=d.WORKTOP_DEPTH_MM,
            thickness_mm=self.worktop_thickness_mm,
        ).at(x=d.WORKTOP_WIDTH_MM / 2 + extension_width_mm / 2)

    def _guide(self):
        """Center the guide at X=414 and seat it on the worktop."""
        GuideRail.with_material(ALUMINIUM).instance(
            name="Guide rail",
            profile=GuideRailProfile.FESTOOL,
            length_mm=self.guide_rail_length_mm,
        ).at(x=d.GUIDE_CENTER_X_MM - d.FESTOOL_WIDTH_MM / 2,
             z=self.worktop_thickness_mm+d.GUIDE_FENCE_LIFT_MM)

    def _support_rails(self):
        """Install linked long rails and the separate left cross rail."""
        # Both long rails run along +X, with their C-openings facing out.
        rail = MountingRailM8.with_material(STEEL)
        rail.instance(
            name="Upper rail", length_mm=d.SUPPORT_LENGTH_MM,
        ).at(x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
             rotation=(0, -90, -90))
        rail.instance(
            name="Lower rail", length_mm=d.SUPPORT_LENGTH_MM,
        ).at(x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
             rotation=(0, 90, -90))
        # Both left sections start at the outer corners. Their equal
        # standard opening patterns meet at the middle, not at a corner.
        cross = rail.instance(
            name="Left rail lower", length_mm=d.LEFT_SECTION_LENGTH_MM,
        ).at(x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
             rotation=(0, -90, 0))
        cross.copy(name="Left rail upper").at(
            x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.RAIL_CENTER_Z_MM,
            rotation=(180, 90, 0),
        )
        MFTRailStraightCoupler.with_material(PETG).instance(name="Left rail coupler").at(
            x=d.RAIL_START_X_MM, z=d.BRACKET_Z_MM,
        )

    def _left_corners(self):
        """Fit two brackets and two linked inserts at the rail intersections."""
        bracket = MFTRailCornerBracket.with_material(PETG)
        insert = MFTRailCornerInsert.with_material(PETG)
        bracket.instance(name="Lower left bracket", foot_thickness_mm=d.BRACKET_FOOT_MM).at(
            x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM,
        )
        insert.instance(name="Lower left insert").at(
            x=d.RAIL_START_X_MM, y=-d.RAIL_SIDE_Y_MM, z=d.INSERT_Z_MM,
        )

        # Both corners now use the same standard hole positions.
        bracket.instance(
            name="Upper left bracket", foot_thickness_mm=d.BRACKET_FOOT_MM,
        ).at(x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM, rotation=(0, 0, -90))
        insert.instance(name="Upper left insert").at(
            x=d.RAIL_START_X_MM, y=d.RAIL_SIDE_Y_MM, z=d.INSERT_Z_MM, rotation=(0, 0, -90),
        )

    def _seam_supports(self):
        """Install two linked supports across the worktop transition."""
        start_x = d.RAIL_START_X_MM + d.SEAM_SUPPORT_START_MM
        support = MFTRailSupportBracket.with_material(PETG).instance(
            name="Lower seam support", length_mm=d.SEAM_SUPPORT_LENGTH_MM,
            foot_thickness_mm=d.BRACKET_FOOT_MM,
        ).at(x=start_x, y=-d.RAIL_SIDE_Y_MM, z=d.BRACKET_Z_MM)
        support.copy(name="Upper seam support").at(
            x=start_x + d.SEAM_SUPPORT_LENGTH_MM, y=d.RAIL_SIDE_Y_MM,
            z=d.BRACKET_Z_MM, rotation=(0, 0, 180),
        )

    def _fence(self):
        """Seat the fence on MDF and keep the two channel lips independent."""
        MountingRailM8.with_material(STEEL).instance(
            name="Fence rail", length_mm=d.FENCE_LENGTH_MM, finish=RailFinish.LOW_END,
        ).at(x=d.FENCE_START_X_MM,
             y=d.FENCE_EDGE_Y_MM - half(d.PROFILE_WIDTH_MM),
             z=self.worktop_thickness_mm, rotation=(0, 0, -90))
        MFTFenceCap.with_material(PETG).instance(name="Fence cap").at(
            x=d.FENCE_START_X_MM+d.FENCE_HIGH_LENGTH_MM-d.FENCE_CAP_INSERT_MM,
            y=d.FENCE_EDGE_Y_MM-half(d.PROFILE_WIDTH_MM),
            z=self.worktop_thickness_mm, rotation=(0, 0, -90),
        )
        saddle = MFTFenceSaddle.with_material(PETG).instance(
            name="Fence saddle 1", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=d.FENCE_START_X_MM + d.FENCE_STATIONS_MM[0], y=d.FENCE_EDGE_Y_MM)
        for index, station in enumerate(d.FENCE_STATIONS_MM[1:], 2):
            saddle.copy(name=f"Fence saddle {index}").at(
                x=d.FENCE_START_X_MM + station, y=d.FENCE_EDGE_Y_MM,
            )
        MFTFenceBackSupport.with_material(PETG).instance(
            name="Low fence back support",
            worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(
            x=d.FENCE_START_X_MM+d.FENCE_LENGTH_MM-d.FENCE_BACK_SUPPORT_END_GAP_MM
              -half(d.FENCE_BACK_SUPPORT_WIDTH_MM),
            y=d.FENCE_EDGE_Y_MM,
        )
        stop_front = d.FENCE_EDGE_Y_MM - d.PROFILE_WIDTH_MM
        MFTFenceStopAssembly.instance(name="Fence stop assembly").at(
            x=d.FENCE_STOP_X_MM, y=stop_front, z=self.worktop_thickness_mm,
        )

    def _bench_dog(self):
        """Seat the installed dog at grid column +4, row -3."""
        # Nominal installed fit, not a simulation of elastic deformation.
        FlexBenchDog.instance(name="Bench dog", installed=1).at(
            x=4 * d.DOG_PITCH_MM, y=-3 * d.DOG_PITCH_MM,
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
        (model.child("Low fence back support"), (0, 260, -40)),
        (model.child("Fence stop assembly").child("Fence stop"), (0, 310, 250)),
        (model.child("Fence stop assembly").child("Fence stop nut"), (0, 310, 215)),
        (model.child("Fence stop assembly").child("Fence stop screw"), (0, 310, 295)),
    ],
)
