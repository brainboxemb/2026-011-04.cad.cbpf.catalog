from cbpf import *


@component
class HingeLeaf:
    """Plate and cylindrical knuckle with a shared local hinge axis."""

    # Section looking along +X (not to scale):
    # Z ^                            ___
    #   |                           /   \
    #   |                         (   +   ) knuckle_y_mm, knuckle_z_mm
    #   | +---------------------+  \___/
    #   | |       plate         | /
    #   +-------------------------------> Y
    #     0                 width_mm
    # The plate and knuckle extend from X=0 along +X.
    length_mm = 40
    width_mm = 30
    thickness_mm = 3
    knuckle_diameter_mm = 8
    knuckle_length_mm = 40
    knuckle_y_mm = 33
    knuckle_z_mm = 4

    def anchors(self):
        # Use the same fixed construction datum as the cylinder center.
        # Joint Z is the outward end normal (-X), not extrusion +X.
        # Joint X clocks the mating orientation toward local -Z.
        return {
            "hinge_axis": AnchorFrame(
                origin=(0, self.knuckle_y_mm, self.knuckle_z_mm),
                z=(-1, 0, 0), x=(0, 0, -1),
            )
        }

    def build(self):
        plate = Box(
            self.length_mm, self.width_mm, self.thickness_mm, anchor=Anchor.BOTTOM
        ).move(x=self.length_mm / 2, y=self.width_mm / 2)
        knuckle = Cylinder(
            d=self.knuckle_diameter_mm,
            h=self.knuckle_length_mm,
            axis=Axis.X,
            anchor=Anchor.LEFT,
        ).move(y=self.knuckle_y_mm, z=self.knuckle_z_mm)
        return plate + knuckle


# Both leaves use the same local datum. The native revolute joint
# keeps the axes coincident and opposing; Leaf A stays grounded.
leaf_a = HingeLeaf(name="LeafA")
leaf_b = HingeLeaf(name="LeafB").attach(
    leaf_a,
    parent="hinge_axis",
    child="hinge_axis",
    kind="revolute",
    value=60,
    limits=(0, 180),
    name="Hinge",
)
model = leaf_a + leaf_b
