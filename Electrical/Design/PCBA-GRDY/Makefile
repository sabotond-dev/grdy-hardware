#!/usr/bin/make
CONFIG=../SCH-GENERIC.kibot.yaml
SCH=PCBA-GRDY.kicad_sch
DEST=mfg-bot

# There is no board yet, so there is only the schematic to check and to print.
all: erc_and_fab

clean:
	rm -rf $(DEST) kibot_error.log

erc_and_fab:
	kibot -e $(SCH) -c $(CONFIG) -d $(DEST) -L kibot_error.log

erc:
	kibot -e $(SCH) -c $(CONFIG) -d $(DEST) -L kibot_error.log -i

.PHONY: all clean erc erc_and_fab
