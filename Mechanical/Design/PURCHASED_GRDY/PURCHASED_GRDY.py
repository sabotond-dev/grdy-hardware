import os
import sys

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    at,
    box,
    cyl,
    hexagon,
    turned,
)

# The bought parts of the GRDY prototype, drawn as far as their neighbours need
# them: outer sizes, holes, the highest part on a board. Threads, markings and
# small parts are left out. Everything that comes from the Grid parts bin
# (PLASTIC-CANVAS, PCBA-VSNX, SCREW-M1.6x16 ...) is in grid-hardware.


def row(dia, z0, z1, x, y_first, count, pitch=2.54):
    """A row of round holes along y."""
    return at(cyl(dia, z0, z1), [(x, y_first + k * pitch) for k in range(count)])


# ====================== CRANK =============================== #

# 12 x 18 x 4 mm, with metal shields. 61701 2Z is the same bearing.
r = turned([(6, 0), (9, 0), (9, 4), (6, 4)])
r = r.cut(turned([(6.8, 3.7), (8.2, 3.7), (8.2, 5), (6.8, 5)]))
r = r.cut(turned([(6.8, -1), (8.2, -1), (8.2, 0.3), (6.8, 0.3)]))
show_object(r, name="BEARING-6701ZZ")

# Magnetised across, comes with the AS5600 board.
show_object(cyl(4, 0, 2), name="MAGNET-D4x2")

# ISO 4762, holds the handle on the arm.
r = turned([(0, 4), (3.5, 4), (3.5, 0), (2, 0), (2, -29.6), (1.6, -30), (0, -30)])
show_object(r.cut(hexagon(3, 2, 5)), name="SCREW-M4x30")

# ISO 4017, full thread. Its head sits in the axle, the knob pulls on it.
r = hexagon(7, 0, 2.8).union(turned([(0, 0.1), (2, 0.1), (2, -19.6), (1.6, -20), (0, -20)]))
show_object(r, name="SCREW-M4x20-HEX")

show_object(hexagon(7, 0, 3.2).cut(cyl(4, -1, 4)), name="NUT-M4")            # ISO 4032
show_object(cyl(9, 0, 0.8).cut(cyl(4.3, -1, 2)), name="WASHER-M4")           # ISO 7089

# Cut from 1 mm felt. 0.8 thick here, as the knob presses them.
show_object(cyl(22, 0, 0.8).cut(cyl(16, -1, 2)), name="FELT-22x16")          # under the wheel
show_object(cyl(16.5, 0, 0.8).cut(cyl(5, -1, 2)), name="FELT-16.5x5")        # under the knob

# ====================== BOARDS ============================== #

# Angle sensor, under the magnet. Address 0x36.
r = box(23, 23, -1.6, 0, r=2.8)
r = r.cut(at(cyl(3.4, -2, 1), [(x, y) for x in (-7.9, 7.9) for y in (-7.9, 7.9)]))
r = r.cut(row(1, -2, 1, -6.47, -4.44, 4)).cut(row(1, -2, 1, 6.6, -2.54, 3))
show_object(r.union(box(4, 5, -0.1, 1.65)), name="PCBA-AS5600")

# Sound board GY-PCM5102, with its own jack taken off. The chips look down.
r = box(17, 30.7, -1.6, 0, r=0.8)
r = r.cut(row(1, -2, 1, -6.8, -12.42, 9))
r = r.cut(at(cyl(1, -2, 1), [(-6.11 + k * 2.54, 14.5) for k in range(6)]))
r = r.union(box(4.4, 6.6, -3.1, -1.5, 0, -2.5))
r = r.union(box(1.6, 3, -3.1, -1.5, -3.6, -5.5)).union(box(1.6, 3, -3.1, -1.5, 5, -3))
show_object(r, name="PCBA-PCM5102")

# Touch sensor board. Address 0x5A.
r = box(20.5, 30.5, -1.6, 0, r=0.6)
r = r.cut(row(1, -2, 1, 8.9, -13.97, 12)).cut(row(1, -2, 1, -8.9, -6.35, 6))
show_object(r.union(box(3, 3, -0.1, 0.9, 2.4)), name="PCBA-MPR121")

# Display, 0.91 inch, 128 x 32 dots, SSD1306. Address 0x3C. z 0 is above the glass.
r = box(38, 12, -2.6, -1.4).cut(row(1, -3, 0, -17.2, -3.81, 4))
show_object(r.union(box(30, 11.5, -1.45, 0, 0.3)), name="PCBA-OLED-128x32")

# ====================== JACK AND SWITCHES =================== #

# PJ-320D, 3.5 mm. It lies on its back here, with the opening on the right.
r = box(12.1, 6.1, -2.5, 2.5, -6.05, r=0.3)
r = r.union(cq.Workplane("YZ").workplane(offset=-0.1).circle(2.5).extrude(2.1))
r = r.cut(cq.Workplane("YZ").workplane(offset=3).circle(1.8).extrude(-14.95))
r = r.union(at(box(1, 1.4, -2.5, -2.3), [(x, -3.45) for x in (-3.3, -6.3, -10.3)]))
r = r.union(box(1, 1.4, -2.5, -2.3, -11.4, 3.45))
r = r.union(at(cyl(0.75, -3.15, -2.4), [(-1.6, 0), (-8.6, 0)]))
show_object(r, name="SMT-JACK-PJ320D")

# TS-1061B, 6 x 3.5 x 3.5 mm, normally open. The height of its case is an
# estimate, the tip of the plunger is not.
r = box(3.5, 6, 0, 2.5).union(box(1.7, 2.6, 2.4, 3.5, r=0.6))
r = r.union(box(1.4, 8, 0, 0.3))
show_object(r, name="SMT-BUTTON-TS1061B")
