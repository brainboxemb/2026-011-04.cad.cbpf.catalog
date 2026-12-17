# Wooden fence with compact side-fastened guide supports

The high rear fence ends at X=317.4 mm. Two straight low boards extend
from X=317.9 to 501.1 mm, with their top flush with the MDF. They use
the existing M8 channel mounts. All boards are 18 mm thick.

Each printed support is a simple 60 mm wide L-section, with 18 mm
contact depth over the wood and a 5 mm outside flange. The flange
extends 18 mm below the board top. Two 4.5 mm through holes with
9 mm countersinks sit 30 mm apart on the exposed side. There is no
raised locating lip. The front and rear sections are mirrored.

The shelf rises by the selected stock thickness: 6, 12, 15, 18 or
22 mm. It supports a local part of the guide from X=321.9 to 381.9 mm.
The installed model defaults to 18 mm. At this height the support
volume is 29985.530995059 mm³, approximately 64% less than the rejected part.

The stop remains at its rightmost fully supported position with its
right edge at X=317.4 mm, 4.5 mm before the nominal guide edge.
Ten independent part expectations check the solid envelope and volume.
Assembly expectations check nominal placement and interference.
The physical saw and screws are not modeled. Confirm actual bearing,
rocking, alignment, screw fit and saw clearance before cutting.

The installed model must also support a real parameter edit of the stock
height. Edit 18 mm to 6 mm, then 22 mm, then restore 18 mm. At each
state the guide underside and both seat tops must remain at the same
height; the low wooden boards and stop end must not move. The support
volume is calculated from its rectangular seat and flange minus two
cylindrical/frustum bores. Check the full installed interference result
at each state.

For the nominal measured Festool profile, the 60 mm shelf covers two
zero-height bearing lands, 16.052 and 3.762 mm wide. With a 23 mm shelf
depth their combined geometric contact area is 455.722 mm² per support.
The actual guide tape and loaded stability have not been established.
