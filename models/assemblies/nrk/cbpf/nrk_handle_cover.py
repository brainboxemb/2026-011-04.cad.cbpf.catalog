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
