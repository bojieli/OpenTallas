#!/usr/bin/env bash
# S81-SERDES 11-30: gate of OT_S81_SERDES_RM_BANKWRITE (ot_s81_rate_match_rt). REF = the same source with the define's name
# renamed away (always the define-off form). DUT must match all 1024 write predicates and 2 x 6000-edge lock step; the
# occupancy-seven near-full mutant must report TRUTH-MISMATCH.  usage: run_s81_rm_bankwrite_bench.sh [workdir]
set -euo pipefail
R=$(cd "$(dirname "$0")/../.." && pwd)
D=${1:-$(mktemp -d)}; mkdir -p "$D"; cd "$D"
SRC="$R/rtl/dsrom_sys/s81_link/col/ot_pdie_serdes_col.sv"
rm_only() { sed -n "/^module $1 /,/^endmodule/p"; }
sed -e 's/OT_S81_SERDES_RM_BANKWRITE/OT_RM_BANKWRITE_REFOFF/g' -e 's/module ot_s81_rate_match_rt /module ot_s81_rate_match_rt_ref /' "$SRC" | rm_only ot_s81_rate_match_rt_ref > reference_rm.sv
rm_only ot_s81_rate_match_rt < "$SRC" > candidate_rm.sv
sed "s/(occupancy >= 4'd6)/(occupancy >= 4'd7)/" candidate_rm.sv > mutant_rm.sv
if cmp -s candidate_rm.sv mutant_rm.sv; then echo "mutant sed did not apply"; exit 2; fi
for v in candidate mutant; do
    iverilog -g2012 -DOT_S81_SERDES_RM_BANKWRITE -DOT_S81_SERDES_RM_RPC8 -DOT_S81_SERDES_RM_LOCAL_EMPTY8 -DOT_S81_SERDES_RM_WPL8 -s tb -o "$v.vvp" "$R/tools/s81_link/tb_s81_rm_bankwrite.sv" reference_rm.sv "${v}_rm.sv"
    for ratio in 2 5; do vvp -n "$v.vvp" +rphase="$ratio" > "$v.r$ratio.log"; done
done
for ratio in 2 5; do
    grep -E 'BANKWRITE keys= *1024.*mismatches= *0$' "candidate.r$ratio.log"
    grep -m1 '^TRUTH-MISMATCH' "mutant.r$ratio.log"
done
echo "RM_BANKWRITE GATE PASS"
