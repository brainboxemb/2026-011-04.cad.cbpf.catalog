"""Native M8 sheet rail; length includes only complete physical openings."""

from enum import Enum
from math import pi

from cbpf import (
    Axis, Circle2D, Plane, Rectangle2D, Sketch, SlotCenterToCenter2D,
    cadmath, component, half, num,
)

# Formed cross-section in local XZ (schematic, looking along the rail):
#
#                  +Z (C-opening)
#       +-----      15 mm      -----+  Z=18
#       |                           |
#       |                           |  PROFILE_HEIGHT_MM
#       +---------------------------+  Z=0
#     X=-13.5                    +13.5
#       |<--- PROFILE_WIDTH_MM --->|
#
# Sheet thickness 1.25 mm; inside bend radius 1.25 mm.
# The opening is centered and the rail starts at Y=0.
PROFILE_WIDTH_MM = 27.0
PROFILE_HEIGHT_MM = 18.0
THICKNESS_MM = 1.25
OPENING_MM = 15.0
BEND_RADIUS_MM = 1.25
K_FACTOR = 0.40
LOW_END_LENGTH_MM = 200
LOW_END_HEIGHT_MM = 6


class RailFinish(Enum):
    STANDARD = "standard"
    LOW_END = "low_end"

# Complete 100 mm product repeat in the unfolded back web:
#
#    round      long       round      transverse
#      O         ()          O           (==)
# |----+---------+-----------+------------+----| --> +Y
# 0   12.5      37.5        62.5         87.5  100
# |<-------------- REPEAT_PITCH_MM ---------->|
#
# Round pitch = 50 mm. Each slot row repeats every 100 mm.
# Longitudinal slot length is along Y; transverse length is along X.
_REPEAT_PITCH_MM = 100
_ROUND_PITCH_MM = _REPEAT_PITCH_MM / 2
_ROUND_FIRST_MM = 12.5
_ROUND_DIAMETER_MM = 12.5
_LONGITUDINAL_FIRST_MM = 37.5
_LONGITUDINAL_LENGTH_MM = 10
_LONGITUDINAL_WIDTH_MM = 6.4
_TRANSVERSE_FIRST_MM = 87.5
_TRANSVERSE_LENGTH_MM = 15
_TRANSVERSE_WIDTH_MM = 8.4

# The complete profile, not its center, must fit in the stock.
_ROUND_END_MM = _ROUND_FIRST_MM + _ROUND_DIAMETER_MM / 2
_LONGITUDINAL_END_MM = _LONGITUDINAL_FIRST_MM + _LONGITUDINAL_LENGTH_MM / 2
_TRANSVERSE_END_MM = _TRANSVERSE_FIRST_MM + _TRANSVERSE_WIDTH_MM / 2

# The fixed-point fold API takes a line datum; its direction, not the
# reference segment length, controls the full native bend through the stock.
_FOLD_REFERENCE_SPAN_MM = 250


@component
class MountingRailM8:
    """Reusable rail with fixed start at Y=0 and formed C-opening toward +Z."""

    # Author at a length that fits all three pattern seeds. Shorter stock
    # is produced by a later length edit, not by an initial zero count.
    length_mm = 250
    finish = RailFinish.STANDARD

    def build(self):
        """Cut the developed blank, then fold the profile."""
        flat_width_mm, inner_fold_mm, outer_fold_mm = self._developed_section()
        rail = self._blank(flat_width_mm)
        rail = self._round_and_longitudinal_openings(rail)
        rail = self._transverse_openings(rail)
        rail = self._fold_profile(rail, inner_fold_mm, outer_fold_mm)
        if self.finish is RailFinish.LOW_END:
            rail = self._trim_low_end(rail)
        return rail

    def _trim_low_end(self, rail):
        """Trim the final 200 mm of formed stock, retaining its perforated web."""
        # The saw-cut datum is 6 mm above the original web underside.
        # Overrun the free end and both outside walls, not the shoulder.
        with Sketch("Low fence end trim", plane=Plane.XY,
                    offset=LOW_END_HEIGHT_MM) as cut:
            Rectangle2D(PROFILE_WIDTH_MM+2, LOW_END_LENGTH_MM+1).move(
                y=self.length_mm-half(LOW_END_LENGTH_MM)+0.5,
            )
        return rail - cut.extrude(PROFILE_HEIGHT_MM-LOW_END_HEIGHT_MM+1)

    def _developed_section(self):
        """Return flat width and the two positive fold datums across the sheet."""
        # Developed sheet across X, symmetric about the fixed back web:
        #
        #  lip |  side  |      back web      |  side  | lip
        # -----+--------+----------0---------+--------+-----
        #   -outer    -inner               +inner   +outer
        #
        # Fold the outer stations first (lips), then the inner stations
        # (sides). The back web remains fixed throughout.
        # Neutral-axis allowance for each of the four 90-degree bends.
        bend_allowance_mm = pi / 2 * (BEND_RADIUS_MM + K_FACTOR * THICKNESS_MM)
        projection_mm = BEND_RADIUS_MM + THICKNESS_MM - bend_allowance_mm / 2
        back_span_mm = PROFILE_WIDTH_MM - 2 * projection_mm
        side_span_mm = PROFILE_HEIGHT_MM - 2 * projection_mm
        lip_span_mm = (PROFILE_WIDTH_MM - OPENING_MM) / 2 - projection_mm

        flat_width_mm = back_span_mm + 2 * side_span_mm + 2 * lip_span_mm
        inner_fold_mm = back_span_mm / 2
        outer_fold_mm = inner_fold_mm + side_span_mm
        return flat_width_mm, inner_fold_mm, outer_fold_mm

    def _blank(self, flat_width_mm):
        """Create the developed rectangular sheet with its start at Y=0."""
        with Sketch("Flat rail blank", plane=Plane.XY) as blank:
            Rectangle2D(flat_width_mm, self.length_mm).move(y=half(self.length_mm))

        return blank.sheet_metal(
            thickness=THICKNESS_MM,
            bend_radius=BEND_RADIUS_MM,
            k_factor=K_FACTOR,
            rule_name="Mounting Rail M8 Rule",
        )

    def _round_and_longitudinal_openings(self, rail):
        """Cut the two mandatory independent patterns in the unfolded sheet."""
        round_count = cadmath.floor(
            (self.length_mm - _ROUND_END_MM) / _ROUND_PITCH_MM,
        ) + 1
        longitudinal_count = cadmath.floor(
            (self.length_mm - _LONGITUDINAL_END_MM) / _REPEAT_PITCH_MM,
        ) + 1
        # SlotCenterToCenter2D takes the centers of the semicircular ends.
        half_straight_mm = (_LONGITUDINAL_LENGTH_MM - _LONGITUDINAL_WIDTH_MM) / 2
        with Sketch(
            "Round and longitudinal openings", plane=Plane.XY, offset=THICKNESS_MM,
        ) as openings:
            round_seed = Circle2D(d=_ROUND_DIAMETER_MM).move(y=_ROUND_FIRST_MM)
            openings.linear_pattern(
                round_seed, count=round_count, spacing=_ROUND_PITCH_MM,
                direction=Axis.Y, alignment="start",
            )
            longitudinal_seed = SlotCenterToCenter2D(
                (0, _LONGITUDINAL_FIRST_MM - half_straight_mm),
                (0, _LONGITUDINAL_FIRST_MM + half_straight_mm),
                _LONGITUDINAL_WIDTH_MM,
            )
            openings.linear_pattern(
                longitudinal_seed, count=longitudinal_count,
                spacing=_REPEAT_PITCH_MM, direction=Axis.Y, alignment="start",
            )

        return rail - openings.extrude(-2 * THICKNESS_MM)

    def _transverse_openings(self, rail):
        """Cut the transverse row only when complete profiles fit."""
        # Positive initial count; subsequent zero count suppresses this
        # exclusive cut and a later positive count restores it.
        count = cadmath.max(
            0, cadmath.floor((self.length_mm - _TRANSVERSE_END_MM) / _REPEAT_PITCH_MM) + 1,
        )
        half_straight_mm = (_TRANSVERSE_LENGTH_MM - _TRANSVERSE_WIDTH_MM) / 2
        with Sketch(
            "Optional transverse openings", plane=Plane.XY, offset=THICKNESS_MM,
        ) as transverse:
            seed = SlotCenterToCenter2D(
                (-half_straight_mm, _TRANSVERSE_FIRST_MM),
                (half_straight_mm, _TRANSVERSE_FIRST_MM),
                _TRANSVERSE_WIDTH_MM,
            )
            transverse.linear_pattern(
                seed, count=count, spacing=_REPEAT_PITCH_MM,
                direction=Axis.Y, alignment="start", auto_suppress=True,
            )

        return rail - transverse.extrude(-2 * THICKNESS_MM)

    def _fold_profile(self, rail, inner_fold_mm, outer_fold_mm):
        """Form both lips before both sides, keeping the back web fixed."""
        # Y=25 is inside even the 50 mm stock and between physical openings.
        # The section is fixed, so the public fold datum needs numeric X;
        # only the actual sheet length remains an editable native parameter.
        for x_mm in (-outer_fold_mm, outer_fold_mm, -inner_fold_mm, inner_fold_mm):
            x = num(x_mm)
            rail = rail.fold(
                line=((x, 0, 0), (x, _FOLD_REFERENCE_SPAN_MM, 0)),
                angle=90, fixed=(0, 25, 0), flip=False,
            )
        return rail
