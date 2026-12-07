#!/bin/bash
set -euo pipefail
test "$(id -u)" = 1000
test -n "${OT_HEAVY_UNIT:-}"
test "$(command -v docker)" = /usr/local/lib/ot-heavy/bin/docker
route=$(pwd -P)
donor=/srv/opentallas-scratch2/claude/ATTEND/svc_t4_m9/kit
kit=$route/kit
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base=$kit/run/results/$rel
logs=$kit/run/logs/$rel

for attempt in $(seq 1 36); do
    if grep -Eq '^[a-f0-9]{64}  prepared_grt\.odb guided_nets=395276 guides=5400480 removed=2728 m9_preserved=[1-9][0-9]*' launch-prepare-retry.log
grep -E '^[a-f0-9]{64}  prepared_grt\.odb$' launch-prepare-retry.log | sha256sum --check
test ! -e "$kit/config.mk"
test ! -e "$route/export/SHA256SUMS"
mkdir -p "$base" "$route/export"
rsync -a --exclude=/run/ --exclude=/macros/ --exclude=/smell_review/ "$donor/" "$kit/"
cp -al "$donor/macros" "$kit/macros"
cp -al "$donor/run/objects" "$kit/run/objects"
ln "$route/prepared_grt.odb" "$base/5_1_grt.odb"
ln "$donor/run/results/$rel/4_cts.sdc" "$base/5_1_grt.sdc"
grep -qx 'export MAX_ROUTING_LAYER = M9' "$kit/config.mk"
cat > "$kit/recovered_m9_pre_drt.tcl" <<'TCL'
::grt::set_allow_congestion 1
puts "SVCRT_M9_DRT accepted residual on exact prior GRT guides"
TCL
printf '\nexport OT_LAYOUT_RENDER = 0\noverride export PRE_DETAIL_ROUTE_TCL = /work/recovered_m9_pre_drt.tcl\n' >> "$kit/config.mk"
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
test -s "$logs/5_2_route.json"
ln "$base/5_2_route.odb" "$route/export/route.odb"
ln "$base/5_1_grt.sdc" "$route/export/route.sdc"
ln "$logs/5_2_route.json" "$route/export/5_2_route.json"
(cd "$route/export" && sha256sum 5_2_route.json route.{odb,def,v,lef,sdc} > SHA256SUMS.tmp && mv SHA256SUMS.tmp SHA256SUMS)
printf 'SVCRT_STAGE1_READY %s %s\n' "$OT_HEAVY_UNIT" "$route/export"
 launch-prepare-retry.log; then break; fi
    if grep -Eq 'ot-run: RAN .*: exit [1-9]' launch-prepare-retry.log; then
        echo "post-GRT replay failed before preparing the route input" >&2
        exit 2
    fi
    sleep 5
done
grep -Eq 'SVCRT_M9_PREPARED guided_nets=395276 guides=5400480 removed=2728 m9_preserved=[1-9][0-9]*' launch-prepare-retry.log
grep -E '^[a-f0-9]{64}  prepared_grt\.odb$' launch-prepare-retry.log | sha256sum --check
test ! -e "$kit/config.mk"
test ! -e "$route/export/SHA256SUMS"
mkdir -p "$base" "$route/export"
rsync -a --exclude=/run/ --exclude=/macros/ --exclude=/smell_review/ "$donor/" "$kit/"
cp -al "$donor/macros" "$kit/macros"
cp -al "$donor/run/objects" "$kit/run/objects"
ln "$route/prepared_grt.odb" "$base/5_1_grt.odb"
ln "$donor/run/results/$rel/4_cts.sdc" "$base/5_1_grt.sdc"
grep -qx 'export MAX_ROUTING_LAYER = M9' "$kit/config.mk"
cat > "$kit/recovered_m9_pre_drt.tcl" <<'TCL'
::grt::set_allow_congestion 1
puts "SVCRT_M9_DRT accepted residual on exact prior GRT guides"
TCL
printf '\nexport OT_LAYOUT_RENDER = 0\noverride export PRE_DETAIL_ROUTE_TCL = /work/recovered_m9_pre_drt.tcl\n' >> "$kit/config.mk"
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
test -s "$logs/5_2_route.json"
ln "$base/5_2_route.odb" "$route/export/route.odb"
ln "$base/5_1_grt.sdc" "$route/export/route.sdc"
ln "$logs/5_2_route.json" "$route/export/5_2_route.json"
(cd "$route/export" && sha256sum 5_2_route.json route.{odb,def,v,lef,sdc} > SHA256SUMS.tmp && mv SHA256SUMS.tmp SHA256SUMS)
printf 'SVCRT_STAGE1_READY %s %s\n' "$OT_HEAVY_UNIT" "$route/export"
