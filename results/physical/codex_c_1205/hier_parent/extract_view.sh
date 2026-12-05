#!/bin/bash
set -eu
kit=$1
mod=$2
out=$PWD
base=$(echo "$kit"/run/results/asap7/*/base)
for stage in 6_final 5_2_route 5_1_grt 4_cts 4_1_cts 3_place 3_5_place_dp 3_4_place_resized 3_3_place_gp 3_2_place_iop; do
    test ! -s "$base/$stage.odb" || break
done
for sdc in "$stage" 4_cts 3_place 2_floorplan; do
    test ! -s "$base/$sdc.sdc" || break
done
test -s "$base/$stage.odb"
printf '%s\n%s\n%s\n' "$kit" "$stage" "$sdc" > source.txt
sha256sum "$base/$stage.odb" "$base/$sdc.sdc" >> source.txt
docker run --rm --network none -u "$(id -u):$(id -g)" -v "$kit:/work:ro" -v "$out:/out" -e HOME=/out -e MOD="$mod" -e STAGE="$stage" -e SDC="$sdc" openroad/orfs:asap7lock bash -lc '
set -eu
source /OpenROAD-flow-scripts/env.sh >/dev/null
cd /OpenROAD-flow-scripts/flow
export RES=$(echo /work/run/results/asap7/*/base)
libs=$(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run print-LIB_FILES | sed -n "s/^LIB_FILES[:=] *//p")
test -n "$libs"
for corner in tt ff; do
    l=$libs
    if [[ "$corner" = ff ]]; then l=$(echo "$libs" | sed "s/_TT_/_FF_/g;s/_tt.lib/_ff.lib/g"); fi
    CORNER="$corner" LIBS="$l" openroad -no_init -threads 4 -exit /out/view.tcl > /out/view_$corner.log
done
'
