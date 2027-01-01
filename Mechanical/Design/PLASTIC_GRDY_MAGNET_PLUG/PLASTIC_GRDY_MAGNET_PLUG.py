import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    cyl,
    hexagon,
)

# Closes the axle from below and holds MAGNET-D4x2 in the middle, above the
# AS5600. Glued into the axle's hexagon.

ACROSS = 6.9
BOTTOM_Z = 5.25
HEIGHT = 2.75
MAGNET_HOLE = 4.2
MAGNET_DEPTH = 2.1

r = hexagon(ACROSS, BOTTOM_Z, BOTTOM_Z + HEIGHT)
r = r.cut(cyl(MAGNET_HOLE, BOTTOM_Z - 1, BOTTOM_Z + MAGNET_DEPTH))

show_object(r, name="PLASTIC_GRDY_MAGNET_PLUG")
