#!/bin/bash
set -eu
d=/dev/shm/CODEX-G3
run() {
    docker run --rm -u "$(id -u):$(id -g)" -e HOME=/tmp -e DB="$2" -e CORNER="$1" -v "$d/kit:/work:ro" -v "$d/wt/tools/die_plan:/tools:ro" -v "$d/eco:/out" -w /OpenROAD-flow-scripts/flow openroad/orfs:asap7lock /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad -threads 6 -no_init -exit "/out/$3.tcl" > "$d/eco/$3.$1.log" 2>&1
}
file=$(echo "$d"/kit/run/results/asap7/*/base/4_cts.odb)
run FF "/work/${file#"$d/kit/"}" phy_delay
run FF /out/phy.odb measure
run TT /out/phy.odb measure
