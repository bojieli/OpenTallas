#!/bin/bash
# geo.sh ODB RPT OUT
D=/srv/opentallas-scratch2/claude/DRC-TRUTH/wing
docker run --rm --network none --memory 12g --user $(id -u):$(id -g) -e ODB=/w/$1 -e RPT=/w/$2 -e OUT=/w/$3 -e HALO=${4:-120} -v $D:/w openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -python -no_init -exit /w/geo.py > $D/$3.log 2>&1
