"""Three-part adjustable support with a centered plate A.

Two printable B cheeks enclose A. Integral spacing sleeves and two
through bolts join the cheeks; the sleeves slide in A's inclined slot.
"""
from cbpf import *
import bathroom_gap_shelf as shelf

SLIDE_RATIO = 0.25
MAX_TRAVEL_MM = 40
NOMINAL_TRAVEL_MM = 20
BOARD_SHIFT_MM = 5
SLOT_WIDTH_MM = 8.5
GUIDE_OUTER_D_MM = 8
GUIDE_BORE_D_MM = 4.5
SIDE_CLEARANCE_MM = 0.3
JOIN_MM = 0.5


def guide_stations(gap_mm):
    return ((gap_mm - 58, -84), (gap_mm - 50.5, -54))


@component
class BathroomShelfCabinetWedge:
    """Fixed plate A, attached to the tray."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18
    clearance_mm = 1
    pilot_diameter_mm = 2.8
    pilot_depth_mm = 10

    def build(self):
        thickness = self.bracket_width_mm * 2 / 3
        with Sketch("Plate A outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(self.gap_mm - 55, -self.drop_mm),
                Right(55),
                Up(self.drop_mm),
                Left(92),
                Close(name="Sloping edge"),
            ])
        plate = outline.extrude(thickness, dir=Direction.BOTH)
        for index, x in enumerate(shelf.screw_stations(self.gap_mm, self.clearance_mm)):
            with Sketch(f"Tray pilot {index + 1}") as pilot:
                Circle2D(d=self.pilot_diameter_mm).move(x=x + BOARD_SHIFT_MM)
            plate = plate - pilot.extrude(-self.pilot_depth_mm)
        lower, upper = guide_stations(self.gap_mm)
        with Sketch("Closed guide slot", plane=Plane.XZ) as slot:
            SlotCenterToCenter2D(
                lower,
                (upper[0] + MAX_TRAVEL_MM * SLIDE_RATIO,
                 upper[1] + MAX_TRAVEL_MM),
                SLOT_WIDTH_MM,
            )
        return plate - slot.extrude(thickness + 2, dir=Direction.BOTH)


def moving_guide_stations(gap_mm):
    """Sleeve centers in B's local frame at the raised position."""
    return tuple((x + MAX_TRAVEL_MM * SLIDE_RATIO, z + MAX_TRAVEL_MM)
                 for x, z in guide_stations(gap_mm))


def cheek(gap_mm, drop_mm, bracket_width_mm, *, with_sleeves):
    thickness = bracket_width_mm / 3
    with Sketch("Plate B outline", plane=Plane.XZ) as outline:
        Path2D([
            Start(5, -drop_mm + 18),
            LineTo(gap_mm - 39, -drop_mm + 18),
            LineTo(gap_mm - 24, -9),
            LineTo(5, -9),
            Close(name="Wall contact"),
        ])
    plate = outline.extrude(thickness, dir=Direction.BOTH)
    sleeve_length = bracket_width_mm * 2 / 3 + 2 * SIDE_CLEARANCE_MM
    for x, z in moving_guide_stations(gap_mm):
        if with_sleeves:
            boss = Cylinder(d=GUIDE_OUTER_D_MM, h=sleeve_length + JOIN_MM,
                            axis=Axis.Y).at(
                x=x, y=thickness / 2 + (sleeve_length - JOIN_MM) / 2, z=z,
            )
            plate = plate + boss
        bore = Cylinder(d=GUIDE_BORE_D_MM,
                        h=thickness * 2 + sleeve_length * 2,
                        axis=Axis.Y).at(x=x, z=z)
        plate = plate - bore
    return plate


@component
class BathroomShelfWallWedge:
    """Moving cheek B1 with two integral spacing sleeves."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        return cheek(self.gap_mm, self.drop_mm, self.bracket_width_mm,
                     with_sleeves=True)


@component
class BathroomShelfWallCover:
    """Moving cheek B2, bolted to B1 across the central plate."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        return cheek(self.gap_mm, self.drop_mm, self.bracket_width_mm,
                     with_sleeves=False)


@component
class BathroomShelfGuideReference:
    """Simplified M4 through-bolt, head and nut envelope."""

    bracket_width_mm = 18

    def build(self):
        half_stack = self.bracket_width_mm * 2 / 3 + SIDE_CLEARANCE_MM
        core = Cylinder(d=4, h=2 * half_stack, axis=Axis.Y)
        head = Cylinder(d=8, h=2, axis=Axis.Y).at(y=-half_stack - 1)
        nut = Cylinder(d=8, h=3, axis=Axis.Y).at(y=half_stack + 1.5)
        return core + head + nut


@assembly
class BathroomShelfAdjustable:
    """Two fixed cabinet plates, two moving wall plates and one tray."""

    gap_mm = 100
    overlap_mm = 20
    drop_mm = 120
    bracket_width_mm = 18
    clearance_mm = 1
    pilot_diameter_mm = 2.8
    pilot_depth_mm = 10
    shelf_length_mm = 180
    board_thickness_mm = 4
    rim_height_mm = 3
    rim_width_mm = 2.5
    rib_depth_mm = 5
    rib_width_mm = 3
    bracket_spacing_mm = 130
    travel_mm = 20

    def build(self):
        fixed = BathroomShelfCabinetWedge.instance(
            name="Cabinet Plate A Left",
            gap_mm=self.gap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
            clearance_mm=self.clearance_mm,
            pilot_diameter_mm=self.pilot_diameter_mm,
            pilot_depth_mm=self.pilot_depth_mm,
        )
        right = fixed.copy(name="Cabinet Plate A Right")
        fixed.at(y=-self.bracket_spacing_mm / 2)
        right.at(y=self.bracket_spacing_mm / 2)

        # The sleeves project from B1 across A's slot. B2 closes the
        # sandwich; tightening the bolts loads the sleeves, not A.
        lateral = self.bracket_width_mm / 2 + SIDE_CLEARANCE_MM
        horizontal = -self.travel_mm * SLIDE_RATIO
        for cheek_type, label, sign in (
            (BathroomShelfWallWedge, "B1", -1),
            (BathroomShelfWallCover, "B2", 1),
        ):
            left = cheek_type.instance(
                name=f"Wall Cheek {label} Left",
                gap_mm=self.gap_mm,
                drop_mm=self.drop_mm,
                bracket_width_mm=self.bracket_width_mm,
            )
            right = left.copy(name=f"Wall Cheek {label} Right")
            left.at(x=horizontal, y=-self.bracket_spacing_mm / 2 + sign * lateral,
                    z=-self.travel_mm)
            right.at(x=horizontal, y=self.bracket_spacing_mm / 2 + sign * lateral,
                     z=-self.travel_mm)

        # The bolts move together with both B cheeks.
        for side, station in (("Left", -self.bracket_spacing_mm / 2),
                              ("Right", self.bracket_spacing_mm / 2)):
            for index, (x, z) in enumerate(moving_guide_stations(self.gap_mm)):
                BathroomShelfGuideReference.instance(
                    name=f"Guide {side} {index + 1}",
                    bracket_width_mm=self.bracket_width_mm,
                ).at(x=x + horizontal, y=station, z=z - self.travel_mm)

        # Shorten the tray on its wall side by 5 mm so it clears the
        # narrowest gap. Preserve the 20 mm cabinet overlap.
        shelf.BathroomShelfBoard.instance(
            name="Shelf Board",
            gap_mm=self.gap_mm,
            overlap_mm=self.overlap_mm - BOARD_SHIFT_MM,
            clearance_mm=self.clearance_mm,
            shelf_length_mm=self.shelf_length_mm,
            board_thickness_mm=self.board_thickness_mm,
            rim_height_mm=self.rim_height_mm,
            rim_width_mm=self.rim_width_mm,
            rib_depth_mm=self.rib_depth_mm,
            rib_width_mm=self.rib_width_mm,
            bracket_spacing_mm=self.bracket_spacing_mm,
            bracket_width_mm=self.bracket_width_mm,
        ).at(x=BOARD_SHIFT_MM)
