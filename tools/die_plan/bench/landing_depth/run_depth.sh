#!/bin/bash
# DIE-KV chain depth bench: configs (K,R,W,DELTA).  PASS = constant offset equal to the unchanged partner's (R=0,W=0,DELTA=0) for the same K,
# mutants (DELTA != 0 = wrong strap) must show a different offset.  Run in verilator/verilator:v5.032 (docker).
set -uo pipefail
cd "$(dirname "$0")"; RTL=${RTL:-$(cd ../../../../rtl/common && pwd)}
run(){ o=obj_$1_$2_$3_$4; rm -rf $o
  verilator --binary --timing -Wno-fatal -Wno-lint -Wno-style -DTBK=$1 -DTBR=$2 -DTBWD=$3 -DTBDELTA=$4 --top-module tb_chain_depth -Mdir $o tb_chain_depth.sv $RTL/ot_dp_clk_landing_ca.sv $RTL/ot_dp_clk_landing.sv $RTL/ot_meso_fifo.sv > $o.build.log 2>&1 || { echo "BUILD FAIL $*"; return; }
  ./$o/Vtb_chain_depth | grep TB_CHAIN | head -n 1; }
rc=0
for K in 2 3; do
  base=$(run $K 0 0 0); echo "$base"; off0=$(echo "$base" | sed 's/.*OFFSET //')
  for cfg in "1 0" "0 1" "1 1" "2 0" "0 2" "2 2" "2 1"; do set -- $cfg
    l=$(run $K $1 $2 0); echo "$l"; nc=$(echo "$l" | sed 's/.*nonconst \([-0-9]*\).*/\1/'); o=$(echo "$l" | sed 's/.*OFFSET //')
    if [ "$nc" = 0 ] && [ "$o" = "$off0" ]; then echo "  PASS depth R=$1 W=$2"; else echo "  FAIL depth R=$1 W=$2"; rc=1; fi
  done
  for cfg in "1 0 1" "1 0 -1" "0 1 1" "2 2 -1" "2 2 2"; do set -- $cfg
    l=$(run $K $1 $2 $3); echo "$l"; nc=$(echo "$l" | sed 's/.*nonconst \([-0-9]*\).*/\1/'); o=$(echo "$l" | sed 's/.*OFFSET //')
    if [ "$nc" = 0 ] && [ "$o" = "$off0" ]; then echo "  MUTANT NOT CAUGHT R=$1 W=$2 DELTA=$3"; rc=1; else echo "  mutant red R=$1 W=$2 DELTA=$3"; fi
  done
done
echo "RUN_DEPTH_RC $rc"
