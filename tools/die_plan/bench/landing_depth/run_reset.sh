#!/bin/bash
# DIE-KV reset-side bench of the start-chain depth: E extra stages (0,1,2) each with its own raw-reset tap must give the partner's
# release order shifted by exactly E and no early/late/X start.  Mutants: stage without tap (MUT 1), late tap (MUT 2), strap not adjusted (KD 1).
# Run in verilator/verilator:v5.032 (docker).
set -uo pipefail
cd "$(dirname "$0")"; RTL=${RTL:-$(cd ../../../../rtl/common && pwd)}
SRC="tb_chain_reset.sv $RTL/ot_dp_clk_landing_ca.sv $RTL/ot_dp_clk_landing.sv $RTL/ot_meso_fifo.sv"
run(){ o=objr_$1_$2_$3; rm -rf $o
  verilator --binary --timing -Wno-fatal -Wno-lint -Wno-style -DTBE=$1 -DTBMUT=$2 -DTBKD=$3 --top-module tb_chain_reset -Mdir $o $SRC > $o.build.log 2>&1 || { echo "BUILD FAIL $*"; return; }
  ./$o/Vtb_chain_reset | grep TB_CHAIN_RESET | head -n 1; }
ok(){ echo "$1" | grep -q "TB_CHAIN_RESET" && echo "$1" | grep -q "bad_stage 0 bad_tap 0 bad_order 0 bad_rx 0"; }
rc=0
for E in 0 1 2; do l=$(run $E 0 0); echo "$l"; if ok "$l" && echo "$l" | grep -q "compared [1-9]"; then echo "  PASS E=$E"; else echo "  FAIL E=$E"; rc=1; fi; done
for cfg in "1 1 0" "2 1 0" "1 2 0" "2 2 0" "1 0 1" "2 0 1"; do set -- $cfg
  l=$(run $1 $2 $3); echo "$l"; if echo "$l" | grep -q "BUILD FAIL"; then echo "  BUILD FAIL (not a result)"; rc=1; elif ok "$l"; then echo "  MUTANT NOT CAUGHT E=$1 MUT=$2 KD=$3"; rc=1; else echo "  mutant red E=$1 MUT=$2 KD=$3"; fi; done
echo "RUN_RESET_RC $rc"
