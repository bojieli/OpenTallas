#!/bin/bash
# Status hold in dsdv_hostb_seqhost_mux, built through its real define switches: runs that must PASS, controls that must FAIL (time limit
# shorter than the gap; switch off; random host word without ARM, or with a gap longer than ARM), and three settings that must not build (name without a value, both names, value too small).
# usage: tb_dsdv_hostb_status_hold.sh [work dir]      VERILATOR = verilator binary
set -u
H=$(cd "$(dirname "$0")" && pwd); R=${H%/rtl/dsrom_sys/s81_dv/unit/test}; W=${1:-$(mktemp -d)}; mkdir -p "$W"
V=${VERILATOR:-verilator}; bad=0; S=OT_S81_STATUS_HOLD
M="$R/physical/die_plan/s81/bind/source_modules/portfix178/dsdv_hostb_seqhost_mux.sv"; L="$R/rtl/lib/ot_rst_relay.sv"
F=-Wno-fatal
b() { o=$1; n=$2; shift 2; "$V" --binary --timing $F -Wno-lint -Wno-style --top-module tb -GN=$n "$@" -Mdir "$W/$o" \
  "$H/tb_dsdv_hostb_status_hold.sv" "$M" "$L" > "$W/$o.log" 2>&1; }
t() { want=$1; o=$2; shift 2; r=$("$W/$o/Vtb" "$@" | grep -E "^(PASS|FAIL) "); echo "want $want, $o: $r"; case "$r" in "$want "*) ;; *) bad=1;; esac; }
b n64 64 +define+$S=64 && b n0 0 +define+$S=0 && b host 0 -GARM=8000 +define+${S}_HOST && b host_obs 0 -GARM=8000 +define+${S}_HOST +define+S81_HOSTB_LAND_OBS \
  && b off 0 || { echo "FAIL build"; tail -5 "$W"/*.log; exit 1; }
t PASS n64 +GAP=40
t PASS n64 +GAP=40 +HOST=20
t FAIL n64 +GAP=200
t PASS n0 +GAP=20000; t PASS n0 +GAP=3500 +HOST=300
for o in host host_obs; do t PASS $o +GAP=20000; t PASS $o +GAP=3500 +HOST=9000; t PASS $o +GAP=7500 +RND=1 +HOST=8500
  t PASS $o +GAP=7000 +RND=1 +HOST=7500; t FAIL $o +GAP=8100 +RND=1 +HOST=9000; done
t FAIL n0 +GAP=7000 +RND=1 +HOST=9000
t FAIL off +GAP=40
s() { k=$1; shift; rm -rf "$W/$k"
  F=; if b "$k" 0 "$@"; then echo "BUILT, must stop: $k"; bad=1; elif grep -q "N must be 0 or >= 64" "$W/$k.log"; then echo "does not build, as it must: $k"; else echo "stopped for another reason: $k"; bad=1; fi
  F=-Wno-fatal; if b "$k" 0 "$@" && "$W/$k/Vtb" > "$W/$k.run" 2>&1; then echo "RAN, must stop: $k"; bad=1; else echo "with errors ignored it stops at time 0: $k"; fi; }
s bare +define+$S
s both +define+$S=0 +define+${S}_HOST
s small +define+$S=1
[ $bad = 0 ] && echo "ALL PASS (controls fail as they must)" || { echo "BENCH FAILED"; exit 1; }
