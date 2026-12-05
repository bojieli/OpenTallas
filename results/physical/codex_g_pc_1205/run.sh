#!/bin/bash
set -euo pipefail
D=$(cd "$(dirname "$0")/.." && pwd)
sdc=$(echo "$D"/kit/run/results/asap7/*/base/4_cts.sdc)
run_corner() {
    local p=$1 c=$2 o="$D/assay/p$1"
    docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e CORNER="$c" -v "$D/kit:/work:ro" -v "$D/wt/tools/die_plan:/tools:ro" -v "$D/assay/sta.tcl:/sta.tcl:ro" -v "$o:/out" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 2 -no_init -exit /sta.tcl > "$o/$c.log" 2>&1
}
pids=()
for p in 833 1666 2000; do
    mkdir -p "$D/assay/p$p"
    sed -E "/^create_clock /s/-period 833\.0000/-period $p.0000/" "$sdc" > "$D/assay/p$p/trial.sdc"
    for c in TT FF; do run_corner "$p" "$c" & pids+=("$!"); done
done
rc=0
for pid in "${pids[@]}"; do wait "$pid" || rc=1; done
exit "$rc"
