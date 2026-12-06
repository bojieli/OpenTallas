#!/bin/bash
set -euo pipefail
job=$(cd "$(dirname "$0")" && pwd)
source_odb=$(realpath "$1")
edits=$(realpath "$2")
out=$(realpath "$3")
dock_image=openroad/orfs:asap7lock
sha256sum "$source_odb" "$edits" "$job/"{clk_freeze,seam_trim,trim}.tcl
docker run --rm --user "$(id -u):$(id -g)" --cpus 2 \
    -v "$job:/job:ro" -v "$(dirname "$source_odb"):/seed:ro" \
    -v "$(dirname "$edits"):/edits:ro" -v "$out:/out" \
    -e "TRIM_INPUT=$(basename "$source_odb")" -e "TRIM_EDITS=$(basename "$edits")" \
    "$dock_image" /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad \
    -no_init -threads 2 -exit /job/trim.tcl
test -s "$out/trimmed.odb" && test -s "$out/trimmed.def"
sha256sum "$out/trimmed."{odb,def}
