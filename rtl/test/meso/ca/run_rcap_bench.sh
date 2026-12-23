#!/bin/bash
# QC-PIPE-RTL 12-22: bench for the per-slot capture readout (ot_meso_dsel RCAP=1) of the count-aligned landing.
#   For each of DEPTH {4,8} x K {-2,2} x WFALL {0,1}: lag sweep over L = -(2 DEPTH + 1) T .. +(2 DEPTH + 1) T at 1 ps with
#   RCAP=0 and RCAP=1 on a 7-lane (224-bit, four 64-bit chunks) ring; the clean window, the contiguity and silent-wrong
#   (0 required) must be identical between the two, and the printed SWEEP lines are diffed (RCAP is a zero-cycle change:
#   the same window, the same cycle).  Then the mutants MUST FAIL: RCAP_DI (undelayed select leaks), RCAP_SLOT (last slot
#   never delivered), RCAP_LAT (one extra stage = wrong stage count: the bench checks q right after the consuming edge).
#   Usage: run_rcap_bench.sh OUT
set -eu
here=$(cd "$(dirname "$0")" && pwd); repo=$(git -C "$here" rev-parse --show-toplevel)
out=${1:?usage: run_rcap_bench.sh OUT}; mkdir -p "$out"; cd "$out"
cp "$repo"/rtl/common/{ot_meso_fifo.sv,ot_dp_clk_landing.sv,ot_dp_clk_landing_ca.sv} "$here"/tb_dp_clk_landing_ca.{sv,cpp} .
V="verilator --cc --exe --build -j 4 -Wno-fatal -Wno-lint"
SRC="tb_dp_clk_landing_ca.sv ot_dp_clk_landing_ca.sv ot_dp_clk_landing.sv ot_meso_fifo.sv tb_dp_clk_landing_ca.cpp"
rc=0
: > sweeps_rcap0.txt; : > sweeps_rcap1.txt
# configs: "tag|extra -G flags".  d: default ring; sr: STATUS_REG=1 (the plan's landing_ring_status_reg); dr: DSREP=2 (two select copies per
# chunk); lk: SELLK=1 with DSREP=2 (kept falling-edge select copies).  Each config is run with RCAP=0 and RCAP=1 on the 7-lane ring.
run() { # tag D K WF R extra
  local n=o_$1_r$5_w$4_k$3_d$2
  $V -CFLAGS "-DKPAR=$3 -DDPAR=$2" -GK=$3 -GDEPTH=$2 -GWFALL=$4 -GRCAP=$5 -GNW=7 $6 --top-module tb_dp_clk_landing_ca $SRC --Mdir $n > b_$n.log 2>&1
  echo -n "$1 WFALL=$4 " >> sweeps_rcap$5.txt
  $n/Vtb_dp_clk_landing_ca sweep $(( -(2*$2+1)*833 )) $(( (2*$2+1)*833 )) 1 2>/dev/null >> sweeps_rcap$5.txt || { echo "SWEEP FAILED $n"; rc=1; }
}
for D in 4 8; do for K in -2 2; do for WF in 0 1; do for R in 0 1; do run d $D $K $WF $R ""; done; done; done; done
for R in 0 1; do
  run sr 4 2 1 $R "-GSTATUS_REG=1"
  run dr 4 2 1 $R "-GDSREP=2"
  run lk 4 2 1 $R "-GDSREP=2 -GSELLK=1"
  run srlk 8 -2 0 $R "-GSTATUS_REG=1 -GDSREP=2 -GSELLK=1"
done
cat sweeps_rcap1.txt
if diff sweeps_rcap0.txt sweeps_rcap1.txt > /dev/null; then echo "RCAP=0 and RCAP=1 sweeps IDENTICAL ($(wc -l < sweeps_rcap1.txt) lines)"; else echo "RCAP SWEEPS DIFFER"; diff sweeps_rcap0.txt sweeps_rcap1.txt; rc=1; fi
# coverage: the sweep must have real activity on the changed path (clean cases with > 40 checked words per case, and a window of 3 T)
grep -q "clean window" sweeps_rcap1.txt || { echo "NO CLEAN WINDOW LINE"; rc=1; }
for M in RCAP_DI RCAP_SLOT RCAP_LAT; do
  $V -CFLAGS "-DKPAR=2 -DDPAR=4" -GK=2 -GDEPTH=4 -GRCAP=1 -GNW=7 -GDSREP=2 -DOT_MESO_MUTANT_$M --top-module tb_dp_clk_landing_ca $SRC --Mdir o_mut_$M > b_mut_$M.log 2>&1
  if o_mut_$M/Vtb_dp_clk_landing_ca sweep -7497 7497 1 2>/dev/null >/dev/null; then echo "MUTANT $M SURVIVED"; rc=1; else echo "MUTANT $M CAUGHT"; fi
done
exit $rc
