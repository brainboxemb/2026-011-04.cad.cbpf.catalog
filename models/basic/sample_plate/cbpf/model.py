"""Sample plate: three sketches, a mounting-hole pattern and a drawing."""
from cbpf import *

CORNER_RADIUS_MM = 6
MOUNT_HOLE_D_MM = 8
MOUNT_HOLE_EDGE_OFFSET_MM = 12
BOSS_D_MM = 24
BOSS_HEIGHT_MM = 14
BORE_D_MM = 12


@component
class SamplePlate:
    """Rounded plate with two mounting holes and a bored central boss."""

    width_mm = 80
    depth_mm = 50
    thickness_mm = 8

    def build(self):
        plate = self._build_base()
        plate = self._cut_mounting_holes(plate)
        plate = self._add_boss(plate)
        return self._cut_bore(plate)

    def _build_base(self):
        with Sketch("Base") as base:
            Rectangle2D(self.width_mm, self.depth_mm)
        plate = base.extrude(self.thickness_mm)
        plate = plate.fillet(CORNER_RADIUS_MM, edges=Edges.VERTICAL)
        return plate

    def _cut_mounting_holes(self, plate):
        # Mounting holes are 12 mm from the two X ends.
        #    +---------------------------+
        #    |  o          O          o  |  Y=0
        #    +---------------------------+  -> X
        #       <------ hole pitch --->
        hole_pitch = self.width_mm - 2 * MOUNT_HOLE_EDGE_OFFSET_MM
        with Sketch("Holes", plane=plate.face(Faces.TOP)) as holes:
            Circle2D(d=MOUNT_HOLE_D_MM).move(x=-half(hole_pitch))
        source_cut = holes.extrude(through_all=True)
        plate = plate - source_cut
        plate = plate.rectangular_pattern(
            source_cut, count=(2, 1), spacing=(hole_pitch, 1),
        )
        return plate

    def _add_boss(self, plate):
        plate = plate + Cylinder(
            d=BOSS_D_MM, h=BOSS_HEIGHT_MM, anchor=Anchor.BOTTOM,
        ).at(z=self.thickness_mm)
        return plate

    def _cut_bore(self, plate):
        # Bore through the boss and the plate in the third sketch.
        bore_length = self.thickness_mm + BOSS_HEIGHT_MM
        with Sketch("Bore", plane=Plane.XY, offset=bore_length) as bore:
            Circle2D(d=BORE_D_MM)
        return plate - bore.extrude(-bore_length)

model = SamplePlate.instance()
model.with_drawing(name="SamplePlate")
