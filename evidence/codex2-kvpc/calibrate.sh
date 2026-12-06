#!/bin/bash
set -eu
r=$(dirname "$PWD")
image=$(docker image inspect --format '{{.Id}}' openroad/orfs:asap7lock)
for form in edited seed; do
    case "$form" in
        edited) odb=/work/reset_branch.odb;;
        seed) odb=/seed/4_cts.odb;;
    esac
    docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e PYTHONDONTWRITEBYTECODE=1 -e OT_TT_SETUP_MEASURE=1 -e OT_TT_PATH_N=100 -e OT_TT_PATH_REPORT="/out/$form.rpt" -e OT_TT_PATH_DUMP="/out/$form.tsv" -e ODB="$odb" -v "$r/kit:/work:ro" -v "$r/seed:/seed:ro" -v "$PWD:/out" "$image" bash -c 'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; exec openroad -no_init -threads 8 -exit /work/tt_setup_repair.tcl' > "$form.log" 2>&1
    grep 'OT_TT_SETUP_REPAIR measure' "$form.log"
done
