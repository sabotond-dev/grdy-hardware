import os
import sys

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    M4_HOLE,
    cyl,
    hexagon,
)

# Sets how heavy the crank turns: it presses a felt ring onto the arm. The nut
# is pressed in from above and turns with the knob.

DIA = 18
HEIGHT = 7
FLUTES = 16
NUT_FLOOR = 2

r = cyl(DIA, 0, HEIGHT)
r = r.cut(
    cq.Workplane("XY").workplane(offset=-1)
    .polarArray(DIA / 2 + 0.5, 0, 360, FLUTES).circle(1.2).extrude(HEIGHT + 2)
)
r = r.cut(hexagon(7.1, NUT_FLOOR, HEIGHT + 1)).cut(cyl(M4_HOLE, -1, HEIGHT + 1))

show_object(r, name="PLASTIC_GRDY_KNOB")
