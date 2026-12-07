#!/bin/bash
set -euo pipefail
source ./require-fleet.sh
route=$(pwd -P)
out=$route/synth
kit=$out/kit
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base=$kit/run/results/$rel
logs=$kit/run/logs/$rel
export PATH="$out/bin:$PATH" SIGNOFF_DOCKER="$out/bin/docker"
export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
export OT_LAYOUT_RENDER=0
seed=$out/provenance/epyc8-grt-checkpoint
(cd "$seed" && sha256sum --check SHA256SUMS)
cmp "$kit/config.mk" "$seed/config.mk"
img=openroad/orfs:asap7lock-ot6
digest=$(docker image inspect --format '{{.Id}}' "$img")
for f in 5_1_grt.odb 5_1_grt.sdc; do
    ln "$seed/$f" "$base/$f"
done
ln "$seed/route.guide" "$base/route.guide"
cp -p "$out/provenance/stage1-image" "$out/provenance/stage1-image.before-ot6"
cp -p "$out/provenance/stage1-seed-kind" "$out/provenance/stage1-seed-kind.before-ot6"
printf '%s\n' "$img" "$digest" > "$out/provenance/stage1-image"
printf '%s\n' t2-complete > "$out/provenance/stage1-seed-kind"
printf '%s\n' 'epyc8 exact native 5_1; new default ot6 detailed router' > "$out/provenance/stage1-detail-resume-mode"
test -s "$kit/stage1-export.tcl"
test ! -e "$base/5_2_route.odb"
test ! -e "$route/export/SHA256SUMS"
docker run --rm --cpus=16 --memory=72g --memory-swap=72g \
    -e OT_DRT_TOP_WRONGWAY=1 -v "$kit:/work" -v "$route/export:/export" -w /OpenROAD-flow-scripts/flow "$img" bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 do-5_2_route
openroad -no_init -exit /work/stage1-export.tcl
' > "$route/stage1-ot6-resume.log" 2>&1
grep -Fxq SVCRT_STAGE1_EXPORT_COMPLETE "$route/stage1-ot6-resume.log"
for f in route.def route.v route.lef; do test -s "$route/export/$f"; done
test -s "$logs/5_2_route.json"
ln "$base/5_2_route.odb" "$route/export/route.odb"
ln "$base/5_1_grt.sdc" "$route/export/route.sdc"
ln "$logs/5_2_route.json" "$route/export/5_2_route.json"
(cd "$route/export" && sha256sum 5_2_route.json route.{odb,def,v,lef,sdc} > SHA256SUMS.tmp && mv SHA256SUMS.tmp SHA256SUMS)
printf 'SVCRT_STAGE1_READY %s %s\n' "$OT_HEAVY_UNIT" "$route/export"
