#!/bin/bash
set -eu
r=$(pwd)
src=$r/wt/evidence/codex2-kvpc
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
echo "$image"
run=(docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -v "$r/kit:/work" -v "$r/seed:/seed:ro" -v "$src:/scripts:ro")
"${run[@]}" "$image" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -no_init -threads 8 -exit /scripts/reset_branch.tcl > "$r/edit.log" 2>&1
for corner in TT FF; do
    "${run[@]}" -e OT_CORNER="$corner" -e ODB=/work/reset_branch.odb "$image" bash -ec 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -no_init -threads 8 -exit /work/postcts_gate.tcl' > "$r/$corner.log" 2>&1
done
