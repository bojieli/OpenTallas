#!/bin/bash
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
cd /work
openroad -exit -no_splash -python /work/eq.py
openroad -threads 8 -exit -no_splash /work/seat.tcl
for arm in input eq; do
 ODB=/work/$arm.odb OT_TT_SETUP_MEASURE=1 OT_TT_PATH_N=500 OT_TT_PATH_DUMP=/work/$arm.tsv OT_TT_PATH_REPORT=/work/$arm.rpt openroad -threads 8 -exit -no_splash /work/tt_setup_repair.tcl > /work/$arm.log 2>&1
 grep 'OT_TT_SETUP_REPAIR measure' /work/$arm.log
done
