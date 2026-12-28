#!/bin/bash
# control_flow.sh STRIPROOT PARENTDIR CONTROLDIR : the parent without strips, then both M1/V1 and BEOL decks on the
# full layout of the control and of the strip parent (PARENTDIR/mdrc/merged.gds).  Markers are compared by category.
set -euo pipefail
S=$(readlink -f "$1"); PD=$(readlink -f "$2"); mkdir -p "$3"; W=$(readlink -f "$3"); H=$(dirname "$(readlink -f "$0")"); T=$(dirname "$H")
IMG=${OT_ORFS_IMAGE:-openroad/orfs:asap7lock-ot6}
P=/OpenROAD-flow-scripts/flow/platforms/asap7
export PYTHONDONTWRITEBYTECODE=1
python3 "$H/parent_trial.py" gen "$S" "$W" --control
cp "$T/m1v1_route_rules.tcl" "$T/m1v1/short.lydrc" "$W/"; cp "$PD/mdrc/beol.lydrc" "$W/"
in_img() { docker run --rm --network none -u "$(id -u):$(id -g)" -e HOME=/tmp -v "$W:/w" -v "$PD:/pd:ro" "$IMG" bash -c "$1"; }
in_img "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -exit /w/build.tcl" > "$W/out/build.log" 2>&1
grep -q STRIP-BUILD-DONE "$W/out/build.log"
in_img "sed 's,<lef-files>.*</lef-files>,<lef-files>$P/lef/asap7_tech_1x_201209.lef</lef-files><lef-files>$P/lef/asap7sc7p5t_28_R_1x_220121a.lef</lef-files>,' $P/KLayout/asap7.lyt > /w/out/asap7.lyt"
in_img "cd /w/out && klayout -zz -rd design_name=strip_parent_trial -rd in_def=/w/out/parent.def -rd in_files='$P/gds/asap7sc7p5t_28_R_220121a.gds' -rd seal_file='' -rd out_file=/w/out/parent.gds -rd tech_file=/w/out/asap7.lyt -rd layer_map='' -r /OpenROAD-flow-scripts/flow/util/def2stream.py" > "$W/out/gds.log" 2>&1
# flat decks on the whole 900 x 278 um layout do not finish in useful time: clip 192 tiles per layout (tile_drc.py)
cp "$H/tile_drc.py" "$W/"
cat > "$W/tiles.sh" <<'T'
set -u
for n in control:/w/out/parent.gds strips:/pd/mdrc/merged.gds; do
  k=${n%%:*}; mkdir -p /w/tiles_$k; klayout -b -r /w/tile_drc.py -rd gds=${n#*:} -rd out=/w/tiles_$k
done
for k in control strips; do for g in /w/tiles_$k/t*.gds; do for deck in short beol; do echo "$deck $g"; done; done; done |
  xargs -P 24 -n 2 bash -c 'klayout -b -r /w/$0.lydrc -rd in_gds=$1 -rd report_file=${1%.gds}.$0.lyrdb > ${1%.gds}.$0.log 2>&1'
for k in control strips; do for deck in short beol; do python3 -B /w/tile_drc.py count /w/tiles_$k $deck; done; done
T
in_img "bash /w/tiles.sh"
grep -c "violation type" "$W/out/route_drc.rpt" || true
