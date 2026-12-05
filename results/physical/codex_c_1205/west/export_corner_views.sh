#!/bin/bash
# Export the standard strip ETMs from an already routed database without rebuilding predecessors.
set -euo pipefail
k=$(realpath "$1")
mkdir -p "$k/views"
docker run --rm --network none --cpus 4 --memory 16g --user "$(id -u):$(id -g)" -e HOME=/tmp -v "$k:/work" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock bash -lc '
set -e
source /OpenROAD-flow-scripts/env.sh >/dev/null
M=(make --no-print-directory DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=4)
getvar() { "${M[@]}" "print-$1" | sed -n "s/^$1[:=] *//p"; }
tt=$(getvar LIB_FILES)
test -n "$tt"
lefs="$(getvar TECH_LEF) $(getvar SC_LEF) $(getvar ADDITIONAL_LEFS)"
R=$(echo /work/run/results/asap7/*/base)
for c in tt ff; do
    libs=$tt
    if test "$c" = ff; then libs=$(echo "$tt" | sed "s/_TT_/_FF_/g; s/_tt\.lib/_ff.lib/g"); fi
    echo "LIBS_$c=$libs"
    OT_CORNER="$c" OT_LIBS="$libs" OT_LEFS="$lefs" RES="$R" OT_MOD=kv3_hgland_w OT_OUT=/work/views openroad -threads 4 -exit /work/corners.tcl > "/work/views/corner_$c.log"
done > /work/views/libs.txt
cp "$R"/*.lef /work/views/'
python3 -I "$k/signoff.py" run --run-dir "$k/run" --kit "$k" --out "$k/signoff" --image openroad/orfs:asap7lock
