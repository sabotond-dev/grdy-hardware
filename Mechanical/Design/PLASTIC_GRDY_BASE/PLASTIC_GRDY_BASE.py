import math

import cadquery as cq

# Shared GRDY sizes - single source of truth for everything that two or more
# of the printed parts depend on, so they can't silently drift apart.
#
# Frame of every part that lies in the module: mm, x to the right, y to the
# back, z up. The origin is the middle of the module, z 0 is the top of
# PCBA-VSNX, which lies in PLASTIC-CANVAS turned a quarter clockwise (USB-C on
# the right). The turning parts (axle, plug, wheel, arm) have their own frame
# on the crank's axis, AXIS_Z above z 0.

# ====================== HOUSING (PLASTIC-CANVAS) ============ #

PANEL_STEP_Z = 8.44       # the step inside the rim that the panel lies on
PANEL_TOP_Z = 9.44
PANEL_SIDE = 105.5
CORNER_SCREW = 50         # SCREW-M1.6x16, at (+-50, +-50)
BOARD_POST = 26.67        # the four posts that carry the main board

# Room inside the walls of the housing, one quarter of it. The cut corners
# follow the housing's corner posts.
INSIDE_CORNER = [
    (49.9, 43.9), (48.4, 45.4), (48.4, 47.4),
    (47.4, 48.4), (45.4, 48.4), (43.9, 49.9),
]

# ====================== KEYS ================================ #

# Same grid as BU16 (BUTTON_SPACING in ALU_FP_BASE), two columns of four.
KEY_PITCH = 25.875
KEY_X = (-1.5 * KEY_PITCH, -0.5 * KEY_PITCH)
KEY_Y = tuple(k * KEY_PITCH for k in (-1.5, -0.5, 0.5, 1.5))

# ====================== CRANK =============================== #

CRANK_X = 25
CRANK_Y = 0
AXIS_Z = 1                # z 0 of the turning parts, above the main board
CRANK_REACH = 21.5        # axle to handle
WHEEL_DIA = 52
WHEEL_TOP_Z = 18.75       # in the frame of the turning parts
AXLE_DIA = 11.9
AXLE_BORE = 12.2          # wheel and arm
AXLE_FLAT_X = 5.15        # the flat that turns the axle with the arm
M4_HOLE = 4.4
M4_NUT = 7.2              # pocket for an M4 nut, across the flats
BEARING_SEAT = 18.2       # two 6701ZZ, 12 x 18 x 4
TOWER_DIA = 24            # round wall about the bearings
TOWER_TOP_Z = 16.85

# ====================== DISPLAY, STRIP, BUTTONS ============= #

DISPLAY_X = 16.8
TOP_ROW_Y = 43.6          # display at +, touch strip at -
STRIP_X = 25
STRIP_COVER = 0.7         # plastic between the finger and the strip's wires
DRONE_X = (40.75, 45.85)
DRONE_Y = 32.4

# ====================== JACK ================================ #

# The jack stands upright in the back right corner and opens on top, so that
# a cable blocks none of the four sides. Its holder has its own frame here,
# with x pointing at the corner.
JACK_X = 44.3
JACK_Y = 44.3
JACK_SCREW = 8.061        # from the jack to both screws: (50, 50), (38.6, 38.6)
INNER_SCREW = 38.6


# ====================== HELPERS ============================= #

def box(w, d, z0, z1, x=0, y=0, r=0):
    """Box from z0 to z1 with its middle at (x, y), upright edges rounded by r."""
    b = cq.Workplane("XY").workplane(offset=z0).center(x, y).rect(w, d).extrude(z1 - z0)
    return b.edges("|Z").fillet(r) if r else b


def cyl(dia, z0, z1, x=0, y=0):
    """Round rod from z0 to z1."""
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(dia / 2).extrude(z1 - z0)


def prism(points, z0, z1):
    """Any closed outline, extruded from z0 to z1."""
    return cq.Workplane("XY").workplane(offset=z0).polyline(points).close().extrude(z1 - z0)


def hexagon(across, z0, z1, x=0, y=0, turn=0):
    """Hexagon by its width across the flats. With turn=0 a corner looks at +x."""
    dia = across / math.cos(math.pi / 6)
    h = cq.Workplane("XY").workplane(offset=z0).polygon(6, dia).extrude(z1 - z0)
    return h.rotate((0, 0, 0), (0, 0, 1), turn).translate((x, y, 0))


def slot(p1, p2, width, z0, z1):
    """Long hole between two points, round at both ends."""
    (x1, y1), (x2, y2) = p1, p2
    length = math.hypot(x2 - x1, y2 - y1)
    angle = math.degrees(math.atan2(y2 - y1, x2 - x1))
    return (
        cq.Workplane("XY").workplane(offset=z0)
        .center((x1 + x2) / 2, (y1 + y2) / 2)
        .slot2D(length + width, width, angle).extrude(z1 - z0)
    )


def turned(points, x=0, y=0):
    """Solid of revolution from a half section, given as (radius, z) points."""
    return (
        cq.Workplane("XZ").polyline(points).close()
        .revolve(360, (0, 0, 0), (0, 1, 0)).translate((x, y, 0))
    )


def side_prism(points, x0, x1):
    """Outline seen from the right, given as (y, z) points, from x0 to x1."""
    return cq.Workplane("YZ").workplane(offset=x0).polyline(points).close().extrude(x1 - x0)


def front_prism(points, y0, y1):
    """Outline seen from the front, given as (x, z) points, from y0 to y1."""
    # The XZ plane looks at -y, so it is placed at y1 and extruded to y0.
    return cq.Workplane("XZ").workplane(offset=-y1).polyline(points).close().extrude(y1 - y0)


def at(shape, places):
    """The same solid at several (x, y) places, joined."""
    joined = None
    for x, y in places:
        one = shape.translate((x, y, 0))
        joined = one if joined is None else joined.union(one)
    return joined


def inside_walls(z0, z1):
    """Plate that fills the room inside the housing's walls."""
    q = INSIDE_CORNER
    points = (
        q
        + [(-x, y) for x, y in reversed(q)]
        + [(-x, -y) for x, y in q]
        + [(x, -y) for x, y in reversed(q)]
    )
    return prism(points, z0, z1)
