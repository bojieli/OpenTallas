#!/bin/bash
# prove_ishdr.sh REPAIR_DIR : ot_qc_ishdr (the 8 same-cycle copies of is_hdr in the glue core) == ev_embw && ea6 && (!ROPE || ea50==0), exhaustive, ROPE 0 and 1;
# a mutated compare (ea50==1) must fail.
set -u
O=${1:?}; Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}; W=$(mktemp -d /tmp/prove_ishdr.XXXXXX)
for R in 0 1; do
cat > $W/pw$R.sv <<V
module pw(input ev_embw, ea6, input [5:0] ea50);
  wire y; ot_qc_ishdr #(.ROPE($R)) u(.ev_embw(ev_embw),.ea6(ea6),.ea50(ea50),.y(y));
  wire g = ev_embw && ea6 && (!$R || ea50 == 0);
  wire ok = (y == g);
endmodule
V
$Y -Q -q -p "read_verilog -sv -formal $O/ot_qc_ishdr.sv $W/pw$R.sv; hierarchy -top pw; proc; setattr -mod -unset keep_hierarchy =*; flatten; sat -prove ok 1 -verify" >/dev/null 2>&1 || { echo ISHDR_ROPE${R}_FAIL; exit 1; }
echo ISHDR_ROPE${R}_PASS
done
sed "s/ea50 == 6'd0)/ea50 == 6'd1)/" $O/ot_qc_ishdr.sv > $W/mut.sv
$Y -Q -q -p "read_verilog -sv -formal $W/mut.sv $W/pw1.sv; hierarchy -top pw; proc; setattr -mod -unset keep_hierarchy =*; flatten; sat -prove ok 1 -verify" >/dev/null 2>&1 && { echo ISHDR_MUTATION_NOT_CAUGHT; exit 1; } || echo ISHDR_MUTATION_RED
