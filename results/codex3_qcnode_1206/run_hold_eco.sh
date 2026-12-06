#!/usr/bin/env bash
set -euo pipefail
test "$(id -u)" -ne 0
work=$PWD
out=$work/hold_eco
mkdir "$out" "$out/tools"
rt=${OT_TOOLSTALE_RT:?}/tools/die_plan
cp "$rt"/eco2/{eco2_session.tcl,eco_changes.tcl} "$out/tools/"
cp "$rt"/{clk_freeze.tcl,pg_connect.tcl,abut_nets.tcl,seam_tip_final.tcl} "$out/tools/"
grep -q OT_ECO2_HOLD_NONPORT "$out/tools/eco2_session.tcl"
grep -q ot_drt_fixed_end_iter "$out/tools/eco2_session.tcl"
printf '%s\n' "$rt" > "$out/runtime.txt"
python3 - <<'PY'
import json
from pathlib import Path
out = Path("hold_eco")
lines = ['utl::set_metrics_stage "detailedroute__{}"']
for corner in ("tt", "ff"):
    libs = json.loads(Path(f"sta/rebuilt/{corner}/replay-libraries.json").read_text())["libraries"]
    for lib in libs:
        p = lib["replay_path"]
        h = lib["replay_sha256"]
        lines.append(f'if {{[lindex [exec sha256sum -- {p}] 0] ne "{h}"}} {{error "Liberty identity mismatch: {p}"}}')
    lines.append(f'set ::env(OT_ECO2_{corner.upper()}_LIBS) {{{" ".join(lib["replay_path"] for lib in libs)}}}')
lines.append('source /tools/eco2_session.tcl')
lines.append('utl::metric_int "route__drc_errors" [drt::detailed_route_num_drvs]')
(out / "wrapper.tcl").write_text("\n".join(lines) + "\n")
PY

plat=/OpenROAD-flow-scripts/flow/platforms/asap7
or=/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad
img=openroad/orfs:asap7lock-ot6
docker image inspect --format '{{.Id}}' "$img" > "$out/image.txt"
docker run --rm --user "$(id -u):$(id -g)" --memory 56g -e HOME=/tmp \
  -v "$work:/base:ro" -v "$out:/out" -v "$out/tools:/tools:ro" \
  -e OT_ECO2_ODB=/base/6_final.odb -e OT_ECO2_SPEF=/base/core-reextract.spef \
  -e OT_ECO2_SO_TT=/base/sta/rebuilt/tt/run.tcl -e OT_ECO2_SO_TT_SDC=/base/sta/sessions/tt/sdcdir \
  -e OT_ECO2_SO_FF=/base/sta/rebuilt/ff/run.tcl -e OT_ECO2_SO_FF_SDC=/base/sta/sessions/ff/sdcdir \
  -e OT_ECO2_TOOLS=/tools -e OT_ECO2_OUT=/out -e OT_ECO2_THREADS=8 \
  -e OT_ECO2_PHASES=hold -e 'OT_ECO2_GATES=setup hold' -e OT_ECO2_HOLD_NONPORT=1 \
  -e OT_ECO2_HOLD_MARGIN=20 -e OT_ECO2_REF_TT=8.05 -e OT_ECO2_REF_FF=-41.25 \
  -e OT_ECO2_SETRC="$plat/setRC.tcl" -e OT_ECO2_RCX_RULES="$plat/rcx_patterns.rules" \
  -e OT_ECO2_MIN_LAYER=M2 -e OT_ECO2_MAX_LAYER=M7 -e OT_DRT_FIXED_GUARD=1 \
  "$img" "$or" -no_init -exit -metrics /out/5_2_route.json /out/wrapper.tcl > "$out/eco.log" 2>&1
