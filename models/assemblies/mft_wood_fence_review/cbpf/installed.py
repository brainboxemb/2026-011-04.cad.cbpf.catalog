"""Review the simpler fence on the accepted MFT, without a saw guide."""
from cbpf import *
from mft_work_surface_assembly import MFTWorkSurfaceAssembly
from mft_support_frame_assembly import MFTSupportFrameAssembly
from mft_wood_fence_assembly import MFTWoodFenceAssembly


@assembly
class MFTWoodFenceInstalledReview:
    worktop_thickness_mm = 18

    def build(self):
        MFTWorkSurfaceAssembly.instance(name="Work surface",
            worktop_thickness_mm=self.worktop_thickness_mm).at()
        MFTSupportFrameAssembly.instance(name="Support frame").at()
        MFTWoodFenceAssembly.instance(name="Wooden fence",
            worktop_thickness_mm=self.worktop_thickness_mm).at()


model = MFTWoodFenceInstalledReview()
