#!/usr/bin/env bash
set -eo pipefail
source /OpenROAD-flow-scripts/env.sh > /dev/null 2>&1
cd /OpenROAD-flow-scripts/flow
settings=(WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12)
fm=(bash /work/grt183_make.sh make "${settings[@]}")
dir=/work/run/results/asap7/dp_sle_su_c/base
OT_VCLK_CORNER=ff "${fm[@]}" DESIGN_CONFIG=/work/macro_ff_repair.mk CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN=40 do-grt
test -s "$dir/5_1_grt.odb"
OT_TT_SETUP_RC=grt OT_TT_SETUP_MEASURE=1 OT_TT_PATH_DUMP=/work/grt_before.tsv ODB="$dir/5_1_grt.odb" openroad -no_init -exit -threads 12 /work/tt_setup_repair.tcl > /work/grt_baseline.log 2>&1
OT_TT_SETUP_RC=grt OT_TT_SETUP_GUIDE="$dir/route.guide.tt" ODB="$dir/5_1_grt.odb" OUT="$dir/5_1_grt.odb.tt" openroad -no_init -exit -threads 12 /work/tt_setup_repair.tcl > /work/grt_repair.log 2>&1
OT_TT_SETUP_RC=grt OT_TT_SETUP_MEASURE=1 ODB="$dir/5_1_grt.odb.tt" openroad -no_init -exit -threads 12 /work/tt_setup_repair.tcl > /work/grt_candidate.log 2>&1
if python3 -I /work/tt_setup_keep.py /work/grt_repair.log /work/grt_candidate.log; then
  mv "$dir/5_1_grt.odb" "$dir/5_1_before_tt.odb"
  mv "$dir/5_1_grt.odb.tt" "$dir/5_1_grt.odb"
  mv "$dir/route.guide" "$dir/route.before_tt.guide"
  mv "$dir/route.guide.tt" "$dir/route.guide"
fi
for corner in TT FF; do
  OT_POSTCTS_GRT=1 OT_CORNER="$corner" ODB="$dir/5_1_grt.odb" openroad -no_init -exit -threads 12 /work/postcts_gate.tcl > "/work/postgrt_$corner.log" 2>&1
done
"${fm[@]}" DESIGN_CONFIG=/work/config.mk do-5_2_route
"${fm[@]}" DESIGN_CONFIG=/work/config.mk do-5_3_fillcell do-5_route do-5_route.sdc
"${fm[@]}" DESIGN_CONFIG=/work/config.mk do-finish
