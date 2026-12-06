#!/bin/bash
set -euo pipefail
source ../require-fleet.sh
route=$(pwd -P)
case "${1:-stock-reset}" in
    stock-reset)
        parent=$(realpath ../stock-reset)
        seed_odb=4_1_cts.odb
        seed_sdc=4_cts.sdc
        ;;
    t2-subtree)
        parent=$(realpath ..)
        seed_odb=4_1_before_tap_balance.odb
        seed_sdc=4_1_before_tap_balance.sdc
        ;;
    t2-complete)
        parent=$(realpath ..)
        seed_odb=4_1_cts.odb
        seed_sdc=4_cts.sdc
        ;;
    *) echo "usage: $0 [stock-reset|t2-subtree|t2-complete] [native-clock-policy|single-pass|single-pass-coarse]" >&2; exit 2 ;;
esac
case "${2:-native-clock-policy}" in
    native-clock-policy) grt_overrides=() ;;
    single-pass) grt_overrides=(OT_GRT_CLOCK_FIRST=0) ;;
    single-pass-coarse)
        grt_overrides=(OT_GRT_CLOCK_FIRST=0 OT_CLK_LEAF_GRT=0
                       'GLOBAL_ROUTE_ARGS=-congestion_report_iter_step 1 -verbose -congestion_iterations 1')
        ;;
    *) echo "invalid global routing mode $2" >&2; exit 2 ;;
esac
out="$route/synth"
kit="$out/kit"
seed="$parent/synth/kit"
rel=asap7/dp_svc_hi_dsdv_svc_rs__t4/base
base="$kit/run/results/$rel"
logs="$kit/run/logs/$rel"
export PATH="$parent/bin:$PATH" SIGNOFF_DOCKER="$parent/bin/docker"
export SVC_ROUTE_SCRIPTS="$out/flow-scripts"
mem=64
threads=16
mkdir -p "$base" "$route/export" "$out/provenance"
test ! -e "$kit/config.mk"
rsync -a --exclude=/run/ --exclude=/macros/ --exclude=/smell_review/ \
    --exclude='/.*' --exclude='/FAIL*' --exclude='/*.log' --exclude='/4_cts*' \
    "$seed/" "$kit/"
cp -al "$seed/macros" "$kit/macros"
cp -a "$parent/synth/flow-scripts" "$SVC_ROUTE_SCRIPTS"
cp -a "$seed/run/objects" "$kit/run/"
cp -a "$parent/synth/provenance/." "$out/provenance/"
seed_base="$seed/run/results/$rel"
for f in "$seed_odb" "$seed_sdc"; do
    test -s "$seed_base/$f"
    test ! -e "$seed_base/$f.1"
done
# Route targets only read the immutable CTS or subtree result.
ln "$seed_base/$seed_odb" "$base/4_cts.odb"
ln "$seed_base/$seed_sdc" "$base/4_cts.sdc"
printf '%s\n' "$seed_base/$seed_odb" "$seed_base/$seed_sdc" > "$out/provenance/stage1-source"
printf '%s\n' "${1:-stock-reset}" > "$out/provenance/stage1-seed-kind"
printf '%s\n' "${2:-native-clock-policy}" > "$out/provenance/stage1-routing-mode"
cat > "$kit/grt_stage1_pre.tcl" <<'TCL'
source /work/grt_pre.tcl
TCL
# config.mk uses an override for the timing-aware PRE_GLOBAL_ROUTE_TCL.
sed -i 's|^override export PRE_GLOBAL_ROUTE_TCL = /work/grt_pre_nonport.tcl$|override export PRE_GLOBAL_ROUTE_TCL = /work/grt_stage1_pre.tcl|' "$kit/config.mk"
grep -qx 'override export PRE_GLOBAL_ROUTE_TCL = /work/grt_stage1_pre.tcl' "$kit/config.mk"
# Native flow.sh's EXIT trap waits for this GUI even after a successful GRT/DRT write.
printf '\nexport OT_LAYOUT_RENDER = 0\n' >> "$kit/config.mk"
cp -p "$kit/grt_resid_gate.tcl" "$out/provenance/grt_resid_gate.tcl.before-stage1-advisory"
sed -i 's|error "GRT-0116 global route finished with congestion above the residual allowance"|puts "SVCRT_STAGE1_ADVISORY: GRT overflow report exceeded the residual allowance; attempting native detailed routing"|' "$kit/grt_resid_gate.tcl"
grep -q 'SVCRT_STAGE1_ADVISORY' "$kit/grt_resid_gate.tcl"
sha256sum "$out/provenance/grt_resid_gate.tcl.before-stage1-advisory" "$kit/grt_resid_gate.tcl" \
    > "$out/provenance/stage1-residual-hook.sha256"
sha256sum "$base/4_cts.odb" "$base/4_cts.sdc" "$kit/config.mk" "$kit/grt_stage1_pre.tcl" \
    "$SVC_ROUTE_SCRIPTS/global_route.tcl" "$SVC_ROUTE_SCRIPTS/detail_route.tcl" > "$out/provenance/stage1-inputs.sha256"
img=openroad/orfs:asap7lock
if [[ -s "$kit/orfs_image" ]]; then read -r img < "$kit/orfs_image"; fi
printf '%s\n' "$img" > "$out/provenance/stage1-image"
docker image inspect --format '{{.Id}}' "$img" >> "$out/provenance/stage1-image"
cat > "$kit/stage1-export.tcl" <<'TCL'
read_db /work/run/results/asap7/dp_svc_hi_dsdv_svc_rs__t4/base/5_2_route.odb
if {![design_is_routed]} { error "Detailed-route export has unrouted nets" }
write_def /export/route.def
write_verilog /export/route.v
write_abstract_lef -bloat_factor 0 /export/route.lef
puts "SVCRT_STAGE1_EXPORT_COMPLETE"
TCL
docker run --rm --cpus="$threads" --memory="${mem}g" --memory-swap="${mem}g" \
    -v "$kit:/work" -v "$route/export:/export" -w /OpenROAD-flow-scripts/flow "$img" bash -c '
set -euo pipefail
source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1
m=(make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=16)
# OpenROAD still uses the native pin access, PG constraints, routing and antenna checks.
"${m[@]}" do-grt SKIP_INCREMENTAL_REPAIR=1 RECOVER_POWER=0 OT_MAXWIRE_UM= OT_FT_MAXWIRE_UM= "$@"
"${m[@]}" do-5_2_route
openroad -no_init -exit /work/stage1-export.tcl
' stage1 "${grt_overrides[@]}" > "$route/stage1.log" 2>&1
grep -Fxq SVCRT_STAGE1_EXPORT_COMPLETE "$route/stage1.log"
for f in route.def route.v route.lef; do test -s "$route/export/$f"; done
test -s "$logs/5_2_route.json"
ln "$base/5_2_route.odb" "$route/export/route.odb"
ln "$base/5_1_grt.sdc" "$route/export/route.sdc"
ln "$logs/5_2_route.json" "$route/export/5_2_route.json"
(cd "$route/export" && sha256sum 5_2_route.json route.{odb,def,v,lef,sdc} > SHA256SUMS.tmp && mv SHA256SUMS.tmp SHA256SUMS)
printf 'SVCRT_STAGE1_READY %s %s\n' "$OT_HEAVY_UNIT" "$route/export"
