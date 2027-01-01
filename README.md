# GRDY

A hurdy-gurdy that snaps onto your Grid.

The idea comes from my love for the tekerőlant, the Hungarian hurdy-gurdy. You turn a crank with one hand and play little keys with the other, and if you jerk the crank it starts to rasp (we call that recsegés). Around Szentes and Csongrád people still dance to it. It's a piece of Hungarian heritage and Grid comes from Budapest, so I figured the two should get along.

<img src="Documentation/Pictures/GRDY.jpg" width="640">

*What I hope it ends up looking like. The prototype in here gets a printed crank and a printed front panel, so don't expect it to be this pretty.*

It works a lot like the old one. The faster you crank the louder it gets, and when you stop, so does the sound. Give the crank a quick push and it buzzes. There are eight keys for the melody that feel how deep you press them, two buttons for the drones, a touch strip and a small screen. It makes the sound itself, you get it from the jack on top or over USB-C, and it sends MIDI and clicks onto your other modules like any Grid does.

Heads up before you order or solder anything: nobody has built one yet. So far it's all drawings and numbers, so please double-check them. The stuff I'm not sure about is at the [end of the specification](Documentation/GRDY%20Specification%20%28EN%29.md#what-nobody-knows-yet).

The housing, the main board and the interface boards come straight from [grid-hardware](https://github.com/intechstudio/grid-hardware) and I haven't changed a thing on them. Folders, part numbers and exports work like over there too.

Licence: GPL3

| To | Open |
|---|---|
| build it | [Build guide](Documentation/GRDY%20Build%20Guide%20%28EN%29.md), or as [PDF](Documentation/GRDY%20Build%20Guide%20%28EN%29.pdf) |
| check the numbers | [Specification](Documentation/GRDY%20Specification%20%28EN%29.md), [datasheet](Documentation/GRDY%20Technical%20Datasheet%20%28EN%29.md) |
| follow the wires | [Schematic](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-electrical/PCBA-GRDY_Schematic.pdf), [KiCad files](Electrical/Design/PCBA-GRDY/) |
| look inside | [Assembly](Mechanical/Assembly/) for FreeCAD, and as STEP |
| print it | [Print files](Mechanical/Experiment/GRDY_Prototype/mfg/) |

# Mechanical components

| Component                 | Part number          | Type       | Preview | Links        |
|---------------------------|----------------------|------------|---------|--------------|
| Front panel, printed | PLASTIC_GRDY_FRONT_PANEL | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_FRONT_PANEL.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_FRONT_PANEL/PLASTIC_GRDY_FRONT_PANEL.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_FRONT_PANEL.zip) |
| Crank block | PLASTIC_GRDY_CRANK_BLOCK | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_CRANK_BLOCK.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_CRANK_BLOCK/PLASTIC_GRDY_CRANK_BLOCK.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_CRANK_BLOCK.zip) |
| Axle | PLASTIC_GRDY_AXLE | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_AXLE.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_AXLE/PLASTIC_GRDY_AXLE.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_AXLE.zip) |
| Plug for the magnet | PLASTIC_GRDY_MAGNET_PLUG | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_MAGNET_PLUG.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_MAGNET_PLUG/PLASTIC_GRDY_MAGNET_PLUG.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_MAGNET_PLUG.zip) |
| Wheel | PLASTIC_GRDY_WHEEL | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_WHEEL.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_WHEEL/PLASTIC_GRDY_WHEEL.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_WHEEL.zip) |
| Arm | PLASTIC_GRDY_ARM | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_ARM.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_ARM/PLASTIC_GRDY_ARM.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_ARM.zip) |
| Handle | PLASTIC_GRDY_HANDLE | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_HANDLE.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_HANDLE/PLASTIC_GRDY_HANDLE.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_HANDLE.zip) |
| Sleeve of the handle | PLASTIC_GRDY_SLEEVE | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_SLEEVE.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_SLEEVE/PLASTIC_GRDY_SLEEVE.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_SLEEVE.zip) |
| Knob for the resistance | PLASTIC_GRDY_KNOB | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_KNOB.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_KNOB/PLASTIC_GRDY_KNOB.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_KNOB.zip) |
| Support under the main board | PLASTIC_GRDY_BOARD_SUPPORT | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_BOARD_SUPPORT.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_BOARD_SUPPORT/PLASTIC_GRDY_BOARD_SUPPORT.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_BOARD_SUPPORT.zip) |
| Key plate, if there is no PCBA-VSNX-PLATE | PLASTIC_GRDY_KEY_PLATE | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_KEY_PLATE.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_KEY_PLATE/PLASTIC_GRDY_KEY_PLATE.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_KEY_PLATE.zip) |
| Strip plate, holds four wires | PLASTIC_GRDY_STRIP_PLATE | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_STRIP_PLATE.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_STRIP_PLATE/PLASTIC_GRDY_STRIP_PLATE.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_STRIP_PLATE.zip) |
| Drone button, two of them | PLASTIC_GRDY_DRONE_BUTTON | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_DRONE_BUTTON.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_DRONE_BUTTON/PLASTIC_GRDY_DRONE_BUTTON.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_DRONE_BUTTON.zip) |
| Jack holder, two halves | PLASTIC_GRDY_JACK_HOLDER | Fabricated | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_JACK_HOLDER-A.png" width="100"> | [[Source]](Mechanical/Design/PLASTIC_GRDY_JACK_HOLDER/PLASTIC_GRDY_JACK_HOLDER.py) [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PLASTIC_GRDY_JACK_HOLDER.zip) |
| Ball bearing 12 x 18 x 4, two | BEARING-6701ZZ | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/BEARING-6701ZZ.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Disc magnet, magnetised across | MAGNET-D4x2 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/MAGNET-D4x2.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Screw of the handle | SCREW-M4x30 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/SCREW-M4x30.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Screw in the axle | SCREW-M4x20-HEX | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/SCREW-M4x20-HEX.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Nut, two | NUT-M4 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/NUT-M4.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Washer | WASHER-M4 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/WASHER-M4.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Felt ring under the wheel | FELT-22x16 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/FELT-22x16.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Felt ring under the knob | FELT-16.5x5 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/FELT-16.5x5.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Angle sensor board | PCBA-AS5600 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PCBA-AS5600.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Sound board | PCBA-PCM5102 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PCBA-PCM5102.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Touch board | PCBA-MPR121 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PCBA-MPR121.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Display | PCBA-OLED-128x32 | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PCBA-OLED-128x32.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Audio jack | SMT-JACK-PJ320D | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/SMT-JACK-PJ320D.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |
| Push switch, two | SMT-BUTTON-TS1061B | Purchased | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/SMT-BUTTON-TS1061B.png" width="100"> | [[Download]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-mechanical/PURCHASED_GRDY.zip) |

Shared sizes live in [PLASTIC_GRDY_BASE](Mechanical/Design/PLASTIC_GRDY_BASE/PLASTIC_GRDY_BASE.py). The names are written with underscores because Python imports them, as with ALU_FP_BASE. Where to buy the purchased parts stands in the build guide.

# Grid components

Taken from grid-hardware, unchanged.

| Component                 | Part number          | Count | Links        |
|---------------------------|----------------------|-------|--------------|
| Lower housing | PLASTIC-CANVAS | 1 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/PLASTIC-CANVAS.zip) |
| Mapmode button | PLASTIC-MAPMODE | 1 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/PLASTIC-MAPMODE.zip) |
| Main board, without wheel and screen | PCBA-VSNX | 1 | [[schematic]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-VSNX_Schematic.pdf) [[STEP]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-VSNX-3D.step) |
| Interface board | PCBA-INTERFACE | 4 | [[schematic]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-INTERFACE_Schematic.pdf) [[STEP]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-INTERFACE-3D.step) |
| Spacer board | PCBA-VSNX-SPACER | 2 | [[schematic]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-VSNX-SPACER_Schematic.pdf) [[STEP]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-VSNX-SPACER-3D.step) |
| Key plate | PCBA-VSNX-PLATE | 1 | [[schematic]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-VSNX-PLATE_Schematic.pdf) [[STEP]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-electrical/PCBA-VSNX-PLATE-3D.step) |
| Hall switch | THT-HALL-SWITCH | 8 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/THT-HALL-SWITCH.zip) |
| Low profile keycap | PLASTIC-LOW-PROFILE-KEYCAP | 8 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/PLASTIC-LOW-PROFILE-KEYCAP.zip) |
| Crown | SPACER | 2 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/SPACER.zip) |
| Metric corner screw | SCREW-M1.6x16 | 4 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/SCREW-M1.6x16.zip) |
| Metric PCB screw | SCREW-M1.6x8 | 5 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/SCREW-M1.6x8.zip) |
| Metric PCB screw | SCREW-M1.6x5-C | 4 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/SCREW-M1.6x5-C.zip) |
| Lightpipe | PLASTIC-LIGHTPIPE | 1 | [[Download]](https://github.com/intechstudio/grid-hardware/releases/download/nightly-mechanical/PLASTIC-LIGHTPIPE.zip) |

## PCB Frontpanel
| Component                 | Part number          | Preview | Links        |
|---------------------------|----------------------|---------|--------------|
| GRDY Frontpanel | FP-GRDY | <img src="https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-electrical/FP-GRDY-3D_top.png" width="150"> | [[STEP]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-electrical/FP-GRDY-3D.step) [[PCB3D]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-electrical/FP-GRDY-blender_export.pcb3d) [[Gerber]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-electrical/FP-GRDY-gerber.zip) |

FP-GRDY is the flat 1 mm panel of the product, with the touch strip etched into its back. The prototype does not use it: its printed PLASTIC_GRDY_FRONT_PANEL also carries the small boards.

## Electrical components

| Component                 | Part number          | Links        |
|---------------------------|----------------------|--------------|
| GRDY prototype, wiring | PCBA-GRDY | [[schematic]](https://github.com/sabotond-dev/grdy-hardware/releases/download/nightly-electrical/PCBA-GRDY_Schematic.pdf) [[BOM]](Electrical/Bill%20Of%20Materials/Raw/Bill%20Of%20Materials%20GRDY.csv) |

There is no board of our own yet. Thirty wires join the bought boards to free pads of PCBA-VSNX, and PCBA-GRDY shows each of them with the number it has in the build guide. For the board that follows, PCBA-AMY in grid-hardware already has a DAC, an output stage and an audio jack.

## Firmware

GRDY runs Grid's own firmware with one more component. That branch is not public yet.

# Desktop Tools Used
- FreeCAD
- KiCAD
# Command-Line Tools Used
- CadQuery
- OpenSCAD
- KiBOT

# What comes from where

From grid-hardware at commit e42f4c5: the scripts and workflows in `.github/workflows`, cut down to the parts of GRDY, `FP-GENERIC.kibot.yaml`, `check_silkscreen.sh`, the project settings, and the footprints FP_BUTTON and FP_LED_TIGHT.

New: everything named GRDY, the footprints FP_CRANK, FP_OLED, FP_DRONE and FP_TOUCHSTRIP, and the symbols in `sabo_basics.kicad_sym`.

# Related projects

Two electronic hurdy-gurdies came before GRDY, both whole instruments to play on your lap: [MidiGurdy](https://midigurdy.com/) by Marcus Weseloh, whose [software](https://github.com/midigurdy/midigurdy) is open, and [Digi-Gurdy](https://hackaday.io/project/165251-the-digi-gurdy-and-diginerdygurdy) by John Dingley.
