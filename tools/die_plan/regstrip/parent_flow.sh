#!/bin/bash
# parent_flow.sh STRIPROOT WORKDIR : route a parent with the two 70 b strips bound as macros, STA, merged DRC, checks.
set -euo pipefail
S=$(readlink -f "$1"); mkdir -p "$2"; W=$(readlink -f "$2"); H=$(dirname "$(readlink -f "$0")"); T=$(dirname "$H")
IMG=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock-ot6}
P=/OpenROAD-flow-scripts/flow/platforms/asap7
export PYTHONDONTWRITEBYTECODE=1
HN=ot_regstrip_h70_p240; VN=ot_regstrip_v70_p192r
python3 "$H/parent_trial.py" gen "$S" "$W"
cp "$T/m1v1_route_rules.tcl" "$T/m1v1/short.lydrc" "$W/"
in_img() { docker run --rm --network none -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$W:/w" -v "$S:/s:ro" "$IMG" bash -c "$1"; }
OR=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
in_img "$OR -exit /w/build.tcl" > "$W/out/build.log" 2>&1
grep -q STRIP-BUILD-DONE "$W/out/build.log"
for c in TT FF; do in_img "$OR -exit /w/model_$c.tcl" > "$W/out/model_$c.log" 2>&1; done
LEFS="<lef-files>$P/lef/asap7_tech_1x_201209.lef</lef-files><lef-files>$P/lef/asap7sc7p5t_28_R_1x_220121a.lef</lef-files><lef-files>/s/$HN/out/$HN.lef</lef-files><lef-files>/s/$VN/out/$VN.lef</lef-files>"
in_img "sed 's,<lef-files>.*</lef-files>,$LEFS,' $P/KLayout/asap7.lyt > /w/out/asap7.lyt"
in_img "cd /w/out && klayout -zz -rd design_name=strip_parent_trial -rd in_def=/w/out/parent.def -rd in_files='$P/gds/asap7sc7p5t_28_R_220121a.gds /s/$HN/out/$HN.gds /s/$VN/out/$VN.gds' -rd seal_file='' -rd out_file=/w/out/parent.gds -rd tech_file=/w/out/asap7.lyt -rd layer_map='' -r /OpenROAD-flow-scripts/flow/util/def2stream.py" > "$W/out/gds.log" 2>&1
in_img "klayout -b -r $P/drc/asap7.lydrc -rd in_gds=/w/out/parent.gds -rd report_file=/w/out/drc_asap7.lyrdb" > "$W/out/drc_asap7.log" 2>&1
in_img "klayout -b -r /w/short.lydrc -rd in_gds=/w/out/parent.gds -rd report_file=/w/out/drc_m1v1.lyrdb" > "$W/out/drc_m1v1.log" 2>&1
python3 "$H/parent_trial.py" check "$S" "$W"
