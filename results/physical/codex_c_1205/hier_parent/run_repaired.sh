#!/bin/bash
set -eu
d=/dev/shm/CODEX-C
kit=$d/hier_repaired
source_dir=$d/hier_fast/run/results/asap7/codex_hier_fast/base
res="$kit/run/results/asap7/codex_hier_repaired/base"
mkdir -p "$res"
cp "$source_dir/2_floorplan.sdc" "$res/2_floorplan.sdc"
if test -f "$source_dir/3_place.sdc"; then cp "$source_dir/3_place.sdc" "$res/3_place.sdc"; else cp "$source_dir/2_floorplan.sdc" "$res/3_place.sdc"; fi
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/work" -v "$source_dir:/source:ro" -e HOME=/work openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
r=/work/run/results/asap7/codex_hier_repaired/base
export RECORD=/work/restore.json
ODB=/source/3_4_place_resized.odb NEW_ODB="$r/3_4_place_resized.odb" openroad -no_init -python -exit /work/restore_ft6_reset.py
AUDIT_ONLY=1 ODB="$r/3_4_place_resized.odb" openroad -no_init -python -exit /work/restore_ft6_reset.py
build() { make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=12 "$@"; }
build do-3_5_place_dp
if ! test -e "$r/3_place.odb"; then ln "$r/3_5_place_dp.odb" "$r/3_place.odb"; fi
build do-4_1_cts
if ! test -e "$r/4_cts.odb"; then ln "$r/4_1_cts.odb" "$r/4_cts.odb"; fi
if ! test -e "$r/4_cts.sdc"; then cp "$r/3_place.sdc" "$r/4_cts.sdc"; fi
build do-5_1_grt
'
