"""Experimental adjustable wedge support for the bathroom gap shelf.

The wall wedge is attached to the existing tray. The cabinet wedge
slides downward and outward along the common inclined face. No captive guide or load-rated
locking feature is represented by this geometry study.
"""
from cbpf import *
import bathroom_gap_shelf as shelf

WEDGE_RUN_RATIO = 0.4
WEDGE_TOP_SETBACK_MM = 20
TOP_SEAT_DEPTH_MM = 14
SLIDE_START_SETBACK_MM = 60
CABINET_TOP_CLEARANCE_MM = 2
MAX_TRAVEL_MM = 10
NOMINAL_TRAVEL_MM = 8


@component
class BathroomShelfWallWedge:
    """Upper wall-side wedge with two direct screw pilots."""

    gap_mm = 100
    drop_mm = 100
    bracket_width_mm = 18
    clearance_mm = 1
    pilot_diameter_mm = 2.8
    pilot_depth_mm = 10

    def build(self):
        top_width = self.gap_mm - WEDGE_TOP_SETBACK_MM
        slide_start_x = self.gap_mm - SLIDE_START_SETBACK_MM
        bottom_width = slide_start_x + (self.drop_mm - TOP_SEAT_DEPTH_MM) * WEDGE_RUN_RATIO

        # The top seat retains both shelf screws. Below it, the slide
        # slopes towards the cabinet as it descends.
        with Sketch("Wall wedge outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(shelf.WALL_RELIEF_MM, -self.drop_mm),
                Right(bottom_width - shelf.WALL_RELIEF_MM, name="Bottom"),
                LineTo(slide_start_x, -TOP_SEAT_DEPTH_MM, name="Inclined slide"),
                Right(top_width - slide_start_x, name="Seat underside"),
                Up(TOP_SEAT_DEPTH_MM, name="Seat edge"),
                Left(top_width, name="Shelf seat"),
                Down(shelf.WALL_CONTACT_HEIGHT_MM, name="Upper wall contact"),
                Right(shelf.WALL_RELIEF_MM, name="Wall relief"),
                Close(name="Lower wall clearance"),
            ])
        wedge = outline.extrude(self.bracket_width_mm, dir=Direction.BOTH)
        for index, x in enumerate(shelf.screw_stations(self.gap_mm, self.clearance_mm)):
            with Sketch(f"Screw pilot {index + 1}") as pilot:
                Circle2D(d=self.pilot_diameter_mm).move(x=x)
            wedge = wedge - pilot.extrude(-self.pilot_depth_mm)
        return wedge


@component
class BathroomShelfCabinetWedge:
    """Opposing cabinet-side wedge, free to move in the study."""

    gap_mm = 100
    drop_mm = 100
    bracket_width_mm = 18

    def build(self):
        slide_start_x = self.gap_mm - SLIDE_START_SETBACK_MM
        top_depth = TOP_SEAT_DEPTH_MM + CABINET_TOP_CLEARANCE_MM
        bottom_depth = self.drop_mm - MAX_TRAVEL_MM
        top_x = slide_start_x + CABINET_TOP_CLEARANCE_MM * WEDGE_RUN_RATIO
        bottom_x = slide_start_x + (bottom_depth - TOP_SEAT_DEPTH_MM) * WEDGE_RUN_RATIO
        outer_x = self.gap_mm - NOMINAL_TRAVEL_MM * WEDGE_RUN_RATIO

        # Leave room to travel down 10 mm without extending below the
        # wall wedge. The upper end stays below the screw mounting seat.
        with Sketch("Cabinet wedge outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(bottom_x, -bottom_depth),
                Right(outer_x - bottom_x, name="Bottom"),
                Up(bottom_depth - top_depth, name="Cabinet contact"),
                Left(outer_x - top_x, name="Top relief"),
                Close(name="Inclined slide"),
            ])
        return outline.extrude(self.bracket_width_mm, dir=Direction.BOTH)


@assembly
class BathroomShelfAdjustable:
    """Existing tray with two experimental adjustable support pairs."""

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
    travel_mm = 8

    def build(self):
        self._place_wall_wedges()
        self._place_cabinet_wedges()
        shelf.BathroomShelfBoard.instance(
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

    def _place_wall_wedges(self):
        left = BathroomShelfWallWedge.instance(
            name="Wall Wedge Left",
            gap_mm=self.gap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
            clearance_mm=self.clearance_mm,
            pilot_diameter_mm=self.pilot_diameter_mm,
            pilot_depth_mm=self.pilot_depth_mm,
        )
        right = left.copy(name="Wall Wedge Right")
        left.at(y=-self.bracket_spacing_mm / 2)
        right.at(y=self.bracket_spacing_mm / 2)

    def _place_cabinet_wedges(self):
        left = BathroomShelfCabinetWedge.instance(
            name="Cabinet Wedge Left",
            gap_mm=self.gap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
        )
        right = left.copy(name="Cabinet Wedge Right")
        horizontal_travel = self.travel_mm * WEDGE_RUN_RATIO
        left.at(x=horizontal_travel, y=-self.bracket_spacing_mm / 2, z=-self.travel_mm)
        right.at(x=horizontal_travel, y=self.bracket_spacing_mm / 2, z=-self.travel_mm)
