"""Overlapping sliding plates based on the maintainer's A/B sketch.

X points from wall towards cabinet. A is fixed to the tray and cabinet
side; B slides down towards the wall. The two parts overlap in XZ
but occupy adjacent Y layers. Two screws in A guide the slot in B.
"""
from cbpf import *
import bathroom_gap_shelf as shelf

SLIDE_RATIO = 0.25
MAX_TRAVEL_MM = 40
NOMINAL_TRAVEL_MM = 20
BOARD_SHIFT_MM = 5
SLOT_WIDTH_MM = 4.5
GUIDE_PILOT_DEPTH_MM = 9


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
        for index, (x, z) in enumerate(guide_stations(self.gap_mm)):
            with Sketch(f"Guide pilot {index + 1}", plane=Plane.XZ,
                        offset=-thickness / 2) as pilot:
                Circle2D(d=self.pilot_diameter_mm).move(x=x, y=z)
            plate = plate - pilot.extrude(GUIDE_PILOT_DEPTH_MM)
        return plate


@component
class BathroomShelfWallWedge:
    """Moving plate B, with one closed inclined guide slot."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        thickness = self.bracket_width_mm / 3
        with Sketch("Plate B outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(5, -self.drop_mm + 18),
                LineTo(self.gap_mm - 39, -self.drop_mm + 18),
                LineTo(self.gap_mm - 24, -9),
                LineTo(5, -9),
                Close(name="Wall contact"),
            ])
        plate = outline.extrude(thickness, dir=Direction.BOTH)
        lower, upper = guide_stations(self.gap_mm)
        with Sketch("Closed guide slot", plane=Plane.XZ) as slot:
            SlotCenterToCenter2D(
                lower,
                (upper[0] + MAX_TRAVEL_MM * SLIDE_RATIO,
                 upper[1] + MAX_TRAVEL_MM),
                SLOT_WIDTH_MM,
            )
        return plate - slot.extrude(thickness + 2, dir=Direction.BOTH)


@component
class BathroomShelfGuideReference:
    """Simplified guide screw envelope; not an actual fastener specification."""

    bracket_width_mm = 18
    pilot_diameter_mm = 2.8

    def build(self):
        # Origin is A's outer face. The core fits the pilot and the
        # smooth guide section passes through B with radial clearance.
        guide_length = self.bracket_width_mm / 3 + 0.3
        core = Cylinder(d=self.pilot_diameter_mm, h=8, axis=Axis.Y).at(y=-4)
        guide = Cylinder(d=4, h=guide_length, axis=Axis.Y).at(y=guide_length / 2)
        head = Cylinder(d=8, h=2, axis=Axis.Y).at(y=guide_length + 1)
        return core + guide + head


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

        moving = BathroomShelfWallWedge.instance(
            name="Wall Plate B Left",
            gap_mm=self.gap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
        )
        right = moving.copy(name="Wall Plate B Right")
        # A is 12 mm thick and B is 6 mm thick at nominal width.
        # B sits beside A, not inside its material.
        lateral = self.bracket_width_mm / 2
        horizontal = -self.travel_mm * SLIDE_RATIO
        moving.at(x=horizontal, y=-self.bracket_spacing_mm / 2 + lateral, z=-self.travel_mm)
        right.at(x=horizontal, y=self.bracket_spacing_mm / 2 + lateral, z=-self.travel_mm)

        # Reference screw envelopes remain fixed to A at both travel limits.
        for side, station in (("Left", -self.bracket_spacing_mm / 2),
                              ("Right", self.bracket_spacing_mm / 2)):
            for index, (x, z) in enumerate(guide_stations(self.gap_mm)):
                BathroomShelfGuideReference.instance(
                    name=f"Guide {side} {index + 1}",
                    bracket_width_mm=self.bracket_width_mm,
                    pilot_diameter_mm=self.pilot_diameter_mm,
                ).at(x=x, y=station + self.bracket_width_mm / 3, z=z)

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
