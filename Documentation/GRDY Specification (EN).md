# GRDY Specification

Revision of 1 January 2027. **This is a concept. Nobody has built it yet**, so nothing here was measured on a real module. The sizes come from the 3D model and from the KiCad and FreeCAD files of [grid-hardware](https://github.com/intechstudio/grid-hardware) (commit e42f4c5), the electrical values from data sheets, the loads and currents from calculation.

## Specification Summary

| | |
| --- | --- |
| What it is | A hurdy-gurdy as a Grid module. The crank is the bow, eight keys play the melody, two drones sound under it |
| Size | 106.6 x 106.6 mm, one Grid module. 56.8 mm high from the feet to the top of the handle |
| Weight | About 190 g |
| Taken from VSN1, unchanged | PLASTIC-CANVAS, PCBA-VSNX, four PCBA-INTERFACE, switches, key caps, spacers, screws |
| New | Crank, front panel, holder of the audio jack, touch strip, a sound board |
| Docking | On all four sides, through the normal contacts |
| Sound | Own synth. 3.5 mm stereo jack on top, and USB-C audio at 48 kHz |
| MIDI | Over its own USB-C and through other modules |
| Power | 5 V from USB-C or from a neighbour |

## GRDY Features

| Element | What it does |
| --- | --- |
| Crank | Speed is loudness. Standing still is silence. A short push from the wrist makes the bridge buzz. A knob in the middle sets how heavy it turns |
| Eight keys | D4 to D5. The last one pressed sounds. Easing off a key bends the note down, up to 70 cents |
| Touch strip | Left the bow is smooth. Further right the push buzzes more easily, at the far right it buzzes all the time |
| Two drone buttons | Low D and A, on and off |
| Display | Drones, note, depth of the key, wave of the sound |
| Audio jack | Line output, in the back right corner, opening upward |

## Mechanical design

The frame for every number: millimetres, x to the right, y to the back, z up. The origin is the middle of the module, z 0 is the top of the main board.

### Form factor

One Grid module, 106.6 mm square, with the keys on the grid of BU16 (25.875 mm). The main board lies a quarter turn clockwise from how it lies in a VSN1, so that the eight keys stand on the left and USB-C leaves on the right.

Nothing reaches outside the square. The handle turns on a radius of 21.5 mm round (25, 0), its outer edge ends at x 53.0, the wall of the housing at 53.3.

### Plastic housing

PLASTIC-CANVAS from the shelf. **It is not drilled or cut.** All screws catch the brass inserts that are already in it:

| Screw | Place | Insert | Thread in use |
| --- | --- | --- | --- |
| SCREW-M1.6x16, three corners | (±50, ±50) | 4 mm | 3.1 mm |
| SCREW-M1.6x16 at the jack | (50, 50) | 4 mm | 1.9 mm |
| SCREW-M1.6x8, crank block | (26.67, ±26.67) | 3 mm | 1.3 mm |
| SCREW-M1.6x8, crowns | (-26.67, ±26.67) | 3 mm | 1.5 mm |

### Front panel

There are two, for two purposes:

- **PLASTIC_GRDY_FRONT_PANEL** is for the prototype. It is printed and carries the small boards on its underside. On the step of the housing it is 1 mm thick, as any Grid front panel, and inside the walls it reaches down to z 5.04.
- **FP-GRDY** is for the product: a flat 1 mm board like every front panel of Grid, with the touch strip etched into its back side.

| Opening | Size | Place |
| --- | --- | --- |
| Keys | 19.8 square for the print, 19.0 on FP-GRDY as on the panels of VSN1 | x -38.81 and -12.94, y ±12.94 and ±38.81 |
| Crank | 25.2 round | (25, 0) |
| Display | 25.6 x 8 | (16.8, 43.6) |
| Drone buttons | 10.5 x 5.4 | (43.3, 32.4) |
| Touch strip, a dish 0.4 deep | 46.8 x 7 | (25, -43.6) |
| Light pipe | 3.05 round | (47.5, -17) |
| Jack holder | One way round only | (44.3, 44.3) |

### Crank

From the bottom to the top: PLASTIC_GRDY_BOARD_SUPPORT lies between the floor of the housing and the main board, so that the crank does not bend the board. PLASTIC_GRDY_CRANK_BLOCK stands on the main board and holds two 6701ZZ bearings (12 x 18 x 4) in a tower 24 mm across. The axle is 11.9 mm, closed below by a plug with the magnet, 1 mm above the angle sensor. Wheel (52 mm) and arm sit on the axle and are pressed onto a felt ring by the knob. That sets the resistance.

### Audio jack

The jack stands upright in the back right corner and opens on top, so a cable blocks none of the four sides. Its holder is made of two halves that close round the jack. They meet along the line through both screws, so the screws also hold them together.

With an angled plug, 14 mm high, whose cable leaves over the corner:

| To | Distance |
| --- | --- |
| Handle | 17.4 |
| Arm | 17.2 |
| Wheel | 19.2 |
| Nearest knob of a module at the right | 7.3 |

Between two modules the cable has a lane of 10 mm between key caps and of 14 mm between knobs.

### Fits and gaps

How tight a P1S prints these fits is not known.

| Fit | Printed size | Counterpart |
| --- | --- | --- |
| Bearing seat | 18.2 | Bearing, 18 |
| Axle | 11.9 | Bearing bore, 12 |
| Bore of arm and wheel | 12.2 | Axle, 11.9 |
| Pocket of the angle sensor | 23.5 | Board, 23 |
| Opening in the key plate | 14.1 | Switch, 13.9 |
| Sleeve of the handle | 6.9 | Bore of the handle, 7.3 |

The narrowest gaps in the closed module: 0.2 between sound board and panel, 0.25 between jack holder and rim of the housing, 0.28 between jack holder and the nearest light of the main board (0.13 to 0.23 by the heights in the KiCad file), 0.3 between the angle sensor and the tallest chip below it, 0.4 between sound board and display. The sizes of the small boards were taken from the shops' photos. Please measure them when they arrive.

### Loads

Estimates for parts printed in PLA. A margin of 2 means that it takes twice the load.

| Load | Estimated margin | Wanted |
| --- | --- | --- |
| Shove of 30 N at the handle, on the axle | 4.6 | 2 |
| The same shove, on the crank block | 2.6 | 2 |
| Cranking with 8 N for 200 hours, on the axle | 5.7 | 4 |
| Lifting at the handle with 50 N | 2.6 | 2 |
| Audio plug pressed in with 30 N | 3.7 | 2 |
| Knock of 20 N against the audio plug, on its holder | 2.09 | 2 |
| The same knock, on the screw post of the crank block | 2.05 | 2 |
| Thumb of 20 N between the keys | 3.9 | 2 |
| Thumb of 20 N beside the crank | 2.5 | 2 |
| Thumb of 20 N on a drone button | 2.3 | 2 |

The two knocks against the plug are the weak spot: a poorly printed part falls below 1 there. Someone qualified should check this table before others use the module.

## Interface design

### Magnets

Those of PLASTIC-CANVAS, unchanged.

### Pogo pins

Those of PCBA-VSNX, unchanged.

### Interface Board

PCBA-INTERFACE on all four sides, unchanged. Power and Grid messages go through the contacts as with any module. **Sound does not.** It leaves through GRDY's own jack or its own USB-C.

The back one gets one wire: pad TP15 is the net +5F, which the springs join to the 5 V of the main board. It feeds the sound board.

## Physical composition

| z | Layer |
| --- | --- |
| 48.75 | Top of the handle |
| 19.75 to 24.75 | Arm |
| 11.3 to 19.75 | Wheel |
| 16.0 | Top of the jack's collar |
| 12.78 | Top of the key caps |
| 8.44 to 9.44 | Front panel, on the step of the housing |
| 3.3 to 8.3 | Display, sound board, touch board and strip plate, hanging under the panel |
| 0 to 16.85 | Crank block with its tower |
| 2.4 to 3.6 | Key plate |
| 0 to 2.4 | Two PCBA-VSNX-SPACER, under the keys only |
| -1.6 to 0 | PCBA-VSNX |
| -3.5 to -1.7 | Board support |
| -7.5 to -5.5 | Floor of the housing |
| -8 | Rubber feet |

## Main PCB

PCBA-VSNX without its wheel and its screen. All wires go to pads that are free then. The whole wiring is [PCBA-GRDY](../Electrical/Design/PCBA-GRDY/), with the same wire numbers as in the build guide.

| Pad | Net | Goes to |
| --- | --- | --- |
| J901.1 | +3V3 | Angle sensor and display, from there to the touch board |
| J901.4 | GND | Angle sensor |
| J907.1 | GND | Sound board, from there to the display and the touch board |
| J907.2 | GPIO48 | Sound board, BCK |
| J907.3 | GPIO47 | Sound board, LCK |
| J907.4 | GPIO34 | Sound board, DIN |
| J908.1 | GPIO16 | SDA |
| J908.2 | GPIO18 | SCL. On revision A it is GPIO33 |
| J908.4 | GND | DIR of the angle sensor |
| SW1001.1, SW1001.2 | D0, GND | Drone I |
| SW1002.1 | D1 | Drone II |
| PCBA-INTERFACE, TP15 | +5F | Sound board, VIN |

J901.3 and J908.3 are live pins of the RP2040 (GPIO 10 and 11). They stay free and get a piece of tape before anybody solders beside them. J902 stays empty.

**Power.** U601, an LN1134A332MR-G, makes the 3.3 V and gives 300 mA at most. By estimate it carries about 153 mA in GRDY, much the same as in a VSN1 (about 156 mA). Only the sound board is on 5 V. There is no fuse in that wire.

**USB.** One cable in the whole system, as always with Grid.

## [HW Component] Keys

The eight hall sensors of PCBA-VSNX with THT-HALL-SWITCH and PLASTIC-LOW-PROFILE-KEYCAP.

| Key | Place x, y | Note | Sensor | Element in Grid |
| --- | --- | --- | --- | --- |
| 1 | -38.81, -38.81 | D4 | U909 | 7 |
| 2 | -38.81, -12.94 | F4 | U906 | 6 |
| 3 | -38.81, 12.94 | A4 | U905 | 5 |
| 4 | -38.81, 38.81 | C5 | U902 | 4 |
| 5 | -12.94, -38.81 | E4 | U908 | 3 |
| 6 | -12.94, -12.94 | G4 | U907 | 2 |
| 7 | -12.94, 12.94 | B4 | U904 | 1 |
| 8 | -12.94, 38.81 | D5 | U901 | 0 |

## [HW Component] Angle sensor

AS5600, 12 bit, on a ready-made board of 23 mm. I2C address 0x36. A disc magnet of 4 x 2 mm, magnetised across its diameter, turns 1 mm above the chip. Boards of this kind are set to 3.3 V by a small resistor, R1. Check that it is there.

## [HW Component] Touch strip

Four fields that run into each other as zigzags, 11.4 mm apart, 46 mm long in all. In the prototype they are bare wires in the grooves of PLASTIC_GRDY_STRIP_PLATE under 0.7 mm of PLA. In FP-GRDY they are copper on the back side.

An MPR121 reads them, I2C address 0x5A, electrodes 0, 1, 9 and 8 from left to right. A resistor of 1 kilohm in each wire would protect it from static shocks. It is not in the prototype.

## [HW Component] Display

SSD1306, 128 x 32, 0.91 inch, I2C address 0x3C.

Angle sensor, touch board and display share one bus at 400 kHz, on up to 24 cm of thin wire. The pull-ups are those on the boards. If the display has none, add 4.7 kilohm from each line to 3.3 V, or go down to 200 kHz.

## [HW Component] Sound board

GY-PCM5102 with a PCM5102A, I2S at 48 kHz, no master clock, SCK to GND. Its two regulators make 3.3 V from the 5 V. The four bridges on its back: 1 (FLT), 2 (DEMP) and 4 (FMT) at L, 3 (XSMT) at H. At L the third one keeps it silent.

The jack is a line output. Use line inputs only, with phantom power off. If it hums with a laptop on its charger, an isolating transformer in the audio cable cures it.

## [FW Component] Sound

The synth runs on core 0 of the ESP32-S3, 64 samples at a time at 48 kHz, and goes to the jack and to USB alike. By a count of the machine code it needs 47 to 59 percent of that core at 160 MHz, more with buzz. Nobody has measured it.

## [FW Component] USB

USB MIDI, USB audio (an input named GRDY) and the port for Grid Editor. To make room, keyboard and mouse actions do not work over GRDY's own USB. Through another module's cable they do.

| What you do | MIDI |
| --- | --- |
| Play the keys | Channel 1, notes D4 to D5 |
| Switch the drones | Channel 2, notes 38 (D2) and 45 (A2) |
| Turn the crank faster | CC 11 on both channels |
| Push from the wrist | CC 16 |
| Slide along the strip | CC 74 |
| Press a key deeper | Channel pressure, and pitch bend when easing off. Set the receiver to 2 semitones |

## [FW Component] Grid Protocol

GRDY answers as a VSN1L, so neighbours and Grid Editor work as they are. The crank is the wheel (element 8), the keys are elements 0 to 7, drone I is element 9 and drone II element 10. At every stop of the crank a note-off goes out for all of its notes, so that none of them hangs.

The program is a branch of Grid's firmware and not public yet. It builds. It has never been on a board.

## What nobody knows yet

- Whether the program runs on the board.
- How the keys feel. The depth at which a note starts is a guess.
- How well the strip feels a finger through 0.7 mm of plastic.
- Whether the processor has enough time for everything at once.
- How loud the jack is, and whether it hums.
- Where the picture sits behind the window, because the shop gives no drawing of the display.
- Whether a finger on drone button I gets in the way of the turning handle.
- How much room an angled plug really leaves beside the crank.

## The board that comes next

If the prototype plays well, one PCBA takes the place of the loose boards and the wires. Most of what it needs is already in grid-hardware: PCBA-AMY has a PCM5101, an output stage with a TL074 and the jack PJ-3583-B. What is new is the angle sensor under the axle, the touch sensor for the strip in FP-GRDY, and a display on a flat cable. Parts of the crank would then be turned from aluminium and steel, the handle from walnut.
