"""Review the simpler fence on the accepted MFT, with the existing Festool saw guide."""
from cbpf import *
from mft_work_surface_assembly import MFTWorkSurfaceAssembly
from mft_support_frame_assembly import MFTSupportFrameAssembly
from mft_wood_fence_assembly import MFTWoodFenceAssembly
from models.components.guide_rail.cbpf.component import GuideRail, GuideRailProfile
from models.components.guide_rail.cbpf.materials import ALUMINIUM
import mft_dimensions as d


@assembly
class MFTWoodFenceInstalledReview:
    worktop_thickness_mm = 18
    guide_rail_length_mm = 800
    workpiece_thickness_mm = 18

    def build(self):
        MFTWorkSurfaceAssembly.instance(name="Work surface",
            worktop_thickness_mm=self.worktop_thickness_mm).at()
        MFTSupportFrameAssembly.instance(name="Support frame").at()
        MFTWoodFenceAssembly.instance(name="Wooden fence",
            worktop_thickness_mm=self.worktop_thickness_mm,
            workpiece_thickness_mm=self.workpiece_thickness_mm).at()
        # The guide is supported at the same height as the selected stock.
        GuideRail.with_material(ALUMINIUM).instance(
            name="Guide rail", profile=GuideRailProfile.FESTOOL,
            length_mm=self.guide_rail_length_mm,
        ).at(x=d.GUIDE_CENTER_X_MM-d.FESTOOL_WIDTH_MM/2,
             z=self.worktop_thickness_mm+self.workpiece_thickness_mm)


model = MFTWoodFenceInstalledReview()
