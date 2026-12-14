"""Inclined handle cover inserts and the stepped left cover."""

from math import sqrt

from cbpf import *


def _cover_outline(width_mm, length_mm, end_margin_mm):
    # The 30-degree related setback is shared by the two source parts.
    setback = 5 * sqrt(3)
    relief_radius = 2.6
    left = -width_mm / 2
    right = width_mm / 2
    shoulder = right - setback
    bottom = -length_mm / 2
    top = length_mm / 2
    lower = bottom + end_margin_mm
    upper = top - end_margin_mm
    return Path2D([
        Start(left, bottom, radius=1),
        LineTo(shoulder, bottom),
        LineTo(shoulder, lower - 2 * relief_radius, radius=1),
        ArcTo(through=(shoulder - relief_radius, lower - relief_radius),
              end=(shoulder, lower)),
        LineTo(right, lower),
        LineTo(right, upper, radius=1),
        LineTo(shoulder, upper, radius=1),
        ArcTo(through=(shoulder - relief_radius, upper + relief_radius),
              end=(shoulder, upper + 2 * relief_radius)),
        LineTo(shoulder, top),
        LineTo(left, top, radius=1),
        Close(radius=1),
    ])


@component
class RightCoverInsert:
    def __init__(self, width_mm=105.1, length_mm=138.5, thickness_mm=2):
        self.width_mm = width_mm
        self.length_mm = length_mm
        self.thickness_mm = thickness_mm

    def build(self):
        return _cover_outline(self.width_mm, self.length_mm, 9.75).extrude(
            self.thickness_mm, dir=Direction.BOTH
        )


@component
class LeftSteppedCover:
    def __init__(self, width_mm=105.1, length_mm=138.5, thickness_mm=12):
        self.width_mm = width_mm
        self.length_mm = length_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = _cover_outline(self.width_mm, self.length_mm, 9.35).extrude(
            self.thickness_mm, dir=Direction.BOTH
        )
        right = self.width_mm / 2
        shoulder = right - 5 * sqrt(3)
        intermediate = right - 2 * sqrt(3)
        # Machine two underside steps in the projecting lip.
        # The top 4 mm keeps the full lip; the next 2 mm is narrower.
        lower_depth = self.thickness_mm - 6
        lower = Box(right - shoulder + 1, self.length_mm + 2,
                    lower_depth + 1).move(
            x=(right + shoulder + 1) / 2,
            z=-self.thickness_mm / 2 + (lower_depth - 1) / 2,
        )
        body = body - lower
        upper = Box(right - intermediate + 1, self.length_mm + 2,
                    self.thickness_mm - 4 + 1).move(
            x=(right + intermediate + 1) / 2,
            z=-self.thickness_mm / 2 + (self.thickness_mm - 5) / 2,
        )
        return (body - upper).mirror(Plane.YZ)


@component
class RightRecessedCover:
    """Right handle cover with a three-level connector recess."""

    def __init__(self, width_mm=105.1, length_mm=138.5, thickness_mm=12):
        self.width_mm = width_mm
        self.length_mm = length_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = self._outline().extrude(self.thickness_mm, dir=Direction.BOTH)
        body = self._cut_lip_rebates(body)
        return self._cut_connector_recess(body)

    def _outline(self):
        # The shoulder reliefs enter the tab, unlike the thin cover insert.
        left = -self.width_mm / 2
        right = self.width_mm / 2
        shoulder = right - 5 * sqrt(3)
        bottom = -self.length_mm / 2
        top = self.length_mm / 2
        lower = bottom + 9.75
        upper = top - 9.75
        r = 2.6
        return Path2D([
            Start(left, bottom, radius=1),
            LineTo(shoulder, bottom),
            LineTo(shoulder, lower, radius=1),
            ArcTo(through=(shoulder + r, lower + r), end=(shoulder + 2*r, lower)),
            LineTo(right, lower),
            LineTo(right, upper, radius=1),
            LineTo(shoulder + 2*r, upper, radius=1),
            ArcTo(through=(shoulder + r, upper - r), end=(shoulder, upper)),
            LineTo(shoulder, top),
            LineTo(left, top, radius=1),
            Close(radius=1),
        ])

    def _cut_lip_rebates(self, body):
        right = self.width_mm / 2
        shoulder = right - 5 * sqrt(3)
        intermediate = right - 2 * sqrt(3)
        lower_depth = self.thickness_mm - 4
        lower = Box(right - shoulder + 1, self.length_mm + 2,
                    lower_depth + 1).move(
            x=(right + shoulder + 1) / 2,
            z=-self.thickness_mm / 2 + (lower_depth - 1) / 2,
        )
        body = body - lower
        outer_depth = self.thickness_mm - 2
        outer = Box(right - intermediate + 1, self.length_mm + 2,
                    outer_depth + 1).move(
            x=(right + intermediate + 1) / 2,
            z=-self.thickness_mm / 2 + (outer_depth - 1) / 2,
        )
        return body - outer

    def _cut_connector_recess(self, body):
        # The inside pocket is 43 x 89 mm (R3) for the first 3 mm.
        center_x = self.width_mm / 2 - 5 * sqrt(3) - 23.5
        inside = RoundedRectangle2D(43, 89, radius=3).extrude(4).move(
            x=center_x, z=-self.thickness_mm / 2 - 1
        )
        body = body - inside
        # The middle section has a wider central span and narrow end ears.
        middle = self._middle_recess().extrude(self.thickness_mm - 5).move(
            x=center_x, z=-self.thickness_mm / 2 + 3
        )
        body = body - middle
        # The outer 2 mm has a 27 x 73 mm rounded opening.
        outer = RoundedRectangle2D(27, 73, radius=2.6).extrude(3).move(
            x=center_x, z=self.thickness_mm / 2 - 2
        )
        return body - outer

    def _middle_recess(self):
        half_width = 37 / 2
        half_length = 83 / 2
        shoulder_offset = 5.761522369
        inner = half_width - shoulder_offset
        shoulder = half_length - shoulder_offset
        return Path2D([
            Start(-half_width, -shoulder, radius=3),
            LineTo(-inner, -shoulder),
            LineTo(-inner, -half_length),
            LineTo(inner, -half_length, radius=3),
            LineTo(inner, -shoulder, radius=3),
            LineTo(half_width, -shoulder),
            LineTo(half_width, shoulder, radius=3),
            LineTo(inner, shoulder, radius=3),
            LineTo(inner, half_length),
            LineTo(-inner, half_length, radius=3),
            LineTo(-inner, shoulder, radius=3),
            LineTo(-half_width, shoulder),
            Close(radius=3),
        ])
