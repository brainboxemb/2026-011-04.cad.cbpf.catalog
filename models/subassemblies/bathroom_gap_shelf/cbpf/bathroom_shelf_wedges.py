"""Fixed A and a rigid, two-piece sliding housing B.

X increases from wall to cabinet. Guide bolts are fixed to A. Both
moving cheeks have matching slots. Downward B travel moves it towards
the wall, increasing the assembled width. Two short rounded dovetails, a blind stop and a trial snap detent join
B1 and B2 without extra housing screws.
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
KEY_CENTER_X_MM = 8.8
KEY_RADIUS_MM = 0.35
GROOVE_RADIUS_MM = 0.25
KEY_END_CLEARANCE_MM = 0.3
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
        for x, z in guide_stations(self.gap_mm):
            plate = plate - Cylinder(d=GUIDE_BORE_D_MM,
                                     h=thickness + 2, axis=Axis.Y).at(x=x, z=z)
        return cut_cabinet_windows(plate, self.gap_mm, self.drop_mm, thickness)


def cut_cabinet_windows(plate, gap_mm, drop_mm, thickness):
    """Rounded openings leave a continuous rim and diagonal load paths."""
    with Sketch("Upper wall-side window", plane=Plane.XZ) as window:
        Path2D([
            Start(gap_mm - 77, -16, radius=3),
            LineTo(gap_mm - 51, -16),
            LineTo(gap_mm - 65, -43, radius=3),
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
            LineTo(38, -16),
            LineTo(15, -16, radius=2.5),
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


def add_dovetail(plate, mating_y, z, length):
    """Rounded tip corners; shallow flanks print with the outside face down."""
    root = KEY_ROOT_MM / 2
    tip = KEY_TIP_MM / 2
    with Sketch("Male dovetail section", plane=Plane.XY, offset=z) as key:
        Path2D([
            Start(KEY_CENTER_X_MM - root, mating_y - JOIN_MM),
            Right(KEY_ROOT_MM),
            Up(JOIN_MM),
            LineTo(KEY_CENTER_X_MM + tip, mating_y + KEY_DEPTH_MM),
            Left(KEY_TIP_MM, radius=KEY_RADIUS_MM),
            LineTo(KEY_CENTER_X_MM - root, mating_y, radius=KEY_RADIUS_MM),
            Close(),
        ])
    return plate + key.extrude(length)


def form_housing(plate, drop_mm, thickness, space):
    """Raised wall, two stopped keys and a small rounded retention bump."""
    bottom = -drop_mm + 18
    height = drop_mm - 27
    mating_y = thickness / 2 + space
    plate = plate + Box(WALL_BRIDGE_MM, space + JOIN_MM, height).at(
        x=7.5, y=thickness / 2 + (space - JOIN_MM) / 2,
        z=bottom + height / 2,
    )
    # Two segments share one assembly direction. The upper segment
    # stops against the blind end of the cover groove.
    plate = add_dovetail(plate, mating_y, bottom + 10, drop_mm - 80)
    plate = add_dovetail(plate, mating_y, -42, 22)

    # The low pad is outside A's swept envelope. The small snap bump
    # is a trial feature; actual retention depends on the printed fit.
    plate = plate + Box(13.5, space + JOIN_MM, 12).at(
        x=16.25, y=thickness / 2 + (space - JOIN_MM) / 2, z=-90,
    )
    return plate + Sphere(r=DETENT_RADIUS_MM).at(
        x=19, y=mating_y - DETENT_RADIUS_MM + DETENT_PROTRUSION_MM, z=-90,
    )


def form_cover(plate, drop_mm, thickness):
    """Bottom entry and a closed upper end; no separate housing screws."""
    bottom = -drop_mm + 18
    inner_y = -thickness / 2
    root = KEY_ROOT_MM / 2 + DOVETAIL_CLEARANCE_MM
    tip = KEY_TIP_MM / 2 + DOVETAIL_CLEARANCE_MM
    depth = KEY_DEPTH_MM + DOVETAIL_CLEARANCE_MM
    with Sketch("Blind female dovetail section", plane=Plane.XY,
                offset=bottom - JOIN_MM) as groove:
        Path2D([
            Start(KEY_CENTER_X_MM - root, inner_y - JOIN_MM),
            Right(2 * root),
            Up(JOIN_MM),
            LineTo(KEY_CENTER_X_MM + tip, inner_y + depth),
            Left(2 * tip, radius=GROOVE_RADIUS_MM),
            LineTo(KEY_CENTER_X_MM - root, inner_y, radius=GROOVE_RADIUS_MM),
            Close(),
        ])
    plate = plate - groove.extrude(-20 + KEY_END_CLEARANCE_MM - bottom + JOIN_MM)
    return plate - Sphere(r=DETENT_RADIUS_MM + DOVETAIL_CLEARANCE_MM).at(
        x=19, y=inner_y - DETENT_RADIUS_MM + DETENT_PROTRUSION_MM, z=-90,
    )


def cheek(gap_mm, drop_mm, bracket_width_mm, *, housing):
    thickness = bracket_width_mm / 3
    with Sketch("Plate B outline", plane=Plane.XZ) as outline:
        Path2D([
            Start(5, -drop_mm + 18),
            LineTo(gap_mm - 39, -drop_mm + 18),
            LineTo(gap_mm - 24, -9),
            LineTo(5, -9),
            Close(name="Wall contact"),
        ])
    plate = cut_guide_slot(outline.extrude(thickness, dir=Direction.BOTH),
                           gap_mm, thickness)
    plate = cut_cheek_windows(plate, thickness)
    if housing:
        return form_housing(plate, drop_mm, thickness,
                            bracket_width_mm * 2 / 3 + 2 * SIDE_CLEARANCE_MM)
    return form_cover(plate, drop_mm, thickness)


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

        # The stopped dovetail and trial snap detent join B1 and B2.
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
