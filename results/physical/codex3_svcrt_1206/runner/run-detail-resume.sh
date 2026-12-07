#!/bin/bash
set -euo pipefail
source ./require-fleet.sh
route=$(pwd -P)
out=$route/synth
kit=$out/kit
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base=$kit/run/results/$rel
logs=$kit/run/logs/$rel
export PATH="$route/../bin:$PATH" SIGNOFF_DOCKER="$route/../bin/docker"
export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
export OT_LAYOUT_RENDER=0
(cd "$base" && sha256sum --check "$out/provenance/stage1-detail-resume.sha256")
read -r img < "$out/provenance/stage1-image"
[[ $(docker image inspect --format '{{.Id}}' "$img") == $(sed -n '2p' "$out/provenance/stage1-image") ]]
test -s "$kit/stage1-export.tcl"
test ! -e "$base/5_2_route.odb"
test ! -e "$route/export/SHA256SUMS"
docker run --rm --cpus=16 --memory=72g --memory-swap=72g \
    -v "$kit:/work" -v "$route/export:/export" -w /OpenROAD-flow-scripts/flow "$img" bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 do-5_2_route
openroad -no_init -exit /work/stage1-export.tcl
' > "$route/stage1-detail-resume.log" 2>&1
grep -Fxq SVCRT_STAGE1_EXPORT_COMPLETE "$route/stage1-detail-resume.log"
for f in route.def route.v route.lef; do test -s "$route/export/$f"; done
test -s "$logs/5_2_route.json"
ln "$base/5_2_route.odb" "$route/export/route.odb"
ln "$base/5_1_grt.sdc" "$route/export/route.sdc"
ln "$logs/5_2_route.json" "$route/export/5_2_route.json"
(cd "$route/export" && sha256sum 5_2_route.json route.{odb,def,v,lef,sdc} > SHA256SUMS.tmp && mv SHA256SUMS.tmp SHA256SUMS)
printf 'SVCRT_STAGE1_READY %s %s\n' "$OT_HEAVY_UNIT" "$route/export"
