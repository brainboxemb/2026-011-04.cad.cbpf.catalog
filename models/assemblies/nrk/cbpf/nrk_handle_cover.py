"""Thin cover insert of the right-hand handle group."""

from math import sqrt

from cbpf import *


@component
class RightCoverInsert:
    def __init__(self, width_mm=105.1, length_mm=138.5, thickness_mm=2):
        self.width_mm = width_mm
        self.length_mm = length_mm
        self.thickness_mm = thickness_mm

    def build(self):
        # Central extension with a 30-degree related setback.
        # Two semicircular cutter clearances at the shoulder roots.
        SETBACK_MM = 5 * sqrt(3)
        END_MARGIN_MM = 9.75
        RELIEF_RADIUS_MM = 2.6
        left = -self.width_mm / 2
        right = self.width_mm / 2
        shoulder = right - SETBACK_MM
        bottom = -self.length_mm / 2
        top = self.length_mm / 2
        lower = bottom + END_MARGIN_MM
        upper = top - END_MARGIN_MM
        profile = Path2D([
            Start(left, bottom, radius=1),
            LineTo(shoulder, bottom),
            LineTo(shoulder, lower - 2 * RELIEF_RADIUS_MM, radius=1),
            ArcTo(through=(shoulder - RELIEF_RADIUS_MM, lower - RELIEF_RADIUS_MM),
                  end=(shoulder, lower)),
            LineTo(right, lower),
            LineTo(right, upper, radius=1),
            LineTo(shoulder, upper, radius=1),
            ArcTo(through=(shoulder - RELIEF_RADIUS_MM, upper + RELIEF_RADIUS_MM),
                  end=(shoulder, upper + 2 * RELIEF_RADIUS_MM)),
            LineTo(shoulder, top),
            LineTo(left, top, radius=1),
            Close(radius=1),
        ])
        return profile.extrude(self.thickness_mm, dir=Direction.BOTH)
