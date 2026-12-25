"""Fixed A and a sliding housing B assembled from two printable halves.

The full upper edge and continuous wall-side bridge join B1 to B2.
All dovetails slide vertically along Z; guide bolts remain fixed to A.
A's upper flange passes above the moving bridge throughout travel.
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
TOP_Z_MM = -16
TOP_WALL_HEIGHT_MM = 8
TOP_EDGE_INSET_MM = 24
TOP_WALL_BOTTOM_INSET_MM = 25.2
SIDE_KEY_CENTER_X_MM = 8.5
SIDE_KEY_LOWER_Z_MM = -108
SIDE_KEY_LOWER_LENGTH_MM = 22
SIDE_KEY_UPPER_Z_MM = -72
SIDE_KEY_UPPER_LENGTH_MM = 24
TOP_KEY_LEFT_MM = 13
TOP_KEY_RIGHT_INSET_MM = 28
SHELF_FLANGE_MM = 13
OUTER_CORNER_RADIUS_MM = 2
OUTER_BEVEL_MM = 1
KEY_RADIUS_MM = 0.35
GROOVE_RADIUS_MM = 0.25
KEY_END_CLEARANCE_MM = 0.3
KEY_ENTRY_CLEARANCE_MM = 0.5
GUIDE_PITCH_MM = 30.923292192132454
GUIDE_VERTICAL_PITCH_MM = 30
GUIDE_HORIZONTAL_PITCH_MM = 7.5
CHEEK_BOTTOM_RELIEF_MM = 2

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
        plate = self._form_plate(thickness)
        plate = self._cut_mounting_pilots(plate)
        plate = self._cut_guide_bores(plate, thickness)
        return _cut_cabinet_windows(
            plate, self.gap_mm, self.drop_mm, thickness,
        ).rename("Fixed cabinet plate A")

    def _form_plate(self, thickness):
        # The full upper flange carries the tray. Its cabinet-side spine
        # clears B's complete upper bridge, including at the raised state.
        with Sketch("Plate A outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(self.gap_mm - 62, -self.drop_mm, radius=2),
                Right(62, name="Bottom"),
                Up(self.drop_mm, radius=3, name="Cabinet contact"),
                Left(92, name="Shelf seat"),
                Down(SHELF_FLANGE_MM, radius=2),
                Right(72, radius=2),
                Down(51, radius=2),
                LineTo(self.gap_mm - 58, -70, radius=2),
                LineTo(self.gap_mm - 62, -91, radius=2),
                Close(radius=2, name="Lower wall-side edge"),
            ])
        plate = outline.extrude(thickness, dir=Direction.BOTH)
        return plate.chamfer(2, edges=Edges.between("Cabinet contact", "Shelf seat"))

    def _cut_mounting_pilots(self, plate):
        first, second = shelf.screw_stations(self.gap_mm, self.clearance_mm)
        pilot = Cylinder(d=self.pilot_diameter_mm, h=self.pilot_depth_mm).at(
            x=first + BOARD_SHIFT_MM, z=-self.pilot_depth_mm / 2,
        )
        plate = plate - pilot
        return plate.linear_pattern(pilot, count=2, spacing=second-first,
                                    direction=Axis.X)

    def _cut_guide_bores(self, plate, thickness):
        lower, _ = _guide_stations(self.gap_mm)
        bore = Cylinder(d=GUIDE_BORE_D_MM, h=thickness + 2, axis=Axis.Y).at(
            x=lower[0], z=lower[1],
        )
        plate = plate - bore
        return plate.linear_pattern(bore, count=2, spacing=GUIDE_PITCH_MM,
                                    direction=Vector(1, 0, 4))


@component
class BathroomShelfWallWedge:
    """Moving housing B1, with raised wall and male dovetail."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        thickness = self.bracket_width_mm / 3
        plate = _form_cheek(self.gap_mm, self.drop_mm, thickness)
        plate = _form_housing(
            plate, self.gap_mm, self.drop_mm, thickness,
            self.bracket_width_mm * 2 / 3 + 2 * SIDE_CLEARANCE_MM,
        )
        return _bevel_wall_corners(
            plate, self.drop_mm, thickness, housing=True,
        ).rename("Sliding housing B1")

@component
class BathroomShelfWallCover:
    """Moving cover B2, sliding onto B1's dovetail."""

    gap_mm = 100
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        thickness = self.bracket_width_mm / 3
        plate = _form_cheek(self.gap_mm, self.drop_mm, thickness)
        plate = _form_cover(plate, self.gap_mm, thickness)
        return _bevel_wall_corners(
            plate, self.drop_mm, thickness, housing=False,
        ).rename("Sliding cover B2")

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
        spacer = Cylinder(d=GUIDE_OUTER_D_MM, h=shoulder, axis=Axis.Y)
        core = core + spacer.at(y=-center - shoulder / 2)
        core = core + spacer.at(y=center + shoulder / 2)
        head = Cylinder(d=12, h=2, axis=Axis.Y).at(y=-half_stack - 1)
        nut = Cylinder(d=12, h=3, axis=Axis.Y).at(y=half_stack + 1.5)
        return (core + head + nut).rename("Guide bolt reference")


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

        # Two vertical side rails and a wide upper key join B1 and B2.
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
            for index, (x, z) in enumerate(_guide_stations(self.gap_mm)):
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


def _cut_cabinet_windows(plate, gap_mm, drop_mm, thickness):
    """Open the cabinet-side spine and lower web, away from the guide bores."""
    with Sketch("Spine window", plane=Plane.XZ) as window:
        SlotCenterToCenter2D(
            (gap_mm - 10, -53), (gap_mm - 10, -25), 8,
        )
    plate = plate - window.extrude(thickness + 2, dir=Direction.BOTH)
    with Sketch("Lower frame window", plane=Plane.XZ) as window:
        Path2D([
            Start(gap_mm - 32, -76, radius=3),
            LineTo(gap_mm - 10, -76),
            LineTo(gap_mm - 10, -drop_mm + 12, radius=3),
            LineTo(gap_mm - 37, -drop_mm + 12, radius=3),
            Close(radius=3),
        ])
    return plate - window.extrude(thickness + 2, dir=Direction.BOTH)


def _cut_cheek_windows(plate, thickness):
    """Rounded openings leave the wall, top bridge and guide slot solid."""
    with Sketch("Lower triangular window", plane=Plane.XZ) as window:
        Path2D([
            Start(15, -106, radius=2.5),
            LineTo(33, -106),
            LineTo(24, -84, radius=2.5),
            Close(radius=2.5),
        ])
    plate = plate - window.extrude(thickness + 2, dir=Direction.BOTH)
    with Sketch("Middle triangular window", plane=Plane.XZ) as window:
        Path2D([
            Start(15, -76, radius=2.5),
            LineTo(33, -76),
            LineTo(24, -49, radius=2.5),
            Close(radius=2.5),
        ])
    plate = plate - window.extrude(thickness + 2, dir=Direction.BOTH)
    with Sketch("Upper triangular window", plane=Plane.XZ) as window:
        Path2D([
            Start(15, -44, radius=2.5),
            LineTo(43, -29),
            LineTo(15, -29, radius=2.5),
            Close(radius=2.5),
        ])
    return plate - window.extrude(thickness + 2, dir=Direction.BOTH)


def _cut_guide_slot(plate, gap_mm, thickness):
    lower, upper = _guide_stations(gap_mm)
    with Sketch("Inclined guide slot", plane=Plane.XZ) as slot:
        SlotCenterToCenter2D(
            lower,
            (upper[0] + MAX_TRAVEL_MM * SLIDE_RATIO,
             upper[1] + MAX_TRAVEL_MM),
            SLOT_WIDTH_MM,
        )
    return plate - slot.extrude(thickness + 2, dir=Direction.BOTH)


def _form_cheek(gap_mm, drop_mm, thickness):
    """Full-width upper edge and sloping cabinet-side outline."""
    with Sketch("Plate B outline", plane=Plane.XZ) as outline:
        Path2D([
            Start(5, -drop_mm + CHEEK_BOTTOM_RELIEF_MM),
            Right(gap_mm - 44, name="Bottom"),
            LineTo(gap_mm - TOP_EDGE_INSET_MM, TOP_Z_MM,
                   radius=OUTER_CORNER_RADIUS_MM, name="Sloping edge"),
            Left(gap_mm - TOP_EDGE_INSET_MM - 5, name="Upper edge"),
            Close(name="Wall contact"),
        ])
    plate = outline.extrude(thickness, dir=Direction.BOTH)
    plate = _cut_guide_slot(plate, gap_mm, thickness)
    return _cut_cheek_windows(plate, thickness)


def _form_housing(plate, gap_mm, drop_mm, thickness, space):
    """Continuous L-shaped bridge with three vertically sliding keys."""
    bottom = -drop_mm + CHEEK_BOTTOM_RELIEF_MM
    height = TOP_Z_MM - bottom
    mating_y = thickness / 2 + space
    wall_y = thickness / 2 + (space - JOIN_MM) / 2
    plate = plate + Box(WALL_BRIDGE_MM, space + JOIN_MM, height).at(
        x=7.5, y=wall_y, z=bottom + height / 2,
    )

    # The upper bridge follows the full upper edge of the cheek.
    # Its sloped end stays inside the cheek footprint at nominal size.
    with Sketch("Full upper bridge", plane=Plane.XZ, offset=-mating_y) as wall:
        Path2D([
            Start(9.5, TOP_Z_MM - TOP_WALL_HEIGHT_MM),
            LineTo(gap_mm - TOP_WALL_BOTTOM_INSET_MM,
                   TOP_Z_MM - TOP_WALL_HEIGHT_MM),
            LineTo(gap_mm - TOP_EDGE_INSET_MM, TOP_Z_MM),
            LineTo(9.5, TOP_Z_MM),
            Close(),
        ])
    plate = plate + wall.extrude(space + JOIN_MM)

    # Restore a normal longitudinal wall-side dovetail. Two shorter
    # segments share the same vertical insertion direction.
    plate = _add_vertical_key(
        plate, mating_y, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM,
        SIDE_KEY_LOWER_Z_MM, SIDE_KEY_LOWER_LENGTH_MM,
    )
    plate = _add_vertical_key(
        plate, mating_y, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM,
        SIDE_KEY_UPPER_Z_MM, SIDE_KEY_UPPER_LENGTH_MM,
    )

    # The upper key is wide across the bridge, but its engagement is
    # vertical too. It is not a horizontal rail at right angles to
    # the side rail. B2 slides upwards into all three keys.
    width = gap_mm - TOP_KEY_RIGHT_INSET_MM - TOP_KEY_LEFT_MM
    return _add_vertical_key(
        plate, mating_y, TOP_KEY_LEFT_MM + width / 2, width,
        TOP_Z_MM - TOP_WALL_HEIGHT_MM + KEY_END_CLEARANCE_MM,
        TOP_WALL_HEIGHT_MM - 2 * KEY_END_CLEARANCE_MM,
    )


def _add_vertical_key(plate, mating_y, center_x, root_width, bottom_z, length):
    """Rounded dovetail section in XY, extruded along the Z assembly axis."""
    root = root_width / 2
    tip = root + (KEY_TIP_MM - KEY_ROOT_MM) / 2
    with Sketch("Vertical male dovetail", plane=Plane.XY, offset=bottom_z) as key:
        Path2D([
            Start(center_x - root, mating_y - JOIN_MM),
            Right(2 * root),
            Up(JOIN_MM),
            LineTo(center_x + tip, mating_y + KEY_DEPTH_MM),
            Left(2 * tip, radius=KEY_RADIUS_MM),
            LineTo(center_x - root, mating_y, radius=KEY_RADIUS_MM),
            Close(),
        ])
    return plate + key.extrude(length)


def _form_cover(plate, gap_mm, thickness):
    """Two top-entry grooves; the side groove has a blind lower stop."""
    inner_y = -thickness / 2
    bottom = SIDE_KEY_LOWER_Z_MM - KEY_END_CLEARANCE_MM
    side = _vertical_groove(
        inner_y, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM, bottom,
        TOP_Z_MM + KEY_ENTRY_CLEARANCE_MM - bottom,
    )
    plate = plate - side

    width = gap_mm - TOP_KEY_RIGHT_INSET_MM - TOP_KEY_LEFT_MM
    top = _vertical_groove(
        inner_y, TOP_KEY_LEFT_MM + width / 2, width,
        TOP_Z_MM - TOP_WALL_HEIGHT_MM,
        TOP_WALL_HEIGHT_MM + KEY_ENTRY_CLEARANCE_MM,
    )
    return plate - top


def _vertical_groove(inner_y, center_x, root_width, bottom_z, length):
    root = root_width / 2 + DOVETAIL_CLEARANCE_MM
    tip = root + (KEY_TIP_MM - KEY_ROOT_MM) / 2
    depth = KEY_DEPTH_MM + DOVETAIL_CLEARANCE_MM
    with Sketch("Vertical female dovetail", plane=Plane.XY, offset=bottom_z) as groove:
        Path2D([
            Start(center_x - root, inner_y - JOIN_MM),
            Right(2 * root),
            Up(JOIN_MM),
            LineTo(center_x + tip, inner_y + depth),
            Left(2 * tip, radius=GROOVE_RADIUS_MM),
            LineTo(center_x - root, inner_y, radius=GROOVE_RADIUS_MM),
            Close(),
        ])
    return groove.extrude(length)


def _bevel_wall_corners(plate, drop_mm, thickness, *, housing):
    bottom = -drop_mm + CHEEK_BOTTOM_RELIEF_MM
    span = 8 * thickness + 4 if housing else 4 * thickness + 2
    with Sketch("Upper wall corner bevel", plane=Plane.XZ) as cut:
        Path2D([Start(5, TOP_Z_MM), Right(OUTER_BEVEL_MM),
                LineTo(5, TOP_Z_MM - OUTER_BEVEL_MM), Close()])
    plate = plate - cut.extrude(span, dir=Direction.BOTH)
    with Sketch("Lower wall corner bevel", plane=Plane.XZ) as cut:
        Path2D([Start(5, bottom), Right(OUTER_BEVEL_MM),
                LineTo(5, bottom + OUTER_BEVEL_MM), Close()])
    return plate - cut.extrude(span, dir=Direction.BOTH)


def _guide_stations(gap_mm):
    lower_x = gap_mm - 54
    lower_z = -106
    return ((lower_x, lower_z),
            (lower_x + GUIDE_HORIZONTAL_PITCH_MM, lower_z + GUIDE_VERTICAL_PITCH_MM))
