"""Model-local fence assemblies and their materials."""
from cbpf import *
from mft_wood_fence_parts import (
    MFTWoodFenceStrip, MFTWoodFenceStop, MFTWoodStopScrew,
    MFTWoodRailBolt, MFTWoodRailNut, MFTWoodGuideSpacer, mounting_stations,
    GUIDE_SHOULDER_LENGTH_MM, GUIDE_SHOULDER_HEIGHT_MM, SPACER_LENGTH_MM,
)
import mft_dimensions as d

WOOD = Material("Wood (reference)", density_g_cm3=0.65, color="#C8985A")
SPACER_WOOD = Material("Wood spacer (reference)", density_g_cm3=0.65, color="#E5BC7C")
STOP_PETG = Material("PETG stop prototype", density_g_cm3=1.27, color="#287CBA")
HARDWARE = Material("Steel hardware (reference)", density_g_cm3=7.85, color="#9EA6AA")

REAR_START_X_MM = -370
GUIDE_LEFT_X_MM = d.GUIDE_CENTER_X_MM-d.FESTOOL_WIDTH_MM/2
LOCATOR_START_X_MM = GUIDE_LEFT_X_MM-GUIDE_SHOULDER_LENGTH_MM
REAR_LENGTH_MM = LOCATOR_START_X_MM-REAR_START_X_MM
STOP_X_MM = -100


@assembly
class MFTWoodStopAssembly:
    """Stop and nominal clamp screw, in the tightened review position."""

    def build(self):
        MFTWoodFenceStop.with_material(STOP_PETG).instance(name="Stop block").at()
        MFTWoodStopScrew.with_material(HARDWARE).instance(name="M6 clamp screw").at()


@assembly
class MFTWoodFenceAssembly:
    """Bolt wooden strips to the existing outward-facing steel rails."""

    worktop_thickness_mm = 18
    workpiece_thickness_mm = 18

    def build(self):
        edge = d.WORKTOP_DEPTH_MM/2
        # Each fixed piece is its own straight-cut board, not a fused step.
        self._board("Rear fence", REAR_START_X_MM, REAR_LENGTH_MM, 12, 3,
                    edge+9, 1)
        for label, y, sign in (("Rear", edge+9, 1), ("Front", -edge-9, -1)):
            self._board(f"{label} locator", LOCATOR_START_X_MM,
                        GUIDE_SHOULDER_LENGTH_MM, GUIDE_SHOULDER_HEIGHT_MM,
                        2, y, sign)
            self._board(f"{label} bearing", GUIDE_LEFT_X_MM,
                        SPACER_LENGTH_MM, 0, 2, y, sign)
            MFTWoodGuideSpacer.with_material(SPACER_WOOD).instance(
                name=f"{label} guide spacer",
                thickness_mm=self.workpiece_thickness_mm).at(
                    x=GUIDE_LEFT_X_MM+SPACER_LENGTH_MM/2,
                    y=y, z=self.worktop_thickness_mm)
        # Shift the saddle rearward by half the sliding clearance to seat
        # the front jaw against the strip when the screw is tightened.
        MFTWoodStopAssembly.instance(name="Adjustable stop").at(
            x=STOP_X_MM, y=edge+9+0.25, z=self.worktop_thickness_mm)

    def _board(self, label, start_x, length_mm, projection_mm, hole_count,
               center_y, sign):
        center_x = start_x+length_mm/2
        rotation = (0, 0, 0 if sign == 1 else 180)
        MFTWoodFenceStrip.with_material(WOOD).instance(
            name=label, length_mm=length_mm,
            worktop_thickness_mm=self.worktop_thickness_mm,
            projection_mm=projection_mm, hole_count=hole_count).at(
                x=center_x, y=center_y, rotation=rotation)
        for index, station in enumerate(mounting_stations(length_mm, hole_count), 1):
            rotation = (0, 0, 0 if sign == 1 else 180)
            x = center_x+sign*station
            MFTWoodRailBolt.with_material(HARDWARE).instance(
                name=f"{label} M8 bolt {index}").at(
                    x=x, y=center_y, rotation=rotation)
            MFTWoodRailNut.with_material(HARDWARE).instance(
                name=f"{label} M8 channel nut {index}").at(
                    x=x, y=center_y, rotation=rotation)
