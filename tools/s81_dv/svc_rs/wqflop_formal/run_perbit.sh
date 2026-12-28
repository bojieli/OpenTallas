#!/bin/bash
# Bounded per-bit equivalence of dsdv_svc_mem_ar FLOP=1 against its macro form (W=341, DEPTH=8, SYNC=0), 24 cycles,
# with sram_abs.v standing in for ot_sram_1r1w_32x128_m1_r0c0 (read-first registered read, masked write).
# rm == rf holds iff every bit K holds, so the 341 per-bit proofs together are the full-width bounded proof.
# FMUT=2 (flop read one cycle late) must FAIL on every bit tried.  Run from the repo root; usage: run_perbit.sh OUTDIR [P]
set -u; O=$(realpath -m "$1"); P=${2:-4}; mkdir -p "$O"; D=$(dirname "$(readlink -f "$0")"); R=$(pwd)
Y=${YOSYS:-$HOME/.local/opentallas-tools/yosys-0.68/bin/yosys}
one() { timeout 1800 "$Y" -q -l "$O/k$1_m$2.log" -p "read_verilog -sv $R/rtl/dsrom_sys/s81_dv/svc_rs/dsdv_svc_mem_ar.sv $D/sram_abs.v $D/miterk.sv; chparam -set FMUT $2 -set K $1 miterk; hierarchy -top miterk; proc; flatten; memory -nomap; opt_clean; memory_map; opt -fast; async2sync; dffunmap; sat -seq 24 -prove ok 1 -set-init-zero -verify -timeout 1700" >/dev/null 2>&1
  echo "K=$1 FMUT=$2 rc=$? $(grep -ho 'no model found: SUCCESS\|model found: FAIL' "$O/k$1_m$2.log" | head -1)"; }
export -f one; export Y R D O
{ for k in 0 127 128 255 256 340; do echo "$k 2"; done; for k in $(seq 0 340); do echo "$k 0"; done; } | xargs -P "$P" -L 1 bash -c 'one "$0" "$1"' > "$O/RESULTS.txt"
ok=$(grep -c 'FMUT=0 rc=0 no model found: SUCCESS' "$O/RESULTS.txt"); mc=$(grep -c 'FMUT=2 rc=1 model found: FAIL' "$O/RESULTS.txt")
echo "real bits proven $ok/341, mutants caught $mc/6"; [ "$ok" = 341 ] && [ "$mc" = 6 ]
