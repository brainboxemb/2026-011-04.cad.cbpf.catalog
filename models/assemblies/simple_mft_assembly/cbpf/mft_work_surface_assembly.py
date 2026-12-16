"""Original perforated board and its right extension."""
from cbpf import *
from mft_materials import MDF, STEEL, PETG
import mft_dimensions as d
from simple_mft import SimpleMFT
from mft_right_extension import SimpleMFTRightExtension


@assembly
class MFTWorkSurfaceAssembly:
    """Worktop underside at Z=0, centred on the perforated board."""

    worktop_thickness_mm = 18

    def build(self):
        self._work_surface()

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
