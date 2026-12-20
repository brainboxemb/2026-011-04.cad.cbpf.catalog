"""Thin corner-referenced gauge for the measured MFT underside insert."""

from cbpf import Axis, BOTTOM, Box, Hole, Plane, Polygon2D, Sketch, component


@component
class MFTFixingGauge:
    """One printable body; opposite hands cover all four corners by rotation."""

    hand = 1
    side_offset_mm = 52
    end_offset_mm = 136
    corner_cut_mm = 30
    plate_mm = 2
    wall_mm = 2
    lip_height_mm = 8
    test_hole_mm = 8.5
    grid_pitch_mm = 10
    witness_hole_mm = 2

    def build(self):
        # The virtual uncut board corner is XY=(0, 0). The board rests
        # on Z=2; the inside faces of the lips locate its straight edges.
        # Leave the diagonal corner open so the straight edges establish
        # the datum even if the actual corner cut varies slightly.
        w = self.side_offset_mm + 2 * self.grid_pitch_mm
        l = self.end_offset_mm + 2 * self.grid_pitch_mm
        t = self.wall_mm
        start = self.corner_cut_mm + t
        points = [(-t, start), (start, -t), (w, -t), (w, l), (-t, l)]
        points = [(self.hand * x, y) for x, y in points]
        if self.hand < 0:
            points.reverse()
        with Sketch("Gauge plate", plane=Plane.XY) as plate:
            Polygon2D(points)
        body = plate.extrude(self.plate_mm)
        side = Box(t, l-start, self.lip_height_mm, anchor=BOTTOM).move(
            x=-self.hand*t/2, y=(l+start)/2, z=self.plate_mm,
        )
        end = Box(w-start, t, self.lip_height_mm, anchor=BOTTOM).move(
            x=self.hand*(w+start)/2, y=-t/2, z=self.plate_mm,
        )
        body = body + side + end

        # A clearance hole checks the M8 screw; the eight witness holes
        # provide a centimeter grid around the theoretical insert center.
        x = self.hand * self.side_offset_mm
        y = self.end_offset_mm
        witness = Hole(d=self.witness_hole_mm, through_all=True,
                       direction=Axis.Z).at(
            x-self.grid_pitch_mm, y-self.grid_pitch_mm, 0,
        )
        body = body + witness
        body = body.rectangular_pattern(
            witness, count=(3, 3), spacing=self.grid_pitch_mm,
            suppress=[(1, 1)],
        )
        return body + Hole(d=self.test_hole_mm, through_all=True,
                           direction=Axis.Z).at(x, y, 0)
