#!/bin/bash
# AUTO-GEOM rule check (read-only on the kit): dump a placed / CTS ODB with geom_dump.tcl in the pinned ORFS image
# (ODB dir mounted read-only), run the short GRT probe deck geom_grt.tcl on the same ODB in parallel (GEOM-AUTO-2
# 2026-10-27: >= 50 congestion iterations, kit MAX_ROUTING_LAYER), judge both with geom_rules.py and render the
# AUTO-GEOM image with geom_png.py.
#   geom_check.sh OUTDIR        OUTDIR/check.json = {"odb", "image", "id", "mem_gb", "rules_args": [...],
#                               optional "grt": false, "grt_max": "M5", "grt_iter": 50} from autopilot.py
# Writes OUTDIR/geom.tsv (dump), OUTDIR/grt.log + cong.rpt (GRT probe), OUTDIR/auto_geom.json (rule results),
# OUTDIR/auto_geom.png, prints "AP_AUTO_GEOM <verdict line>".
set -uo pipefail
OUT=$(cd "$1" && pwd)
TOOLS=$(cd "$(dirname "$0")" && pwd)
J() { python3 -I -c 'import json,sys;d=json.load(open(sys.argv[1]));v=d.get(sys.argv[2],sys.argv[3]);print(str(v).lower() if isinstance(v,bool) else v)' "$OUT/check.json" "$1" "$2"; }
ODB=$(J odb ""); IMG=$(J image openroad/orfs:asap7lock); ID=$(J id x); MEM=$(J mem_gb 8)
GRT=$(J grt true); GITER=$(J grt_iter 50)
# DIE-QC-63/KITS 11-02: wall limit of the GRT probe (QC/HBM probes ran 15-44 h at ~1 extra iteration/h and held
# the wave item, and through the parent OWNERS row its sibling classes).  On the limit the probe container is
# stopped and grt = NA "GRT did not finish" (geom_rules); the kit route GRT measures overflow.  grt_wall_s 0 = no limit.
GWALL=$(J grt_wall_s 7200)
test -f "$ODB" || { echo "AP_AUTO_GEOM_ERROR checkpoint missing: $ODB"; exit 2; }
OD=$(dirname "$ODB"); OB=$(basename "$ODB")
KIT=$(cd "$OD/../../../../.." 2>/dev/null && pwd)
kv() { [ -f "$KIT/config.mk" ] && sed -nE "s/^\s*(export\s+)?$1\s*[:?]?=\s*(\S+).*/\2/p" "$KIT/config.mk" | tail -1; }
GMAX=$(J grt_max "$(kv MAX_ROUTING_LAYER)"); GMAX=${GMAX:-M5}
GMIN=$(kv MIN_ROUTING_LAYER); GMIN=${GMIN:-M2}
GADJ=$(kv ROUTING_LAYER_ADJUSTMENT); GADJ=${GADJ:-0.25}   # ORFS asap7 platform default (config.mk ROUTING_LAYER_ADJUSTMENT ?= 0.25), as the flow GRT
DK=${SIGNOFF_DOCKER:-docker}; $DK info >/dev/null 2>&1 || { echo "docker is not reachable for this user: run this under ot-run (the job shim gives docker; no sudo)" >&2; exit 3; }
# SDC clock source ports (create_clock ... [get_ports {...}]): their nets are CTS-built clock trees, not signal routes.
# At 3_place they are not sigType CLOCK, so the deck excluded only clk/ck/tile_clk by name and routed every forwarded
# clock (QC fclk_in_* nets 1-4.4k sinks each) as signal.
CLKP=$(python3 -I -c 'import re,sys
try: t=open(sys.argv[1]).read()
except OSError: t=""
o=[]
for m in re.finditer(r"create_clock[^\n]*?\[get_ports\s+(\{[^}]*\}|\S+?)\s*\]", t):
    o += m.group(1).strip("{}").split()
print(" ".join(dict.fromkeys(o)))' "$KIT/constraint.sdc")
printf 'read_db /odb/%s\nsource /out/geom_dump.tcl\n' "$OB" > "$OUT/dump.tcl"
cp "$TOOLS/geom_dump.tcl" "$TOOLS/geom_grt.tcl" "$OUT/"
run() {  # name mem script log env...
  local nm=$1 mem=$2 sc=$3 lg=$4; shift 4
  local ev=(); for e in "$@"; do ev+=(-e "$e"); done
  $DK run --rm --name "ap-ageom-$ID-$nm-$$" --cpus 2 --memory "${mem}g" --memory-swap "${mem}g" -v "$OD":/odb:ro -v "$OUT":/out \
    -e HUID=$(id -u) -e HGID=$(id -g) "${ev[@]}" -w /out "$IMG" bash -lc \
    "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -exit $sc > $lg 2>&1; rc=\$?; chown -R \$HUID:\$HGID /out; exit \$rc"
}
GPID=""
if [ "$GRT" = true ]; then
  run grt "$MEM" /out/geom_grt.tcl /out/grt.log OT_GRT_ODB=/odb/$OB OT_GRT_MAX=$GMAX OT_GRT_MIN=$GMIN OT_GRT_ADJ=$GADJ \
      OT_GRT_ITER=$GITER OT_GRT_RPT=/out/cong.rpt "OT_GRT_CLOCK_PORTS=$CLKP" &
  GPID=$!
fi
run dump "$MEM" /out/dump.tcl /out/dump.log OT_GEOM_OUT=/out/geom.tsv
rc=$?
tail -1 "$OUT/dump.log"
if [ -n "$GPID" ]; then
  T0=$SECONDS
  while [ "$GWALL" -gt 0 ] && kill -0 "$GPID" 2>/dev/null && [ $((SECONDS - T0)) -lt "$GWALL" ]; do sleep 20; done
  if kill -0 "$GPID" 2>/dev/null && [ "$GWALL" -gt 0 ]; then
    $DK stop -t 10 "ap-ageom-$ID-grt-$$" >/dev/null 2>&1
    echo "AP_AUTO_GEOM_GRT TIMEOUT ${GWALL}s after dump ($(grep -c 'Start extra iteration' "$OUT/grt.log" 2>/dev/null) it): grt NA, route GRT decides"
  fi
  wait "$GPID"; echo "AP_AUTO_GEOM_GRT rc $? ($GMIN-$GMAX adj $GADJ, $GITER it)"
fi
[ $rc = 0 ] || { echo "AP_AUTO_GEOM_ERROR dump rc $rc"; exit $rc; }
# PLACED-SCAN-1115: early-fail diagnostic (advisory, never a gate): zero-logic bus hops over the plan reach / one-cycle
# reach with no station on the matched group.  Names the group; its AP_PLACED_SCAN line is read by kit_wave.  Missing
# script or any error = skipped.  OT_PLACED_SCAN=0 turns it off.
if [ "${OT_PLACED_SCAN:-1}" = 1 ] && [ -f "$TOOLS/placed_scan.py" ]; then
  SCAN_PIN=()
  if [ "${OT_PLACED_RELAY_EVIDENCE:-0}" = 1 ] && [ -f "$KIT/.rt_pin_run.json" ]; then
    SCAN_PIN=(--checkpoint "$ODB" --runtime-pin "$KIT/.rt_pin_run.json")
  fi
  timeout 600 python3 -I "$TOOLS/placed_scan.py" "$OUT/geom.tsv" --kit "$KIT" --out "$OUT" --top 0 "${SCAN_PIN[@]}" 2>&1 | head -2 | cut -c1-900 \
    || echo "AP_PLACED_SCAN_ERROR"
fi
# FP-CONVERGE-S81 PLACED-REACH (FABLE-RC-S81): opt-in stop of a ROUTE-goal kit when the placed scan shows bits over one cycle
if [ "${OT_PLACED_REACH_STOP:-0}" = 1 ] && [ "${OT_KIT_GOAL:-}" = route ] && [ -s "$OUT/placed_scan.json" ] \
   && python3 -I -c 'import json,sys;sys.exit(0 if int(json.load(open(sys.argv[1])).get("bits_over_cycle") or 0)>0 else 1)' "$OUT/placed_scan.json"; then
  echo "AP_PLACED_REACH_STOP route goal: placed scan has bits over one cycle ($OUT/placed_scan.json)"; exit 3
fi
mapfile -t RA < <(python3 -I -c 'import json,sys;[print(a) for a in json.load(open(sys.argv[1])).get("rules_args",[])]' "$OUT/check.json")
GA=(); [ "$GRT" = true ] && GA=(--grt-log "$OUT/grt.log")
# Actual kit models classify synchronous memory boundaries; never infer them from names.
# OPT-IN (COORD 10-29): only when OT_GEOM_MEMORY_REACH=1; default keeps the flop-only r2r rule unchanged.
if [ "${OT_GEOM_MEMORY_REACH:-0}" = 1 ]; then
  GA+=(--memory-reach)
  while IFS= read -r -d '' ml; do GA+=(--memory-lib "$ml"); done < <(find "$KIT/macros" -type f \( -name '*.lib' -o -name '*.lib.gz' \) -print0 2>/dev/null)
fi
# Typed 12.2a1 die-owned arcs need BOTH matching metadata files and actual
# checkpoint connectivity; missing/invalid metadata grants no exemption.
if [ -f "$KIT/ft_interface.json" ] || [ -f "$KIT/ft_ports.json" ]; then
  GA+=(--ft-interface "$KIT/ft_interface.json" --ft-ports "$KIT/ft_ports.json")
fi
# Declared landing ring (COORD 10-29 11:09, GEOM-59): land_slots.json + face_guard.json (PASS) make a ring slot the
# pin register, judged at the farthest slot; missing/invalid metadata grants no exemption (recorded in land_ring).
if [ -f "$KIT/land_slots.json" ] || [ -f "$KIT/face_guard.json" ]; then
  GA+=(--land-slots "$KIT/land_slots.json" --face-guard "$KIT/face_guard.json")
fi
# Kit spare_out.json (DIE-HBM-100 11-11): constant-tied spare output bits are not "unregistered" pins.
[ -f "$KIT/spare_out.json" ] && GA+=(--spare-out "$KIT/spare_out.json")
# KV-PC-DELTA-1115: the nearest-tap split in the metric applies the kit's own tap cap / reach / macro rule, as clock_taps.tcl does
TK=(); v=$(kv OT_TAP_MAX_SINKS); [ -n "$v" ] && TK+=(--tap-max-sinks "$v"); v=$(kv OT_TAP_PITCH_UM); [ -n "$v" ] && TK+=(--tap-pitch-um "$v")
v=$(kv OT_TAP_SPILL_UM); [ -n "$v" ] && TK+=(--tap-spill-um "$v"); [ "$(kv OT_TAP_SKIP_MACRO)" = 1 ] && TK+=(--tap-skip-macro)
# REPORT-ONLY fill_corridor beside the raw fill (COORD 2026-11-27, C-SPARSE-OUTLINE): only when the kit carries the plan type record
if [ -f "$KIT/corridor_type.json" ] && [ -f "$TOOLS/geom_corridor.py" ]; then
  GA+=(--corridor-type-json "$KIT/corridor_type.json")
fi
python3 -I "$TOOLS/geom_rules.py" "$OUT/geom.tsv" --odb "$ODB" --json "$OUT/auto_geom.json" --max-layer "$GMAX" "${GA[@]}" "${TK[@]}" "${RA[@]}"
vrc=$?
# GEOM-ADVISORY-RC-1122 (COORD: KV-HUB-R6 hub_Ei unit oth-ubuntu-1616143-1795359133 exited 1 on an advisory AUTO-GEOM FAIL line while its record was
# PASS / geom PASS-COND, and the hub posted a false DIED): AUTO-GEOM is advisory (kit_wave.geom_gate, OWNER 11-03 targets-not-gates); a rule FAIL WITH
# a verdict line is a finished check, rc 0, the FAIL text stays in the line and auto_geom.json.  rc != 0 only when the check did not judge (no verdict,
# a crash) or with OT_GEOM_STRICT=1 (the old exit 1 on a rule FAIL).
if [ "$vrc" = 1 ] && [ "${OT_GEOM_STRICT:-0}" != 1 ] && python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); sys.exit(0 if d.get("verdict") == "FAIL" and str(d.get("line", "")).startswith("AUTO-GEOM FAIL") else 1)' "$OUT/auto_geom.json" 2>/dev/null; then
  echo "AP_AUTO_GEOM_ADVISORY rule FAIL recorded (advisory: the wave gate reads the line, PASS-COND GEOM-ADVISORY); check finished, rc 0"
  vrc=0
fi
PA=(); [ "$GRT" = true ] && PA=(--cong "$OUT/cong.rpt")
python3 -E "$TOOLS/geom_png.py" "$OUT/geom.tsv" "$OUT/auto_geom.json" "$OUT/auto_geom.png" "${PA[@]}" \
  >/dev/null 2>&1 && echo "AP_AUTO_GEOM_PNG $OUT/auto_geom.png" || echo "AP_AUTO_GEOM_PNG_ERROR"
exit $vrc
