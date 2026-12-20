"""Open-frame corner gauge for the MFT underside insert."""

from cbpf import *


@component
class MFTFixingGauge:
    """One printable body; opposite hands cover all four corners."""

    hand = 1
    side_offset_mm = 52
    end_offset_mm = 136
    corner_cut_mm = 30
    plate_mm = 2
    wall_mm = 2
    lip_height_mm = 8
    test_hole_mm = 8.5
    station_margin_mm = 20
    window_margin_mm = 10
    window_start_mm = 40
    pad_length_mm = 24
    cross_span_mm = 24
    cross_slot_mm = 2

    def build(self):
        width = self.side_offset_mm + self.station_margin_mm
        length = self.end_offset_mm + self.station_margin_mm
        body = self._plate(width, length)
        body = self._locating_lips(body, width, length)
        body = self._open_window(body, width)
        return self._viewing_cross(body)

    def _plate(self, width, length):
        t = self.wall_mm
        start = self.corner_cut_mm + t
        points = [(-t, start), (start, -t), (width, -t),
                  (width, length), (-t, length)]
        points = [(self.hand * x, y) for x, y in points]
        if self.hand < 0:
            points.reverse()
        with Sketch("Gauge frame", plane=Plane.XY) as plate:
            Polygon2D(points)
        return plate.extrude(self.plate_mm)

    def _locating_lips(self, body, width, length):
        t = self.wall_mm
        start = self.corner_cut_mm + t
        # The two separated side pads locate the same straight board edge.
        for center in (start + self.pad_length_mm/2,
                       length - self.pad_length_mm/2):
            pad = Box(t, self.pad_length_mm, self.lip_height_mm,
                      anchor=BOTTOM).move(
                x=-self.hand*t/2, y=center, z=self.plate_mm,
            )
            body = body + pad
        end = Box(width-start, t, self.lip_height_mm, anchor=BOTTOM).move(
            x=self.hand*(width+start)/2, y=-t/2, z=self.plate_mm,
        )
        return body + end

    def _open_window(self, body, width):
        # Keep a continuous frame and a solid bridge around the M8 station.
        end = self.end_offset_mm - self.cross_span_mm/2 - self.window_margin_mm
        window = Box(width-2*self.window_margin_mm,
                     end-self.window_start_mm, self.plate_mm+2).move(
            x=self.hand*width/2, y=(end+self.window_start_mm)/2,
            z=self.plate_mm/2,
        )
        return body - window

    def _viewing_cross(self, body):
        # The four surviving circular arcs retain the screw-centering profile.
        x = self.hand*self.side_offset_mm
        y = self.end_offset_mm
        body = body + Hole(d=self.test_hole_mm, through_all=True,
                           direction=Axis.Z).at(x, y, 0)
        across = Box(self.cross_span_mm, self.cross_slot_mm,
                     self.plate_mm+2).move(x=x, y=y, z=self.plate_mm/2)
        along = Box(self.cross_slot_mm, self.cross_span_mm,
                    self.plate_mm+2).move(x=x, y=y, z=self.plate_mm/2)
        return (body - across) - along
