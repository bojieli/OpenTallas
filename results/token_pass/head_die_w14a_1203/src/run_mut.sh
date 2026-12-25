#!/bin/bash
# build die_mut once, run the controls; a control PASSES (is "caught") when the run does NOT print DIE_SPINE PASS or its latency differs
O=/srv/opentallas-scratch2/claude/HEAD-FULL-DIE/FUNC; D=$O/die
python3 -B $O/mk_mut.py || exit 3
$O/build.sh tb die_mut.f obj_mut || exit 2
mkdir -p $D/mutruns
C="+DIR=$D/img_sk11 +OT_ROM_DIR=$D/img_sk11 +NPOS=2 +GAP=10357 +GO_AT=400 +MAXC=24000 +LB=8421"
run(){ n=$1; shift; $D/obj_mut/sim $C "$@" > $D/mutruns/$n.log 2>&1; echo "== $n rc=$?"; grep -E "^MUTATION|^DIE_SPINE" $D/mutruns/$n.log | head -8; }
run off &
run data_late +MUT=1 &
run lane_late +MUT=2 &
run lane_swap +MUT=3 &
run nostart +NOSTART &
run xlat6 +XLAT=6 &
run xshift1 +XSHIFT=1 &
wait
echo MUT_DONE
