#!/bin/bash
# Same-cycle miter of the S-ring write path of rtl/rom/ot_coll_tp8_static.sv: SWDP=0 vs SWDP=1 (reduced ring model, tp8_swdp_ring_miter.v),
# sat -tempinduct and bounded; the MUT=1 rows (address not delayed with the data) must FAIL. Needs yosys on PATH. Not run on a workstation.
cd "$(dirname "$0")" || exit 1
for cfg in "4 4 6 0" "4 4 6 1" "6 8 8 0" "6 8 8 1" "9 8 344 0"; do set -- $cfg
 for mode in tempinduct bmc; do
  if [ $mode = tempinduct ]; then opt="-tempinduct -seq 1 -maxsteps $((2**$1+$3+8))"; else opt="-seq $((2**$1+$3+8))"; fi
  yosys -q -p "read_verilog tp8_swdp_ring_miter.v; hierarchy -top miter -chparam AW $1 -chparam DW $2 -chparam LS $3 -chparam MUT $4; proc; memory -nomap; memory_map; opt; flatten; sat $opt -prove ok 1 -set-init-zero -verify" > /tmp/swdp_miter_$1_$3_$4_$mode.log 2>&1
  echo "AW=$1 DW=$2 LS=$3 MUT=$4 $mode rc=$? (MUT=0 must be 0, MUT=1 must be nonzero)"
 done
done
