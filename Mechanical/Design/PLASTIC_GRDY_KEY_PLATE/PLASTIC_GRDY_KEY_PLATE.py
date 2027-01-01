import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    BOARD_POST,
    KEY_X,
    KEY_Y,
    at,
    box,
    cyl,
    prism,
    turned,
)

# The eight THT-HALL-SWITCH click into it. A copy of PCBA-VSNX-PLATE for the
# key half only, for when there is no spare one at hand.

THICK = 1.2
OPENING_X = 14.1
OPENING_Y = 15.3
EDGE_X = -4.84

r = prism([
    (EDGE_X, 50), (-44, 50), (-45.5, 48.5), (-47.5, 48.5), (-48.5, 47.5), (-48.5, 45.5), (-50, 44),
    (-50, -44), (-48.5, -45.5), (-48.5, -47.5), (-47.5, -48.5), (-45.5, -48.5), (-44, -50), (EDGE_X, -50),
], 0, THICK)

key = box(OPENING_X, OPENING_Y, -1, THICK + 1, r=0.5)
r = r.cut(at(key, [(x, y) for x in KEY_X for y in KEY_Y]))
r = r.cut(at(cyl(12, -1, THICK + 1), [(-BOARD_POST, BOARD_POST), (-BOARD_POST, -BOARD_POST)]))

# Parts of the main board and the springs of the four PCBA-INTERFACE.
r = r.cut(box(17.5, 10.2, -1, THICK + 1, -21.5))
r = r.cut(box(22, 10.2, -1, THICK + 1, -50.4, r=1))
r = r.cut(box(12.8, 10.2, -1, THICK + 1, -4.83, r=1))
r = r.cut(at(box(9, 6, -1, THICK + 1, r=0.5), [(-BOARD_POST, 50), (-BOARD_POST, -50)]))
r = r.cut(at(box(6, 9, -1, THICK + 1, r=0.5), [(-50, BOARD_POST), (-50, -BOARD_POST)]))

# SCREW-M1.6x5-C into the nuts on the main board.
screw = turned([(0, -1), (0.95, -1), (0.95, THICK - 0.65), (2.6, THICK + 1), (0, THICK + 1)])
r = r.cut(at(screw, [(-12.94, 25.88), (-12.94, -25.88), (-38.81, 25.88), (-38.81, -25.88)]))

show_object(r, name="PLASTIC_GRDY_KEY_PLATE")
