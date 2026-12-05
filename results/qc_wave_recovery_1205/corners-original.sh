#!/bin/bash
set -euo pipefail
for m in qfd_dv_s8x_btab qfd_dv_s8x_prog; do
 d="$PWD/source/$m"
 s=$(jq -r '.corners.tt.macro_libs[0] | split("/")[-1] | sub("_tt.lib$";"")' "$d/signoff.json")
 out="$PWD/original_recipe/$m"
 mkdir -p "$out"
 for c in TT FF; do
  docker run --rm --user "$(id -u):$(id -g)" --network none -e OT_CORNER="$c" -e DESIGN_NAME="$m" -e ODB=/in/6_final.odb -e SPEF=/in/6_final.spef -v "$out:/work" -v "$PWD/corners-original.tcl:/corners.tcl:ro" -v "$d:/in:ro" -v "$d/6_final.sdc:/work/constraint.sdc:ro" -v "$PWD/source/physical/asap7_memory_macros_v2/$s:/work/macros:ro" --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -threads 4 -no_init -exit /corners.tcl > "$out/$c.log" 2>&1
 done
done
