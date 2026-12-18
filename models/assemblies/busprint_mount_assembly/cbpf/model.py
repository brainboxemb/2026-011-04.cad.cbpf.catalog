"""Installed BusPrint Mount, including the original reference envelopes."""
from cbpf import *
import busprint_dimensions as dimensions
from busprint_mount import BusPrintBase
from busprint_clamp import BusPrintLeftClamp, BusPrintRightClamp


@component
class BusPrintPCBReference:
    length_mm = dimensions.PCB_LENGTH_MM
    width_mm = dimensions.PCB_WIDTH_MM
    thickness_mm = dimensions.PCB_THICKNESS_MM

    def build(self):
        # The supplied source models a solid PCB without drilled holes.
        return Box(self.length_mm, self.width_mm, self.thickness_mm,
                   anchor=Anchor.BOTTOM)


@component
class BusPrintRJ45Reference:
    length_mm = dimensions.RJ45_LENGTH_MM
    width_mm = dimensions.RJ45_WIDTH_MM
    height_mm = 13

    def build(self):
        return Box(self.length_mm, self.width_mm, self.height_mm,
                   anchor=Anchor.TOP)


@component
class BusPrintWoodReference:
    length_mm = 104
    width_mm = 55
    thickness_mm = 12
    rj45_length_mm = dimensions.RJ45_LENGTH_MM
    rj45_width_mm = dimensions.RJ45_WIDTH_MM
    rj45_gap_mm = dimensions.RJ45_GAP_MM
    rj45_y_offset_mm = dimensions.RJ45_Y_OFFSET_MM

    def build(self):
        body = Box(self.length_mm, self.width_mm, self.thickness_mm,
                   anchor=Anchor.TOP)
        # Match the source: the local cut starts 1 mm below the board
        # midplane. At 12 mm board thickness this gives 7 mm deep recesses.
        with Sketch("Connector recesses", plane=body.face(Faces.TOP)) as sketch:
            recess = Rectangle2D(self.rj45_length_mm, self.rj45_width_mm).move(
                x=(self.rj45_gap_mm + self.rj45_length_mm) / 2,
                y=self.rj45_y_offset_mm,
            )
            sketch.mirror(recess, Axis.Y)
        return body - sketch.extrude(self.thickness_mm / 2 + 1,
                                     dir=Direction.NEGATIVE)


@component
class BusPrintScrewReference:
    length_mm = 20
    diameter_mm = 3.2
    head_diameter_mm = 6.5
    head_height_mm = 2.5

    def build(self):
        # Head underside is the local Z=0 datum. Thread details omitted,
        # exactly as in the supplied OpenSCAD reference.
        shaft = Cylinder(d=self.diameter_mm, h=self.length_mm,
                         anchor=Anchor.TOP)
        return shaft + Cylinder(d=self.head_diameter_mm, h=self.head_height_mm,
                                anchor=Anchor.BOTTOM)


@component
class BusPrintWasherReference:
    diameter_mm = 8
    height_mm = 1

    def build(self):
        # Preserve the source's solid washer envelope for comparison.
        return Cylinder(d=self.diameter_mm, h=self.height_mm, anchor=Anchor.BOTTOM)


@assembly
class BusPrintMountAssembly:
    """Place the three printable parts and original non-printing references."""
    pcb_length_mm = dimensions.PCB_LENGTH_MM
    pcb_width_mm = dimensions.PCB_WIDTH_MM
    pcb_thickness_mm = dimensions.PCB_THICKNESS_MM
    base_thickness_mm = dimensions.BASE_THICKNESS_MM
    spacer_height_mm = dimensions.SPACER_HEIGHT_MM
    end_extension_mm = dimensions.END_EXTENSION_MM
    pcb_hole_inset_mm = dimensions.PCB_HOLE_INSET_MM
    hole_y_offset_mm = dimensions.HOLE_Y_OFFSET_MM
    outer_hole_offset_mm = dimensions.OUTER_HOLE_OFFSET_MM
    outer_hole_pitch_mm = dimensions.OUTER_HOLE_PITCH_MM
    inner_boss_diameter_mm = dimensions.INNER_BOSS_DIAMETER_MM
    outer_boss_diameter_mm = dimensions.OUTER_BOSS_DIAMETER_MM
    mounting_bore_mm = dimensions.MOUNTING_BORE_MM
    rj45_length_mm = dimensions.RJ45_LENGTH_MM
    rj45_width_mm = dimensions.RJ45_WIDTH_MM
    rj45_gap_mm = dimensions.RJ45_GAP_MM
    rj45_y_offset_mm = dimensions.RJ45_Y_OFFSET_MM
    notch_width_mm = 20
    notch_depth_mm = 14
    top_thickness_mm = 5.35
    side_wall_mm = 3
    clearance_mm = 0.3
    ear_diameter_mm = 10
    pcb_overlap_mm = 10
    clamp_bore_mm = 3.5
    label_size_mm = 5
    engraving_depth_mm = 0.6
    rj45_height_mm = 13
    wood_thickness_mm = 12
    wood_length_extra_mm = 40
    wood_width_extra_mm = 30
    screw_length_mm = 20
    screw_diameter_mm = 3.2
    screw_head_diameter_mm = 6.5
    screw_head_height_mm = 2.5
    washer_diameter_mm = 8
    washer_height_mm = 1

    @property
    def _pcb_z(self):
        return self.base_thickness_mm + self.spacer_height_mm

    @property
    def _clamp_top(self):
        return self._pcb_z + self.pcb_thickness_mm + self.top_thickness_mm

    def build(self):
        # The wood top is Z=0; the PCB sits on the six spacer stations.
        self._wood()
        self._mount()
        self._electronics()
        self._fasteners()

    def _wood(self):
        BusPrintWoodReference.with_appearance("#A0522D")(
            name="Wood reference",
            length_mm=self.pcb_length_mm + self.wood_length_extra_mm,
            width_mm=self.pcb_width_mm + self.wood_width_extra_mm,
            thickness_mm=self.wood_thickness_mm,
            rj45_length_mm=self.rj45_length_mm,
            rj45_width_mm=self.rj45_width_mm,
            rj45_gap_mm=self.rj45_gap_mm,
            rj45_y_offset_mm=self.rj45_y_offset_mm,
        ).at()

    def _mount(self):
        BusPrintBase.with_appearance("#1E90FF")(
            name="Base",
            pcb_length_mm=self.pcb_length_mm,
            pcb_width_mm=self.pcb_width_mm,
            base_thickness_mm=self.base_thickness_mm,
            spacer_height_mm=self.spacer_height_mm,
            end_extension_mm=self.end_extension_mm,
            pcb_hole_inset_mm=self.pcb_hole_inset_mm,
            hole_y_offset_mm=self.hole_y_offset_mm,
            outer_hole_offset_mm=self.outer_hole_offset_mm,
            outer_hole_pitch_mm=self.outer_hole_pitch_mm,
            inner_boss_diameter_mm=self.inner_boss_diameter_mm,
            outer_boss_diameter_mm=self.outer_boss_diameter_mm,
            mounting_bore_mm=self.mounting_bore_mm,
            rj45_length_mm=self.rj45_length_mm,
            rj45_width_mm=self.rj45_width_mm,
            rj45_gap_mm=self.rj45_gap_mm,
            rj45_y_offset_mm=self.rj45_y_offset_mm,
            notch_width_mm=self.notch_width_mm,
            notch_depth_mm=self.notch_depth_mm,
        ).at()

        # Both clamps use the same local mounting interface.
        clamp_dimensions = dict(
            pcb_width_mm=self.pcb_width_mm,
            pcb_thickness_mm=self.pcb_thickness_mm,
            base_thickness_mm=self.base_thickness_mm,
            spacer_height_mm=self.spacer_height_mm,
            top_thickness_mm=self.top_thickness_mm,
            end_extension_mm=self.end_extension_mm,
            side_wall_mm=self.side_wall_mm,
            pcb_hole_inset_mm=self.pcb_hole_inset_mm,
            hole_y_offset_mm=self.hole_y_offset_mm,
            outer_hole_offset_mm=self.outer_hole_offset_mm,
            outer_hole_pitch_mm=self.outer_hole_pitch_mm,
            outer_boss_diameter_mm=self.outer_boss_diameter_mm,
            clearance_mm=self.clearance_mm,
            ear_diameter_mm=self.ear_diameter_mm,
            pcb_overlap_mm=self.pcb_overlap_mm,
            clamp_bore_mm=self.clamp_bore_mm,
            label_size_mm=self.label_size_mm,
            engraving_depth_mm=self.engraving_depth_mm,
        )
        BusPrintLeftClamp.with_appearance("#FFA500")(
            name="Left clamp", **clamp_dimensions,
        ).at(x=-self.pcb_length_mm / 2)
        BusPrintRightClamp.with_appearance("#FFA500")(
            name="Right clamp", **clamp_dimensions,
        ).at(x=self.pcb_length_mm / 2)

    def _electronics(self):
        BusPrintPCBReference.with_appearance("#228B22")(
            name="PCB reference",
            length_mm=self.pcb_length_mm, width_mm=self.pcb_width_mm,
            thickness_mm=self.pcb_thickness_mm,
        ).at(z=self._pcb_z)

        connector = BusPrintRJ45Reference.with_appearance("#C0C0C0")
        center = (self.rj45_gap_mm + self.rj45_length_mm) / 2
        for sign, side in ((-1, "Left"), (1, "Right")):
            connector.instance(
                name=f"{side} RJ45 reference",
                length_mm=self.rj45_length_mm, width_mm=self.rj45_width_mm,
                height_mm=self.rj45_height_mm,
            ).at(x=sign * center, y=self.rj45_y_offset_mm, z=self._pcb_z)

    def _fasteners(self):
        # Six occurrences of each reference definition, in the actual
        # mounting locations. No hardware is part of the printable output.
        screw = BusPrintScrewReference.with_appearance("#C0C0C0")
        washer = BusPrintWasherReference.with_appearance("#696969")
        inner_x = self.pcb_length_mm / 2 - self.pcb_hole_inset_mm
        outer_x = self.pcb_length_mm / 2 + self.outer_hole_offset_mm
        for sign, side in ((-1, "Left"), (1, "Right")):
            for station, x, y in (
                ("PCB", sign * inner_x, self.hole_y_offset_mm),
                ("Front", sign * outer_x, -self.outer_hole_pitch_mm / 2),
                ("Back", sign * outer_x, self.outer_hole_pitch_mm / 2),
            ):
                label = f"{side} {station}"
                washer.instance(
                    name=f"{label} washer",
                    diameter_mm=self.washer_diameter_mm, height_mm=self.washer_height_mm,
                ).at(x=x, y=y, z=self._clamp_top)
                screw.instance(
                    name=f"{label} screw",
                    length_mm=self.screw_length_mm, diameter_mm=self.screw_diameter_mm,
                    head_diameter_mm=self.screw_head_diameter_mm,
                    head_height_mm=self.screw_head_height_mm,
                ).at(x=x, y=y, z=self._clamp_top + self.washer_height_mm)


installed = BusPrintMountAssembly()

# The original exploded mode lifts the parts by 12.5, 37.5 and 62.5 mm.
# Hardware uses the same fixed presentation offsets as the source.
moves = [
    (installed.child("Base"), (0, 0, 12.5)),
    (installed.child("PCB reference"), (0, 0, 37.5)),
    (installed.child("Left RJ45 reference"), (0, 0, 37.5)),
    (installed.child("Right RJ45 reference"), (0, 0, 37.5)),
    (installed.child("Left clamp"), (0, 0, 62.5)),
    (installed.child("Right clamp"), (0, 0, 62.5)),
]
for side in ("Left", "Right"):
    for station in ("PCB", "Front", "Back"):
        moves.append((installed.child(f"{side} {station} washer"), (0, 0, 100)))
        moves.append((installed.child(f"{side} {station} screw"), (0, 0, 150)))
installed.with_exploded_view("Exploded", moves=moves)
model = installed.show_assembled()
