#!/bin/bash
# cong_probe.sh KIT PROBEDIR exact|screen|screen-replace|floorplan-replace [SPEC]   -- private place + global-route probe of a COPY of a kit.
# Run on the kit's host under ot-run (--mem 48 --threads 8).  Never writes into KIT.  No route, no sign-off, a report only.
#   exact          first global route on the kit's own 4_cts.odb with its own hooks (control: must reproduce the kit number)
#   screen         global route on the kit's 3_place.odb without a clock tree (control of the screen arms)
#   screen-replace re-place from 2_floorplan.odb (rung SPEC added by cong_edit.tcl), then the screen route
#   floorplan-replace  as screen-replace but from 1_synth.odb (use with WIDEN_CUT / WIDEN_ADD = channel widening rung)
# PROBEDIR/RESULT.txt: rc, the final congestion table, setup slack (information).  Exit 1 when the route did not finish.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); SRC=$(cd "$1" && pwd); mkdir -p "$2"; A=$(cd "$2" && pwd); MODE=$3; SPEC=${4:-}; K=$A/kit
NICK=$(sed -n 's/^export DESIGN_NICKNAME *= *//p' "$SRC/config.mk")
R=run/results/asap7/$NICK/base
if [ ! -f "$A/input_sha.txt" ]; then
  mkdir -p "$K"
  rsync -a --exclude "$R/*.odb" --exclude run/logs --exclude run/reports --exclude review --exclude smell_review --exclude hat_snap \
    --exclude grt_policy --exclude '5_1_grt*' --exclude '4_cts_pre*' --exclude __pycache__ --exclude 'lec_*' "$SRC/" "$K/" || exit 2
  for f in 1_synth 2_floorplan 3_place 4_cts; do cp "$SRC/$R/$f.odb" "$K/$R/" || exit 2; done
  mkdir -p "$K/run/logs/asap7/$NICK/base" "$K/run/reports/asap7/$NICK/base"
  FT=$(cat "$SRC/../flow_tag" 2>/dev/null); echo "$FT" > "$A/flow_tag"
  (cd "$K/$R" && sha256sum 3_place.odb 4_cts.odb 2_floorplan.odb) > "$A/input_sha.txt"
fi
cp "$HERE/cong_probe_pre.tcl" "$HERE/cong_edit.tcl" "$K/"
sed -i '/^# PHYSLOOP-PROBE/,$d' "$K/config.mk"
printf '# PHYSLOOP-PROBE\noverride export PRE_GLOBAL_ROUTE_TCL = /work/cong_probe_pre.tcl\n' >> "$K/config.mk"
B=/work/$R
CPUS=${CPUS:-8}; MEM=${MEM:-48}
M="make DESIGN_CONFIG=/work/config.mk WORK_HOME=/work/run FLOW_VARIANT=base NUM_CORES=$CPUS"
S=":"
if [ -n "${WIDEN_CUT:-}" ] && [ ! -f "$A/widen.json" ]; then
  python3 -I "$HERE/../../cong_stretch_kit.py" "$K" --cut "$WIDEN_CUT" --add "$WIDEN_ADD" --macros "$SRC/review/macros.tsv" > "$A/widen.json" || { cat "$A/widen.json"; exit 3; }
fi
if [ "$MODE" != exact ]; then
  touch "$K/cong_screen.on"; printf 'override export OT_GRT_CLOCK_FIRST = 0\n' >> "$K/config.mk"
  PL=":"
  if [ "$MODE" = screen-replace ] || [ "$MODE" = floorplan-replace ]; then
    ED=":"; DR=":"
    if [ -n "$SPEC" ]; then cp "$SPEC" "$K/cong_spec.txt"
      ED="ODB=$B/2_floorplan.odb SPEC=/work/cong_spec.txt MODE=add openroad -exit /work/cong_edit.tcl"
      DR="ODB=$B/3_4_place_resized.odb MODE=drop openroad -exit /work/cong_edit.tcl"; fi
    FP=":"; [ "$MODE" = floorplan-replace ] && FP="$M do-floorplan"   # moved macros / outline: from 1_synth again
    PL="$FP && $ED && $M do-3_1_place_gp_skip_io do-3_2_place_iop do-3_3_place_gp do-3_4_place_resized && $DR && $M do-3_5_place_dp do-3_place"
  fi
  S="$PL && cp $B/3_place.odb $B/4_cts.odb && cp $B/3_place.sdc $B/4_cts.sdc"
fi
NAME=physloop-cong-$(basename "$A")-$$
docker run --rm --name "$NAME" --cpus="$CPUS" --memory="${MEM}g" --memory-swap="${MEM}g" -v "$K":/work -e OT_FLOW_TAG="$(cat "$A/flow_tag" 2>/dev/null)" \
  -w /OpenROAD-flow-scripts/flow "${OT_ORFS_IMAGE:-openroad/orfs:asap7lock}" bash -lc "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; $S && $M do-5_1_grt; rc=\$?; chown -R $(id -u):$(id -g) /work; exit \$rc"
rc=$?
L=$K/run/logs/asap7/$NICK/base/5_1_grt.tmp.log; [ -f "$L" ] || L=$K/run/logs/asap7/$NICK/base/5_1_grt.log
{ echo "rc=$rc"; grep -h PHYSLOOP_PROBE "$L"; grep -h -A12 'Final congestion report' "$L" | tail -12; grep -h -A4 PHYSLOOP_SETUP "$L"; } > "$A/RESULT.txt"
cat "$A/RESULT.txt"
grep -q 'PHYSLOOP_PROBE first global_route done' "$A/RESULT.txt" || { echo "PROBE INCOMPLETE" | tee -a "$A/RESULT.txt"; exit 1; }
