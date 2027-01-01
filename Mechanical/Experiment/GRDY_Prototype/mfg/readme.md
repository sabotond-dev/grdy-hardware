## How to print the GRDY prototype

16 pieces, about 50 g of PLA, one plate of 256 x 256 mm. **Nobody has printed them yet.**

- Open `GRDY_Prototype.3mf` in Bambu Studio. Every part lies in its print position and brings its own settings. Compare them with the table, because nobody has opened the file there yet
- For any other slicer import the STL files. They lie in their print position too. DRONE_BUTTON is needed twice, all others once
- Do not scale. The gaps are already in the parts
- Support will not be needed. The dish of the touch strip and the pocket of the jack bridge over air, so look at both in the preview
- Give the sleeve a brim

| Part | Layer | Walls | Infill |
| --- | --- | --- | --- |
| PLASTIC_GRDY_FRONT_PANEL | 0.2 | 3 | 40% |
| PLASTIC_GRDY_CRANK_BLOCK | 0.2 | 4 | 60% |
| PLASTIC_GRDY_WHEEL | 0.2 | 4 | 60% |
| PLASTIC_GRDY_KEY_PLATE | 0.2 | 4 | 100% |
| PLASTIC_GRDY_BOARD_SUPPORT | 0.2 | 4 | 100% |
| PLASTIC_GRDY_KNOB | 0.2 | 4 | 100% |
| PLASTIC_GRDY_ARM | 0.2 | 5 | 100% |
| PLASTIC_GRDY_JACK_HOLDER-A and -B | 0.12 | 4 | 100% |
| PLASTIC_GRDY_MAGNET_PLUG | 0.12 | 4 | 100% |
| PLASTIC_GRDY_SLEEVE | 0.12 | 4 | 100% |
| PLASTIC_GRDY_HANDLE | 0.12 | 4 | 60% |
| PLASTIC_GRDY_AXLE | 0.12 | 5 | 100% |
| PLASTIC_GRDY_STRIP_PLATE | 0.12 | 3 | 100% |
| PLASTIC_GRDY_DRONE_BUTTON | 0.12 | 3 | 100% |

PLASTIC_GRDY_KEY_PLATE is only needed if there is no PCBA-VSNX-PLATE at hand.
