#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD
route=$(realpath "$1")
[[ $route = "$root"/* ]]
final=$root/etile_final_checked
rel=asap7/dp_ot_s81_etile__t1/base
base=$final/run/results/$rel
logs=$final/run/logs/$rel
reports=$final/run/reports/$rel
mkdir -p "$base" "$logs" "$reports"
seed=$root/etile_seed
for f in config.mk constraint.sdc flow_tag core_taps.txt core_taps_ff.sdc clock_binding.json core_latency.json kit_tap_related_pairs.tcl sdc_lint.json face_guard.json; do
  ln "$seed/$f" "$final/"
done
cp -al "$seed/macros" "$seed/nomcap" "$final/"
ln "$root/logic/"*.gds "$final/macros/"
ln "$root/logic/"*.gds.json "$final/macros/"
ln "$route/5_2_route.odb" "$base/6_final.odb"
ln "$route/5_2_route.def" "$base/6_final.def"
ln "$route/5_2_route.json" "$logs/"
ln "$route/router.rpt" "$reports/5_route_drc.rpt"
ln "$seed/run/results/$rel/6_final.sdc" "$base/"
if [[ -f "$route/antenna.rpt" ]]; then ln "$route/antenna.rpt" "$reports/"; fi
cat > "$final/export.tcl" <<'TCL'
read_liberty /OpenROAD-flow-scripts/flow/platforms/asap7/lib/NLDM/asap7sc7p5t_AO_RVT_TT_nldm_211120.lib.gz
read_db /base/6_final.odb
if {![design_is_routed]} {error "Export source is unrouted"}
write_verilog /base/6_final.v
write_abstract_lef -bloat_factor 0 /base/ot_s81_etile__t1.lef
set_thread_count 8
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
extract_parasitics -ext_model_file /OpenROAD-flow-scripts/flow/platforms/asap7/rcx_patterns.rules
write_spef /base/6_final.spef
puts ETILE_EXPORT_DONE
TCL
cat > "$final/docker_user" <<'SH'
#!/usr/bin/env bash
set -euo pipefail
[[ "$1" == run ]]
shift
exec docker run --user "$(id -u):$(id -g)" --network none "$@"
SH
chmod +x "$final/docker_user"
docker run --rm --network none --user "$(id -u):$(id -g)" -v "$base:/base" -v "$final/export.tcl:/export.tcl:ro" \
  --entrypoint /OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad openroad/orfs:asap7lock -no_init -threads 8 -exit /export.tcl
sha256sum "$base"/6_final.{odb,def,v,sdc,spef} "$logs/5_2_route.json" > "$final/routed_export.sha256"
OT_AUTO_EXPORT=0 OT_MDRC_HARD_CORES='^ot_v41_rom_elem_' python3 -I source/tools/die_plan/signoff.py run --docker "$final/docker_user" \
  --run-dir "$final/run" --kit "$final" --out "$final/signoff" --image openroad/orfs:asap7lock \
  --corners tt,ff --flow-tag "$(cat "$final/flow_tag")" || test -s "$final/signoff/signoff.json"
sha256sum -c "$final/routed_export.sha256"
for c in tt ff; do
  if [ -s "$final/signoff/$c/etm_$c.lib" ]; then
    ln "$final/signoff/$c/etm_$c.lib" "$base/ot_s81_etile__t1_$c.lib"
  fi
done
sha256sum "$base"/ot_s81_etile__t1*.{lef,lib} > "$final/parent_views.sha256"
