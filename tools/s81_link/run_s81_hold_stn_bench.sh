#!/usr/bin/env bash
# run_s81_hold_stn_bench.sh [workdir]: gate of the reset-hold release stage of OT_S81_SERDES_INCORE_STN (iverilog).  REF = the same module with the define off.
# The mutant (two stages instead of one) must FAIL.  Prints HOLD_STN GATE PASS.
set -euo pipefail
R=$(cd "$(dirname "$0")/../.." && pwd); D=${1:-$(mktemp -d)}; mkdir -p "$D"; cd "$D"
SRC="$R/rtl/dsrom_sys/s81_link/ot_pdie_serdes_locksafe.sv"; TB="$R/rtl/dsrom_sys/s81_link/tb_s81_hold_stn.sv"
sed -n '/^module ot_pdie_pma_reset_hold /,/^endmodule/p;/^module ot_pdie_pma_release_chain /,/^endmodule/p' "$SRC" > unit.sv
sed -e 's/OT_S81_SERDES_INCORE_STN/OT_HOLD_STN_REFOFF/g' -e 's/module ot_pdie_pma_reset_hold /module ot_pdie_pma_reset_hold_ref /' -e 's/module ot_pdie_pma_release_chain /module ot_pdie_pma_release_chain_ref /' -e 's/ot_pdie_pma_release_chain #/ot_pdie_pma_release_chain_ref #/' unit.sv > ref.sv
sed 's/\.STAGES(1)) u_stn_rst/.STAGES(2)) u_stn_rst/' unit.sv > mutant.sv
cmp -s unit.sv mutant.sv && { echo "mutant sed did not apply"; exit 2; }
iverilog -g2012 -DOT_S81_SERDES_INCORE_STN -s tb_s81_hold_stn -o cand.vvp "$TB" ref.sv unit.sv
iverilog -g2012 -DOT_S81_SERDES_INCORE_STN -s tb_s81_hold_stn -o mut.vvp "$TB" ref.sv mutant.sv
vvp -n cand.vvp | tee cand.log; grep -q 'TB_S81_HOLD_STN PASS' cand.log
vvp -n mut.vvp | tee mut.log; grep -q 'TB_S81_HOLD_STN FAIL' mut.log
echo "HOLD_STN GATE PASS"
