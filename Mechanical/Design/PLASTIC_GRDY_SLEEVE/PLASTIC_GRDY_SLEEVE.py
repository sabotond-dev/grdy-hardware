import os
import sys

_design_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _design_dir not in sys.path:
    sys.path.insert(0, _design_dir)

from PLASTIC_GRDY_BASE.PLASTIC_GRDY_BASE import (
    M4_HOLE,
    cyl,
)

# SCREW-M4x30 clamps this tube to the arm. The handle turns round it.

OUTSIDE = 6.9
LENGTH = 18.9             # 0.3 longer than the handle's bore, so the handle
                          # stays free when the screw is tight

r = cyl(OUTSIDE, 0, LENGTH).cut(cyl(M4_HOLE, -1, LENGTH + 1))

show_object(r, name="PLASTIC_GRDY_SLEEVE")
