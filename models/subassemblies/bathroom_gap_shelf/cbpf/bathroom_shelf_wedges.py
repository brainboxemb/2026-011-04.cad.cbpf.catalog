"""Fixed A and a sliding housing B assembled from two printable halves.

The continuous wall-side bridge joins B1 to B2 without crossing A.
The housing dovetails slide along Z; the tray dovetails slide along X.
The guide bolts remain fixed to A.
A retains its straight diagonal and full upper seat throughout travel.
"""
from cbpf import *

SLIDE_RATIO = 0.25
MAX_TRAVEL_MM = 40
NOMINAL_TRAVEL_MM = 20
BOARD_SHIFT_MM = 5
SLOT_WIDTH_MM = 8.5
GUIDE_OUTER_D_MM = 8
GUIDE_BORE_D_MM = 4.5
SLEEVE_BORE_MM = 4.3
BOLT_D_MM = 4
BOLT_LENGTH_MM = 35
BOLT_HEAD_D_MM = 7
BOLT_HEAD_H_MM = 4
WASHER_D_MM = 12
WASHER_H_MM = 1
NUT_FLATS_MM = 7
NUT_H_MM = 5
SIDE_CLEARANCE_MM = 0.3
JOIN_MM = 0.5
WALL_BRIDGE_MM = 5
DOVETAIL_CLEARANCE_MM = 0.3
KEY_ROOT_MM = 2.4
KEY_TIP_MM = 4.2
KEY_DEPTH_MM = 3
TOP_Z_MM = -16
TOP_EDGE_INSET_MM = 24
SIDE_KEY_CENTER_X_MM = 8.5
SIDE_KEY_FIRST_Z_MM = -108
SIDE_KEY_LENGTH_MM = 22
SIDE_KEY_PITCH_MM = 32
TRAY_WALL_CLEARANCE_MM = 1
TRAY_CORNER_RADIUS_MM = 5
TRAY_RAIL_START_MM = 12
TRAY_RAIL_END_INSET_MM = 6
TRAY_RAIL_ROOT_MM = 7
TRAY_RAIL_HEIGHT_MM = 3.1
TRAY_RAIL_HEAD_MM = 0.6
TRAY_RAIL_TIP_RADIUS_MM = 0.2
TRAY_GROOVE_DEPTH_MM = TRAY_RAIL_HEIGHT_MM + DOVETAIL_CLEARANCE_MM
TRAY_GROOVE_END_CLEARANCE_MM = 0.5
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
PAD_D_MM = 8.4
PAD_DEPTH_MM = 1
PAD_NOMINAL_PROJECTION_MM = 1
PAD_WIDTH_ALLOWANCE_MM = 2 * PAD_NOMINAL_PROJECTION_MM

@component
class SupportA:
    """Fixed plate A, attached to the tray."""

    gap_mm = 140
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        thickness = self.bracket_width_mm * 2 / 3
        plate = self._form_plate(thickness)
        plate = self._cut_guide_bores(plate, thickness)
        plate = _cut_cabinet_windows(
            plate, self.gap_mm, self.drop_mm, thickness,
        )
        plate = self._add_tray_rail(plate, thickness)
        return self._cut_pad_seats(plate).rename("Support A")

    def _form_plate(self, thickness):
        # Broad top seat and straight diagonal: the original tapered support.
        with Sketch("Outline", plane=Plane.XZ) as outline:
            Path2D([
                Start(self.gap_mm - 55, -self.drop_mm, radius=2),
                Right(55, name="Bottom"),
                Up(self.drop_mm, radius=3, name="Cabinet contact"),
                Left(self.gap_mm - 8, name="Shelf seat"),
                Close(radius=2, name="Diagonal"),
            ])
        plate = outline.extrude(thickness, dir=Direction.BOTH)
        return plate.chamfer(2, edges=Edges.between("Cabinet contact", "Shelf seat"))

    def _add_tray_rail(self, plate, thickness):
        # Symmetric dovetail with a short flat tip land for side-on printing.
        root = TRAY_RAIL_ROOT_MM / 2
        tip = thickness / 2
        with Sketch("Dovetail", plane=Plane.YZ,
                    offset=TRAY_RAIL_START_MM) as rail:
            Path2D([
                Start(-root, -JOIN_MM),
                Right(TRAY_RAIL_ROOT_MM),
                Up(JOIN_MM),
                LineTo(tip, TRAY_RAIL_HEIGHT_MM - TRAY_RAIL_HEAD_MM),
                Up(TRAY_RAIL_HEAD_MM),
                Left(thickness, radius=TRAY_RAIL_TIP_RADIUS_MM),
                Down(TRAY_RAIL_HEAD_MM, radius=TRAY_RAIL_TIP_RADIUS_MM),
                LineTo(-root, 0),
                Close(),
            ])
        length = self.gap_mm - TRAY_RAIL_END_INSET_MM - TRAY_RAIL_START_MM
        return plate + rail.extrude(length)

    def _cut_pad_seats(self, plate):
        pocket = _pad_pocket(Axis.X).at(
            x=self.gap_mm - _pad_offset(), z=-96,
        )
        plate = plate - pocket
        return plate.linear_pattern(
            pocket, count=3, spacing=36, direction=Axis.Z,
        )

    def _cut_guide_bores(self, plate, thickness):
        lower, _ = _guide_stations(self.gap_mm)
        bore = Cylinder(d=GUIDE_BORE_D_MM, h=thickness + 2, axis=Axis.Y).at(
            x=lower[0], z=lower[1],
        )
        plate = plate - bore
        return plate.linear_pattern(bore, count=2, spacing=GUIDE_PITCH_MM,
                                    direction=Vector(1, 0, 4))


@component
class HousingB1:
    """Moving housing B1, with raised wall and male dovetail."""

    gap_mm = 140
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        thickness = self.bracket_width_mm / 3
        plate = _form_cheek(self.gap_mm, self.drop_mm, thickness)
        plate = _form_housing(
            plate, self.drop_mm, thickness,
            self.bracket_width_mm * 2 / 3 + 2 * SIDE_CLEARANCE_MM,
        )
        plate = _bevel_wall_corners(
            plate, self.drop_mm, thickness, housing=True,
        )
        return self._cut_pad_seats(plate).rename("Housing B1")

    def _cut_pad_seats(self, plate):
        # Center the seats on the solid wall bridge, away from the keys.
        pocket = _pad_pocket(Axis.X).at(
            x=5 + _pad_offset(),
            y=self.bracket_width_mm / 3 + SIDE_CLEARANCE_MM, z=-100,
        )
        plate = plate - pocket
        return plate.linear_pattern(
            pocket, count=3, spacing=32, direction=Axis.Z,
        )

@component
class CoverB2:
    """Moving cover B2, sliding onto B1's dovetail."""

    gap_mm = 140
    drop_mm = 120
    bracket_width_mm = 18

    def build(self):
        thickness = self.bracket_width_mm / 3
        plate = _form_cheek(self.gap_mm, self.drop_mm, thickness)
        plate = _form_cover(plate, thickness)
        return _bevel_wall_corners(
            plate, self.drop_mm, thickness, housing=False,
        ).rename("Cover B2")

@component
class GuideBolt:
    """Purchased M4×35 socket head screw, without modeled threads."""

    def build(self):
        shaft = Cylinder(d=BOLT_D_MM, h=BOLT_LENGTH_MM + JOIN_MM,
                         axis=Axis.Y).at(y=(BOLT_LENGTH_MM - JOIN_MM) / 2)
        head = Cylinder(d=BOLT_HEAD_D_MM, h=BOLT_HEAD_H_MM,
                        axis=Axis.Y).at(y=-BOLT_HEAD_H_MM / 2)
        bolt = head + shaft
        with Sketch("Hex socket", plane=Plane.XZ) as socket:
            RegularPolygon2D(sides=6, across_flats=3)
        return (bolt - socket.extrude(3, dir=Direction.BOTH).at(y=-3)).rename("Bolt")


@component
class GuideSleeve:
    """Printable sleeve: print eight, standing on a circular end."""

    length_mm = 6.6

    def build(self):
        return _ring(GUIDE_OUTER_D_MM, self.length_mm).rename("Sleeve")


@component
class GuideWasher:
    """Purchased large M4 washer, nominal dimensions."""

    def build(self):
        return _ring(WASHER_D_MM, WASHER_H_MM).rename("Washer")


@component
class GuideNut:
    """Purchased M4 locking nut, simplified thread-free envelope."""

    def build(self):
        with Sketch("Hex", plane=Plane.XZ) as profile:
            RegularPolygon2D(sides=6, across_flats=NUT_FLATS_MM)
        nut = profile.extrude(NUT_H_MM, dir=Direction.BOTH)
        bore = Cylinder(d=SLEEVE_BORE_MM, h=NUT_H_MM + 2, axis=Axis.Y)
        return (nut - bore).rename("Locknut")


@component
class Tray:
    """Flat-bottom tray with two recessed sliding dovetail grooves."""

    gap_mm = 140
    overlap_mm = 20
    shelf_length_mm = 220
    board_thickness_mm = 7
    rim_height_mm = 3
    rim_width_mm = 2.5
    bracket_spacing_mm = 130
    bracket_width_mm = 18

    def build(self):
        board = self._form_tray()
        board = self._cut_mounting_grooves(board)
        return self._cut_pad_seats(board).rename("Tray")

    def _form_tray(self):
        end_x = self.gap_mm + self.overlap_mm - BOARD_SHIFT_MM
        width = end_x - TRAY_WALL_CLEARANCE_MM
        center_x = (end_x + TRAY_WALL_CLEARANCE_MM) / 2
        height = self.board_thickness_mm + self.rim_height_mm
        with Sketch("Outline") as outline:
            RoundedRectangle2D(
                width, self.shelf_length_mm, radius=TRAY_CORNER_RADIUS_MM,
            ).move(x=center_x)
        board = outline.extrude(height)

        with Sketch("Recess", offset=height) as recess:
            RoundedRectangle2D(
                width - 2 * self.rim_width_mm,
                self.shelf_length_mm - 2 * self.rim_width_mm,
                radius=TRAY_CORNER_RADIUS_MM - self.rim_width_mm,
            ).move(x=center_x)
        return board - recess.extrude(-self.rim_height_mm)

    def _cut_mounting_grooves(self, board):
        # Match the rail section directly, with side and roof clearance.
        # The groove opens at the underside and at the wall-side end.
        center = -self.bracket_spacing_mm / 2
        root = TRAY_RAIL_ROOT_MM / 2 + DOVETAIL_CLEARANCE_MM
        tip = self.bracket_width_mm / 3 + DOVETAIL_CLEARANCE_MM
        shoulder_z = TRAY_RAIL_HEIGHT_MM - TRAY_RAIL_HEAD_MM
        with Sketch("Dovetail groove", plane=Plane.YZ) as profile:
            Path2D([
                Start(center - root, -JOIN_MM),
                Right(2 * root),
                Up(JOIN_MM),
                LineTo(center + tip, shoulder_z),
                LineTo(center + tip, TRAY_GROOVE_DEPTH_MM),
                Left(2 * tip),
                LineTo(center - tip, shoulder_z),
                LineTo(center - root, 0),
                Close(),
            ])
        end = (self.gap_mm - TRAY_RAIL_END_INSET_MM
               + TRAY_GROOVE_END_CLEARANCE_MM - BOARD_SHIFT_MM)
        groove = profile.extrude(end)
        board = board - groove
        return board.linear_pattern(
            groove, count=2, spacing=self.bracket_spacing_mm, direction=Axis.Y,
        )


    def _cut_pad_seats(self, board):
        # Three pads within the cabinet overlap, not over the gap.
        pocket = _pad_pocket(Axis.Z).at(
            x=self.gap_mm + self.overlap_mm / 2 - BOARD_SHIFT_MM,
            y=-self.shelf_length_mm / 2 + 30, z=_pad_offset(),
        )
        board = board - pocket
        return board.linear_pattern(
            pocket, count=3, spacing=(self.shelf_length_mm - 60) / 2,
            direction=Axis.Y,
        )


@assembly
class AdjustableShelf:
    """Two fixed plates, two rigid sliding housings and one tray."""

    gap_mm = 140
    overlap_mm = 20
    drop_mm = 120
    bracket_width_mm = 18
    shelf_length_mm = 220
    board_thickness_mm = 7
    rim_height_mm = 3
    rim_width_mm = 2.5
    bracket_spacing_mm = 130
    travel_mm = 20

    def build(self):
        fixed = SupportA.instance(
            name="Support L",
            gap_mm=self.gap_mm,
            drop_mm=self.drop_mm,
            bracket_width_mm=self.bracket_width_mm,
        )
        right = fixed.copy(name="Support R")
        fixed.at(y=-self.bracket_spacing_mm / 2)
        right.at(y=self.bracket_spacing_mm / 2)

        # Three aligned side keys join B1 and B2 without crossing A.
        # Both slots move together relative to A's fixed guide bolts.
        lateral = self.bracket_width_mm / 2 + SIDE_CLEARANCE_MM
        horizontal = PAD_WIDTH_ALLOWANCE_MM - self.travel_mm * SLIDE_RATIO
        for cheek_type, label, sign in (
            (HousingB1, "Housing", -1),
            (CoverB2, "Cover", 1),
        ):
            left = cheek_type.instance(
                name=f"{label} L",
                gap_mm=self.gap_mm,
                drop_mm=self.drop_mm,
                bracket_width_mm=self.bracket_width_mm,
            )
            right = left.copy(name=f"{label} R")
            left.at(x=horizontal, y=-self.bracket_spacing_mm / 2 + sign * lateral,
                    z=-self.travel_mm)
            right.at(x=horizontal, y=self.bracket_spacing_mm / 2 + sign * lateral,
                     z=-self.travel_mm)

        self._place_guides()

        # Shorten the tray on its wall side by 5 mm so it clears the
        # narrowest gap. Preserve the 20 mm cabinet overlap.
        Tray.instance(
            name="Tray",
            gap_mm=self.gap_mm,
            overlap_mm=self.overlap_mm,
            shelf_length_mm=self.shelf_length_mm,
            board_thickness_mm=self.board_thickness_mm,
            rim_height_mm=self.rim_height_mm,
            rim_width_mm=self.rim_width_mm,
            bracket_spacing_mm=self.bracket_spacing_mm,
            bracket_width_mm=self.bracket_width_mm,
        ).at(x=BOARD_SHIFT_MM)


    def _place_guides(self):
        # The screw clamps the sleeves and A. Washers clear both
        # moving cheeks by 0.3 mm; the sleeves run in the slots.
        center = self.bracket_width_mm / 3
        sleeve_length = center + 2 * SIDE_CLEARANCE_MM
        sleeve_center = center + sleeve_length / 2
        washer_center = center + sleeve_length + WASHER_H_MM / 2
        under_head = center + sleeve_length + WASHER_H_MM

        stations = [
            (f"{side}{index + 1}", x, y, z)
            for side, y in (("L", -self.bracket_spacing_mm / 2),
                            ("R", self.bracket_spacing_mm / 2))
            for index, (x, z) in enumerate(_guide_stations(self.gap_mm))
        ]

        # One definition for each hardware type. Create all linked
        # occurrences at the origin before applying parameterized poses.
        first = stations[0][0]
        bolt = GuideBolt.instance(name=f"Bolt {first}")
        sleeve = GuideSleeve.instance(
            name=f"Sleeve {first}-1", length_mm=sleeve_length,
        )
        washer = GuideWasher.instance(name=f"Washer {first}-1")
        nut = GuideNut.instance(name=f"Nut {first}")
        guides = [(
            bolt, sleeve, sleeve.copy(name=f"Sleeve {first}-2"),
            washer, washer.copy(name=f"Washer {first}-2"), nut,
        )]
        for label, _, _, _ in stations[1:]:
            guides.append((
                bolt.copy(name=f"Bolt {label}"),
                sleeve.copy(name=f"Sleeve {label}-1"),
                sleeve.copy(name=f"Sleeve {label}-2"),
                washer.copy(name=f"Washer {label}-1"),
                washer.copy(name=f"Washer {label}-2"),
                nut.copy(name=f"Nut {label}"),
            ))

        for (_, x, y, z), guide in zip(stations, guides):
            bolt, left_sleeve, right_sleeve, left_washer, right_washer, nut = guide
            bolt.at(x=x, y=y - under_head, z=z)
            left_sleeve.at(x=x, y=y - sleeve_center, z=z)
            right_sleeve.at(x=x, y=y + sleeve_center, z=z)
            left_washer.at(x=x, y=y - washer_center, z=z)
            right_washer.at(x=x, y=y + washer_center, z=z)
            nut.at(x=x, y=y + under_head + NUT_H_MM / 2, z=z)


def _ring(diameter, length):
    """Through-bored sleeve or washer in its installed Y-axis frame."""
    ring = Cylinder(d=diameter, h=length, axis=Axis.Y)
    bore = Cylinder(d=SLEEVE_BORE_MM, h=length + 2, axis=Axis.Y)
    return ring - bore


def _cut_cabinet_windows(plate, gap_mm, drop_mm, thickness):
    """Three matching openings along the cabinet-side load path."""
    with Sketch("Opening", plane=Plane.XZ) as window:
        RoundedRectangle2D(24, 20, radius=4).move(
            x=gap_mm - 22, y=-drop_mm + 28,
        )
    opening = window.extrude(thickness + 2, dir=Direction.BOTH)
    plate = plate - opening
    plate = plate.linear_pattern(opening, count=3, spacing=32, direction=Axis.Z)

    # A second row fills the wide part of the wedge without entering
    # either guide bore or the straight diagonal.
    with Sketch("Inner opening", plane=Plane.XZ) as window:
        RoundedRectangle2D(24, 20, radius=4).move(x=gap_mm - 54, y=-60)
    opening = window.extrude(thickness + 2, dir=Direction.BOTH)
    plate = plate - opening
    plate = plate.linear_pattern(opening, count=2, spacing=32, direction=Axis.Z)

    # The wider 140 mm support has space for a third upper opening.
    with Sketch("Outer opening", plane=Plane.XZ) as window:
        RoundedRectangle2D(24, 20, radius=4).move(x=gap_mm - 86, y=-28)
    return plate - window.extrude(thickness + 2, dir=Direction.BOTH)


def _cut_cheek_windows(plate, thickness):
    """Six identical openings in two regular columns."""
    with Sketch("Opening", plane=Plane.XZ) as window:
        RoundedRectangle2D(16, 18, radius=4).move(x=24, y=-100)
    opening = window.extrude(thickness + 2, dir=Direction.BOTH)
    plate = plate - opening
    return plate.rectangular_pattern(
        opening, count=(2, 3), spacing=(32, 32), plane=Plane.XZ,
    )


def _pad_pocket(axis):
    return Cylinder(d=PAD_D_MM, h=PAD_DEPTH_MM + JOIN_MM, axis=axis)


def _pad_offset():
    return (PAD_DEPTH_MM - JOIN_MM) / 2


def _cut_guide_slot(plate, gap_mm, thickness):
    lower, upper = _guide_stations(gap_mm)
    with Sketch("Guide slot", plane=Plane.XZ) as slot:
        SlotCenterToCenter2D(
            (lower[0] - PAD_WIDTH_ALLOWANCE_MM, lower[1]),
            (upper[0] + MAX_TRAVEL_MM * SLIDE_RATIO - PAD_WIDTH_ALLOWANCE_MM,
             upper[1] + MAX_TRAVEL_MM),
            SLOT_WIDTH_MM,
        )
    return plate - slot.extrude(thickness + 2, dir=Direction.BOTH)


def _form_cheek(gap_mm, drop_mm, thickness):
    """Full-width upper edge and sloping cabinet-side outline."""
    with Sketch("Outline", plane=Plane.XZ) as outline:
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


def _form_housing(plate, drop_mm, thickness, space):
    """Continuous wall-side bridge; the central upper edge stays open."""
    bottom = -drop_mm + CHEEK_BOTTOM_RELIEF_MM
    height = TOP_Z_MM - bottom
    mating_y = thickness / 2 + space
    wall_y = thickness / 2 + (space - JOIN_MM) / 2
    plate = plate + Box(WALL_BRIDGE_MM, space + JOIN_MM, height).at(
        x=7.5, y=wall_y, z=bottom + height / 2,
    )

    # The upper segment joins the top region at the wall-side corner.
    # A full transverse bridge would collide with the diagonal of A.
    # The pinned backend does not qualify additive patterns of these
    # extrusions, so the three joins are explicit.
    plate = _add_vertical_key(
        plate, mating_y, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM,
        SIDE_KEY_FIRST_Z_MM, SIDE_KEY_LENGTH_MM, name="Side key 1",
    )
    plate = _add_vertical_key(
        plate, mating_y, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM,
        SIDE_KEY_FIRST_Z_MM + SIDE_KEY_PITCH_MM, SIDE_KEY_LENGTH_MM,
        name="Side key 2",
    )
    return _add_vertical_key(
        plate, mating_y, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM,
        SIDE_KEY_FIRST_Z_MM + 2 * SIDE_KEY_PITCH_MM, SIDE_KEY_LENGTH_MM,
        name="Side key 3",
    )


def _add_vertical_key(plate, mating_y, center_x, root_width, bottom_z, length, *, name):
    """Rounded dovetail section in XY, extruded along the Z assembly axis."""
    root = root_width / 2
    tip = root + (KEY_TIP_MM - KEY_ROOT_MM) / 2
    with Sketch(name, plane=Plane.XY, offset=bottom_z) as key:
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


def _form_cover(plate, thickness):
    """One top-entry groove with a blind lower stop."""
    bottom = SIDE_KEY_FIRST_Z_MM - KEY_END_CLEARANCE_MM
    side = _vertical_groove(
        -thickness / 2, SIDE_KEY_CENTER_X_MM, KEY_ROOT_MM, bottom,
        TOP_Z_MM + KEY_ENTRY_CLEARANCE_MM - bottom, name="Side groove",
    )
    return plate - side


def _vertical_groove(inner_y, center_x, root_width, bottom_z, length, *, name):
    root = root_width / 2 + DOVETAIL_CLEARANCE_MM
    tip = root + (KEY_TIP_MM - KEY_ROOT_MM) / 2
    depth = KEY_DEPTH_MM + DOVETAIL_CLEARANCE_MM
    with Sketch(name, plane=Plane.XY, offset=bottom_z) as groove:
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
    with Sketch("Top bevel", plane=Plane.XZ) as cut:
        Path2D([Start(5, TOP_Z_MM), Right(OUTER_BEVEL_MM),
                LineTo(5, TOP_Z_MM - OUTER_BEVEL_MM), Close()])
    plate = plate - cut.extrude(span, dir=Direction.BOTH)
    with Sketch("Bottom bevel", plane=Plane.XZ) as cut:
        Path2D([Start(5, bottom), Right(OUTER_BEVEL_MM),
                LineTo(5, bottom + OUTER_BEVEL_MM), Close()])
    return plate - cut.extrude(span, dir=Direction.BOTH)


def _guide_stations(gap_mm):
    lower_x = gap_mm - 54
    lower_z = -106
    return ((lower_x, lower_z),
            (lower_x + GUIDE_HORIZONTAL_PITCH_MM, lower_z + GUIDE_VERTICAL_PITCH_MM))
