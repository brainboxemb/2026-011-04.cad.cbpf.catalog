"""Removable rear fence, cap, mounting supports and sliding stop."""
from cbpf import *
from mounting_rail_m8 import MountingRailM8, RailFinish
from mft_fence_saddle import MFTFenceSaddle
from mft_fence_back_support import MFTFenceBackSupport
from mft_fence_cap import MFTFenceCap
from mft_fence_stop_assembly import MFTFenceStopAssembly
from mft_materials import STEEL, PETG
import mft_dimensions as d


@assembly
class MFTFenceAssembly:
    """Fence-local X starts at the steel left end; Y=0 is the rear face.

    Z=0 is the worktop underside. The rail and stop sit at the worktop
    thickness; mounting supports extend below it to the support rail.
    """

    worktop_thickness_mm = 18

    def build(self):
        self._rail_and_cap()
        self._mounting_supports()
        self._stop()

    def _rail_and_cap(self):
        """Seat the capped steel rail on the worktop."""
        MountingRailM8.with_material(STEEL).instance(
            name="Fence rail", length_mm=d.FENCE_LENGTH_MM, finish=RailFinish.LOW_END,
        ).at(y=-half(d.PROFILE_WIDTH_MM),
             z=self.worktop_thickness_mm, rotation=(0, 0, -90))
        MFTFenceCap.with_material(PETG).instance(name="Fence cap").at(
            x=d.FENCE_HIGH_LENGTH_MM-d.FENCE_CAP_INSERT_MM,
            y=-half(d.PROFILE_WIDTH_MM),
            z=self.worktop_thickness_mm, rotation=(0, 0, -90),
        )

    def _mounting_supports(self):
        """Locate the full-height rail and brace its lowered end."""
        saddle = MFTFenceSaddle.with_material(PETG).instance(
            name="Fence saddle 1", worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=d.FENCE_STATIONS_MM[0])
        for index, station in enumerate(d.FENCE_STATIONS_MM[1:], 2):
            saddle.copy(name=f"Fence saddle {index}").at(x=station)
        MFTFenceBackSupport.with_material(PETG).instance(
            name="Low fence back support",
            worktop_thickness_mm=self.worktop_thickness_mm,
        ).at(x=d.FENCE_LENGTH_MM-d.FENCE_BACK_SUPPORT_END_GAP_MM
               -half(d.FENCE_BACK_SUPPORT_WIDTH_MM))

    def _stop(self):
        """Keep the sliding stop as a separately expandable assembly."""
        MFTFenceStopAssembly.instance(name="Fence stop assembly").at(
            x=d.FENCE_STOP_X_MM-d.FENCE_START_X_MM,
            y=-d.PROFILE_WIDTH_MM, z=self.worktop_thickness_mm,
        )
