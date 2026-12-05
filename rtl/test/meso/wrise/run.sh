#!/bin/bash
# KV-PC-HUB item 3 / LATCH-FLOP K2: landing-ring writer falling -> rising edge (clock.latch_flop.ring_write_rise).
# Pass: rise writer at strap K+1 == fall-writer ring delayed ONE clk (the +1 cycle), plain and pc (WREG/DSREP/STATUS/GUARD) forms.
# Info: rise writer at the SAME K == fall ring, 0 cycles (the window already holds).  Mutants that must FAIL: K not bumped
# against the +1 relation, bumped K against the 0 relation, K+2 against +1.   usage: run.sh OUTDIR
set -uo pipefail
R=$(cd "$(dirname "$0")/../../../.." && pwd); OUT=${1:?output directory}; mkdir -p "$OUT"; rc=0
V=(verilator --binary --timing --build -j 8 --top-module tb -Wno-fatal -Wno-lint -Wno-style)
S=("$R/rtl/test/meso/wrise/tb_wrise.sv" "$R/rtl/common/ot_dp_clk_landing_ca.sv" "$R/rtl/common/ot_meso_fifo.sv" "$R/rtl/common/ot_dp_clk_landing.sv")
PC=", .WREG(1), .DSREP(4), .STATUS_REG(1), .GUARD_REG(1), .WRITE_CHUNK(16)"
one() { # tag expect kd off rp
  local t=$1 e=$2 kd=$3 off=$4 rp=$5
  "${V[@]}" "+define+KDELTA=$kd" "+define+OFF=$off" "+define+RP=$rp" --Mdir "$OUT/$t" "${S[@]}" > "$OUT/$t.build.log" 2>&1 || { echo "BUILD_FAIL $t"; tail -3 "$OUT/$t.build.log"; rc=1; return; }
  "$OUT/$t/Vtb" +seed=7 +n=200 > "$OUT/$t.log" 2>&1
  local l; l=$(grep WRISE_EQUIV "$OUT/$t.log"); echo "$t expect $e: $l"
  case "$l" in *" $e") ;; *) rc=1;; esac
}
one plus1_plain    PASS 1 1 ""
one plus1_pc       PASS 1 1 "$PC"
one same_k_plain   PASS 0 0 ""
one same_k_pc      PASS 0 0 "$PC"
one mut_nobump_plain FAIL 0 1 ""
one mut_nobump_pc    FAIL 0 1 "$PC"
one mut_bump_vs0_pc  FAIL 1 0 "$PC"
one mut_k2_pc        FAIL 2 1 "$PC"
echo "RC $rc"; exit $rc
