"""Square-pattern brackets and separate screw-mounted shelf.

X spans the gap from the wall; Y follows the wall; Z=0 is the vanity top.
Only the tray overhang rests on the vanity; the brackets end inside the gap.
"""
from cbpf import *

WALL_RELIEF_MM = 3
WALL_CONTACT_HEIGHT_MM = 12
FRAME_BORDER_MM = 10
TOP_BORDER_MM = 14
CROSS_RIB_MM = 8
OPENING_RADIUS_MM = 4
CUT_MARGIN_MM = 1
BOARD_WALL_CLEARANCE_MM = 1
SCREW_CLEARANCE_D_MM = 4
SCREW_HEAD_D_MM = 7.5
BOARD_CORNER_RADIUS_MM = 5
RIB_END_CLEARANCE_MM = 0.5
RIB_EDGE_MARGIN_MM = 12
RIB_JOIN_MM = 0.5


def opening_size(gap_mm, clearance_mm):
    """Width of each of the four openings."""
    frame_width = gap_mm - clearance_mm - WALL_RELIEF_MM
    return (frame_width - 2 * FRAME_BORDER_MM - CROSS_RIB_MM) / 2


def screw_stations(gap_mm, clearance_mm):
    """Two X stations shared by the bracket screw pilots and board holes."""
    size = opening_size(gap_mm, clearance_mm)
    first = WALL_RELIEF_MM + FRAME_BORDER_MM + size / 2
    return first, first + size + CROSS_RIB_MM


@component
class BathroomShelfBracket:
    """One flat-printable square frame contained within the gap."""

    gap_mm = 100
    drop_mm = 100
    bracket_width_mm = 18
    clearance_mm = 1
    pilot_diameter_mm = 2.8
    pilot_depth_mm = 10

    def build(self):
        bracket = self._form_frame()
        bracket = self._cut_square_pattern(bracket)
        return self._cut_screw_pilots(bracket)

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
                Left(self.gap_mm - self.clearance_mm, name="Board seat"),
                Close(name="Upper wall contact"),
            ])
        return outline.extrude(self.bracket_width_mm, dir=Direction.BOTH)

    def _cut_square_pattern(self, bracket):
        size = opening_size(self.gap_mm, self.clearance_mm)
        height = (self.drop_mm - TOP_BORDER_MM - FRAME_BORDER_MM - CROSS_RIB_MM) / 2
        center_z = -(self.drop_mm + TOP_BORDER_MM - FRAME_BORDER_MM) / 2
        row_offset = (height + CROSS_RIB_MM) / 2

        # The pinned sketch API supports single-region finite cuts.
        # Cut the four fixed openings separately, retaining the central cross.
        for row, z in enumerate((center_z - row_offset, center_z + row_offset)):
            for column, x in enumerate(screw_stations(self.gap_mm, self.clearance_mm)):
                with Sketch(f"Square opening {row + 1}.{column + 1}", plane=Plane.XZ) as opening:
                    RoundedRectangle2D(size, height, radius=OPENING_RADIUS_MM).move(x=x, y=z)
                bracket = bracket - opening.extrude(
                    self.bracket_width_mm + 2 * CUT_MARGIN_MM, dir=Direction.BOTH,
                )
        return bracket

    def _cut_screw_pilots(self, bracket):
        # Blind pilot holes for direct thread-forming screws.
        for index, x in enumerate(screw_stations(self.gap_mm, self.clearance_mm)):
            with Sketch(f"Screw pilot {index + 1}", plane=Plane.XY) as seat:
                Circle2D(d=self.pilot_diameter_mm).move(x=x)
            bracket = bracket - seat.extrude(-self.pilot_depth_mm)
        return bracket


@component
class BathroomShelfBoard:
    """Printable shallow tray with four flush screw holes."""

    gap_mm = 100
    overlap_mm = 20
    clearance_mm = 1
    shelf_length_mm = 180
    board_thickness_mm = 4
    rim_height_mm = 3
    rim_width_mm = 2.5
    rib_depth_mm = 5
    rib_width_mm = 3
    bracket_spacing_mm = 130
    bracket_width_mm = 18

    def build(self):
        board = self._form_tray()
        board = self._reinforce_underside(board)
        return self._cut_screw_holes(board).rename("Shelf tray")

    def _form_tray(self):
        front_x = self.gap_mm + self.overlap_mm
        width = front_x - BOARD_WALL_CLEARANCE_MM
        center_x = (front_x + BOARD_WALL_CLEARANCE_MM) / 2
        total_height = self.board_thickness_mm + self.rim_height_mm

        with Sketch("Rounded tray outline") as outline:
            RoundedRectangle2D(
                width, self.shelf_length_mm, radius=BOARD_CORNER_RADIUS_MM,
            ).move(x=center_x)
        board = outline.extrude(total_height)

        with Sketch("Tray recess", offset=total_height) as recess:
            RoundedRectangle2D(
                width - 2 * self.rim_width_mm,
                self.shelf_length_mm - 2 * self.rim_width_mm,
                radius=BOARD_CORNER_RADIUS_MM - self.rim_width_mm,
            ).move(x=center_x)
        return board - recess.extrude(-self.rim_height_mm)

    def _reinforce_underside(self, board):
        # Four longitudinal ribs span between the brackets. Keep the
        # bracket seats and the 20 mm vanity overlap flat and unobstructed.
        span = self.bracket_spacing_mm - self.bracket_width_mm - 2 * RIB_END_CLEARANCE_MM
        pitch = (self.gap_mm - 2 * RIB_EDGE_MARGIN_MM) / 3

        for index in range(4):
            rib = Box(
                self.rib_width_mm,
                span,
                self.rib_depth_mm + RIB_JOIN_MM,
                anchor=Anchor.BOTTOM,
            ).at(x=RIB_EDGE_MARGIN_MM + index * pitch, z=-self.rib_depth_mm)
            board = board + rib
        return board

    def _cut_screw_holes(self, board):
        # Enter from the recessed floor, not the top of the rim.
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
    pilot_diameter_mm = 2.8
    pilot_depth_mm = 10
    shelf_length_mm = 180
    board_thickness_mm = 4
    rim_height_mm = 3
    rim_width_mm = 2.5
    rib_depth_mm = 5
    rib_width_mm = 3
    bracket_spacing_mm = 130

    def build(self):
        bracket = BathroomShelfBracket.instance(
            name="Bracket Left",
            gap_mm=self.gap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
            clearance_mm=self.clearance_mm,
            pilot_diameter_mm=self.pilot_diameter_mm,
            pilot_depth_mm=self.pilot_depth_mm,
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
            rim_height_mm=self.rim_height_mm,
            rim_width_mm=self.rim_width_mm,
            rib_depth_mm=self.rib_depth_mm,
            rib_width_mm=self.rib_width_mm,
            bracket_spacing_mm=self.bracket_spacing_mm,
            bracket_width_mm=self.bracket_width_mm,
        )
