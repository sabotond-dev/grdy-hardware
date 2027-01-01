
## ASSEMBLY-GRDY

The whole module with all 92 parts in their places, without the wires.

| File | For |
| --- | --- |
| `ASSEMBLY-GRDY.FCStd` | FreeCAD 1.1. Saved by FreeCAD itself, no addon needed |
| `ASSEMBLY-GRDY.step` | Any other CAD program |

---

## Names

Every part carries its part number. Copies are counted with a dot, so `SCREW-M1.6x8.2` is the second SCREW-M1.6x8.

- `PLASTIC_GRDY_…` and the bought parts of GRDY have their source in `Mechanical/Design`. The shapes here are the same.
- `PLASTIC-CANVAS`, `PCBA-VSNX`, `PCBA-INTERFACE`, the switches, key caps and screws of Grid are **simplified stand-ins**. Everything that touches or neighbours a part of GRDY is at its real size. For their full shape take the files of [grid-hardware](https://github.com/intechstudio/grid-hardware).
- PCBA-VSNX-SPACER is 1.1 mm high here and the nuts on PCBA-VSNX 2.2 mm. In reality they are 1.2 and 2.5 mm, so the key plate stands 0.2 mm higher in the real module. The key caps are at their real height.

---

## Frame

Millimetres, x to the right, y to the back, z up. The origin is the middle of the module, z 0 is the top of PCBA-VSNX. In `Mechanical/Design` the front panel, the crank block and the board support use the same frame. Axle, plug, wheel and arm have theirs on the axis of the crank, at (25, 0, 1). The jack holder has its own on the axis of the jack, at (44.3, 44.3), with x pointing at the corner. All other parts start at their own zero.
