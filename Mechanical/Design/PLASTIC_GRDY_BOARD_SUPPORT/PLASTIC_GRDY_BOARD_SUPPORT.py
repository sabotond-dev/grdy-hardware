import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    BOARD_POST,
    at,
    box,
    cyl,
    turned,
)

# Lies on the ribs of the housing's floor, below the main board. Whoever leans
# on the crank presses the crank block's edges down: this carries the force
# into the floor, so that the main board doesn't bend.

FLOOR_Z = -3.5
THICK = 1.8
TOP_Z = FLOOR_Z + THICK

# The gaps in the middle are for the parts on the main board's underside.
r = at(box(30, 7, FLOOR_Z, TOP_Z, 25.5, r=1.5), [(0, 11.75), (0, -11.75)])
r = r.union(at(box(10, 13, FLOOR_Z, TOP_Z, BOARD_POST), [(0, 19), (0, -19)]))
r = r.union(at(cyl(11, FLOOR_Z, TOP_Z, BOARD_POST), [(0, BOARD_POST), (0, -BOARD_POST)]))
r = r.union(box(9.5, 20, FLOOR_Z, TOP_Z, 26.25))

# Wider below, for the round corners at the feet of the posts.
post = turned([(0, FLOOR_Z - 1), (4.95, FLOOR_Z - 1), (2.75, FLOOR_Z + 1.2), (2.75, 0), (0, 0)])
r = r.cut(at(post, [(BOARD_POST, BOARD_POST), (BOARD_POST, -BOARD_POST)]))

show_object(r, name="PLASTIC_GRDY_BOARD_SUPPORT")
