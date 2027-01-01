import os
import sys

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    BOARD_POST,
    CORNER_SCREW,
    CRANK_X,
    DISPLAY_X,
    DRONE_X,
    DRONE_Y,
    INNER_SCREW,
    JACK_SCREW,
    JACK_X,
    JACK_Y,
    KEY_X,
    KEY_Y,
    PANEL_SIDE,
    PANEL_STEP_Z,
    PANEL_TOP_Z,
    STRIP_COVER,
    STRIP_X,
    TOP_ROW_Y,
    at,
    box,
    cyl,
    inside_walls,
    prism,
    slot,
)

# The prototype's panel. It lies in the housing like the module's own, held by
# the same screws. All the small boards hang below it, so it is thicker inside
# the walls. The flat 1 mm panel for the product is FP-GRDY.

UNDER_Z = 7.04            # inside the walls
DEEP_Z = 5.04             # between the keys: a thumb pressing hard there would
                          # crack a thin plate
BED_Z = 5.94              # around the touch strip
KEY_OPENING = 19.8
DISH = 0.4                # the touch strip is a shallow dish for the finger
LABEL_DEPTH = 0.4
FONT = "Liberation Sans"
CAP_HEIGHT = 0.729        # height of a capital in that font, for size 1

THROUGH = (DEEP_Z - 1, PANEL_TOP_Z + 1)


def in_corner(shape):
    """From the jack's own frame (x points at the corner) into the module's."""
    return shape.rotate((0, 0, 0), (0, 0, 1), 45).translate((JACK_X, JACK_Y, 0))


def label(text, height, x, y, halign):
    """Cutter for an engraved label, by the height of its capitals. y is the
    foot of the letters."""
    return (
        cq.Workplane("XY").workplane(offset=PANEL_TOP_Z - LABEL_DEPTH).center(x, y)
        .text(text, height / CAP_HEIGHT, LABEL_DEPTH + 1, font=FONT, kind="bold", halign=halign, valign="bottom")
    )


# ====================== PLATE =============================== #

# The rim is as thin as the module's own panel, because it lies on the step of
# the housing. Its upper edge is the first printed layer and spreads a little.
r = box(PANEL_SIDE, PANEL_SIDE, PANEL_STEP_Z, PANEL_TOP_Z, r=1.6).faces(">Z").edges().chamfer(0.3)
r = r.union(inside_walls(UNDER_Z, PANEL_STEP_Z))
r = r.union(
    inside_walls(DEEP_Z, UNDER_Z)
    .intersect(box(46.6, 99.8, DEEP_Z, UNDER_Z, -26.6).cut(box(8, 8, DEEP_Z, UNDER_Z, -46)))
)
bed = box(52, 13, BED_Z, UNDER_Z, 23.9, -43.4).union(box(21.4, 24, BED_Z, UNDER_Z, 8.6, -27))
bed = bed.cut(box(14, 11.5, BED_Z, UNDER_Z, 7.5, -30))     # chips of the MPR121 board
r = r.union(inside_walls(BED_Z, UNDER_Z).intersect(bed))

# ====================== OPENINGS ============================ #

key = box(KEY_OPENING, KEY_OPENING, *THROUGH, r=1.5)
r = r.cut(at(key, [(x, y) for x in KEY_X for y in KEY_Y]))
r = r.cut(cyl(25.2, *THROUGH, CRANK_X))
r = r.cut(box(25.6, 8, *THROUGH, DISPLAY_X, TOP_ROW_Y, r=1))
# One opening for both drone buttons. Their edges stop under the panel.
r = r.cut(box(10.5, 5.4, *THROUGH, sum(DRONE_X) / 2, DRONE_Y, r=0.8))
r = r.cut(cyl(3.05, *THROUGH, 47.5, -17))                  # PLASTIC-LIGHTPIPE above D910
r = r.cut(at(cyl(1.9, *THROUGH), [
    (-CORNER_SCREW, -CORNER_SCREW), (CORNER_SCREW, -CORNER_SCREW), (-CORNER_SCREW, CORNER_SCREW),
]))

# ====================== ROOMS ON THE UNDERSIDE ============== #

r = r.cut(box(28.6, 29.2, DEEP_Z - 1, PANEL_STEP_Z, 25.3))                  # crank block
r = r.cut(at(cyl(8, DEEP_Z - 1, PANEL_STEP_Z), [
    (-BOARD_POST, BOARD_POST), (-BOARD_POST, -BOARD_POST),
]))                                                                         # SPACER
r = r.cut(box(39, 12.6, DEEP_Z - 1, 8.24, 17.3, TOP_ROW_Y))                 # display
r = r.cut(box(17.6, 32.8, DEEP_Z - 1, 8.04, 5.5, 21))                       # sound board
r = r.cut(box(10.5, 7.5, DEEP_Z - 1, PANEL_STEP_Z, sum(DRONE_X) / 2, DRONE_Y))

# ====================== TOUCH STRIP ========================= #

half = 46.8 / 2 - 3.5
r = r.cut(slot(
    (STRIP_X - half, -TOP_ROW_Y), (STRIP_X + half, -TOP_ROW_Y), 7, PANEL_TOP_Z - DISH, PANEL_TOP_Z + 1,
))
# PLASTIC_GRDY_STRIP_PLATE is glued in here, with a way out for each wire.
strip_z = PANEL_TOP_Z - DISH - STRIP_COVER
r = r.cut(box(46.7, 9.5, strip_z - 4, strip_z, 24.2, -TOP_ROW_Y, r=0.6))
r = r.cut(at(box(1.8, 4, strip_z - 4, strip_z), [(2.6 + k * 11.4, -37.8) for k in range(4)]))
# The two left wires run to the right in here, above the touch board. Kept
# shallow, because the panel would crack first above it.
r = r.cut(box(18.4, 2.8, 4.2, 7.2, 10.9, -37.2))

# ====================== JACK ================================ #

# PLASTIC_GRDY_JACK_HOLDER goes in here from above.
r = r.cut(in_corner(prism([
    (-5.15, -4.85), (3, -4.85), (4.15, -2.97), (4.15, 2.97), (3, 4.85), (-5.15, 4.85),
], 0.44, PANEL_TOP_Z + 1)))
# Beyond the opening only the rim is left, which lies on the housing. Thin
# remains below it would break off.
r = r.cut(in_corner(box(6, 14, DEEP_Z - 1, PANEL_STEP_Z, 5.2)))
r = r.cut(cyl(2.4, *THROUGH, INNER_SCREW, INNER_SCREW))
# Toward the corner the opening runs on, for the foot below the corner screw. A
# closed rim stays round it, 1.2 wide.
r = r.cut(in_corner(slot((3, 0), (JACK_SCREW, 0), 4, 6.44, PANEL_TOP_Z + 1)))

# ====================== LABELS ============================== #

for cutter in (
    label("BOW", 2.6, 2, -38, "left"),
    label("BUZZ", 2.6, 48, -38, "right"),
    label("OUT", 2.2, 32.9, 42.5, "center"),
    label("I", 1.8, DRONE_X[0], 27.2, "center"),
    label("II", 1.8, DRONE_X[1], 27.2, "center"),
):
    r = r.cut(cutter)

show_object(r, name="PLASTIC_GRDY_FRONT_PANEL")
