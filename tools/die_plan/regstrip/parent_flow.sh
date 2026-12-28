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
# merged parent DRC with the real strip geometry (the project's gate deck for parents with macros; the flat platform deck
# on the whole parent does not finish in useful time).  A FAIL verdict is reported by the check below, not by set -e.
python3 -I "$T/merged_gds_drc.py" run --parent-def "$W/out/parent.def" --design strip_parent_trial \
  --core $HN="$S/$HN/out/$HN.odb" --core $VN="$S/$VN/out/$VN.odb" --lef "$S/$HN/out/$HN.lef" --lef "$S/$VN/out/$VN.lef" \
  --out "$W/mdrc" --image "$IMG" --mem-gb 48 > "$W/out/mdrc.log" 2>&1 || true
in_img "klayout -b -r /w/short.lydrc -rd in_gds=/w/mdrc/merged.gds -rd report_file=/w/out/drc_m1v1.lyrdb" > "$W/out/drc_m1v1.log" 2>&1
python3 "$H/parent_trial.py" check "$S" "$W"
