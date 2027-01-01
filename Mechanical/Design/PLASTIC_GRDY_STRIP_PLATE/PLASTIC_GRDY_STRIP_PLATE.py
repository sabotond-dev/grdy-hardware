import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    at,
    box,
)

# Four wires lie in its zigzag grooves and feel the finger through the front
# panel. Glued into the panel from below, grooves up. As a part of its own it
# closes the grooves, and the wires are easier to lay in.

THICK = 2.4
GROOVE = 1.5
DEPTH = 1.35
PITCH = 11.4              # four fields, 0 is the middle of the plate
FIRST = -17

ZIGZAG = [
    (-4.6, 5), (-4.6, -2.6), (-2.3, -2.6), (-2.3, 2.6), (0, 2.6),
    (0, -2.6), (2.3, -2.6), (2.3, 2.6), (4.6, 2.6), (4.6, -2.6),
]


def groove():
    """One zigzag, as a row of straight grooves that overlap at the corners."""
    joined = None
    last = len(ZIGZAG) - 2
    for i, ((x1, y1), (x2, y2)) in enumerate(zip(ZIGZAG, ZIGZAG[1:])):
        # Longer by half a groove at every corner, but not at the two ends.
        a = GROOVE / 2 if i > 0 else 0
        b = GROOVE / 2 if i < last else 0
        length = abs(x2 - x1) + abs(y2 - y1)
        ux, uy = (x2 - x1) / length, (y2 - y1) / length
        x1, y1, x2, y2 = x1 - ux * a, y1 - uy * a, x2 + ux * b, y2 + uy * b
        one = box(
            abs(x2 - x1) or GROOVE, abs(y2 - y1) or GROOVE, -DEPTH, 1, (x1 + x2) / 2, (y1 + y2) / 2
        )
        joined = one if joined is None else joined.union(one)
    return joined


r = box(46.2, 9, -THICK, 0, r=0.5).faces("<Z").edges().chamfer(0.4)
r = r.cut(at(groove(), [(FIRST + k * PITCH, 0) for k in range(4)]))

show_object(r, name="PLASTIC_GRDY_STRIP_PLATE")
