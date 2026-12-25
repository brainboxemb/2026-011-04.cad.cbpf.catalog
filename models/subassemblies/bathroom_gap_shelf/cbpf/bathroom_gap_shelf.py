"""Square-pattern brackets and separate screw-mounted shelf.

X spans the gap from the wall; Y follows the wall; Z=0 is the vanity top.
The upper lip rests on the vanity, and the lower stop approaches its side.
"""
from cbpf import *

LIP_THICKNESS_MM = 8
WALL_RELIEF_MM = 3
WALL_CONTACT_HEIGHT_MM = 12
FRAME_BORDER_MM = 10
CROSS_RIB_MM = 8
OPENING_RADIUS_MM = 4
CUT_MARGIN_MM = 1
BOARD_WALL_CLEARANCE_MM = 1
SCREW_CLEARANCE_D_MM = 4.5
SCREW_HEAD_D_MM = 9


def opening_size(gap_mm, clearance_mm):
    """Side of each of the four square openings."""
    frame_width = gap_mm - clearance_mm - WALL_RELIEF_MM
    return (frame_width - 2 * FRAME_BORDER_MM - CROSS_RIB_MM) / 2


def screw_stations(gap_mm, clearance_mm):
    """Two X stations shared by the bracket inserts and board holes."""
    size = opening_size(gap_mm, clearance_mm)
    first = WALL_RELIEF_MM + FRAME_BORDER_MM + size / 2
    return first, first + size + CROSS_RIB_MM


@component
class BathroomShelfBracket:
    """One flat-printable square frame with a vanity support lip."""

    gap_mm = 100
    overlap_mm = 20
    drop_mm = 100
    bracket_width_mm = 18
    clearance_mm = 1
    insert_diameter_mm = 5.6
    insert_depth_mm = 8

    def build(self):
        bracket = self._form_frame()
        bracket = self._cut_square_pattern(bracket)
        return self._cut_insert_seats(bracket)

    def _form_frame(self):
        # The lower wall-side edge is recessed, so the upper wall pad
        # and lower vanity-side pad form the intended opposing contacts.
        with Sketch("Frame outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(0, -WALL_CONTACT_HEIGHT_MM),
                Right(WALL_RELIEF_MM, name="Wall relief"),
                Down(self.drop_mm - WALL_CONTACT_HEIGHT_MM),
                Right(self.gap_mm - self.clearance_mm - WALL_RELIEF_MM),
                Up(self.drop_mm, name="Vanity side contact"),
                Right(self.overlap_mm + self.clearance_mm, name="Vanity seat"),
                Up(LIP_THICKNESS_MM),
                Left(self.gap_mm + self.overlap_mm, name="Board seat"),
                Close(name="Upper wall contact"),
            ])
        return outline.extrude(self.bracket_width_mm, dir=Direction.BOTH)

    def _cut_square_pattern(self, bracket):
        size = opening_size(self.gap_mm, self.clearance_mm)
        center_z = (LIP_THICKNESS_MM - self.drop_mm) / 2
        row_offset = (size + CROSS_RIB_MM) / 2

        # The pinned sketch API supports single-region finite cuts.
        # Cut the four fixed openings separately, retaining the central cross.
        for row, z in enumerate((center_z - row_offset, center_z + row_offset)):
            for column, x in enumerate(screw_stations(self.gap_mm, self.clearance_mm)):
                with Sketch(f"Square opening {row + 1}.{column + 1}", plane=Plane.XZ) as opening:
                    RoundedRectangle2D(size, size, radius=OPENING_RADIUS_MM).move(x=x, y=z)
                bracket = bracket - opening.extrude(
                    self.bracket_width_mm + 2 * CUT_MARGIN_MM, dir=Direction.BOTH,
                )
        return bracket

    def _cut_insert_seats(self, bracket):
        # Blind, flat-bottom pockets for trial M4 heat-set inserts.
        for index, x in enumerate(screw_stations(self.gap_mm, self.clearance_mm)):
            with Sketch(f"Insert seat {index + 1}", plane=Plane.XY,
                        offset=LIP_THICKNESS_MM) as seat:
                Circle2D(d=self.insert_diameter_mm).move(x=x)
            bracket = bracket - seat.extrude(-self.insert_depth_mm)
        return bracket


@component
class BathroomShelfBoard:
    """Separate board with four countersunk fastener holes."""

    gap_mm = 100
    overlap_mm = 20
    clearance_mm = 1
    shelf_length_mm = 180
    board_thickness_mm = 12
    bracket_spacing_mm = 130

    def build(self):
        front_x = self.gap_mm + self.overlap_mm
        board = Box(
            front_x - BOARD_WALL_CLEARANCE_MM,
            self.shelf_length_mm,
            self.board_thickness_mm,
            anchor=Anchor.BOTTOM,
        ).at(x=(front_x + BOARD_WALL_CLEARANCE_MM) / 2)

        for y in (-self.bracket_spacing_mm / 2, self.bracket_spacing_mm / 2):
            for x in screw_stations(self.gap_mm, self.clearance_mm):
                board = board + CountersinkHole(
                    d=SCREW_CLEARANCE_D_MM,
                    countersink_d=SCREW_HEAD_D_MM,
                    direction=Vector(0, 0, -1),
                ).at(x, y, self.board_thickness_mm)
        return board


@assembly
class BathroomGapShelf:
    """Two linked bracket occurrences and one removable board."""

    gap_mm = 100
    overlap_mm = 20
    drop_mm = 100
    bracket_width_mm = 18
    clearance_mm = 1
    insert_diameter_mm = 5.6
    insert_depth_mm = 8
    shelf_length_mm = 180
    board_thickness_mm = 12
    bracket_spacing_mm = 130

    def build(self):
        bracket = BathroomShelfBracket.instance(
            name="Bracket Left",
            gap_mm=self.gap_mm,
            overlap_mm=self.overlap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
            clearance_mm=self.clearance_mm,
            insert_diameter_mm=self.insert_diameter_mm,
            insert_depth_mm=self.insert_depth_mm,
        )
        right = bracket.copy(name="Bracket Right")
        bracket.at(y=-self.bracket_spacing_mm / 2)
        right.at(y=self.bracket_spacing_mm / 2)
        BathroomShelfBoard.instance(
            name="Shelf Board",
            gap_mm=self.gap_mm,
            overlap_mm=self.overlap_mm,
            clearance_mm=self.clearance_mm,
            shelf_length_mm=self.shelf_length_mm,
            board_thickness_mm=self.board_thickness_mm,
            bracket_spacing_mm=self.bracket_spacing_mm,
        ).at(z=LIP_THICKNESS_MM)
