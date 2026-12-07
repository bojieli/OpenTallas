#!/bin/bash
# hourly: regenerate lanes/LIVE-LANES.tsv + DEAD-LANES.tsv and commit them.
# HOUSEKEEP2 12-06: the old copy lived in scratch CLASS-TRACK/ (deleted by the sweep; unit failed 127 from 10:07). Everything now sits in ~/coord or rt/current.
export PATH=$HOME/.local/bin:/usr/local/bin:$PATH
C=$HOME/coord; W=$C/lanes/live-lanes-work; T=/srv/opentallas-scratch2/claude/rt/current/tools/class_track
mkdir -p $W
python3 -I $T/live_lanes.py build --spec $C/lanes/live_spec.tsv --dead-from $C/lanes/COORD-LANES-1125-2005.tsv --posts $C/lanes/posts --active-hours 6 --pins $C/lanes/DEAD-PINS.tsv --heartbeat-dir $C/lanes/heartbeat --out $W/LIVE-LANES.new --dead-out $W/DEAD-LANES.new || exit 1
cp $W/LIVE-LANES.new $C/lanes/LIVE-LANES.tsv; cp $W/DEAD-LANES.new $C/lanes/DEAD-LANES.tsv
cd $C && bash bin/coord-commit.sh "CLASS-TRACK hourly LIVE-LANES refresh" lanes/LIVE-LANES.tsv lanes/DEAD-LANES.tsv 2>&1 | tail -1
