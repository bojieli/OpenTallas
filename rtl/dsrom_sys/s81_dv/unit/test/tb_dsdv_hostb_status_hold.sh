#!/bin/bash
# dsdv_hostb_status_hold: four cases that must PASS and one that must FAIL (time limit shorter than the gap).
# usage: tb_dsdv_hostb_status_hold.sh [work dir]      VERILATOR = verilator binary
set -u
H=$(cd "$(dirname "$0")" && pwd); R=$(git -C "$H" rev-parse --show-toplevel); W=${1:-$(mktemp -d)}; mkdir -p "$W"
V=${VERILATOR:-verilator}; bad=0
awk '/^module dsdv_hostb_status_hold/,/^endmodule/' "$R/physical/die_plan/s81/bind/source_modules/portfix178/dsdv_hostb_seqhost_mux.sv" > "$W/dut.sv"
for n in 64 0; do
  "$V" --binary --timing -Wno-fatal -Wno-lint -Wno-style --top-module tb -GN=$n -Mdir "$W/o$n" \
    "$H/tb_dsdv_hostb_status_hold.sv" "$W/dut.sv" "$R/rtl/lib/ot_rst_relay.sv" > "$W/b$n.log" 2>&1 || { echo "FAIL build N=$n"; tail -5 "$W/b$n.log"; exit 1; }
done
t() { want=$1; n=$2; shift 2; o=$("$W/o$n/Vtb" "$@" | grep -E "^(PASS|FAIL) "); echo "want $want: $o"; case "$o" in "$want "*) ;; *) bad=1;; esac; }
t PASS 64 +GAP=40
t PASS 64 +GAP=40 +HOST=20
t PASS 0  +GAP=3500
t PASS 0  +GAP=3500 +HOST=300
t FAIL 64 +GAP=200
[ $bad = 0 ] && echo "ALL PASS (control fails as it must)" || { echo "BENCH FAILED"; exit 1; }
