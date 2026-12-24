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
# slice assignment of the core (the generate block that replaced the single emb_word_data line), taken from the generated core text
CORE=$O/qfd_sys_face_lctx3_core.sv
python3 -I - $CORE $W <<'P'
import re,sys
t=open(sys.argv[1]).read(); W=sys.argv[2]
m=re.search(r'    wire \[7:0\] is_hdr_c;.*?end endgenerate\n',t,re.S); assert m,'ishdr generate not in core'
blk=m.group(0)
for ROPE in (0,1):
    tb='''module sl(input ck, input ev_embw, input [8:0] ea, input [511:0] rx_payload, output wire ok);
  parameter ROPE=%d;
  reg [511:0] emb_word_data, emb_ref;
%s
  wire is_hdr = ev_embw && ea[6] && (!ROPE || ea[5:0]==6'd0);
  always @(posedge ck) emb_ref <= is_hdr ? {496'd0, rx_payload[15:0]} : rx_payload[511:0];
  assign ok = (emb_word_data == emb_ref);
endmodule
'''%(ROPE,blk)
    open('%s/sl%d.sv'%(W,ROPE),'w').write(tb)
    open('%s/sl%d_mut.sv'%(W,ROPE),'w').write(tb.replace('(gh == 0)','(gh == 1)'))
P
for R in 0 1; do
$Y -Q -q -p "read_verilog -sv -formal $O/ot_qc_ishdr.sv $W/sl$R.sv; hierarchy -top sl; proc; setattr -mod -unset keep_hierarchy =*; flatten; sat -tempinduct -prove ok 1 -set-init-zero -verify" >/dev/null 2>&1 || { echo ISHDR_SLICE_ROPE${R}_FAIL; exit 1; }
echo ISHDR_SLICE_ROPE${R}_PASS
$Y -Q -q -p "read_verilog -sv -formal $O/ot_qc_ishdr.sv $W/sl${R}_mut.sv; hierarchy -top sl; proc; setattr -mod -unset keep_hierarchy =*; flatten; sat -tempinduct -prove ok 1 -set-init-zero -verify" >/dev/null 2>&1 && { echo ISHDR_SLICE_MUTANT_NOT_CAUGHT; exit 1; } || echo ISHDR_SLICE_MUTANT_RED
done
