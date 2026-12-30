from cbpf import *
import bathroom_shelf_wedges as wedges

length_mm = Parameter("length_mm", 6.6)

model = wedges.GuideSleeve(length_mm=length_mm).rotate(Axis.X, 90)
