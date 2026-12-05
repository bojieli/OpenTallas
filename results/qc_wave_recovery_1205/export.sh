#!/bin/bash
set -euo pipefail
m=$1
s=$2
d=$PWD/source/$m
out=$PWD/regenerated/$m
mkdir -p "$out"
sha256sum -c "$d/check.sha256"
zstd -dc "$d/6_final.spef.zst" > "$d/6_final.spef"
for c in TT FF; do
 docker run --rm --network none --user "$(id -u):$(id -g)" -e MODULE="$m" -e CORNER="$c" -e SRAM="$s" -v "$d:/input:ro" -v "$out:/out" -v "$PWD/view.tcl:/view.tcl:ro" -v "$PWD/source/physical/asap7_memory_macros_v2/$s:/sram:ro" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /view.tcl > "$out/$c.log" 2>&1
done
