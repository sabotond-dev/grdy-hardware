import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    BEARING_SEAT,
    BOARD_POST,
    CRANK_X,
    DRONE_Y,
    INNER_SCREW,
    TOWER_DIA,
    TOWER_TOP_Z,
    at,
    box,
    cyl,
    front_prism,
    prism,
    side_prism,
    turned,
)

# Carries the crank. It stands on the main board and is screwed through it
# into two of the housing's posts, so whoever cranks pushes on the housing and
# not on the front panel.

HUB_TOP = 8.3
ARM_TOP = 6.9
SENSOR_TOP = 3.65         # upper side of the AS5600 board
SENSOR_ROOM = 23.5        # pocket for that board, 23 x 23
SWITCH_SEAT = 3.84        # the two drone switches stand here
POST_TOP = 7              # 0.04 below the front panel, so that the screw
                          # beside the jack doesn't pull the panel down to it
SCREW_FLOOR = 2.2         # the brass inserts sit at the bottom of the posts:
                          # with this floor SCREW-M1.6x8 reaches 1.3 into them

# ====================== BODY ================================ #

# 27.4 wide, so that the lights of the main board stay free on the right.
r = box(27.4, 28, 0, HUB_TOP, x=25.3, r=2)
r = r.union(at(box(12, 20, 0, ARM_TOP, r=2.5), [(BOARD_POST, 23), (BOARD_POST, -23)]))

# The arm at the back right reaches on to the jack. A knock on a plug ends
# here, in a part that is screwed to the housing.
r = r.union(prism([
    (28.2, 27), (33, 27), (37.5, 30.6), (37.5, 35.6), (39.7, 35.6), (39.7, 37), (28.2, 37),
], 0, ARM_TOP))

# Seat of the drone switches. It leans out over solder joints in front and
# over lights of the main board at the back.
r = r.union(side_prism([
    (31, 0), (33.7, 0), (35.9, 2.2), (35.9, SWITCH_SEAT), (29.2, SWITCH_SEAT), (29.2, 3.4), (31, 1.6),
], 37, 49.4))
r = r.union(front_prism([(37.4, 3.7), (38.5, 3.7), (38.5, SWITCH_SEAT), (37.4, 5)], 30.8, 35.6))

# Post for the screw beside the jack. It stands beside a nut of the main board
# and leans over it.
r = r.union(
    cyl(4.6, 0, POST_TOP, INNER_SCREW, INNER_SCREW)
    .intersect(box(6, 8, 0, POST_TOP, 40, INNER_SCREW))
)
r = r.union(prism([(37, 33), (42.2, 33), (42.2, 38), (40.9, 39.3), (37, 39.3)], 0, SWITCH_SEAT))
r = r.cut(front_prism([(34, -1), (38.8, -1), (38.8, 2.5), (36.5, 4.8), (34, 4.8)], 35.9, 41.9))
r = r.cut(side_prism([(39.6, -1), (43, -1), (43, 3.4), (39.6, 0)], 36, 42))
r = r.cut(cyl(1.35, POST_TOP - 4.4, POST_TOP + 1, INNER_SCREW, INNER_SCREW))

# ====================== TOWER =============================== #

# Thick wall: the lip on top has to hold when somebody lifts the module by the
# crank's handle.
r = r.union(cyl(TOWER_DIA, HUB_TOP, TOWER_TOP_Z, CRANK_X))

# Lower at the back left, for the edge of the sound board. 1 mm stays above the
# sensor's pocket, because the wall of the tower can't be printed on air.
r = r.cut(
    box(4, 10.4, SENSOR_TOP + 1, HUB_TOP + 0.01, 12.6, 9.2)
    .cut(cyl(TOWER_DIA, 0, 20, CRANK_X))
)

# The AS5600 board is pushed up into this pocket from below.
r = r.cut(box(SENSOR_ROOM, SENSOR_ROOM, -1, SENSOR_TOP, CRANK_X, r=0.5))

# The cone prints without supports. The lip on top holds the bearings.
r = r.cut(turned([
    (0, 3), (SENSOR_ROOM / 2, 3), (SENSOR_ROOM / 2, SENSOR_TOP), (BEARING_SEAT / 2, 7.9),
    (BEARING_SEAT / 2, 15.45), (8.2, 15.45), (8.2, 18), (0, 18),
], CRANK_X))

# ====================== ROOM FOR THE MAIN BOARD ============= #

r = r.cut(box(4, 8.8, -1, 2.3, 12.6))                    # the two long chips
r = r.cut(box(5, 16.4, -1, 1.6, 38, -3.1))               # lights
r = r.cut(at(box(8, 3.8, -1, 1, 26.5), [(0, 12.8), (0, -12.8)]))

# Ways out for the sensor's wires, only 2 high so that the walls stay strong.
r = r.cut(box(4.4, 5, -1, 2, 16.6, -13)).cut(box(3.4, 5, -1, 2, 34.6, 13))
# The 3.3 V wire starts in front of the switches and runs to the back below.
r = r.cut(box(1.4, 8, -1, 1.2, 44.1, DRONE_Y + 0.1))

# ====================== SCREWS ============================== #

# SCREW-M1.6x8 into the housing's posts. The corner at the bottom is rounded,
# because it carries the most when somebody knocks the plug.
screw = cyl(1.9, -1, 10).union(cyl(4.4, SCREW_FLOOR, 10).faces("<Z").edges().fillet(0.6))
r = r.cut(at(screw, [(BOARD_POST, BOARD_POST), (BOARD_POST, -BOARD_POST)]))

show_object(r, name="PLASTIC_GRDY_CRANK_BLOCK")
