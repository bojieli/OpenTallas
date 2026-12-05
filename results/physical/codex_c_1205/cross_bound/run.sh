#!/bin/bash
set -eu
cd "${1:?pilot kit}"
docker run --rm --network none -v "$PWD:/work" -w /OpenROAD-flow-scripts/flow \
    --user "$(id -u):$(id -g)" -e HOME=/work -e NUM_CORES=16 openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
M=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16)
"${M[@]}" cts
OT_VCLK_CORNER=ff "${M[@]}" grt HOLD_SLACK_MARGIN=15
"${M[@]}" route
"${M[@]}" do-finish
"${M[@]}" do-generate_abstract
R=$(echo /work/run/results/asap7/*/base)
printf "read_db %s/6_final.odb\ndrt::check_drc -output_file /work/fresh_drc.rpt\n" "$R" > /work/fresh.tcl
openroad -no_init -exit /work/fresh.tcl > /work/fresh.log
LIBS=$("${M[@]}" print-LIB_FILES | sed -n "s/^LIB_FILES[:=] *//p")
LEFS=$("${M[@]}" print-TECH_LEF print-SC_LEF print-ADDITIONAL_LEFS | sed -n "s/^[A-Z_]*LEF[S]*[:=] *//p" | xargs)
mkdir -p /work/views
for corner in tt ff; do
    libset=$LIBS
    if [ "$corner" = ff ]; then libset=$(echo "$LIBS" | sed "s/_TT_/_FF_/g;s/_tt.lib/_ff.lib/g"); fi
    OT_CORNER="$corner" OT_LIBS="$libset" OT_LEFS="$LEFS" RES="$R" OT_MOD=kv3_hgland_e OT_OUT=/work/views openroad -exit /work/corners.tcl > /work/views/"$corner".log
done
'
