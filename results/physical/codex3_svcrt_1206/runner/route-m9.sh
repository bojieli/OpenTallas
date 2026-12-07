#!/bin/bash
set -euo pipefail
test "$(id -u)" = 1000
test -n "${OT_HEAVY_UNIT:-}"
test "$(command -v docker)" = /usr/local/lib/ot-heavy/bin/docker
route=$(pwd -P)
recovery=$(realpath ..)
donor=$recovery/kit
kit=$route/kit
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base=$kit/run/results/$rel
logs=$kit/run/logs/$rel

grep -Fxq 'SVCRT_M9_ACCEPTED guided_nets=395276 guides=5400480 advisory_global_overflow=617' "$recovery/launch-accept-guides.log"
(cd "$recovery" && grep -E '^[a-f0-9]{64}  accepted_grt\.odb$' launch-accept-guides.log | sha256sum --check)
test ! -e "$kit/config.mk"
test ! -e "$route/export/SHA256SUMS"
mkdir -p "$base" "$route/export"
rsync -a --exclude=/run/ --exclude=/macros/ --exclude=/smell_review/ "$donor/" "$kit/"
cp -al "$donor/macros" "$kit/macros"
cp -al "$donor/run/objects" "$kit/run/objects"
ln "$recovery/accepted_grt.odb" "$base/5_1_grt.odb"
ln "$donor/run/results/$rel/5_1_grt.sdc" "$base/5_1_grt.sdc"
grep -qx 'export MAX_ROUTING_LAYER = M9' "$kit/config.mk"
sed -i '/^override export PRE_DETAIL_ROUTE_TCL = \/work\/recovered_m9_pre_drt.tcl$/d' "$kit/config.mk"
sha256sum "$base/5_1_grt.odb" "$base/5_1_grt.sdc" "$kit/config.mk" > m9-detail-inputs.sha256

img=openroad/orfs:asap7lock
docker image inspect --format '{{.Id}}' "$img" > m9-detail-image.sha256
docker run --rm --user "$(id -u):$(id -g)" -e HOME=/tmp --cpus=16 --memory=96g --memory-swap=96g \
    -v "$kit:/work" -v "$route/export:/export" -w /OpenROAD-flow-scripts/flow "$img" bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16 do-5_2_route
openroad -no_init -exit /work/stage1-export.tcl
' > m9-detail.log 2>&1

grep -Fxq SVCRT_STAGE1_EXPORT_COMPLETE m9-detail.log
for f in route.def route.v route.lef; do test -s "$route/export/$f"; done
test -s "$base/5_2_route.odb"
test -s "$logs/5_2_route.json"
python3 - "$logs/5_2_route.json" <<'PY'
import json
import sys

with open(sys.argv[1]) as stream:
    result = json.load(stream)
count = result.get("detailedroute__route__drc_errors")
if type(count) is not int or count < 0 or result.get("detailedroute__flow__errors__count", 0):
    raise SystemExit("native detailed-route completion or final router DRC count is missing")
PY
ln "$base/5_2_route.odb" "$route/export/route.odb"
ln "$base/5_1_grt.sdc" "$route/export/route.sdc"
ln "$logs/5_2_route.json" "$route/export/5_2_route.json"
(cd "$route/export" && sha256sum 5_2_route.json route.{odb,def,v,lef,sdc} > SHA256SUMS.tmp && mv SHA256SUMS.tmp SHA256SUMS)
printf 'SVCRT_STAGE1_READY %s %s\n' "$OT_HEAVY_UNIT" "$route/export"
