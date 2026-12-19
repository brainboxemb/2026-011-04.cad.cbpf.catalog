"""Simple MFT: work surface, support frame, fence and removable accessories."""
from cbpf import *

from flex_bench_dog import FlexBenchDog
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM
from mft_work_surface_assembly import MFTWorkSurfaceAssembly
from mft_support_frame_assembly import MFTSupportFrameAssembly
from mft_wood_fence_assembly import MFTWoodFenceAssembly
import mft_dimensions as d


@assembly
class SimpleMFTAssembly:
    """Install the mechanical groups at the worktop underside datum."""

    guide_rail_length_mm = 800
    workpiece_thickness_mm = 18

    def build(self):
        MFTWorkSurfaceAssembly.instance(
            name="Work surface", worktop_thickness_mm=d.WORKTOP_THICKNESS_MM,
        ).at()
        MFTSupportFrameAssembly.instance(name="Support frame").at()
        MFTWoodFenceAssembly.instance(
            name="Fence", worktop_thickness_mm=d.WORKTOP_THICKNESS_MM,
        ).at()
        self._guide()
        self._bench_dog()

    def _guide(self):
        """Center the guide at X=414; the workpiece defines its height."""
        GuideRail.with_material(ALUMINIUM).instance(
            name="Guide rail",
            profile=GuideRailProfile.FESTOOL,
            length_mm=self.guide_rail_length_mm,
        ).at(x=d.GUIDE_CENTER_X_MM - d.FESTOOL_WIDTH_MM / 2,
             z=d.WORKTOP_THICKNESS_MM + self.workpiece_thickness_mm)

    def _bench_dog(self):
        """Seat the installed dog at grid column +4, row -3."""
        # Nominal installed fit, not a simulation of elastic deformation.
        FlexBenchDog.instance(name="Bench dog", installed=1).at(
            x=4 * d.DOG_PITCH_MM, y=-3 * d.DOG_PITCH_MM,
            z=d.WORKTOP_THICKNESS_MM,
        )


model = SimpleMFTAssembly()

# Separate every physical occurrence for the saved assembly review.
model.with_exploded_view(
    "Assembly review",
    moves=[
        (model.child("Work surface").child("Worktop"), (0, 0, 140)),
        (model.child("Work surface").child("Right extension"), (150, 0, 140)),
        (model.child("Support frame").child("Upper rail"), (0, 500, -470)),
        (model.child("Support frame").child("Lower rail"), (0, -220, 0)),
        (model.child("Support frame").child("Left rail lower"), (-170, -60, 0)),
        (model.child("Support frame").child("Left rail upper"), (-170, 60, 0)),
        (model.child("Support frame").child("Left rail coupler"), (-240, 0, -50)),
        (model.child("Support frame").child("Lower left bracket"), (-310, -210, -75)),
        (model.child("Support frame").child("Upper left bracket"), (-310, 210, -405)),
        (model.child("Support frame").child("Lower left insert"), (-230, -145, -30)),
        (model.child("Support frame").child("Upper left insert"), (-230, 145, -250)),
        (model.child("Support frame").child("Lower seam support"), (0, -180, -100)),
        (model.child("Support frame").child("Upper seam support"), (0, 180, -100)),
        (model.child("Guide rail"), (300, 0, 530)),
        (model.child("Fence").child("Rear fence"), (0, 310, 170)),
        (model.child("Fence").child("Rear bearing"), (0, 310, 170)),
        (model.child("Fence").child("Rear guide stop"), (0, 310, 210)),
        (model.child("Fence").child("Rear bearing M8 bolt 1"), (0, 410, 100)),
        (model.child("Fence").child("Rear bearing M8 channel nut 1"), (0, 180, -80)),
        (model.child("Fence").child("Rear bearing M8 bolt 2"), (0, 410, 100)),
        (model.child("Fence").child("Rear bearing M8 channel nut 2"), (0, 180, -80)),
        (model.child("Fence").child("Front bearing"), (0, -310, 170)),
        (model.child("Fence").child("Front guide stop"), (0, -310, 210)),
        (model.child("Fence").child("Front bearing M8 bolt 1"), (0, -410, 100)),
        (model.child("Fence").child("Front bearing M8 channel nut 1"), (0, -180, -80)),
        (model.child("Fence").child("Front bearing M8 bolt 2"), (0, -410, 100)),
        (model.child("Fence").child("Front bearing M8 channel nut 2"), (0, -180, -80)),
        (model.child("Fence").child("Rear fence M8 bolt 1"), (0, 410, 100)),
        (model.child("Fence").child("Rear fence M8 channel nut 1"), (0, 180, -80)),
        (model.child("Fence").child("Rear fence M8 bolt 2"), (0, 410, 100)),
        (model.child("Fence").child("Rear fence M8 channel nut 2"), (0, 180, -80)),
        (model.child("Fence").child("Rear fence M8 bolt 3"), (0, 410, 100)),
        (model.child("Fence").child("Rear fence M8 channel nut 3"), (0, 180, -80)),
        (model.child("Fence").child("Adjustable stop").child("Stop block"), (0, 310, 250)),
        (model.child("Fence").child("Adjustable stop").child("M6 clamp screw"), (0, 420, 250)),
        (model.child("Bench dog"), (0, -180, 550)),
    ],
)
