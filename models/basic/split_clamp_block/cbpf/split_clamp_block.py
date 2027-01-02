"""Split clamp block with a raised top pad and side grips."""

from cbpf import *


@component
class SplitClampBlock:
    """Rounded split block with raised grips and recessed housing seams."""

    width_mm = 140
    height_mm = 140
    corner_radius_mm = 20
    bore_diameter_mm = 90
    split_width_mm = 8
    depth_mm = 100

    pad_length_mm = 48
    pad_width_mm = 16
    pad_height_mm = 2

    rib_diameter_mm = 4
    rib_length_mm = 40
    lower_rib_from_top_mm = 62
    rib_count = 3
    rib_pitch_mm = 10  # Provisional until the remaining dimensions are supplied.

    front_hole_diameter_mm = 12
    front_hole_pitch_mm = 100
    front_hole_depth_mm = 3

    groove_span_mm = 56
    groove_line_width_mm = 1
    groove_bottom_from_top_mm = 70
    groove_depth_mm = 3
    groove_corner_radius_mm = 8

    end_fillet_mm = 8
    split_fillet_mm = 2
    bore_fillet_mm = 2
    pad_fillet_mm = 1.5
    rib_fillet_mm = 1.99
    hole_fillet_mm = 1
    groove_fillet_mm = 1

    def build(self):
        """Build the block, raised details, holes and housing seams."""
        base = self._build_block()
        body = base + self._build_top_pad()
        body = body + self._build_side_ribs()
        front_holes = self._build_front_holes(base)
        body = body - front_holes
        body = body.mirror(Plane.XZ, source=front_holes)
        body = body - self._build_side_groove()
        wrap_groove = self._build_wrap_groove()
        body = body - wrap_groove
        body = body.mirror(Plane.XZ, source=wrap_groove)
        body = self._finish_edges(body)
        return body.with_appearance("#A0A8AC")

    def _build_block(self):
        """Draw the complete front profile without trimming individual curves."""
        with Sketch("Open clamp profile", plane=Plane.XZ) as profile:
            RoundedRectangle2D(
                self.width_mm, self.height_mm, radius=self.corner_radius_mm,
            ).move(y=half(self.height_mm))
            Circle2D(d=self.bore_diameter_mm).move(y=half(self.height_mm))
            Rectangle2D(self.split_width_mm, half(self.height_mm)).move(
                y=half(half(self.height_mm)),
            )
        return profile.extrude(
            self.depth_mm, dir=Direction.BOTH, profiles=[(55, 70)],
        )

    def _build_top_pad(self):
        """Raise the centered slot-shaped pad on the top surface."""
        with Sketch("Top pad", plane=Plane.XY, offset=self.height_mm) as pad:
            SlotCenterPoint2D(
                (0, 0), (half(self.pad_length_mm - self.pad_width_mm), 0),
                self.pad_width_mm,
            )
        return pad.extrude(self.pad_height_mm)

    def _build_side_ribs(self):
        """Pattern one half-embedded circle and extrude the complete row."""
        lower_z = self.height_mm - self.lower_rib_from_top_mm
        with Sketch("Side ribs", plane=Plane.XZ) as ribs:
            seed = Circle2D(d=self.rib_diameter_mm).move(
                x=-half(self.width_mm), y=lower_z,
            )
            ribs.linear_pattern(
                seed,
                count=self.rib_count,
                spacing=self.rib_pitch_mm,
                direction=Axis.Y,
            )
        return ribs.extrude(self.rib_length_mm, dir=Direction.BOTH)

    def _build_front_holes(self, base):
        """Pattern the lower-left hole on the original front cap."""
        with Sketch("Front holes", plane=base.front) as holes:
            seed = Circle2D(d=self.front_hole_diameter_mm).move(
                x=-half(self.front_hole_pitch_mm),
                y=half(self.height_mm - self.front_hole_pitch_mm),
            )
            holes.rectangular_pattern(
                seed,
                count=(2, 2),
                spacing=self.front_hole_pitch_mm,
            )
        return holes.extrude(self.front_hole_depth_mm, dir=Direction.NEGATIVE)

    def _build_side_groove(self):
        """Cut the U-shaped seam around the three grip ribs."""
        bottom = self.height_mm - self.groove_bottom_from_top_mm
        top = self.height_mm + self.corner_radius_mm
        span = self.groove_span_mm
        line = self.groove_line_width_mm
        radius = self.groove_corner_radius_mm
        # The YZ sketch is on the original left wall, before the ribs.
        with Sketch("Grip seam", plane=Plane.YZ, offset=-half(self.width_mm)) as seam:
            Path2D([
                Start(-half(span), bottom, radius=radius),
                Right(span, name="outer_bottom"),
                Up(top - bottom, radius=radius),
                Left(span),
                Close(),
            ])
            Path2D([
                Start(-half(span) + line, bottom + line, radius=radius - line),
                Right(span - 2 * line, name="inner_bottom"),
                Up(top - bottom - 2 * line, radius=radius - line),
                Left(span - 2 * line),
                Close(),
            ])
        return seam.extrude(self.groove_depth_mm, profiles=[(0, 70.5)])

    def _build_wrap_groove(self):
        """Continue one seam over the top and down the opposite side."""
        margin = self.corner_radius_mm
        outside = half(self.width_mm) + margin
        inside = half(self.width_mm) - self.groove_depth_mm
        upper = self.height_mm - self.groove_depth_mm
        radius = self.corner_radius_mm - self.groove_depth_mm
        left_start = (self.height_mm - self.groove_bottom_from_top_mm
                      + self.groove_corner_radius_mm)
        # Start at the outside edge of the side groove, then cut inward
        # by its width. The inner top corners follow the housing radius.
        start = Plane.XZ.move(y=half(self.groove_span_mm))
        with Sketch("Wrap seam", plane=Plane.XZ) as seam:
            Path2D([
                Start(-outside, left_start),
                Right(outside - inside),
                Up(upper - left_start),
                Right(2 * inside, radius=radius, name="inner_top"),
                Down(upper + margin, radius=radius),
                Right(outside - inside),
                Up(self.height_mm + 2 * margin),
                Left(2 * outside),
                Close(),
            ])
        return seam.extrude(self.groove_line_width_mm, from_object=start)


    def _finish_edges(self, body):
        """Round the exposed edges in the tutorial's finishing order."""
        # Pick the outer perimeter only; the bore, slit and holes have
        # their own smaller radii.
        body = body.fillet(
            self.end_fillet_mm,
            edges=[(0, -50, 140), (0, 50, 140)],
            tangent_chain=True,
        )
        body = body.fillet(
            self.split_fillet_mm,
            edges=[(-4, 0, 0), (4, 0, 0)],
            tangent_chain=True,
        )
        body = body.fillet(
            self.bore_fillet_mm,
            edges=[(45, -50, 70), (45, 50, 70)],
            tangent_chain=True,
        )
        body = body.fillet(
            self.pad_fillet_mm,
            edges=[(0, -8, 142)],
            tangent_chain=True,
        )
        body = body.fillet(
            self.rib_fillet_mm,
            edges=[
                (-72, -20, 78), (-72, 20, 78),
                (-72, -20, 88), (-72, 20, 88),
                (-72, -20, 98), (-72, 20, 98),
            ],
        )
        body = body.fillet(
            self.hole_fillet_mm,
            edges=[
                (-44, -50, 20), (56, -50, 20),
                (-44, -50, 120), (56, -50, 120),
                (-44, 50, 20), (56, 50, 20),
                (-44, 50, 120), (56, 50, 120),
            ],
        )
        return body.fillet(
            self.groove_fillet_mm,
            edges=[(-70, 0, 70), (-70, 0, 71)],
            tangent_chain=True,
        )
