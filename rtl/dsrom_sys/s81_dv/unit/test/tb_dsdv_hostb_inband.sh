#!/bin/bash
# OT_S81_INBAND_HOST in dsdv_hostb_seqhost_mux: runs that must PASS, controls that must FAIL (switch off, ring source not selected),
# and one setting that must not build (HOSTB_ENABLE 0).   usage: tb_dsdv_hostb_inband.sh [work dir]   VERILATOR = verilator binary
set -u
H=$(cd "$(dirname "$0")" && pwd); R=${H%/rtl/dsrom_sys/s81_dv/unit/test}; W=${1:-$(mktemp -d)}; mkdir -p "$W"
V=${VERILATOR:-verilator}; bad=0; S=+define+OT_S81_INBAND_HOST; F=-Wno-fatal
b() { o=$1; h=$2; shift 2; "$V" --binary --timing $F -Wno-lint -Wno-style --top-module tb +define+HBE=$h "$@" -Mdir "$W/$o" "$H/tb_dsdv_hostb_inband.sv" \
  "$R/physical/die_plan/s81/bind/source_modules/portfix178/dsdv_hostb_seqhost_mux.sv" "$R"/rtl/dsrom_sys/s81_dv/hostb/dsdv_hostb_{source,landing}.sv \
  "$R"/rtl/dsrom_sys/s81_dv/hostb/dsdv_static_ks6.sv "$R"/rtl/lib/ot_{rst_relay,reset_sync}.sv > "$W/$o.log" 2>&1; }
t() { want=$1; o=$2; shift 2; r=$("$W/$o/Vtb" "$@" | grep -E "^(PASS|FAIL) "); echo "want $want, $o: $r"; case "$r" in "$want "*) ;; *) bad=1;; esac; }
b on 1 $S && b hold 1 $S +define+OT_S81_STATUS_HOLD_HOST && b obs 1 $S +define+S81_HOSTB_LAND_OBS && b off 1 && b nosel 1 $S -GSEL=0 \
  || { echo "FAIL build"; tail -5 "$W"/*.log; exit 1; }
for o in on hold obs; do for m in 0 1 2; do t PASS $o +MODE=$m; done; done
t FAIL off +MODE=0; t FAIL nosel +MODE=0
F=; if b dead 0 $S; then echo "BUILT, must stop: HOSTB_ENABLE 0"; bad=1
elif grep -q "OT_S81_INBAND_HOST needs HOSTB_ENABLE 1" "$W/dead.log"; then echo "does not build, as it must: HOSTB_ENABLE 0"; else echo "stopped for another reason"; bad=1; fi
F=-Wno-fatal; if b dead2 0 $S && "$W/dead2/Vtb" > "$W/dead2.run" 2>&1; then echo "RAN, must stop: HOSTB_ENABLE 0"; bad=1; else echo "with errors ignored it stops at time 0"; fi
[ $bad = 0 ] && echo "ALL PASS (controls fail as they must)" || { echo "BENCH FAILED"; exit 1; }
