import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    PANEL_STEP_Z,
    PANEL_TOP_Z,
    box,
)

# Two of them, printed white so that they are easy to find on the dark panel.
# The edge stops under the front panel, the switch below pushes it back up.

SIDE = 4.8
EDGE = 7
EDGE_THICK = 1
PROUD = 0.9               # above the front panel

top = PANEL_TOP_Z - PANEL_STEP_Z + PROUD
r = box(SIDE, SIDE, -EDGE_THICK, top, r=0.5).faces(">Z").edges().chamfer(0.4)
r = r.union(box(SIDE, EDGE, -EDGE_THICK, 0, r=0.4))

show_object(r, name="PLASTIC_GRDY_DRONE_BUTTON")
