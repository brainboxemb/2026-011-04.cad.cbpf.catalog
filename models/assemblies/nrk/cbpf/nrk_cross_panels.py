"""Cross panels with open recesses and cutter-clearance corners."""

from math import sqrt

from cbpf import *


def _relieved_recess_boundary(half_width, floor, opening_direction):
    """Common R7 dogbone corners with R1 tangential entry blends.

    Return the connected left-wall to right-wall boundary of the recess.
    The two relief circles are centered R7/sqrt(2) inside the theoretical
    corners. R1 blends connect each circle tangentially to the flat
    walls and floor. Only the opening direction differs between panels.

       |              |
       |              |
       (__)--------(__)
    """
    CUTTER_RADIUS_MM = 7
    BLEND_RADIUS_MM = 1
    diagonal = CUTTER_RADIUS_MM / sqrt(2)
    tangent_radius = CUTTER_RADIUS_MM + BLEND_RADIUS_MM
    vertical = (diagonal + BLEND_RADIUS_MM) / tangent_radius
    horizontal = sqrt(1 - vertical**2)
    tangent = diagonal + tangent_radius * horizontal
    arc_end = tangent - BLEND_RADIUS_MM * horizontal
    protrusion = BLEND_RADIUS_MM * (1 - vertical)
    blend_mid = tangent - BLEND_RADIUS_MM * sqrt((1 - vertical) / 2)
    blend_protrusion = BLEND_RADIUS_MM * (1 - sqrt((1 + vertical) / 2))
    sign = opening_direction
    return [
        ArcTo(
            through=(-half_width - blend_protrusion, floor + sign * blend_mid),
            end=(-half_width - protrusion, floor + sign * arc_end),
        ),
        ArcTo(
            through=(-half_width, floor),
            end=(-half_width + arc_end, floor - sign * protrusion),
        ),
        ArcTo(
            through=(-half_width + blend_mid, floor - sign * blend_protrusion),
            end=(-half_width + tangent, floor),
        ),
        LineTo(half_width - tangent, floor),
        ArcTo(
            through=(half_width - blend_mid, floor - sign * blend_protrusion),
            end=(half_width - arc_end, floor - sign * protrusion),
        ),
        ArcTo(
            through=(half_width, floor),
            end=(half_width + protrusion, floor + sign * arc_end),
        ),
        ArcTo(
            through=(half_width + blend_protrusion, floor + sign * blend_mid),
            end=(half_width, floor + sign * tangent),
        ),
    ]


def _relief_tangent_distance():
    """Distance from a theoretical corner to the flat-wall tangent."""
    diagonal = 7 / sqrt(2)
    return diagonal + sqrt(8**2 - (diagonal + 1)**2)


@component
class UpperCrossPanel:
    """Cross rail with a central projecting tab and a blind underside recess."""

    def __init__(self, width_mm=400, thickness_mm=12):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = self._build_outline()
        return self._cut_underside_recess(body)

    def _build_outline(self):
        FRONT_MM = -25
        SHOULDER_DEPTH_MM = 28
        TAB_HALF_WIDTH_MM = 113
        TAB_EXTENSION_MM = 22
        shoulder_width = self.width_mm / 2 - TAB_HALF_WIDTH_MM
        profile = Path2D([
            Start(-self.width_mm / 2, FRONT_MM, radius=1),
            Right(self.width_mm),
            Up(SHOULDER_DEPTH_MM, radius=1),
            Left(shoulder_width, radius=1),
            Up(TAB_EXTENSION_MM, radius=7),
            Left(2 * TAB_HALF_WIDTH_MM, radius=1),
            Down(TAB_EXTENSION_MM, radius=1),
            Left(shoulder_width, radius=7),
            Close(radius=1),
        ])
        return profile.extrude(self.thickness_mm, dir=Direction.BOTH)

    def _cut_underside_recess(self, body):
        HALF_RECESS_MM = 96.5
        FLOOR_Y_MM = -13
        OPEN_END_Y_MM = 26
        DEPTH_MM = 4
        profile = Path2D([
            Start(-HALF_RECESS_MM, OPEN_END_Y_MM),
            LineTo(-HALF_RECESS_MM, FLOOR_Y_MM + _relief_tangent_distance()),
            *_relieved_recess_boundary(HALF_RECESS_MM, FLOOR_Y_MM, 1),
            LineTo(HALF_RECESS_MM, OPEN_END_Y_MM),
            Close(),
        ])
        recess = profile.extrude(DEPTH_MM + 1).move(
            z=-self.thickness_mm / 2 - 1
        )
        return body - recess


@component
class LowerCrossPanel:
    """U-shaped cross panel with a relieved opening and two fixing slots."""

    def __init__(self, width_mm=400, thickness_mm=12):
        self.width_mm = width_mm
        self.thickness_mm = thickness_mm

    def build(self):
        body = self._build_outline()
        return self._cut_fixing_slots(body)

    def _build_outline(self):
        DEPTH_MM = 185.5
        HALF_RECESS_MM = 98
        RECESS_DEPTH_MM = 133.5
        front = -DEPTH_MM / 2
        floor = front + RECESS_DEPTH_MM
        profile = Path2D([
            Start(-self.width_mm / 2, front, radius=1),
            LineTo(-HALF_RECESS_MM, front),
            LineTo(-HALF_RECESS_MM, floor - _relief_tangent_distance(), radius=1),
            *_relieved_recess_boundary(HALF_RECESS_MM, floor, -1),
            LineTo(HALF_RECESS_MM, front),
            LineTo(self.width_mm / 2, front, radius=1),
            Up(DEPTH_MM, radius=1),
            Left(self.width_mm, radius=1),
            Close(radius=1),
        ])
        return profile.extrude(self.thickness_mm, dir=Direction.BOTH)

    def _cut_fixing_slots(self, body):
        # Keep the cap centers 71 and 19 mm from the right stock edge.
        right_edge = self.width_mm / 2
        with Sketch("Fixing slot", plane=body.face(Faces.TOP)) as sketch:
            SlotCenterToCenter2D(
                (right_edge - 71, -61.5), (right_edge - 19, -61.5), 8
            )
        cut = sketch.extrude(through_all=True)
        body = body - cut
        return body.linear_pattern(cut, count=2, spacing=75, direction=Axis.Y)
