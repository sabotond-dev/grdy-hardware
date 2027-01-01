import os
import sys

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    JACK_SCREW,
    PANEL_TOP_Z,
    box,
    cyl,
    prism,
    slot,
    turned,
)

# Holds the 3.5 mm jack (PJ-320D) upright in the back right corner. Two halves,
# glued together round the jack, put into the front panel from above and held
# by two screws: SCREW-M1.6x16 into the housing's corner, SCREW-M1.6x8 into the
# crank block's post. x points at the corner of the module.

PLATE_H = 2.5
PLATE_TOP = PANEL_TOP_Z + PLATE_H
TOP_Z = 16                # 0.15 above the jack's nose, so a plug that is pushed
                          # in rests on the holder and not on the jack
COLLAR_R = 5.4
ROOF_Z = 14               # the jack's body ends here, its nose goes on
FLOOR_Z = 1.75
CORNER_FLOOR = 1.2        # seat of the corner screw above the panel: with this
                          # it reaches 1.9 into the brass insert

# ====================== BODY ================================ #

# Closed all round, because a knock on the plug makes the jack press against it
# from inside. One corner is cut off: a wire runs down there.
r = prism([(-5, -4.7), (2.9, -4.7), (4, -2.9), (4, 2.9), (2.9, 4.7), (-3.2, 4.7), (-5, 3)], 4.35, PANEL_TOP_Z)
# Further down only the outer side goes on. Two wires leave behind it, and a
# light of the main board stands below.
r = r.union(prism([(-0.7, -4.7), (2.9, -4.7), (4, -2.9), (4, 2.9), (2.9, 4.7), (-0.7, 4.7)], 0.35, 4.35))

# The plate reaches over the housing's step on both sides, so that a knock
# presses on the housing and not on the panel.
plate = box(16.5, 16.5, PANEL_TOP_Z, PLATE_TOP, r=2).faces(">Z").edges().chamfer(0.4)
r = r.union(plate.rotate((0, 0, 0), (0, 0, 1), 45).translate((0.212, 0, 0)))

collar = (
    cq.Workplane("XZ").moveTo(0, PLATE_TOP).lineTo(COLLAR_R + 1, PLATE_TOP)
    .radiusArc((COLLAR_R, PLATE_TOP + 1), 1)
    .lineTo(COLLAR_R, TOP_Z - 0.6).lineTo(COLLAR_R - 0.6, TOP_Z).lineTo(0, TOP_Z).close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
)
r = r.union(collar)

# Stands on the housing's step, below the head of the corner screw.
r = r.union(slot((3, 0), (JACK_SCREW, 0), 3.7, PANEL_TOP_Z - 0.95, PANEL_TOP_Z))

# ====================== THE JACK ============================ #

r = r.cut(box(5.3, 6.5, FLOOR_Z, ROOF_Z, r=0.3))
r = r.cut(turned([(0, 13), (2.65, 13), (2.65, TOP_Z - 0.3), (3.95, TOP_Z + 1), (0, TOP_Z + 1)]))
# Room for the uppermost solder tab, which stays without a wire, and the way out
# for the wire of the one below it.
r = r.cut(box(1.1, 1.6, 9.9, 11.2, -2.5, 3.75))
r = r.cut(box(3.6, 2.6, 6.75, 8.44, -3.7, 3.7))
# The two pegs on the jack's back.
r = r.cut(box(1.85, 1.2, 4.55, 5.95, -2.525)).cut(box(1.85, 1.2, 11.55, 12.95, -2.525))

# ====================== SCREWS ============================== #

head = cyl(3.6, PANEL_TOP_Z + CORNER_FLOOR, 20, JACK_SCREW).faces("<Z").edges().fillet(0.2)
r = r.cut(cyl(1.9, 0, 20, JACK_SCREW)).cut(head)
# Wider, since post and housing never stand exactly as far apart as planned.
r = r.cut(cyl(2.2, 0, 20, -JACK_SCREW))

# ====================== TWO HALVES ========================== #

# Split through both screws, so that each screw holds both halves and a knock
# doesn't hang on the glue. Lying on the seam they print without supports.
half_a = r.cut(box(40, 20, -5, 25, 0, -10))
half_b = r.cut(box(40, 20, -5, 25, 0, 10))

show_object(half_a, name="PLASTIC_GRDY_JACK_HOLDER-A")
show_object(half_b, name="PLASTIC_GRDY_JACK_HOLDER-B")
