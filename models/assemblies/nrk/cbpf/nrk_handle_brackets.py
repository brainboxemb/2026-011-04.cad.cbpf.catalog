"""Front/rear handle brackets in common cabinet X/Z machining datums.

All four parts share the handle seating profile. The front brackets also
reach the base and carry the lower cross-member seat. The left group is
reflected in X and shifted 0.25 mm along cabinet Y in the original STEP.
The original design does not establish whether the small machining
differences are intentional; retain them.
"""

from cbpf import *


def _rear_outline():
    """Compact rear support with rounded outer corners."""
    return Path2D([
        Start(200, 302),
        LineTo(200, 114.732050808),
        ArcTo(through=(199.5, 113.866025404), end=(198.5, 113.866025404)),
        LineTo(108.279031319, 165.955125959),
        LineTo(109.391915557, 167.98986353),
        ArcTo(through=(109.397517802, 167.9999673), end=(109.4032364, 168.010005674)),
        LineTo(187.051070828, 302.5),
        ArcTo(through=(187.417096231, 302.866025404), end=(187.917096231, 303)),
        LineTo(199, 303),
        ArcTo(through=(199.707106781, 302.707106781), end=(200, 302)),
        Close(),
    ])


def _front_outline():
    """Tall front bracket, including the relief at the lower cross member."""
    return Path2D([
        Start(199, 303),
        LineTo(187.917096231, 303),
        ArcTo(through=(187.417096231, 302.866025404), end=(187.051070828, 302.5)),
        LineTo(98.133974596, 148.491071666),
        ArcTo(through=(98.034074174, 148.249890711), end=(98, 147.991071666)),
        LineTo(98, 13),
        ArcTo(through=(98.292893219, 12.292893219), end=(99, 12)),
        LineTo(195, 12),
        ArcTo(through=(195.707106781, 12.292893219), end=(196, 13)),
        LineTo(196, 104.25),
        ArcTo(through=(195.78173596, 104.873609565), end=(195.222222222, 105.224996043)),
        ArcTo(through=(193.26392414, 106.454848718), end=(192.5, 108.637482194)),
        LineTo(192.5, 108.75),
        ArcTo(through=(193.525126266, 111.224873734), end=(196, 112.25)),
        LineTo(199, 112.25),
        ArcTo(through=(199.707106781, 112.542893219), end=(200, 113.25)),
        LineTo(200, 302),
        ArcTo(through=(199.707106781, 302.707106781), end=(199, 303)),
        Close(),
    ])


def _handle_seat(wide_triangle=False, lower_relief=False):
    """Common inclined handle seat, with two independently observed variants."""
    elements = [Start(200, 118)]
    if lower_relief:
        # Right front has an additional relieved lower edge.
        elements += [
            LineTo(195.267949192, 120.732050808),
            ArcTo(through=(194.535898385, 120), end=(193.535898385, 119.732050808)),
            ArcTo(through=(193.018260295, 119.800199155), end=(192.535898385, 120)),
            LineTo(110.263485025, 167.5),
            ArcTo(through=(109.50466598, 167.599900422), end=(108.897459622, 167.133974596)),
        ]
    else:
        elements.append(LineTo(110.397459622, 169.732050808))
    elements += [
        LineTo(116.647459622, 180.557368355),
        LineTo(120.97758664, 178.057368355),
        LineTo(193.113248654, 303),
        LineTo(199, 303),
        ArcTo(through=(199.707106781, 302.707106781), end=(200, 302)),
    ]
    if wide_triangle:
        # The right rear triangular land extends 5 mm farther upward.
        elements += [LineTo(200, 289.92820323), LineTo(131.802904188, 171.807368355)]
    else:
        elements += [LineTo(200, 284.92820323), LineTo(133.967967697, 170.557368355)]
    elements += [LineTo(200, 132.43375673), Close()]
    return Path2D(elements)


def _lower_cross_seat():
    """12.5 mm lower cross-panel groove, following the outer relief."""
    return Path2D([
        Start(196, 104.25),
        LineTo(196, 99.75),
        LineTo(98, 99.75),
        LineTo(98, 112.25),
        LineTo(196, 112.25),
        ArcTo(through=(193.525126266, 111.224873734), end=(192.5, 108.75)),
        LineTo(192.5, 108.637482194),
        ArcTo(through=(193.26392414, 106.454848718), end=(195.222222222, 105.224996043)),
        ArcTo(through=(195.78173596, 104.873609565), end=(196, 104.25)),
        Close(),
    ])


def _rear(thickness_mm, seat_depth_mm, wide_triangle):
    body = _rear_outline().extrude(thickness_mm, dir=Direction.BOTH)
    seat = _handle_seat(wide_triangle=wide_triangle).extrude(seat_depth_mm + 1).move(
        z=thickness_mm / 2 - seat_depth_mm
    )
    return body - seat


def _front(thickness_mm, seat_depth_mm, lower_relief):
    body = _front_outline().extrude(thickness_mm, dir=Direction.BOTH)
    # Front and rear seats open toward each other, not the same local face.
    seat = _handle_seat(lower_relief=lower_relief).extrude(seat_depth_mm + 1).move(
        z=-thickness_mm / 2 - 1
    )
    body = body - seat
    cross = _lower_cross_seat().extrude(seat_depth_mm + 1).move(
        z=-thickness_mm / 2 - 1
    )
    return body - cross


@component
class RightRearHandleBracket:
    def __init__(self, thickness_mm=12, seat_depth_mm=4):
        self.thickness_mm = thickness_mm
        self.seat_depth_mm = seat_depth_mm

    def build(self):
        return _rear(self.thickness_mm, self.seat_depth_mm, wide_triangle=True)


@component
class LeftRearHandleBracket:
    def __init__(self, thickness_mm=12, seat_depth_mm=4):
        self.thickness_mm = thickness_mm
        self.seat_depth_mm = seat_depth_mm

    def build(self):
        return _rear(self.thickness_mm, self.seat_depth_mm, wide_triangle=False).mirror(Plane.YZ)


@component
class RightFrontHandleBracket:
    def __init__(self, thickness_mm=12, seat_depth_mm=4):
        self.thickness_mm = thickness_mm
        self.seat_depth_mm = seat_depth_mm

    def build(self):
        return _front(self.thickness_mm, self.seat_depth_mm, lower_relief=True)


@component
class LeftFrontHandleBracket:
    def __init__(self, thickness_mm=12, seat_depth_mm=4):
        self.thickness_mm = thickness_mm
        self.seat_depth_mm = seat_depth_mm

    def build(self):
        return _front(self.thickness_mm, self.seat_depth_mm, lower_relief=False).mirror(Plane.YZ)
