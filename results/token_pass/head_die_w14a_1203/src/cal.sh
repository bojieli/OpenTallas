#!/bin/bash
O=/srv/opentallas-scratch2/claude/HEAD-FULL-DIE/FUNC
$O/build.sh tb_cal cal.f obj_cal || exit 2
D=$O/die
$D/obj_cal/sim +DIR=$D/img_sk11 +OT_ROM_DIR=$D/img_sk11 > $D/run_cal.log 2>&1
rc=$?; tail -8 $D/run_cal.log; echo CAL rc=$rc
