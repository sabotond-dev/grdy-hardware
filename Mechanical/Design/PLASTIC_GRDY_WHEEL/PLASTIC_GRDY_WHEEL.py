import os
import sys

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    AXLE_BORE,
    CRANK_REACH,
    M4_HOLE,
    M4_NUT,
    WHEEL_DIA,
    WHEEL_TOP_Z,
    box,
    cyl,
    hexagon,
    turned,
)

# The wheel lies below the arm and turns with it. The fluted rim can be pushed
# with a finger, as on the wooden wheel of a hurdy-gurdy.

R = WHEEL_DIA / 2
RIM = 3
RIM_BOTTOM = 10.3
DISC_BOTTOM = 16.65
CHAMFER = 0.6
FLUTES = 48

r = turned([
    (0, DISC_BOTTOM), (R - RIM, DISC_BOTTOM), (R - RIM, RIM_BOTTOM), (R, RIM_BOTTOM),
    (R, WHEEL_TOP_Z - CHAMFER), (R - CHAMFER, WHEEL_TOP_Z), (0, WHEEL_TOP_Z),
])

# The nut of the handle's screw sits in here from below. That screw also turns
# the wheel with the arm.
r = r.union(
    cyl(11.4, 13.6, 16.9, CRANK_REACH)
    .intersect(cyl(WHEEL_DIA - 1, 13, 17))
)
# A flat side of the nut faces out, so the rim keeps 0.9 beside it. The pocket
# runs down through the rim, else the rim's lower edge keeps the nut out.
r = r.cut(hexagon(M4_NUT, 9.25, 17.25, CRANK_REACH, turn=30))
r = r.cut(cyl(M4_HOLE, 15.75, WHEEL_TOP_Z + 1, CRANK_REACH))
r = r.cut(cyl(AXLE_BORE, 14.75, WHEEL_TOP_Z + 1))

# The upper edge stays smooth, and so does the rim beside the handle's nut.
flutes = (
    cq.Workplane("XY").workplane(offset=9.2)
    .polarArray(R + 0.7, 0, 360, FLUTES).circle(1.3).extrude(8)
    .cut(box(6, 15, 9, 18, R))
)
r = r.cut(flutes)

show_object(r, name="PLASTIC_GRDY_WHEEL")
