"""Left and right routed side panels.

Local X is cabinet depth, local Y is height, local Z is panel thickness.
The original STEP has no feature history. The irregular routed boundaries
below retain the independently recovered circular arcs and straight segments.
The panel outline, hand opening, machining depth and handedness are explicit
design operations. Final functional relationships between grooves are pending.
"""

from math import radians, sqrt, tan

from cbpf import *


@component
class LeftSidePanel:
    def __init__(self, thickness_mm=12, recess_depth_mm=4):
        self.thickness_mm = thickness_mm
        self.recess_depth_mm = recess_depth_mm

    def build(self):
        return _build_panel(self.thickness_mm, self.recess_depth_mm)


@component
class RightSidePanel:
    def __init__(self, thickness_mm=12, recess_depth_mm=4):
        self.thickness_mm = thickness_mm
        self.recess_depth_mm = recess_depth_mm

    def build(self):
        return _build_panel(self.thickness_mm, self.recess_depth_mm).mirror(Plane.XY)


def _build_panel(thickness_mm, recess_depth_mm):
    body = _blank_outline().extrude(thickness_mm, dir=Direction.BOTH)

    # The inside face is routed around a central island. Both closed
    # boundaries belong to one pocket; do not model this as joined plates.
    with Sketch("Peripheral recess", plane=body.face(Faces.TOP)) as sketch:
        _peripheral_outer_boundary()
        _peripheral_island_boundary()
    body = body - sketch.extrude(-recess_depth_mm, profiles=[(100, 6)])

    # A separate diagonal locating groove has the same 4 mm nominal depth.
    diagonal = _diagonal_recess().extrude(recess_depth_mm + 1).move(
        z=thickness_mm / 2 - recess_depth_mm
    )
    body = body - diagonal

    # Through hand opening, with R15 corner transitions and R140 crown.
    opening = _handle_opening().extrude(thickness_mm + 2, dir=Direction.BOTH)
    return body - opening


def _blank_outline():
    FRONT_MM = -28.5
    REAR_MM = 377.5
    BOTTOM_MM = -28.25
    FRONT_ROOF_MM = 553.75
    REAR_ROOF_MM = 285.97567382
    front_slope = tan(radians(15))
    ridge_x = (REAR_ROOF_MM + REAR_MM - FRONT_ROOF_MM
               + FRONT_MM * front_slope) / (1 + front_slope)
    ridge_y = FRONT_ROOF_MM + (ridge_x - FRONT_MM) * front_slope
    return Path2D([
        Start(FRONT_MM, BOTTOM_MM, radius=6, name="front_bottom"),
        LineTo(REAR_MM, BOTTOM_MM, name="base"),
        LineTo(REAR_MM, REAR_ROOF_MM, radius=6, name="rear"),
        LineTo(ridge_x, ridge_y, radius=6, name="inclined_roof"),
        LineTo(FRONT_MM, FRONT_ROOF_MM, radius=6, name="upper_roof"),
        Close(radius=6, name="front"),
    ])


def _handle_opening():
    # 120 mm wide, straight lower edge, two R15 blends tangent to R140 crown.
    cx = 111.5
    half_width = 60
    bottom = 124.25
    blend_y = 211.75
    r = 15
    crown = 140
    dx = half_width - r
    dy = sqrt((crown + r)**2 - dx**2)
    tx = dx * crown / (crown + r)
    ty = blend_y + dy * r / (crown + r)
    crown_low = blend_y + dy - crown
    # The two blend arcs use the measured top point as their through point.
    return Path2D([
        Start(cx - half_width, bottom),
        LineTo(cx + half_width, bottom),
        LineTo(cx + half_width, blend_y),
        ArcTo(through=(cx + dx, blend_y + r), end=(cx + tx, ty)),
        ArcTo(through=(cx, crown_low), end=(cx - tx, ty)),
        ArcTo(through=(cx - dx, blend_y + r), end=(cx - half_width, blend_y)),
        Close(),
    ])


def _peripheral_outer_boundary():
    """Outside boundary of the inside-face routing, in cabinet datums."""
    return Path2D([
        # Rear bottom joint and 12.5 mm rear-wall recess.
        Start(357.0, -8.25),
        LineTo(369.5, -8.25),
        ArcTo(through=(372.074292391, -6.014717268), end=(370.222222222, -3.152322066)),
        ArcTo(through=(369.700694746, -2.792601919), end=(369.5, -2.191676707)),
        LineTo(369.5, 261.155868663),
        ArcTo(through=(370.117316568, 262.079748196), end=(371.207106781, 261.862975444)),
        LineTo(377.207106781, 255.862975444),
        ArcTo(through=(377.423879533, 255.538552095), end=(377.5, 255.155868663)),
        LineTo(377.5, 267.176683943),
        ArcTo(through=(376.882683432, 266.25280441), end=(375.792893219, 266.469577162)),
        # Sloped roof groove and R2.6 cutter clearances at its endpoints.
        LineTo(83.549218527, 558.713251854),
        ArcTo(through=(82.997292823, 560.493930125), end=(84.15366545, 561.956202135)),
        ArcTo(through=(85.670101833, 563.934115819), end=(84.82577791, 566.279076151)),
        ArcTo(through=(84.451310023, 566.72407187), end=(84.220702482, 567.257989045)),
        LineTo(83.249329189, 570.883203524),
        ArcTo(through=(83.182082591, 571.460893132), end=(83.283883434, 572.033504673)),
        ArcTo(through=(82.117396804, 575.107632699), end=(78.871880523, 574.580775741)),
        ArcTo(through=(78.426884804, 574.206307855), end=(77.892967629, 573.975700313)),
        LineTo(-18.275570825, 548.207418097),
        ArcTo(through=(-18.532156531, 548.156380027), end=(-18.793208916, 548.13926975)),
        ArcTo(through=(-19.113681367, 548.165112358), end=(-19.425871974, 548.241972342)),
        ArcTo(through=(-22.5, 547.075485711), end=(-21.973143042, 543.829969431)),
        ArcTo(through=(-21.598675156, 543.384973711), end=(-21.368067614, 542.851056537)),
        LineTo(-20.396694322, 539.225842057),
        ArcTo(through=(-20.329447724, 538.648152449), end=(-20.431248567, 538.075540909)),
        ArcTo(through=(-20.074074755, 535.732947547), end=(-17.964761936, 534.653078933)),
        ArcTo(through=(-16.898109143, 534.881950126), end=(-16.019245656, 535.528269841)),
        ArcTo(through=(-15.574249936, 535.902737727), end=(-15.040332762, 536.133345269)),
        LineTo(-14.758819045, 536.208776642),
        ArcTo(through=(-13.891238571, 536.036204155), end=(-13.5, 535.242850815)),
        # Front groove and interruption for the upper cross member.
        LineTo(-13.5, 192.75),
        ArcTo(through=(-14.085786438, 191.335786438), end=(-15.5, 190.75)),
        LineTo(-26.5, 190.75),
        ArcTo(through=(-27.914213562, 191.335786438), end=(-28.5, 192.75)),
        LineTo(-28.5, 176.25),
        ArcTo(through=(-27.914213562, 177.664213562), end=(-26.5, 178.25)),
        LineTo(-15.5, 178.25),
        ArcTo(through=(-14.085786438, 177.664213562), end=(-13.5, 176.25)),
        LineTo(-13.5, -26.25),
        ArcTo(through=(-14.085786438, -27.664213562), end=(-15.5, -28.25)),
        # Bottom locating groove.
        LineTo(1.0, -28.25),
        ArcTo(through=(-0.414213562, -27.664213562), end=(-1.0, -26.25)),
        LineTo(-1.0, -1.25),
        ArcTo(through=(-0.707106781, -0.542893219), end=(0.0, -0.25)),
        LineTo(356.0, -0.25),
        ArcTo(through=(356.707106781, -0.542893219), end=(357.0, -1.25)),
        LineTo(357.0, -2.191676707),
        ArcTo(through=(356.799305254, -2.792601919), end=(356.277777778, -3.152322066)),
        ArcTo(through=(354.425707609, -6.014717268), end=(357.0, -8.25)),
        Close(),
    ])


def _peripheral_island_boundary():
    """Island left by the peripheral routing, including handle stations."""
    return Path2D([
        # Lower cross-member seating groove and R6 end reliefs.
        Start(40.5, 112.25),
        LineTo(40.5, 105.75),
        ArcTo(through=(42.257359313, 101.507359313), end=(46.5, 99.75)),
        LineTo(216.07179677, 99.75),
        ArcTo(through=(216.726450441, 99.505928946), end=(217.061540088, 98.892857143)),
        ArcTo(through=(219.072077976, 95.214426324), end=(223.0, 93.75)),
        ArcTo(through=(227.242640687, 95.507359313), end=(229.0, 99.75)),
        LineTo(229.0, 112.25),
        ArcTo(through=(223.429674604, 118.234595202), end=(217.061540088, 113.107142857)),
        ArcTo(through=(216.726450441, 112.494071054), end=(216.07179677, 112.25)),
        LineTo(189.0, 112.25),
        ArcTo(through=(194.984595202, 117.820325396), end=(189.857142857, 124.188459912)),
        ArcTo(through=(189.244071054, 124.523549559), end=(189.0, 125.17820323)),
        # Two 12.5 mm wide handle cover grooves and their end caps.
        LineTo(189.0, 302.25),
        ArcTo(through=(182.75, 308.5), end=(176.5, 302.25)),
        LineTo(176.5, 134.25),
        LineTo(171.5, 134.25),
        LineTo(171.5, 124.25),
        LineTo(176.5, 124.25),
        LineTo(176.5, 112.25),
        LineTo(46.5, 112.25),
        LineTo(46.5, 124.25),
        LineTo(51.5, 124.25),
        LineTo(51.5, 134.25),
        LineTo(46.5, 134.25),
        LineTo(46.5, 302.25),
        ArcTo(through=(40.25, 308.5), end=(34.0, 302.25)),
        # Upper cross-member station and front upright.
        LineTo(34.0, 215.75),
        ArcTo(through=(33.707106781, 215.042893219), end=(33.0, 214.75)),
        LineTo(25.676955262, 214.75),
        ArcTo(through=(22.0, 214.75), end=(22.0, 211.073044738)),
        LineTo(22.0, 191.75),
        ArcTo(through=(21.707106781, 191.042893219), end=(21.0, 190.75)),
        LineTo(1.0, 190.75),
        ArcTo(through=(-0.414213562, 191.335786438), end=(-1.0, 192.75)),
        LineTo(-1.0, 539.128114105),
        # Inner roof and rear upright.
        ArcTo(through=(-0.79335334, 539.736875534), end=(-0.258819045, 540.094039932)),
        LineTo(72.715520234, 559.64745521),
        ArcTo(through=(73.233158324, 559.64745521), end=(73.681446061, 559.388636165)),
        LineTo(356.707106781, 276.362975444),
        ArcTo(through=(356.923879533, 276.038552095), end=(357.0, 275.655868663)),
        LineTo(357.0, 13.25),
        ArcTo(through=(356.707106781, 12.542893219), end=(356.0, 12.25)),
        # Base panel seat and front lower station.
        LineTo(14.0, 12.25),
        ArcTo(through=(12.585786438, 12.835786438), end=(12.0, 14.25)),
        LineTo(12.0, 34.126524617),
        ArcTo(through=(12.348554352, 35.254676767), end=(13.272727273, 35.989606574)),
        ArcTo(through=(15.43957679, 39.897542667), end=(12.0, 42.75)),
        LineTo(1.0, 42.75),
        ArcTo(through=(-0.414213562, 43.335786438), end=(-1.0, 44.75)),
        LineTo(-1.0, 176.25),
        ArcTo(through=(-0.414213562, 177.664213562), end=(1.0, 178.25)),
        LineTo(21.0, 178.25),
        ArcTo(through=(21.707106781, 177.957106781), end=(22.0, 177.25)),
        LineTo(22.0, 157.926955262),
        ArcTo(through=(21.436390846, 155.093500707), end=(23.838477631, 153.488477631)),
        ArcTo(through=(24.833454555, 153.686390846), end=(25.676955262, 154.25)),
        LineTo(33.0, 154.25),
        ArcTo(through=(33.707106781, 153.957106781), end=(34.0, 153.25)),
        LineTo(34.0, 125.17820323),
        ArcTo(through=(33.755928946, 124.523549559), end=(33.142857143, 124.188459912)),
        ArcTo(through=(28.015404798, 117.820325396), end=(34.0, 112.25)),
        LineTo(40.5, 112.25),
        Close(),
    ])


def _diagonal_recess():
    """45 degree locating groove with asymmetric R6 and R6.25 end reliefs."""
    return Path2D([
        Start(14.054968304, 495.271427213),
        LineTo(288.412399405, 220.913996113),
        ArcTo(through=(287.111762897, 214.375254832), end=(292.655040092, 210.671355426)),
        ArcTo(through=(294.951140686, 211.128078231), end=(296.897680779, 212.428714739)),
        LineTo(305.736515544, 221.267549504),
        ArcTo(through=(305.736515544, 229.752830878), end=(297.25123417, 229.752830878)),
        LineTo(22.893803069, 504.110261978),
        ArcTo(through=(14.054968305, 504.110261978), end=(14.054968304, 495.271427213)),
        Close(),
    ])
