import os
import sys
import math

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    AXLE_BORE,
    AXLE_FLAT_X,
    CRANK_REACH,
    M4_HOLE,
    WHEEL_TOP_Z,
    box,
    cyl,
)

# Axle to handle. Lies on the wheel.

THICK = 5
HUB_R = 9.5
TIP_R = 6.5
HALF_WIDTH = 5
INNER_R = 3               # where the bar meets the two round ends


def shoulder(end_r):
    """Where the inner radius touches the bar and the round end, seen from the
    middle of that end: (x on the bar, x on the end, y on the end)."""
    reach = end_r + INNER_R
    x = math.sqrt(reach ** 2 - (HALF_WIDTH + INNER_R) ** 2)
    return x, x * end_r / reach, (HALF_WIDTH + INNER_R) * end_r / reach


hub_bar, hub_x, hub_y = shoulder(HUB_R)
tip_bar, tip_x, tip_y = shoulder(TIP_R)
tip_bar, tip_x = CRANK_REACH - tip_bar, CRANK_REACH - tip_x

r = (
    cq.Workplane("XY").workplane(offset=WHEEL_TOP_Z)
    .moveTo(hub_x, hub_y)
    .radiusArc((hub_bar, HALF_WIDTH), -INNER_R)
    .lineTo(tip_bar, HALF_WIDTH)
    .radiusArc((tip_x, tip_y), -INNER_R)
    .threePointArc((CRANK_REACH + TIP_R, 0), (tip_x, -tip_y))
    .radiusArc((tip_bar, -HALF_WIDTH), -INNER_R)
    .lineTo(hub_bar, -HALF_WIDTH)
    .radiusArc((hub_x, -hub_y), -INNER_R)
    .threePointArc((-HUB_R, 0), (hub_x, hub_y))
    .close().extrude(THICK)
    .faces(">Z").edges().chamfer(0.6)
)

# The flat side makes the axle turn with the arm.
flat = AXLE_FLAT_X + 0.15
r = r.cut(
    cyl(AXLE_BORE, WHEEL_TOP_Z - 1, WHEEL_TOP_Z + THICK + 1)
    .cut(box(4, 14, WHEEL_TOP_Z - 2, WHEEL_TOP_Z + THICK + 2, flat + 2))
)
r = r.cut(cyl(M4_HOLE, WHEEL_TOP_Z - 1, WHEEL_TOP_Z + THICK + 1, CRANK_REACH))

show_object(r, name="PLASTIC_GRDY_ARM")
