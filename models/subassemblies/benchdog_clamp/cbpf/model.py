"""Benchdog clamp: retained visible WIP mechanism and its fit references.

X is across the rail, Y follows the rail and hinge pin, Z is up.
The parts use the original source frame; the assembly shifts all six
occurrences together to place the rail underside at Z=0.
Earlier hidden or suppressed designs are not included.
"""
from cbpf import *

# Shared fixed dimensions of the actual retained source.
SLOT_CENTER_X_MM = 2
RAIL_LIP_THICKNESS_MM = 2
RAIL_SIDE_WALL_MM = 1.8
RAIL_SLOT_DEPTH_MM = 8.4
RAIL_BASE_DEPTH_MM = 10.4
HINGE_SPAN_MM = 16
ARM_WIDTH_MM = 4
PIN_CLEARANCE_MM = 0.2
PIN_END_EXTENSION_MM = 0.5
PIN_HEAD_D_MM = 5
PIN_HEAD_THICKNESS_MM = 1.5


@assembly
class BenchdogClamp:
    """Assemble the slide and hinge with the reference rail and dog."""

    rail_inside_width_mm = 12.0
    rail_opening_mm = 7.0
    rail_top_mm = 6.0
    rail_clearance_mm = 0.3

    pin_diameter_mm = 3.0
    hinge_height_mm = 3.5
    hinge_outer_radius_mm = 3.0
    hinge_axial_clearance_mm = 0.25
    hinge_left_shift_mm = 3.0

    profile_inside_width_mm = 12.55
    profile_opening_mm = 8.30
    profile_length_mm = 40.0

    doghole_diameter_mm = 20.0
    benchdog_rail_clearance_mm = 0.5
    benchdog_along_position_mm = 19.5

    def build(self):
        # Keep the original component frames; place the rail underside at Z=0.
        final_z_shift = RAIL_BASE_DEPTH_MM - self.rail_top_mm
        self._install_slide(final_z_shift)
        self._install_hinge_arms(final_z_shift)
        self._install_hinge_pin(final_z_shift)
        self._install_rail_context(final_z_shift)
        self._install_bench_dog(final_z_shift)

    def _install_slide(self, final_z_shift):
        BenchdogClampSlide.instance(
            name="Slide",
            rail_inside_width_mm=self.rail_inside_width_mm,
            rail_opening_mm=self.rail_opening_mm,
            rail_clearance_mm=self.rail_clearance_mm,
            rail_top_mm=self.rail_top_mm,
            pin_diameter_mm=self.pin_diameter_mm,
            hinge_height_mm=self.hinge_height_mm,
            hinge_outer_radius_mm=self.hinge_outer_radius_mm,
            hinge_axial_clearance_mm=self.hinge_axial_clearance_mm,
            hinge_left_shift_mm=self.hinge_left_shift_mm,
        ).at(z=final_z_shift)

    def _install_hinge_arms(self, final_z_shift):
        arm_station = (HINGE_SPAN_MM - ARM_WIDTH_MM) / 2
        left_arm = BenchdogClampHingeArm.instance(
            name="LeftArm",
            rail_top_mm=self.rail_top_mm,
            pin_diameter_mm=self.pin_diameter_mm,
            hinge_height_mm=self.hinge_height_mm,
            hinge_outer_radius_mm=self.hinge_outer_radius_mm,
            hinge_left_shift_mm=self.hinge_left_shift_mm,
        )
        right_arm = left_arm.copy(name="RightArm")
        left_arm.at(y=-arm_station, z=final_z_shift)
        right_arm.at(y=arm_station, z=final_z_shift)

    def _install_hinge_pin(self, final_z_shift):
        BenchdogClampHingePin.instance(
            name="Pin",
            rail_top_mm=self.rail_top_mm,
            pin_diameter_mm=self.pin_diameter_mm,
            hinge_height_mm=self.hinge_height_mm,
            hinge_left_shift_mm=self.hinge_left_shift_mm,
        ).at(z=final_z_shift)

    def _install_rail_context(self, final_z_shift):
        BenchdogClampRailContext.instance(
            name="Rail",
            rail_top_mm=self.rail_top_mm,
            profile_inside_width_mm=self.profile_inside_width_mm,
            profile_opening_mm=self.profile_opening_mm,
            profile_length_mm=self.profile_length_mm,
        ).at(z=final_z_shift)

    def _install_bench_dog(self, final_z_shift):
        BenchdogClampDog.instance(
            name="Dog",
            rail_top_mm=self.rail_top_mm,
            profile_inside_width_mm=self.profile_inside_width_mm,
            doghole_diameter_mm=self.doghole_diameter_mm,
            benchdog_rail_clearance_mm=self.benchdog_rail_clearance_mm,
            benchdog_along_position_mm=self.benchdog_along_position_mm,
        ).at(z=final_z_shift)


@component
class BenchdogClampSlide:
    """T-slide with the fixed middle hinge eye."""

    rail_inside_width_mm = 12.0
    rail_opening_mm = 7.0
    rail_clearance_mm = 0.3
    rail_top_mm = 6.0
    pin_diameter_mm = 3.0
    hinge_height_mm = 3.5
    hinge_outer_radius_mm = 3.0
    hinge_axial_clearance_mm = 0.25
    hinge_left_shift_mm = 3.0

    def build(self):
        # XZ section (Y along the rail and hinge):
        #       eye O---- reinforcement
        #           | neck |
        #     ------+      +------ rail top
        #         +----------+
        #         |   foot   |
        #         +----------+
        #              ^ SLOT_CENTER_X_MM
        eye_z = self.rail_top_mm + self.hinge_height_mm
        eye_x = SLOT_CENTER_X_MM - self.hinge_left_shift_mm
        eye_bottom = eye_z - self.hinge_outer_radius_mm - self.rail_clearance_mm
        eye_width = HINGE_SPAN_MM - 2 * ARM_WIDTH_MM - 2 * self.hinge_axial_clearance_mm
        slide = self._build_rail_slide(eye_bottom)
        slide = self._add_hinge_eye(slide, eye_x, eye_z, eye_bottom, eye_width)
        return self._cut_pin_bore(slide, eye_x, eye_z)

    def _build_rail_slide(self, eye_bottom):
        foot_bottom = self.rail_top_mm - RAIL_SLOT_DEPTH_MM + self.rail_clearance_mm
        neck_bottom = self.rail_top_mm - RAIL_LIP_THICKNESS_MM - self.rail_clearance_mm

        slide = Box(
            self.rail_inside_width_mm - 2 * self.rail_clearance_mm,
            HINGE_SPAN_MM,
            neck_bottom - foot_bottom,
            anchor=Anchor.BOTTOM,
        ).at(x=SLOT_CENTER_X_MM, z=foot_bottom)
        slide = slide + Box(
            self.rail_opening_mm - 2 * self.rail_clearance_mm,
            HINGE_SPAN_MM,
            eye_bottom - neck_bottom,
            anchor=Anchor.BOTTOM,
        ).at(x=SLOT_CENTER_X_MM, z=neck_bottom)
        return slide

    def _add_hinge_eye(self, slide, eye_x, eye_z, eye_bottom, eye_width):
        # The fixed eye sits between the two 4 mm moving arms.
        slide = slide + Box(
            4, eye_width, eye_z - eye_bottom, anchor=Anchor.BOTTOM,
        ).at(x=eye_x, z=eye_bottom)
        slide = slide + Cylinder(
            r=self.hinge_outer_radius_mm, h=eye_width, axis=Axis.Y,
        ).at(x=eye_x, z=eye_z)

        # Retained final source reinforcement on the right of the eye.
        REINFORCEMENT_START_FROM_AXIS_MM = 1.75
        REINFORCEMENT_END_X_MM = 6.5
        REINFORCEMENT_ABOVE_AXIS_MM = 2
        reinforcement_x = eye_x + REINFORCEMENT_START_FROM_AXIS_MM
        slide = slide + Box(
            REINFORCEMENT_END_X_MM - reinforcement_x,
            eye_width,
            eye_z + REINFORCEMENT_ABOVE_AXIS_MM - eye_bottom,
            anchor=Anchor.BOTTOM_LEFT,
        ).at(x=reinforcement_x, z=eye_bottom)
        return slide

    def _cut_pin_bore(self, slide, eye_x, eye_z):
        # The tool extends through the entire fixed eye along Y.
        pin_hole = Cylinder(
            d=self.pin_diameter_mm + PIN_CLEARANCE_MM, h=20, axis=Axis.Y,
        ).at(x=eye_x, z=eye_z)
        return slide - pin_hole


@component
class BenchdogClampHingeArm:
    """One hinge arm; both sides use linked occurrences."""

    rail_top_mm = 6.0
    pin_diameter_mm = 3.0
    hinge_height_mm = 3.5
    hinge_outer_radius_mm = 3.0
    hinge_left_shift_mm = 3.0

    def build(self):
        ARM_LENGTH_MM = 11
        ARM_THICKNESS_MM = 3
        eye_x = SLOT_CENTER_X_MM - self.hinge_left_shift_mm
        eye_z = self.rail_top_mm + self.hinge_height_mm

        # The arm ends at the hinge axis, and the circular eye completes it.
        arm = Box(
            ARM_LENGTH_MM, ARM_WIDTH_MM, ARM_THICKNESS_MM,
            anchor=Anchor.BOTTOM_RIGHT,
        ).at(x=eye_x, z=eye_z - ARM_THICKNESS_MM / 2)
        arm = arm + Cylinder(
            r=self.hinge_outer_radius_mm, h=ARM_WIDTH_MM, axis=Axis.Y,
        ).at(x=eye_x, z=eye_z)
        pin_hole = Cylinder(
            d=self.pin_diameter_mm + PIN_CLEARANCE_MM, h=20, axis=Axis.Y,
        ).at(x=eye_x, z=eye_z)
        return arm - pin_hole


@component
class BenchdogClampHingePin:
    """Hinge pin with one enlarged head."""

    rail_top_mm = 6.0
    pin_diameter_mm = 3.0
    hinge_height_mm = 3.5
    hinge_left_shift_mm = 3.0

    def build(self):
        eye_x = SLOT_CENTER_X_MM - self.hinge_left_shift_mm
        eye_z = self.rail_top_mm + self.hinge_height_mm
        pin_start_y = -HINGE_SPAN_MM / 2
        pin = Cylinder(
            d=self.pin_diameter_mm,
            h=HINGE_SPAN_MM + PIN_END_EXTENSION_MM,
            axis=Axis.Y,
            anchor=Anchor.FRONT,
        ).at(x=eye_x, y=pin_start_y, z=eye_z)
        head = Cylinder(
            d=PIN_HEAD_D_MM,
            h=PIN_HEAD_THICKNESS_MM,
            axis=Axis.Y,
            anchor=Anchor.FRONT,
        ).at(x=eye_x, y=pin_start_y - PIN_HEAD_THICKNESS_MM, z=eye_z)
        return pin + head


@component
class BenchdogClampRailContext:
    """Reference rail section used to check the slide fit."""

    rail_top_mm = 6.0
    profile_inside_width_mm = 12.55
    profile_opening_mm = 8.30
    profile_length_mm = 40.0

    SLOT_LIP_RADIUS = 1.6
    LOWER_RADIUS = 0.9

    def build(self):
        rail = self._build_rail_section()
        return self._finish_edges(rail)

    def _build_rail_section(self):
        half_inside = self.profile_inside_width_mm / 2
        half_opening = self.profile_opening_mm / 2
        left_inside = SLOT_CENTER_X_MM - half_inside
        right_inside = SLOT_CENTER_X_MM + half_inside
        left_outer = left_inside - RAIL_SIDE_WALL_MM
        right_outer = right_inside + RAIL_SIDE_WALL_MM
        left_opening = SLOT_CENTER_X_MM - half_opening
        right_opening = SLOT_CENTER_X_MM + half_opening

        WING_TOP_DEPTH_MM = 6.8
        WING_GROOVE_DEPTH_MM = 7.6
        WING_BOTTOM_DEPTH_MM = 9.4
        WING_GROOVE_START_X_MM = 17.1
        WING_GROOVE_END_X_MM = 29
        WING_END_X_MM = 39.5
        top = self.rail_top_mm
        lip_bottom = top - RAIL_LIP_THICKNESS_MM
        slot_floor = top - RAIL_SLOT_DEPTH_MM
        base = top - RAIL_BASE_DEPTH_MM
        wing_top = top - WING_TOP_DEPTH_MM
        wing_groove = top - WING_GROOVE_DEPTH_MM
        wing_bottom = top - WING_BOTTOM_DEPTH_MM

        # XZ rail section, from the left outside corner clockwise:
        #    +----+     +----+    top
        #    |    +--+--+    |
        #    |    |     |    |       +-- groove --+
        #    |    +-----+    +-------+__+---------+ wing
        #    +---------------+--------------------+
        #    ^ left_outer    ^ right_outer        -> +X
        # This is the exact retained 20-vertex section, not a generic rail.
        with Sketch("Dummy rail profile", plane=Plane.XZ) as sketch:
            Polygon2D([
                ("left_outer_top", (left_outer, top)),
                ("left_opening_top", (left_opening, top)),
                ("left_lip_tip", (left_opening, lip_bottom)),
                ("left_lip_root", (left_inside, lip_bottom)),
                ("slot_floor_left", (left_inside, slot_floor)),
                ("slot_floor_right", (right_inside, slot_floor)),
                ("right_lip_root", (right_inside, lip_bottom)),
                ("right_lip_tip", (right_opening, lip_bottom)),
                ("right_opening_top", (right_opening, top)),
                ("right_outer_top", (right_outer, top)),
                ("wing_start", (right_outer, wing_top)),
                ("groove_start_top", (WING_GROOVE_START_X_MM, wing_top)),
                ("groove_start_bottom", (WING_GROOVE_START_X_MM, wing_groove)),
                ("groove_end_bottom", (WING_GROOVE_END_X_MM, wing_groove)),
                ("groove_end_top", (WING_GROOVE_END_X_MM, wing_top)),
                ("wing_tip_top", (WING_END_X_MM, wing_top)),
                ("wing_tip_bottom", (WING_END_X_MM, wing_bottom)),
                ("wing_bottom_root", (right_outer, wing_bottom)),
                ("right_outer_bottom", (right_outer, base)),
                ("left_outer_bottom", (left_outer, base)),
            ])

        rail = sketch.extrude(self.profile_length_mm, dir=Direction.BOTH)
        return rail

    def _finish_edges(self, rail):
        rail = rail.fillet(
            self.SLOT_LIP_RADIUS,
            edges=Edges.from_vertices("left_outer_top", "right_outer_top"),
        )
        return rail.fillet(
            self.LOWER_RADIUS,
            edges=Edges.from_vertices("left_outer_bottom"),
        )


@component
class BenchdogClampDog:
    """Straight bench dog reference; the source head is suppressed."""

    rail_top_mm = 6.0
    profile_inside_width_mm = 12.55
    doghole_diameter_mm = 20.0
    benchdog_rail_clearance_mm = 0.5
    benchdog_along_position_mm = 19.5

    DOG_HEIGHT = 27.5

    def build(self):
        left_rail_edge = SLOT_CENTER_X_MM - self.profile_inside_width_mm / 2 - RAIL_SIDE_WALL_MM
        dog_x = left_rail_edge - self.benchdog_rail_clearance_mm - self.doghole_diameter_mm / 2
        return Cylinder(
            d=self.doghole_diameter_mm,
            h=self.DOG_HEIGHT,
            anchor=Anchor.BOTTOM,
        ).at(x=dog_x, y=self.benchdog_along_position_mm,
             z=self.rail_top_mm - RAIL_BASE_DEPTH_MM)


model = BenchdogClamp()
