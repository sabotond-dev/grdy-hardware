import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    AXLE_DIA,
    AXLE_FLAT_X,
    cyl,
    front_prism,
    hexagon,
    turned,
)

# Turns in the two bearings. SCREW-M4x20-HEX is glued in from below and runs up
# through it into the knob that sets how heavy the crank turns.

FOOT_Z = 5.25
FOOT_DIA = 13             # turns with the inner ring, stays clear of the shield
SHOULDER_Z = 6.45         # the lower bearing stands on this
TOP_Z = 23
R = AXLE_DIA / 2

r = turned([
    (0, FOOT_Z), (FOOT_DIA / 2, FOOT_Z), (FOOT_DIA / 2, SHOULDER_Z), (R, SHOULDER_Z),
    (R, TOP_Z - 0.4), (R - 0.4, TOP_Z), (0, TOP_Z),
])

# The flat turns the axle with the arm. It starts with a slope, since a sharp
# step would be the place to break.
r = r.cut(front_prism([(AXLE_FLAT_X, 24), (AXLE_FLAT_X, 18.2), (6.35, 16.4), (8, 16.4), (8, 24)], -7, 7))

# The pocket ends low, below the place where the crank bends the axle most.
r = r.cut(hexagon(7.2, 5, 11))
r = r.cut(cyl(4.3, 10, 24))

show_object(r, name="PLASTIC_GRDY_AXLE")
