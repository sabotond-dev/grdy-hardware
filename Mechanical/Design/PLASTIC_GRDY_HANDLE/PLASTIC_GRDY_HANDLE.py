import math
import os
import sys

import cadquery as cq

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    cyl,
)

# The handle. Printed for the prototype, turned from walnut for the product:
# 13 x 24 mm, drilled through, oiled.

LENGTH = 24
R = 6.5                   # widest point
WAIST_R = 5.7
BORE = 7.3                # turns on PLASTIC_GRDY_SLEEVE
HEAD_DIA = 9.8            # the screw's head and washer sink in here
HEAD_DEPTH = 5.4

# The curve of the side, as (radius, height).
profile = [
    (R - 1.6, 0), (R - 0.55, 0.55), (R - 0.25, 1.9), (R - 0.45, 5), (WAIST_R, 0.41 * LENGTH),
    (R - 0.4, 0.59 * LENGTH), (R - 0.05, 0.7 * LENGTH), (R, 0.76 * LENGTH),
]
# Spaced by the square root of the distance. Spaced by the distance itself the
# waist bulges between the two points beside it.
steps = [0]
for p, q in zip(profile, profile[1:]):
    steps.append(steps[-1] + math.sqrt(math.dist(p, q) / math.dist(*profile[:2])))
# Direction and speed at both ends. At the top it runs on into the straight part.
ends = [(1.57508, 0.16024), (0, 1.30687)]

r = (
    cq.Workplane("XZ").lineTo(*profile[0])
    .spline(profile[1:], tangents=ends, parameters=steps, scale=False, includeCurrent=True)
    .lineTo(R, LENGTH - 1)
    .radiusArc((R - 1, LENGTH), -1)
    .lineTo(0, LENGTH).close()
    .revolve(360, (0, 0, 0), (0, 1, 0))
)
r = r.cut(cyl(BORE, -1, LENGTH + 1)).cut(cyl(HEAD_DIA, LENGTH - HEAD_DEPTH, LENGTH + 1))

show_object(r, name="PLASTIC_GRDY_HANDLE")
