#!/bin/bash
# flow.sh WORKDIR : route, views, DRC and checks of a strip made by ot_regstrip.py. Needs docker (ORFS image), iverilog.
set -euo pipefail
W=$(readlink -f "$1"); H=$(dirname "$(readlink -f "$0")"); T=$(dirname "$H")
IMG=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock-ot6}
P=/OpenROAD-flow-scripts/flow/platforms/asap7
NAME=$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1]))["name"])' "$W/strip.json")
mkdir -p "$W/out/cells"
cp "$T/m1v1_route_rules.tcl" "$T/pg_v6_spacing.tcl" "$T/m1v1/short.lydrc" "$W/"
in_img() { docker run --rm --network none -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$W:/w" "$IMG" bash -c "$1"; }
OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
in_img "$OR -exit /w/build.tcl" > "$W/out/build.log" 2>&1
grep -q STRIP-BUILD-DONE "$W/out/build.log"
for c in TT FF SS; do in_img "$OR -exit /w/model_$c.tcl" > "$W/out/model_$c.log" 2>&1; done
in_img 'P=/OpenROAD-flow-scripts/flow/platforms/asap7; R=""
for f in INVBUF_RVT_TT_nldm_220122.lib.gz SIMPLE_RVT_TT_nldm_211120.lib.gz SEQ_RVT_TT_nldm_220123.lib AO_RVT_TT_nldm_211120.lib.gz; do
  zcat -f $P/lib/NLDM/asap7sc7p5t_$f > /tmp/$f.lib; R="$R read_liberty -ignore_miss_func /tmp/$f.lib;"; done
/OpenROAD-flow-scripts/tools/install/yosys/bin/yosys -q -p "$R write_verilog -noattr /w/out/cells/liberty_cells.v"'
in_img "sed 's,<lef-files>.*</lef-files>,<lef-files>$P/lef/asap7_tech_1x_201209.lef</lef-files><lef-files>$P/lef/asap7sc7p5t_28_R_1x_220121a.lef</lef-files>,' $P/KLayout/asap7.lyt > /w/out/asap7.lyt"
in_img "cd /w/out && klayout -zz -rd design_name=$NAME -rd in_def=/w/out/$NAME.def -rd in_files='$P/gds/asap7sc7p5t_28_R_220121a.gds' -rd seal_file='' -rd out_file=/w/out/$NAME.gds -rd tech_file=/w/out/asap7.lyt -rd layer_map='' -r /OpenROAD-flow-scripts/flow/util/def2stream.py" > "$W/out/gds.log" 2>&1
in_img "klayout -b -r $P/drc/asap7.lydrc -rd in_gds=/w/out/$NAME.gds -rd report_file=/w/out/drc_asap7.lyrdb" > "$W/out/drc_asap7.log" 2>&1
in_img "klayout -b -r /w/short.lydrc -rd in_gds=/w/out/$NAME.gds -rd report_file=/w/out/drc_m1v1.lyrdb" > "$W/out/drc_m1v1.log" 2>&1
# the M1/V1 deck must report its planted violations and nothing else, or its empty report proves nothing
cp "$T/m1v1/control.py" "$W/"; mkdir -p "$W/out/m1v1_control"
in_img "klayout -b -r /w/control.py -rd deck=/w/short.lydrc -rd work=/w/out/m1v1_control" > "$W/out/m1v1_control.log" 2>&1
python3 "$H/check.py" "$W"
