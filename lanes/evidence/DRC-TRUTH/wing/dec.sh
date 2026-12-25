#!/bin/bash
docker run --rm --network none --memory 8g --user $(id -u):$(id -g) -v /srv/opentallas-scratch2/claude/DRC-TRUTH/wing:/w openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /w/dec.py > /srv/opentallas-scratch2/claude/DRC-TRUTH/wing/dec.log 2>&1
