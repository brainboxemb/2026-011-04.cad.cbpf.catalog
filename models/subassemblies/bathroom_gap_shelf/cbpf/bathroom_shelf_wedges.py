"""Fixed A and a rigid, two-piece sliding housing B.

The guide bolts stay in A. Downward B travel increases the support width.
B1 and B2 assemble horizontally along X, with matching dovetails on the
upper cross-wall and two short wall-side pads. All raised features grow
from the flat print faces; the joint is separate from the inclined guide.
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
WALL_BRIDGE_MM = 5
DOVETAIL_CLEARANCE_MM = 0.3
KEY_ROOT_MM = 2.4
KEY_TIP_MM = 4.2
KEY_DEPTH_MM = 3
TOP_WALL_END_MM = 28
TOP_WALL_HEIGHT_MM = 8
SIDE_PAD_END_MM = 15
OUTER_CORNER_RADIUS_MM = 2
OUTER_BEVEL_MM = 1
KEY_RADIUS_MM = 0.35
GROOVE_RADIUS_MM = 0.25
KEY_END_CLEARANCE_MM = 0.3
KEY_ENTRY_CLEARANCE_MM = 0.5
DETENT_RADIUS_MM = 3
DETENT_PROTRUSION_MM = 0.3


def guide_stations(gap_mm):
    return ((gap_mm - 58, -87), (gap_mm - 50.5, -57))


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
                Start(self.gap_mm - 55, -self.drop_mm, radius=2),
                Right(55, name="Bottom"),
                Up(self.drop_mm, radius=3, name="Cabinet contact"),
                Left(70, name="Shelf seat"),
                Down(15, radius=2, name="Top clearance"),
                LineTo(self.gap_mm - 76.5, -46, radius=2),
                Down(4, radius=1),
                Close(radius=1, name="Sloping edge"),
            ])
        plate = outline.extrude(thickness, dir=Direction.BOTH)
        plate = plate.chamfer(2, edges=Edges.between("Cabinet contact", "Shelf seat"))
        for index, x in enumerate(shelf.screw_stations(self.gap_mm, self.clearance_mm)):
            with Sketch(f"Tray pilot {index + 1}") as pilot:
                Circle2D(d=self.pilot_diameter_mm).move(x=x + BOARD_SHIFT_MM)
            plate = plate - pilot.extrude(-self.pilot_depth_mm)
        for x, z in guide_stations(self.gap_mm):
            plate = plate - Cylinder(d=GUIDE_BORE_D_MM,
                                     h=thickness + 2, axis=Axis.Y).at(x=x, z=z)
        return cut_cabinet_windows(plate, self.gap_mm, self.drop_mm, thickness)


def cut_cabinet_windows(plate, gap_mm, drop_mm, thickness):
    """Rounded openings leave a continuous rim and diagonal load paths."""
    with Sketch("Upper wall-side window", plane=Plane.XZ) as window:
        Path2D([
            Start(gap_mm - 61, -16, radius=3),
            LineTo(gap_mm - 45, -16),
            LineTo(gap_mm - 63, -43, radius=3),
            Close(radius=3),
        ])
    # Start radius is specified once, at Start; Close rounds the last vertex.
    plate = plate - window.extrude(thickness + 2, dir=Direction.BOTH)
    with Sketch("Upper cabinet-side window", plane=Plane.XZ) as window:
        Path2D([
            Start(gap_mm - 37, -16, radius=3),
            LineTo(gap_mm - 10, -16),
            LineTo(gap_mm - 10, -53, radius=3),
            Close(radius=3),
        ])
    plate = plate - window.extrude(thickness + 2, dir=Direction.BOTH)
    with Sketch("Lower cabinet-side window", plane=Plane.XZ) as window:
        Path2D([
            Start(gap_mm - 37, -58, radius=3),
            LineTo(gap_mm - 10, -58),
            LineTo(gap_mm - 10, -drop_mm + 12, radius=3),
            LineTo(gap_mm - 43, -drop_mm + 12, radius=3),
            Close(radius=3),
        ])
    return plate - window.extrude(thickness + 2, dir=Direction.BOTH)


def cut_cheek_windows(plate, thickness):
    """Two rounded triangular openings avoid the rail, slot and detent."""
    with Sketch("Lower triangular window", plane=Plane.XZ) as window:
        Path2D([
            Start(15, -76, radius=2.5),
            LineTo(33, -76),
            LineTo(24, -49, radius=2.5),
            Close(radius=2.5),
        ])
    plate = plate - window.extrude(thickness + 2, dir=Direction.BOTH)
    with Sketch("Upper triangular window", plane=Plane.XZ) as window:
        Path2D([
            Start(15, -41, radius=2.5),
            LineTo(38, -21),
            LineTo(15, -21, radius=2.5),
            Close(radius=2.5),
        ])
    return plate - window.extrude(thickness + 2, dir=Direction.BOTH)


def cut_guide_slot(plate, gap_mm, thickness):
    lower, upper = guide_stations(gap_mm)
    with Sketch("Inclined guide slot", plane=Plane.XZ) as slot:
        SlotCenterToCenter2D(
            lower,
            (upper[0] + MAX_TRAVEL_MM * SLIDE_RATIO,
             upper[1] + MAX_TRAVEL_MM),
            SLOT_WIDTH_MM,
        )
    return plate - slot.extrude(thickness + 2, dir=Direction.BOTH)


def dovetail_stations():
    """All three keys have the same horizontal insertion direction."""
    return ((-90, SIDE_PAD_END_MM), (-55, SIDE_PAD_END_MM),
            (-13, TOP_WALL_END_MM))


def add_dovetail(plate, mating_y, z, end_x):
    """Rounded male key with shallow, self-supporting flanks."""
    root = KEY_ROOT_MM / 2
    tip = KEY_TIP_MM / 2
    start_x = 5 + KEY_ENTRY_CLEARANCE_MM
    with Sketch("Male dovetail section", plane=Plane.YZ, offset=start_x) as key:
        Path2D([
            Start(mating_y - JOIN_MM, z - root),
            Right(JOIN_MM),
            LineTo(mating_y + KEY_DEPTH_MM, z - tip),
            Up(KEY_TIP_MM, radius=KEY_RADIUS_MM),
            LineTo(mating_y, z + root, radius=KEY_RADIUS_MM),
            Left(JOIN_MM),
            Close(),
        ])
    return plate + key.extrude(end_x - KEY_END_CLEARANCE_MM - start_x)


def form_housing(plate, drop_mm, thickness, space):
    """Continuous side wall and a real upper cross-wall, grown from B1."""
    bottom = -drop_mm + 18
    height = drop_mm - 27
    mating_y = thickness / 2 + space
    wall_y = thickness / 2 + (space - JOIN_MM) / 2
    plate = plate + Box(WALL_BRIDGE_MM, space + JOIN_MM, height).at(
        x=7.5, y=wall_y, z=bottom + height / 2,
    )

    # The upper wall has its full footprint on B1. No cantilever roof.
    plate = plate + Box(TOP_WALL_END_MM - 9.5, space + JOIN_MM,
                        TOP_WALL_HEIGHT_MM).at(
        x=(TOP_WALL_END_MM + 9.5) / 2, y=wall_y, z=-13,
    )
    for z in (-90, -55):
        plate = plate + Box(SIDE_PAD_END_MM - 9.5, space + JOIN_MM, 8).at(
            x=(SIDE_PAD_END_MM + 9.5) / 2, y=wall_y, z=z,
        )
    for z, end_x in dovetail_stations():
        plate = add_dovetail(plate, mating_y, z, end_x)

    return plate + Sphere(r=DETENT_RADIUS_MM).at(
        x=8, y=mating_y - DETENT_RADIUS_MM + DETENT_PROTRUSION_MM, z=-73,
    )


def cut_dovetail(plate, inner_y, z, end_x):
    """Wall-side entry and a closed end in the direction of assembly."""
    root = KEY_ROOT_MM / 2 + DOVETAIL_CLEARANCE_MM
    tip = KEY_TIP_MM / 2 + DOVETAIL_CLEARANCE_MM
    depth = KEY_DEPTH_MM + DOVETAIL_CLEARANCE_MM
    with Sketch("Female dovetail section", plane=Plane.YZ, offset=4.5) as groove:
        Path2D([
            Start(inner_y - JOIN_MM, z - root),
            Right(JOIN_MM),
            LineTo(inner_y + depth, z - tip),
            Up(2 * tip, radius=GROOVE_RADIUS_MM),
            LineTo(inner_y, z + root, radius=GROOVE_RADIUS_MM),
            Left(JOIN_MM),
            Close(),
        ])
    return plate - groove.extrude(end_x - 4.5)


def form_cover(plate, thickness):
    """Three matched grooves, open towards the wall for lateral assembly."""
    inner_y = -thickness / 2
    for z, end_x in dovetail_stations():
        plate = cut_dovetail(plate, inner_y, z, end_x)
    return plate - Sphere(r=DETENT_RADIUS_MM + DOVETAIL_CLEARANCE_MM).at(
        x=8, y=inner_y - DETENT_RADIUS_MM + DETENT_PROTRUSION_MM, z=-73,
    )


def bevel_wall_corners(plate, drop_mm, thickness, housing):
    """Small bevels on the external wall-contact corners only."""
    bottom = -drop_mm + 18
    # The cut crosses the plate and raised wall, without touching a key.
    span = 4 * thickness + 2
    if housing:
        span = 8 * thickness + 4
    with Sketch("Upper wall corner bevel", plane=Plane.XZ) as cut:
        Path2D([Start(5, -9), Right(OUTER_BEVEL_MM),
                LineTo(5, -9 - OUTER_BEVEL_MM), Close()])
    plate = plate - cut.extrude(span, dir=Direction.BOTH)
    with Sketch("Lower wall corner bevel", plane=Plane.XZ) as cut:
        Path2D([Start(5, bottom), Right(OUTER_BEVEL_MM),
                LineTo(5, bottom + OUTER_BEVEL_MM), Close()])
    return plate - cut.extrude(span, dir=Direction.BOTH)


def cheek(gap_mm, drop_mm, bracket_width_mm, *, housing):
    thickness = bracket_width_mm / 3
    with Sketch("Plate B outline", plane=Plane.XZ) as outline:
        Path2D([
            Start(5, -drop_mm + 18),
            LineTo(gap_mm - 39, -drop_mm + 18),
            LineTo(gap_mm - 24 - 30 / (drop_mm - 27), -11,
                   radius=OUTER_CORNER_RADIUS_MM),
            LineTo(gap_mm - 26, -9),
            LineTo(5, -9),
            Close(name="Wall contact"),
        ])
    plate = cut_guide_slot(outline.extrude(thickness, dir=Direction.BOTH),
                           gap_mm, thickness)
    plate = cut_cheek_windows(plate, thickness)
    if housing:
        plate = form_housing(plate, drop_mm, thickness,
                             bracket_width_mm * 2 / 3 + 2 * SIDE_CLEARANCE_MM)
    else:
        plate = form_cover(plate, thickness)
    return bevel_wall_corners(plate, drop_mm, thickness, housing)


@component
class BathroomShelfWallWedge:
    """Moving housing B1, with raised wall and male dovetail."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        return cheek(self.gap_mm, self.drop_mm, self.bracket_width_mm,
                     housing=True)


@component
class BathroomShelfWallCover:
    """Moving cover B2, sliding onto B1's dovetail."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        return cheek(self.gap_mm, self.drop_mm, self.bracket_width_mm,
                     housing=False)


@component
class BathroomShelfGuideReference:
    """Simplified M4 through-bolt, head and nut envelope."""

    bracket_width_mm = 18

    def build(self):
        # Reference only: an M4 bolt with two external shoulder spacers.
        # The spacers bear on A, not on the moving housing cheeks.
        center = self.bracket_width_mm / 3
        shoulder = self.bracket_width_mm / 3 + SIDE_CLEARANCE_MM
        half_stack = center + shoulder
        core = Cylinder(d=4, h=2 * half_stack, axis=Axis.Y)
        for sign in (-1, 1):
            core = core + Cylinder(d=GUIDE_OUTER_D_MM, h=shoulder,
                                    axis=Axis.Y).at(y=sign * (center + shoulder / 2))
        head = Cylinder(d=12, h=2, axis=Axis.Y).at(y=-half_stack - 1)
        nut = Cylinder(d=12, h=3, axis=Axis.Y).at(y=half_stack + 1.5)
        return core + head + nut


@assembly
class BathroomShelfAdjustable:
    """Two fixed plates, two rigid sliding housings and one tray."""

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

        # The three horizontal dovetails and trial detent join B1 and B2.
        # Both slots move together relative to A's fixed guide bolts.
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

        # Guide bolts stay fixed to A at every travel position.
        for side, station in (("Left", -self.bracket_spacing_mm / 2),
                              ("Right", self.bracket_spacing_mm / 2)):
            for index, (x, z) in enumerate(guide_stations(self.gap_mm)):
                BathroomShelfGuideReference.instance(
                    name=f"Guide {side} {index + 1}",
                    bracket_width_mm=self.bracket_width_mm,
                ).at(x=x, y=station, z=z)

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
