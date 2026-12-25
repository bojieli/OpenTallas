#!/bin/bash
# usage: run.sh NAME THREADS MEMG
D=/srv/opentallas-scratch2/claude/DRC-TRUTH/wing
docker run --rm --network none --memory ${3}g --user $(id -u):$(id -g) -v $D:/w openroad/orfs:asap7lock-ot6 /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads $2 -no_init -exit /w/$1.tcl > $D/$1.log 2>&1
echo "exit $?" >> $D/$1.log
