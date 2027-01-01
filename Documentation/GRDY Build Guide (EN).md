# Build guide: GRDY in the Grid housing

1 January 2027. Nobody has built one yet.

## What you are building

GRDY is a hurdy-gurdy that snaps onto your Grid. It has the normal housing and a VSN1 main board, so it connects on all four sides. You crank it to make it sound, and its eight keys feel how deep you press them.

![GRDY in the Grid housing, seen from the front right. Named are the eight keys, the knob, the crank handle, the display, the jack that opens upward, the two drone buttons, the USB-C socket, the contacts and the touch strip](Pictures/title.png)

Nothing gets cut or drilled. The jack points up in the back right corner, in a small holder on GRDY’s own front panel. The cable leaves over that corner, away from the crank, and lies between the modules next to it. All four sides stay free.

![GRDY from above among other modules. The jack with an angled plug stands in the back right corner, 17 mm away from the path of the handle, and its cable lies in the lane between two modules](Pictures/jack_top.png)

| What | How |
| --- | --- |
| Connects | On all four sides, with the normal magnets and contacts. Power, Grid’s messages and MIDI pass through |
| Sound | Comes out of GRDY’s own jack or USB-C. The contacts carry none |
| With a cable in the jack | All four sides stay free, so GRDY can stand anywhere in the grid. Only a cable in its own USB socket still takes the right side |
| Time | One print, then three evenings |
| Cost | About 17,600 Ft with two of the three deliveries. Filament, felt, foam tape, module parts and tools are not in it |
| Skills | Careful hands and fine soldering: thirty thin wires |
| State | Checked on the computer only. Nobody has built one yet |

**How this works.** There are 33 steps. “Done when” says what you should see before you move on. If you see something else, stop and look in “If something does not work”. The whole module in 3D is in [ASSEMBLY-GRDY](../Mechanical/Assembly/), for FreeCAD or any other CAD program.

**Left, right, front and back** always mean GRDY lying in front of you, keys on the left, USB socket on the right.

**If you know electronics,** start with “Wiring” and “For the hardware team”. The pins, sizes and loads are there, and what to check before anyone orders anything.

## Get the module parts

Ask the hardware team for these. They’re all normal VSN1 parts. The housing stays as it is. The main board and one contact board only get some wires soldered on.

| Part | Count | Name in the hardware folder |
| --- | --- | --- |
| Lower housing with its magnets, threaded inserts, side button and feet | 1 | PLASTIC-CANVAS, PLASTIC-MAPMODE |
| Main board, without wheel and screen | 1 | PCBA-VSNX |
| Contact board | 4 | PCBA-INTERFACE |
| Spacer board | 2 | PCBA-VSNX-SPACER |
| Key plate | 1 | PCBA-VSNX-PLATE |
| Key switch | 8 | THT-HALL-SWITCH |
| Key cap with light window | 8 | PLASTIC-LOW-PROFILE-KEYCAP |
| Crown, the round spacer | 2 | SPACER |
| Corner screw | 4 | SCREW-M1.6x16 |
| Screw M1.6 x 8 | 5 | SCREW-M1.6x8 |
| Screw M1.6 x 5 with flat head | 4 | SCREW-M1.6x5-C |
| Light pipe | 1 | PLASTIC-LIGHTPIPE |

A whole VSN1 works too, but then somebody who solders a lot has to take the wheel and the screen off its board. If the lab has thin wire-wrap wire, AWG30, take three metres in different colors. Then you don’t need the telephone cable.

## Print the parts

All 16 pieces fit on one plate. They’re drawn to print without supports.

1. Open [`GRDY_Prototype.3mf`](../Mechanical/Experiment/GRDY_Prototype/mfg/) in Bambu Studio. Pick the P1S with the 0.4 mm nozzle, and your PLA.
2. Each part should bring its own settings. If they don’t match the table below, set them by hand.
3. Press Slice plate. If it complains about places, press Arrange first.
4. Print. It takes about 50 g of filament, any color. For a second color, move the handle, the wheel or the two drone buttons to a plate of their own.

| Part | Layer | Walls | Infill |
| --- | --- | --- | --- |
| Front panel | 0.2 mm | 3 | 40 % |
| Crank block, wheel | 0.2 mm | 4 | 60 % |
| Key plate, support, knob | 0.2 mm | 4 | 100 % |
| Arm | 0.2 mm | 5 | 100 % |
| Both halves of the jack holder, plug, sleeve | 0.12 mm | 4 | 100 % |
| Handle | 0.12 mm | 4 | 60 % |
| Axle | 0.12 mm | 5 | 100 % |
| Strip plate, drone buttons | 0.12 mm | 3 | 100 % |

Nobody has printed them yet, or opened this file in Bambu Studio. So after slicing, check two spots in the preview first: the shallow dish of the touch strip and the pocket for the jack. Both bridge over air. Give the sleeve a brim, and keep it away from the front left corner of the plate.

**Done when** no corner has lifted and you can count 16 pieces: crank block, axle, plug, wheel, arm, sleeve, handle, knob, support, key plate, front panel, strip plate, both halves of the jack holder and two drone buttons.

## Order the parts

About 17,600 Ft in all: 11,310 Ft at HESTORE, 1,990 Ft at elektrobot.hu, 1,544 Ft at csapagy.hu, plus delivery from the first two. Delivery from csapagy.hu, felt and foam tape come on top. Show the list to the hardware team first. They may have some of it. Prices are from 31 December 2026, with VAT.

| Part | What it does here | Count | Where |
| --- | --- | --- | --- |
| Sound board GY-PCM5102 | Turns the sound into a signal for the jack | 1 | HESTORE [100.433.41](https://www.hestore.hu/prod_10043341.html) |
| Angle sensor AS5600 with its magnet | Feels how fast the crank turns | 1 | HESTORE [100.463.14](https://www.hestore.hu/prod_10046314.html) |
| Display 0.91 inch, 128 x 32, SSD1306 | Shows the notes and the wave | 1 | HESTORE [100.403.88](https://www.hestore.hu/prod_10040388.html) |
| Jack 3.5 mm, PJ-320D | The sound output | 1 | HESTORE [100.427.67](https://www.hestore.hu/prod_10042767.html) |
| Push switch, 6 x 3.5 mm | Sits under a drone button | 2 | HESTORE [100.419.97](https://www.hestore.hu/prod_10041997.html) |
| Hexagon screw M4 x 20 | Sits in the axle, for the knob | 1 | HESTORE [100.384.39](https://www.hestore.hu/prod_10038439.html) |
| Socket screw M4 x 30 | Holds the handle | 1 | HESTORE [100.375.24](https://www.hestore.hu/prod_10037524.html) |
| Nut M4 | One in the wheel, one in the knob | 2 | HESTORE [100.231.20](https://www.hestore.hu/prod_10023120.html) |
| Washer M4 | Under the handle’s screw | 1 | HESTORE [100.231.12](https://www.hestore.hu/prod_10023112.html) |
| Superglue gel | Axle, sensor, panel | 1 | HESTORE [100.369.13](https://www.hestore.hu/prod_10036913.html) |
| Ribbon cable, 10 colors, 20 cm | The strip and a few wires. The third one is for practice | 3 | HESTORE [100.449.66](https://www.hestore.hu/prod_10044966.html) |
| Flat telephone cable, 6 x AWG30, 1 m | The thin wires in six colors | 1 | HESTORE [100.474.07](https://www.hestore.hu/prod_10047407.html) |
| Touch board MPR121 | Feels the finger on the strip | 1 | [elektrobot.hu](https://www.elektrobot.hu/termek.php?filename=5105.html&i=5105), 1,990 Ft |
| Ball bearing 12 x 18 x 4 mm, 61701 2Z or 6701ZZ | Lets the crank run light | 2 | [csapagy.hu](https://www.csapagy.hu/index.php?route=product%2Flist&keyword=12x18x4&description=1), 1,544 Ft for both |

To order the HESTORE part in one go, paste these lines into [Gyors megrendelés](https://www.hestore.hu/toolsandservice.php) and press Importálás kosárba. Nobody has tried this yet. If it finds nothing, take the dots out.

```
100.433.41;1
100.463.14;1
100.403.88;1
100.427.67;1
100.419.97;2
100.384.39;1
100.375.24;1
100.231.20;2
100.231.12;1
100.369.13;1
100.449.66;3
100.474.07;1
```

**Optional: an audio cable with an angled plug.** HESTORE has a 0.5 m one, VENTION BAKBD-T, [100.497.26](https://www.hestore.hu/prod_10049726.html), for about 1,390 Ft, not counted above. The plug is about 14 mm high. It ends a little above the lower end of the handle and leaves 17 mm next to it, room for one finger. I found no flatter one in the shops. If you ever see a plug of 8 mm or less, take it, because it stays below the handle. A straight plug fits too, but it’s about as tall as the handle.

**From a craft shop:** felt, 1 mm thick, 60 x 60 mm, and double-sided foam tape, 1 mm thick.

**From home or the lab:** thin solder with flux inside, insulating tape, thin shrink tube, a pen, a soft cloth, a towel, two books of the same thickness, about 5 cm, a small mirror, any 3.5 mm audio cable if you don’t order the angled one, a mixer or powered speakers with a line input, and another Grid module for the last test.

**Tools:** soldering iron with a fine tip, side cutters, tweezers, small Phillips screwdriver PH0, 3 mm hex key, craft knife and mat, compasses, multimeter, gloves, safety glasses. Also a computer with Chrome or Edge, and a USB-C cable that carries data, not only power.

## Evening one: the crank

Tonight you get to crank it and hear it on your computer. One hour of that is waiting for glue.

**On the table:** the bare main board, one contact board, crank block, axle, plug, wheel, arm, sleeve, handle and knob. For a first fit also the front panel, both drone buttons and both halves of the jack holder. Both bearings, the angle sensor with its magnet, both M4 screws, two nuts, the washer, the felt, the foam tape, the telephone cable and two ribbon cables. Superglue, insulating tape, gloves, glasses, the computer and its USB cable.

![Cut through the finished crank, with the name of every part from the knob down to the housing](Pictures/crank_cut.png)

### Step 1. Load the program

> The program isn’t in this repo. It’s a branch of Grid’s firmware that isn’t public yet. Ask me for its two `.uf2` files and the check page before you start.

Do this before you solder anything, then you know the board is fine. Touch a radiator or some other earthed metal first. Static shocks can hurt a bare board. Lay it on wood or paper, USB socket on the right, and close Grid Editor.

1. Hold down the small button in the middle of the board’s left edge.
2. Keep holding it and plug in the USB cable. A drive called GRID-S3 shows up, like a memory stick. Now let go.
3. Drag `grdy-02-untested.uf2` onto that drive. After a few seconds the drive goes away by itself. If Windows complains, ignore it.
4. The lights blink green. Open `grdy-check.html` in Chrome or Edge, press Connect and pick the one entry in the list.

**Done when** the first line says the main board runs.

If the drive never shows up, the board may be so new that it has no loader yet. The hardware team puts that on once.

From now on, leave that button alone. If you hold it while GRDY starts, it wipes the stored actions and what the keys have learned. And never let Grid Editor update the firmware. That puts the normal one back. If that’s what you want, do these steps again with `restore-stock-1.5.6.uf2`.

### Step 2. Check the printed parts, cut felt and foam

Pull off loose threads of plastic. Try both drone buttons in their opening in the front panel, then both halves of the jack holder together in theirs, from the front. The holder only fits one way round.

Cut two rings out of the felt. The large one is 22 mm across with a 16 mm hole, the small one 16.5 mm across with a 5 mm hole. Cut the hole first. They don’t have to be perfect.

Cut three pads out of the foam tape: two of 14 x 4 mm and one of 24 x 8 mm.

**Done when** both buttons slide in their opening by their own weight and the plate of the jack holder lies flat on the panel. If something sticks, scrape its edges a little with the knife.

### Step 3. Press in both bearings

Turn the crank block over. There’s a round hole in the middle of the square pocket. Push one bearing in until it stops, then the second one behind it. Only press on the outer ring. Pressing on the inner one damages the bearing.

**Done when** both sit straight and the inner rings turn freely under a fingertip. If a bearing is loose, wrap one layer of tape around it.

### Step 4. Glue the long screw into the axle

Gloves and glasses on. Superglue sticks skin together right away. Spread gel along the thread of the M4 x 20 hexagon screw. Push it into the axle from the wide end, turning as you go, until its head sits in the six-sided pocket.

**Done when** about 8 mm of thread sticks out at the thin end.

### Step 5. Close the axle with the magnet plug

Take the small magnet out of the angle sensor’s bag and test it first. Hold another magnet to its rim and turn it: one side has to pull, the opposite side has to push. If the whole rim does the same, it’s the wrong kind and the sensor can’t feel it turn. If it’s the right kind, glue it into the round pocket of the plug, level with the surface, either flat side out. Then glue the plug into the wide end of the axle, magnet outward, and leave it for an hour.

**Careful:** swallowed magnets can injure badly, so keep them away from children.

**Done when** you can see the magnet, it doesn’t move when you push it, and nothing sticks out past the end of the axle.

### Step 6. Push the axle through the bearings

Push it in from below by hand until its foot touches the bearing. Then put tape across the thread so it stays there for now.

**Done when** it turned without scraping before you taped it.

### Step 7. Glue the angle sensor below the axle

Time to solder. Do it on the table, away from the printed parts, with a window open. The tip is about 350 °C hot. It burns skin and melts the print.

A good joint goes like this:

1. Strip 2 mm of the wire, twist the strands if it has any, and put a little solder on the end.
2. Hold the tip against the metal of the hole or pad for two seconds, then touch the solder to the metal, not to the tip. A small flat drop is enough.
3. Lay the wire on the drop and heat both until the solder flows around the wire.
4. Take the iron away and hold still until the joint is solid.

It should look smooth. A ball sitting on top needs more heat. Practise on the spare ribbon cable first. All thirty wires in this guide lie flat on top like this. None goes through a hole, because there’s hardly any room behind the boards.

Cut five thin wires, 8 cm each, and solder them to the back of the sensor board, the side without the chip. Keep the joints lower than 2 mm, and don’t let solder join two holes.

| Wire | Hole on the angle sensor |
| --- | --- |
| Red | VCC |
| Black | GND |
| Yellow | SDA |
| Green | SCL |
| Blue | DIR |

![The angle sensor from the side with the chip, with the names of its seven holes and the five wires](Pictures/wire_sensor.png)

Turn the crank block over and take the tape off the axle. Push the sensor board into the square pocket until it stops, chip toward the axle. Its two rows of holes lie toward the two long arms of the block. One upper corner of the block is lower than the others. The row with SDA goes to the arm away from that corner.

Put a drop of glue on each of the four corners of the board, none near the axle. Then tape over the joints.

**Done when** the axle still turns freely and every wire holds when you pull it gently.

### Step 8. Solder the sensor to the main board

The pads for these wires are in four groups on the right half of the main board. Some pads in between still carry a signal, and there’s 5 V under the lacquer next to them. So first tape over the pads marked in the drawing, and never scrape the board. Keep the red joint at the back right lower than 2 mm, because a part of the crank block comes over it.

![The main board from above, with the names of the pads at the back left, back right and front left, which wire of steps 8 and 9 goes to each, and the three pads that get tape](Pictures/wire_board.png)

| Wire | Pad on the main board |
| --- | --- |
| Red | 3.3 V, back right |
| Black | GND, back right |
| Yellow | SDA, front left |
| Green | SCL, front left |
| Blue | GND, front left |

**Done when** no solder joins two pads and the multimeter doesn’t beep between 3.3 V and GND. A short chirp is fine.

### Step 9. Solder on eight long wires

These go to the front panel on evening three. Leave the insulation on their loose ends until then, so nothing can touch. Seven go on the main board. The eighth, the orange one, goes on a contact board and brings 5 V to the sound board. It’s the only wire with 5 V, so don’t use orange for anything else. On evening two this contact board goes behind the back wall.

| Wire | Length | Pad | Later goes to |
| --- | --- | --- | --- |
| Red | 12 cm | 3.3 V, back right | Display VCC |
| Black | 9 cm | GND, back left | Sound board GND |
| White | 9 cm | BCK, back left | Sound board BCK |
| Gray, from the ribbon cable | 9 cm | LRCK, back left | Sound board LCK |
| Blue | 9 cm | DIN, back left | Sound board DIN |
| Yellow | 14 cm | SDA, front left | Display SDA |
| Green | 14 cm | SCL, front left | Display SCL |
| Orange, from the ribbon cable | 8 cm | 5, at the right end of a contact board | Sound board VIN |

3.3 V, SDA and SCL already have a wire from step 8. Melt the joint and lay the new end in next to it. The joint at 3.3 V has to stay lower than 2 mm here too.

![The contact board from the side with the parts. At its right end the pad marked 5 is drawn large, with the orange wire on it and the pads TX, S1 and G beside it](Pictures/wire_five.png)

Now measure, with no cable plugged in. The pad 5V is on the underside of the main board.

| Between | What the multimeter does |
| --- | --- |
| 5V on the underside and every pad with a wire | It does not beep |
| Every pad with a wire and the pads beside it, also the taped ones | It does not beep |
| 3.3 V and SDA, then 3.3 V and SCL | It does not beep and shows about 10 kilohms |
| The orange wire and the pads TX and G beside it | It does not beep |

**Done when** all four measurements fit and you’ve compared all thirteen wires with the drawings, one by one.

### Step 10. Screw wheel, arm and handle together

Press a nut into the six-sided pocket on the underside of the wheel. Put the arm on top of the wheel, then the sleeve, the handle over the sleeve, and the washer. Put in the M4 x 30 screw and tighten it well. It clamps the sleeve, not the handle.

Press the other nut into the knob from its open side, all the way to the bottom.

**Done when** the screw is tight and the handle still spins.

### Step 11. Test one: the crank

Put the crank on to try it: large felt ring over the tower, crank on the axle with the flat sides together, small felt ring, knob.

Everything is still on the table. Make sure nothing metal touches the main board, then plug in the USB cable. Open `grdy-check.html` and press Connect. Step 30 has a picture of that page. Hold the block with one hand and crank with the other.

Now press Listen and allow the microphone. To your computer, GRDY is one.

**On Windows,** switch off the sound filter once: Settings, System, Sound, the input GRDY, Audio enhancements, Off. It thinks a steady tone is noise and swallows it.

**Done when** the page finds the crank sensor, the magnet sits right and the dial follows the crank. You hear the two drones. Faster is louder, and when you stop, it’s silent. The page doesn’t find the display and the touch strip yet. They come on evening three.

Pull the cable out and take the crank off again.

## Evening two: the housing and the keys

Tonight the board goes into its housing and the keys start to play. No glue, no waiting.

**On the table:** the housing with its side button, the support, the main board with the crank block on its wires, four contact boards, one of them with the orange wire, eight key switches with their caps, the key plate, two spacer boards, two crowns, and the M1.6 x 5 and M1.6 x 8 screws. For the test at the end also the crank with both felt rings and the knob, and the USB cable.

This is the housing at the end of the evening. The keys have the same numbers as on the check page.

![The open housing from above, with the eight numbered keys, the crank block with the seat of the two switches and the post for the screw at the jack, the small push buttons, the pads and the contact boards](Pictures/open_housing.png)

### Step 12. Lay the support into the housing

Its rings go over the two right posts, with the wider side of the holes down. The frame lies on the ribs of the floor and holds up the main board below the crank.

![The floor of the housing from above, with the support over the two right posts](Pictures/floor.png)

**Done when** it lies flat and doesn’t rock.

### Step 13. Lower the main board into the housing

First put the side button into the hole in the left wall, from inside, like in any module. Then the USB socket goes into its opening and the other end of the board comes down onto the posts. The crank block still hangs on its five short wires. Keep it close to the right wall and don’t let anything pull on them.

**Done when** a USB-C plug goes all the way in from outside.

### Step 14. Put in the four contact boards

One goes behind each wall, like in any module. The gold contacts go into the holes in the wall, and the springs press on the main board. The one with the orange wire goes behind the back wall. Its wire comes up at the right end. Tape it to the outside of the wall for now.

**Done when** you can see the contacts in their holes on all four sides.

### Step 15. Click the switches into the plate

The side of the plate with the wide screw holes faces up. Each switch lets a light of the main board through on one side. That side points to the right on all eight.

The module’s own plate is stiffer than the printed one. Only use the printed one if there’s no other.

**Done when** every switch has clicked in and sits straight.

### Step 16. Screw down spacers and plate

Lay both spacer boards on top of each other on the key side of the main board, then the plate with the switches on top. The four flat-head screws, M1.6 x 5, go into the nuts of the main board.

**Done when** the plate doesn’t rock.

### Step 17. Screw down the two round spacers

The hardware team calls them crowns. They go into the round openings over the two left posts, with one M1.6 x 8 screw each.

**Done when** both are firm and stand straight.

### Step 18. Screw down the crank block

First put a layer of tape over the joints at the back right, because the crank block covers them. The low corner of the block goes to the back left. The block sits over the two right posts, again with one M1.6 x 8 screw each. Turn them by hand until they just hold, then stop. They press on plastic.

No wires under the block. Three come out in front and two at the back, through the slots. The long red one runs to the back through the small slot below the seat of the switches.

**Done when** the block doesn’t move when you push it and the axle turns freely.

### Step 19. Push on the key caps

The light windows point to the right.

**Done when** every key comes back up by itself.

### Step 20. Test two: the keys

Put the crank back on, plug in the cable and connect `grdy-check.html` like before. Nothing new to load.

Press every key once, all the way down, so the program learns how far it goes. Then leave GRDY alone for five seconds and it remembers them. Older main boards forget them without power, so there you press all eight again after every start.

**Done when** the page says all eight are learned and each bar follows its key. Now crank and press. All the way down is in tune, and the note sinks as you ease off. From front to back, the left keys play D, F, A, C and the right keys E, G, B, D.

Pull the cable out and take the crank off again.

## Evening three: the front panel

This is the long one, with most of the wires. At the end GRDY is closed, plays through its jack and sits next to other modules.

**On the table:** the open housing from evening two, the crank with both felt rings and the knob, the front panel, strip plate, both halves of the jack holder and both drone buttons. The display, the sound board, the touch board, the jack, both push switches, the foam pads, all the wires, four M1.6 x 16 screws, one M1.6 x 8 screw and the light pipe. Superglue, gloves, glasses, insulating tape, shrink tube, the soft cloth, a pen, a small mirror or your phone, the towel and the two books. For the tests an audio cable, the mixer or powered speakers, the USB cable and another Grid module.

Tonight’s drawings show the panel from behind, face down, with the edge of the display toward you. Step 24 shows the housing from above, step 29 shows both.

![The finished panel from behind, with the places of the strip plate, the touch board, the light pipe, the sound board, the drone buttons, the jack in its holder and the display](Pictures/panel_back.png)

### Step 21. Lay the four wires of the strip

Pull white, gray, violet and blue out of the ribbon cable, 14 cm each. Lay the strip plate down, grooves up, its four exits pointing away from you. Each zigzag gets one wire, from left to right in that order. Press it down to the bottom of the groove and hold its end with a small drop of glue. The long ends leave through the exits.

**Done when** no wire sticks up above the plate.

### Step 22. Glue the strip plate into the panel

Lay the panel face down on the soft cloth. Spread gel over the whole grooved side of the plate. Put the four wires into their exits first, then press the plate down flat, grooves toward the panel. Keep pressing for a minute. Your thumb will lean on this glue later, so don’t leave dry spots.

**Done when** the plate sits flat all around and nothing moves under your finger.

### Step 23. Set the jack into its holder

Solder three wires, 12 cm each, to the tabs of the jack. One side has three tabs, the other side has one.

| Wire | Tab on the jack |
| --- | --- |
| Brown, from the ribbon cable | On the side with three, the one farthest from the opening. That is the tip, left |
| White, thin | On the side with three, the middle one. That is the ring, right |
| Black | The single tab on the other side. That is ground |

Check this with the multimeter before you glue anything. Plug an audio cable into the jack and touch the other end of the cable: brown beeps with the tip, white with the ring, black with the long part next to the plastic.

![One half of the holder with the jack in it, the place of the other half dashed. The thick brown wire sits on the tab farthest from the opening. The thin white one sits on the middle tab and comes out through the window. Black sits on the single tab on the other side](Pictures/jack_half.png)

First close both halves around the jack without glue, to see how they sit. Then thread the thin white wire through the small window of one half and lay the jack into that half, its three tabs down. Gel goes on the flat faces, none in the opening. Put the other half on and press for a minute.

Put the holder into the panel from the front, wires first, and hold it there with tape. From now on the panel lies on the folded towel, because the holder sticks out at the front.

**Done when** the gel is hard, a plug clicks in and comes out again, and the plate lies flat on the panel.

### Step 24. Wire the two push switches

Start at the table, because the heat would melt the crank block. Tape both switches down side by side, 5.1 mm from middle to middle, legs to the front and to the back. Join both front legs with a short black wire. From there another black one, 8 cm long, goes back between the switches. Solder gray to the back leg of switch I and violet to the back leg of switch II, also 8 cm each. Cover every leg with tape, or with shrink tube if you slid it onto the wire first. Then go back to the housing and glue both switches onto their seat on the crank block, plungers up.

![The two push switches on the crank block, from above. Black joins both front legs and runs back between the switches. Gray leaves from the back leg of switch I and violet from the back leg of switch II. All three go round the screw post to the two rear small buttons](Pictures/wire_switches.png)

Run all three around the back of the screw post and tape them down close to it. Their other ends go to the two rear small buttons in the row next to the keys: black to the back end of the rearmost one, gray to its front end, violet to the back end of the second one. Before you solder, tape over the two tiny parts just left of where gray and violet end, because they carry 3.3 V. Those two ends are only 2 mm apart, so use little solder there.

**Done when** black and gray beep only while you press I, and black and violet only while you press II. Between 3.3 V and gray or violet the multimeter shows about 5 kilohms, and between the orange wire and any of the three it never beeps.

### Step 25. Tape in the drone buttons

Back to the panel. Put both buttons into their opening from behind. A strip of tape across the front keeps them there until the module is closed.

**Done when** both buttons stay in while you lift the panel.

### Step 26. Set the display behind its window

Peel the film off the glass. The glass goes to the window, the four holes at the end away from the jack. Just tape it for now. The glue comes after test three, when you can see where the picture sits.

**Done when** you only see glass through the window and none of its edges.

### Step 27. Stick on the touch board and the sound board

**Touch board.** The names of its holes are hard to read from the flat side, so copy them over with a pen first. Stick the two small foam pads on the side with the parts, along the two short ends and between the rows of holes. Run the white and the gray strip wire under the board and out at its right side, then press it on, parts toward the panel. The row from 0 to 11 is on the right, with 0 at the strip. The left edge of the board sits 3 mm past the left end of the strip plate, its front edge 1 mm behind the front edge of that plate.

**Sound board.** Look for two small chips on it marked LG33. They turn the 5 V into 3.3 V. If one is missing, stop and ask the hardware team, because then the board must not get 5 V. The jack that’s already on it has to come off. Put your glasses on and cut its legs with the side cutters, or ask the hardware team to take it off with hot air. Tape over the stubs that stay. Then look at the four small bridges on the flat side. In the shop’s photo they’re set like in this drawing.

![The four bridges on the back of the sound board. Bridges 1, 2 and 4 join the middle with L, bridge 3 joins the middle with H](Pictures/bridges.png)

Stick the large foam pad on the flat side and press the board on, parts toward you. The short row from SCK to VIN lies at the display. Push the board toward the display and leave a thin gap. Its corner must not stick into the round opening, because the tower of the crank comes through there.

**Done when** both boards lie flat and you can still see all their holes.

### Step 28. Wire the boards on the panel

Thirteen wires, in two drawings that only show the right part of the panel. Go by the names printed on the boards, even if a hole is somewhere else than in the drawing. Keep the dashed shapes free: the crank block comes into the large one, and a small button of the main board sits below each small one. On the touch board, violet goes to 9 and blue to 8, because a steel nut of the main board sits right below 2 and 3. VIN of the sound board stays free until step 29. The three wires from the jack run flat across the back of the display and then along the sound board.

![First drawing: the four wires of the strip go to holes 0, 1, 9 and 8 of the touch board, the three wires of the jack run across the back of the display to L, G and R of the sound board](Pictures/wire_panel_a.png)

![Second drawing: the wires between sound board, display and touch board. VIN of the sound board stays free](Pictures/wire_panel_b.png)

| Wire | Length | From | To |
| --- | --- | --- | --- |
| White | From step 21 | Strip, left end | Touch board 0 |
| Gray | From step 21 | Strip, second | Touch board 1 |
| Violet | From step 21 | Strip, third | Touch board 9 |
| Blue | From step 21 | Strip, right end | Touch board 8 |
| Brown | From step 23 | Jack, tip | Sound board L |
| Black | From step 23 | Jack, ground | Sound board G, between L and R |
| White | From step 23 | Jack, ring | Sound board R |
| Black | 3 cm | Sound board SCK | Sound board, the other G beside R |
| Black | 3 cm | Sound board GND | Display GND |
| Red | 10 cm | Display VCC | Touch board 3.3V |
| Black | 10 cm | Display GND | Touch board GND |
| Yellow | 10 cm | Display SDA | Touch board SDA |
| Green | 10 cm | Display SCL | Touch board SCL |

The last four run flat over the left part of both boards, at most 4.5 mm from the left edge of the touch board, because the small buttons are right next to them. For now, only tape them down beside the touch board. They cross holes you still need in step 29.

**Done when** the multimeter doesn’t beep between red and black.

### Step 29. Join the panel to the main board

Put the two books behind the housing and lay the panel on them face down, with the edge of the display at the housing’s back wall, like the raised lid of a piano. Keep the corner with the jack and the strip free below. You need both for test three. Now strip the loose ends from step 9. Eight joints to go. Solder the orange wire last. It goes to VIN of the sound board and nowhere else, because on any other hole its 5 V can destroy the processor.

![The panel lies on two books behind the housing. Seven wires come over from the main board and the orange one from the back contact board, five to the sound board and three to the display](Pictures/wire_join.png)

| Wire | From | To |
| --- | --- | --- |
| Red | 3.3 V, back right | Display VCC |
| Black | GND, back left | Sound board GND |
| White | BCK, back left | Sound board BCK |
| Gray | LRCK, back left | Sound board LCK |
| Blue | DIN, back left | Sound board DIN |
| Yellow | SDA, front left | Display SDA |
| Green | SCL, front left | Display SCL |
| Orange | 5, back contact board | Sound board VIN |

**Done when** no end is loose and the multimeter doesn’t beep between 3.3 V and GND, or between the orange wire and either of those two.

### Step 30. Test three: everything, still open

**Careful:** loud sound can hurt your ears. Turn the volume all the way down first. The jack is made for the line input of a mixer or of powered speakers, not for headphones. Never plug it into a microphone input, and switch phantom power off, because that can destroy the sound board.

Put the crank on like in step 11, because without it the axle rests on the sensor. Plug an audio cable into the jack from below, with your other hand on the panel, and the USB cable into GRDY. Keep your fingers off the strip for the first two seconds, while it measures itself. Connect `grdy-check.html`, press Test sound and turn the volume up slowly. You should hear D, F, A, D over both drones for two seconds.

Then press each of the two switches on the crank block once, and on an older main board every key too. Slide a finger along the strip from below. To see the display, hold a small mirror or your phone’s front camera under its window.

**Done when** the mark on the page follows your finger, both switches work and the picture sits in the middle of its window. Every line on the page is green except the one for the sound board. Only your ears can check that.

This is the page when everything works. The readings in the picture are made up.

![The check page with every line in green, the dial of the crank, the eight keys and the bars for loudness, buzz and strip](Pictures/check_page.png)

If the display is upside down, hold both switches for two seconds. GRDY remembers it. Then glue the corners of the display and pull both cables out. Hold on to the plate of the jack holder while you pull, because only tape keeps it in the panel.

### Step 31. Close the module

Take the crank off. Then tape over the bare metal that ends up close below the front panel and its boards.

![The main board from above, with the places for insulating tape in orange: the ends of the two rear small buttons with the two tiny parts beside them, the pads at the back left, front left and back right, the flat chip and the steel nut below the touch board, and the two lights below the jack](Pictures/tape_places.png)

Tape down the wires that cross the sound board. Fold the panel over like a lid and lower it straight down over the tower of the crank. No wire may lie on the crank block, on a key, on a small button or below the jack. Spare wire goes in flat loops between the small buttons and the crank block, taped down.

Put in the four corner screws, M1.6 x 16. The one at the jack goes into the wide hole in the plate of its holder, right at the corner, where its head sinks in. The fifth screw, M1.6 x 8, goes through the other hole of that plate into the post below. It cuts its own thread, so turn it slowly and stop as soon as it holds.

Peel the tape off the drone buttons and press the light pipe into its small hole near the right edge. If it’s loose, a tiny drop of glue holds it. The feet are part of the housing. If there are none, it never had any.

**Done when** the panel lies down without pressure before you tighten the screws, every key still comes back up and both drone buttons click.

### Step 32. Put the crank on

The large felt ring goes over the tower. Put the crank on the axle and turn it until the flat sides meet. Then the small felt ring and the knob, by hand.

The knob sets how heavy the crank feels. Tighter is heavier.

**Done when** the crank turns evenly all the way around, without scraping.

### Step 33. Test four: alone, then beside other modules

Plug in both cables, the audio cable into a line input again, with phantom power off. An angled plug points over the corner, away from the crank. Crank for a minute without a break and play something. Slide along the strip: left is smooth, and the further right you go, the easier the string buzzes. Give the crank a short push from the wrist and you hear it.

Then pull out the USB cable and leave the audio cable in. Plug the same USB cable into another Grid module and push that one against each side of GRDY in turn. Only one USB cable in the whole system, never two.

**Done when** you heard no clicks and no hum, and both modules light up green on every side. Grid Editor shows both. It doesn’t know the name GRDY, so there it’s a VSN1L.

## Wiring

All thirty wires in one place. The drawings are in the steps. **Everything runs on 3.3 V, only the sound board gets 5 V.** Wire 24, the orange one, brings the 5 V. Never connect anything else to 5 V, because the processor’s pins can’t take it.

| No. | From | To | Wire | Length | Step |
| --- | --- | --- | --- | --- | --- |
| 1 | Angle sensor VCC | 3.3 V, back right | Red | 8 cm | 7, 8 |
| 2 | Angle sensor GND | GND, back right | Black | 8 cm | 7, 8 |
| 3 | Angle sensor SDA | SDA, front left | Yellow | 8 cm | 7, 8 |
| 4 | Angle sensor SCL | SCL, front left | Green | 8 cm | 7, 8 |
| 5 | Angle sensor DIR | GND, front left | Blue | 8 cm | 7, 8 |
| 6 | 3.3 V, back right | Display VCC | Red | 12 cm | 9, 29 |
| 7 | GND, back left | Sound board GND | Black | 9 cm | 9, 29 |
| 8 | BCK, back left | Sound board BCK | White | 9 cm | 9, 29 |
| 9 | LRCK, back left | Sound board LCK | Gray, ribbon | 9 cm | 9, 29 |
| 10 | DIN, back left | Sound board DIN | Blue | 9 cm | 9, 29 |
| 11 | SDA, front left | Display SDA | Yellow | 14 cm | 9, 29 |
| 12 | SCL, front left | Display SCL | Green | 14 cm | 9, 29 |
| 13 | Switch I, front leg | Switch II, front leg | Black | 1 cm | 24 |
| 14 | Switch II, front leg | Rearmost small button, back end | Black | 8 cm | 24 |
| 15 | Switch I, back leg | Rearmost small button, front end | Gray, ribbon | 8 cm | 24 |
| 16 | Switch II, back leg | Second small button, back end | Violet, ribbon | 8 cm | 24 |
| 17 | Strip, left end | Touch board 0 | White, ribbon | 14 cm | 21, 28 |
| 18 | Strip, second | Touch board 1 | Gray, ribbon | 14 cm | 21, 28 |
| 19 | Strip, third | Touch board 9 | Violet, ribbon | 14 cm | 21, 28 |
| 20 | Strip, right end | Touch board 8 | Blue, ribbon | 14 cm | 21, 28 |
| 21 | Jack, tip | Sound board L | Brown, ribbon | 12 cm | 23, 28 |
| 22 | Jack, ring | Sound board R | White | 12 cm | 23, 28 |
| 23 | Jack, ground | Sound board G, between L and R | Black | 12 cm | 23, 28 |
| 24 | 5, back contact board | Sound board VIN | Orange, ribbon | 8 cm | 9, 29 |
| 25 | Sound board GND | Display GND | Black | 3 cm | 28 |
| 26 | Sound board SCK | Sound board, the other G beside R | Black | 3 cm | 28 |
| 27 | Display VCC | Touch board 3.3V | Red | 10 cm | 28 |
| 28 | Display GND | Touch board GND | Black | 10 cm | 28 |
| 29 | Display SDA | Touch board SDA | Yellow | 10 cm | 28 |
| 30 | Display SCL | Touch board SCL | Green | 10 cm | 28 |

Where they go on the main board, each group from front to back:

| Place | Name in the board drawing | Pads |
| --- | --- | --- |
| Front left | J908 | SDA (GPIO 16), SCL (GPIO 18, on revision A 33), a live output (tape), GND |
| Back left | J907 | GND, BCK (GPIO 48), LRCK (GPIO 47), DIN (GPIO 34) |
| Back right | J901 | GND, a live output (tape), not connected (tape), 3.3 V |
| Front right | J902 | All four stay free |
| Rearmost small button | SW1001 | Signal in front, GND behind |
| Second small button | SW1002 | GND in front, signal behind |
| Back contact board, right end seen from inside | TP15 of PCBA-INTERFACE | 5 V, printed 5. TX lies beside it, GND below |

## If something does not work

**If something gets hot or smells, pull the cable right away.** There’s probably solder between a red or orange and a black joint. Find it and melt it away before you plug in again.

For everything else, first pull the cable out and plug it in again, with your fingers off the strip. GRDY runs with any of the small boards missing and keeps looking for them, so you can solder one, look at the check page and go on. Pull the cable out before you solder. To open GRDY again, pull out both cables, take off the knob and the crank, undo the five screws, lift the panel straight up over the tower and lay it on the books.

### Loading and connecting

| What you see | Likely cause | What to do |
| --- | --- | --- |
| No drive GRID-S3 | The button was let go too early, the cable carries only power, or the board has no loader yet | Repeat step 1 with another cable. If it stays like that, ask the hardware team for the loader |
| The list on the check page is empty | Grid Editor is open, or the program is not on the board | Close Grid Editor and plug GRDY in again. If the list stays empty, load the program again |
| Main board: the program stopped three times | Something in the program or in the wiring | Pull the cable out for five seconds. If it happens again, copy the numbers at the bottom of the page for whoever looks after the program |
| All lights blink purple | The second processor does not answer | Ask the hardware team |

### Boards, crank and keys

| What you see | Likely cause | What to do |
| --- | --- | --- |
| One small board is not found | One of its own wires | Compare it with the wiring table and melt its joints once more |
| Angle sensor, display and touch board are all missing | SDA and SCL are swapped, or 3.3 V or GND is missing | Compare with steps 8, 9 and 29 |
| The wire SDA or SCL is stuck | Solder touches GND or the pad beside it | Look at the pads at the front left first, then at the joints of steps 7, 28 and 29 |
| Magnet not seen, or too weak | The angle sensor is not all the way up, or the magnet is the wrong kind | Push it up to its stop and glue its corners again. Step 5 tells how to test the magnet |
| Magnet too strong | The axle rests on the chip | Put the crank on, it lifts the axle |
| The dial stands still or jumps | The magnet in the plug is loose | Cut the glue at the corners of the sensor board, take it out and glue the magnet in again |
| The crank scrapes or turns heavily | The knob is too tight, or a felt ring has folded | Loosen the knob and lay the rings flat |
| A key plays by itself, or not at all | It has learned wrong | Press Learn the keys again, then every key once, all the way down |
| The keys send notes that are not GRDY’s | A used board still has its old actions | Clear those pages in Grid Editor and store them |
| The panel does not lie flat at the jack | A wire lies below the holder of the jack | Lift the panel and push the wires toward the screw post |
| A drone button does not click | Its tape is still on, or its switch sits crooked | Peel the tape off, or open GRDY and set the switch straight on its seat |

### Display, strip and sound

| What you see | Likely cause | What to do |
| --- | --- | --- |
| The picture stands upside down | The display sits the other way round | Hold both drone buttons for two seconds |
| The strip does not follow the finger | A wire is not at the bottom of its groove, or the glue has a gap | Copy the numbers at the bottom of the page, once with and once without a finger on the strip. The notes that come with the program say how to read them |
| Test sound is silent, all else is fine | Wire 24 or 26 is missing, bridge 3 is not at H, or BCK and LCK are swapped | Compare with steps 9 and 27 to 29 |
| Sound on one side only | One of the wires 21 and 22 | Melt both ends once more |
| It hums at the jack | The computer and the speakers disturb each other through the mains | Run the laptop on its battery. If that helps, an isolating transformer in the audio cable cures it |
| On Windows the sound over USB is thin, wobbles or fades | The sound filter is on | Switch it off as in step 11, then press Listen again |
| On Windows, Live does not list GRDY as an input | The driver type | Choose MME/DirectX in Live’s audio settings |

### Beside other modules

| What you see | Likely cause | What to do |
| --- | --- | --- |
| One side does not connect | Its contact board sits crooked | Open GRDY and press that board down, until its springs touch the main board |
| No sound on the computer while another module has the USB cable | This is normal, the contacts carry no sound | Use the jack, or put the USB cable into GRDY |
| Keyboard and mouse actions do nothing | They do not work through GRDY’s own USB, because the sound took their place there | Put the USB cable into another module |

## For the hardware team

The numbers behind the design. They’re calculated, or from the KiCad files, data sheets or the 3D model. Nothing has been measured yet. Someone qualified should check the design before other people use it.

### Please check before anything is ordered

- [ ] **Pads.** The wires use the screen pads J901, J907 and J908 of PCBA-VSNX, and TP15 of PCBA-INTERFACE. Pins and places are from the KiCad files of revision H and from the firmware. On revision A the program takes GPIO 33 for SCL, like the display driver does. I had no such board to look at, so please check that one if you hand it out.
- [ ] **Room on the 3.3 V.** The main board makes it with one [LN1134A332MR-G, 300 mA at most](https://www.lcsc.com/product-detail/C141419.html). Three small boards now hang on it instead of the screen. By estimate that’s about 153 mA in all, much the same as on a VSN1.
- [ ] **Sound board on 5 V.** Wire 24 brings the 5 V from TP15 of the back contact board. That’s the net +5F, which the springs join to the 5 V of the main board. Two small regulators on the sound board, marked LG33 in the shop’s photo, turn it into 3.3 V. Fed with 3.3 V they couldn’t regulate. There’s no fuse in this wire. The chip itself, a PCM5102A, wants [at least 3.0 V](https://www.ti.com/lit/gpn/pcm5101).
- [ ] **Angle sensor board on 3.3 V.** Modules like this one are [set to 3.3 V by a small resistor, R1](https://www.tinytronics.nl/en/sensors/magnetic-field/as5600-magnetic-angle-sensor-encoder-module). Please check that the shop’s board has it.
- [ ] **I2C.** Three boards share one bus at 400 kHz, on up to 24 cm of thin wire. The pull-ups are the ones on the boards. If the display has none, add 4.7 kilohms from each line to 3.3 V, or go down to 200 kHz.
- [ ] **Static shocks.** The jack, the strip and the pads have no protection of their own. A 1 kilohm resistor in each wire of the strip would help.
- [ ] **USB.** One cable in the whole system. In the schematic, the 5 V of the USB socket reach the neighbours without a fuse, like on any Grid module.
- [ ] **Crank.** Its block rests on the two right posts of the housing and on the printed support. At the back right it also carries both push switches and the screw beside the jack. Axle, arm and wheel are printed in PLA. The loads are further down.

### Blocks

| Block | Part | Connection |
| --- | --- | --- |
| Main board | PCBA-VSNX, ESP32-S3 and RP2040 | USB, and the contacts through four PCBA-INTERFACE |
| Keys | The hall sensors of the main board | As on a VSN1 |
| Drone buttons | Two push switches | Parallel to SW1001 and SW1002 |
| Crank | AS5600, 12 bit, disc magnet 4 x 2 mm | I2C, address 0x36 |
| Display | SSD1306, 128 x 32 | I2C, address 0x3C |
| Strip | MPR121, electrodes 0, 1, 9 and 8, wires under 0.7 mm of PLA | I2C, address 0x5A |
| Sound | PCM5102, stereo line output | I2S at 48 kHz, no master clock, SCK to GND |

The four bridges of the sound board: 1 (FLT), 2 (DEMP) and 4 (FMT) at L, 3 (XSMT) at H. With the third one at L, the board stays silent.

### Fits and gaps

Nobody knows yet how tight these fits come out of a P1S.

| Fit | Printed size | Counterpart |
| --- | --- | --- |
| Bearing seat | 18.2 mm | Bearing, 18 mm |
| Axle | 11.9 mm | Bearing bore, 12 mm |
| Bore of arm and wheel | 12.2 mm | Axle, 11.9 mm |
| Pocket of the angle sensor | 23.5 mm | Board, 23 mm |
| Opening in the key plate | 14.1 mm | Switch, 13.9 mm |
| Sleeve of the handle | 6.9 mm | Bore of the handle, 7.3 mm |

The narrowest gaps in the closed module: 0.2 mm between sound board and panel, 0.25 mm between the plate of the jack holder and the rim of the housing, 0.28 mm between that holder and the nearest light of the main board (0.13 to 0.23 mm by the heights in the KiCad file), 0.3 mm between the angle sensor and the tallest chip below it, 0.4 mm between sound board and display. The foot of the jack holder stands on the corner of the housing on purpose. The shop’s text and its photo give two sizes for the sound board. I went by the photo, about 17 x 31 mm. A board of 17 x 32 mm fits too if it lies at the display’s end of its recess.

The threads of the housing are brass inserts at its bottom, 4 mm long in the corners and 3 mm in the four posts. The screw at the jack goes 1.9 mm into its insert, the other three corner screws 3.1 mm. The two screws of the crank block go in 1.3 mm, the two at the round spacers 1.5 mm.

Above the panel, an angled plug with its cable over the corner stays 17 mm away from the handle and from the arm of the crank, and 7 mm from the nearest knob of a module on the right. Between two modules the cable has a lane of 10 mm between key caps and 14 mm between knobs. The nearest drone button is 5 mm outside the path of the handle.

### Loads

Estimates for parts printed in PLA. A margin of 2 means it takes twice the load.

| Load | Estimated margin | Wanted |
| --- | --- | --- |
| Shove of 30 N at the handle, on the axle | 4.6 | 2 |
| The same shove, on the crank block | 2.6 | 2 |
| Cranking with 8 N for 200 hours, on the axle | 5.7 | 4 |
| Lifting at the handle with 50 N | 2.6 | 2 |
| Audio plug pressed in with 30 N | 3.7 | 2 |
| Knock of 20 N against the audio plug, on the holder of the jack | 2.09 | 2 |
| The same knock, on the screw post of the crank block | 2.05 | 2 |
| Thumb of 20 N between the keys | 3.9 | 2 |
| Thumb of 20 N beside the crank | 2.5 | 2 |
| Thumb of 20 N on a drone button | 2.3 | 2 |

A badly printed part falls short in two of them, both from the knock against the audio plug: the holder of the jack and the screw post.

### Program

It’s Grid’s own firmware 1.5.8 with GRDY’s part added, so actions, neighbours and Grid Editor are still in there. The source is a branch of grid-fw that isn’t public yet.

| What you do | MIDI |
| --- | --- |
| Play the keys | Channel 1, notes D4 to D5 |
| Switch the drones | Channel 2, notes 38 (D2) and 45 (A2) |
| Turn the crank faster | CC 11 on both channels |
| Slide along the strip | CC 74 |
| Push from the wrist | CC 16 |
| Press a key deeper | Channel pressure. Easing off bends the note down, so set the receiver to 2 semitones |

In Grid Editor the crank is the wheel of the VSN1L, and the drones are its first two small buttons.

### What nobody knows yet

- If the program runs on the board. It builds, but nobody has loaded it yet.
- How the keys feel. The depth where a note starts is a guess.
- How well the strip feels a finger through 0.7 mm of plastic.
- If the processor has enough time for everything at once.
- How loud the jack is, and if it hums.
- Where the picture sits behind the window. The shop has no drawing of the display.
- If a finger on drone button I gets in the way of the turning handle.
- How much room an angled plug really leaves next to the crank. Its height was measured from the shop’s photo.
- If Bambu Studio opens the print file the way it should. The file was written and checked without that program.

## Files and links

| File | What for |
| --- | --- |
| [Mechanical/Experiment/GRDY_Prototype/mfg](../Mechanical/Experiment/GRDY_Prototype/mfg/) | All 16 printed parts on one plate, and each one alone |
| [Mechanical/Design](../Mechanical/Design/) | The source of every printed part, in CadQuery |
| [Mechanical/Assembly](../Mechanical/Assembly/) | The whole module in 3D |
| [Electrical/Design/PCBA-GRDY](../Electrical/Design/PCBA-GRDY/) | The thirty wires as a schematic |
| [GRDY Specification (EN).md](GRDY%20Specification%20%28EN%29.md) | Sizes, pins, power, loads and MIDI |

**What’s next:** play it for a week. If it still gets picked up after that, the crank gets made in metal with a walnut handle, and one board of its own replaces all the loose ones.
