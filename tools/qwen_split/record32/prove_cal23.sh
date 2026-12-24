#!/bin/bash
# prove_cal23.sh REPAIR_DIR CAL_COUNTED_SV [NE=16|64] [--mutate=A|B]
# P1 (invariant): running_rep == {5{running}} at every cycle (temporal induction from reset), module ot_qwen_d2d_cal_sysface32_rr2.
# P2 (alias equivalence): rr2 with every replica replaced by `running` is the counted calendar (same registers, same next-state logic):
#     yosys equiv_make / equiv_induct on the matched registers.  P1 + P2 => rr2 behaves exactly as the counted calendar.
set -eu
R=${1:?}; CAL=${2:?}; NE=${3:-16}; MUT=${4:-}
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
W=$(mktemp -d /tmp/prove_cal23.XXXXXX)
RR=$R/ot_qwen_d2d_cal_sysface32_rr2.sv
cp $RR $W/rr2.sv
if [ "$MUT" = "--mutate=A" ]; then   # replica without the clear term
  sed -i 's/    else if(clr) q<=1.b0;/    \/\/ MUT/' $W/rr2.sv; fi
if [ "$MUT" = "--mutate=C" ]; then   # counter enable on the wrong count (changes the logic, not only a replica)
  sed -i 's/running_rep\[0\]&&cnt!=1/running_rep[0]\&\&cnt!=2/' $W/rr2.sv; fi
cat > $W/wrap.sv <<V
module prove_wrap #(parameter NE=$NE, G=NE/16, AW=\$clog2(NE), NB=(NE+31)/32)(input wire ck, input wire[3+2*G-1:0] rst_n, input wire cfg_we, input wire [AW:0] cfg_addr,
  input wire [NB*32-1:0] cfg_data_k, input wire [(3*G+1)*AW-1:0] cfg_seg_k, input wire [6+2*G-1:0] start_k, halt_k, input wire [4+G-1:0] seg_k);
  wire ev_v; wire[2:0] ev_port; wire[3:0] ev_kind; wire[4:0] ev_beat, rr; wire running, fault;
  ot_qwen_d2d_cal_sysface32_rr2 #(.NE(NE)) u(.ck(ck),.rst_n(rst_n),.cfg_we(cfg_we),.cfg_addr(cfg_addr),.cfg_data_k(cfg_data_k),.cfg_seg_k(cfg_seg_k),
    .start_k(start_k),.halt_k(halt_k),.seg_k(seg_k),.ev_v(ev_v),.ev_port(ev_port),.ev_kind(ev_kind),.ev_beat(ev_beat),.running(running),.fault(fault),.running_rep(rr));
  always @* assert(rr=={5{running}});
endmodule
V
# the P1 run wants the replicas equal to `running` from the reset state only: halt/start/clr are shared inputs; running's own D contains
# the cfg/fault path that the replicas lack, but none of it touches `running` (only fault) so the invariant is inductive.
"$Y" -Q -q -l $W/p1.log -p "read_verilog -sv -formal $W/rr2.sv; read_verilog -sv $CAL; read_verilog -sv -formal $W/wrap.sv; hierarchy -top prove_wrap; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; sat -tempinduct -prove-asserts -set-init-zero -seq 1 -show-ports -verify prove_wrap" >/dev/null 2>&1 || { tail -12 $W/p1.log; echo CAL23_P1_FAIL; exit 1; }
grep -a "QED\|Induction step proven" $W/p1.log | tail -2
echo CAL23_P1_PASS
# P2: alias module
python3 -I - $W/rr2.sv $W/alias.sv <<'P'
import re,sys
s=open(sys.argv[1]).read()
m=re.search(r'^module ot_qwen_d2d_cal_sysface32_rr2\b.*?^endmodule',s,re.S|re.M); t=m.group(0)
t=t.replace('ot_qwen_d2d_cal_sysface32_rr2','ot_qwen_d2d_cal_sysface32_alias',1)
t=t.replace('output reg running, fault,\n  output wire [4:0] running_rep','output reg running, fault')
t=re.sub(r'genvar gr;.*?endgenerate\s*generate.*?endgenerate','',t,flags=re.S)
t=re.sub(r'cnt1_r\[\d\]',"(cnt==14'd1)",t)
t=t.replace('wire [4:0] cnt1_r;','')
t=re.sub(r'running_rep\[\d\]','running',t)
t=re.sub(r'wire ra=.*?;\n\s*ot_qwen_syscal32_and3 u_advance\(.*?\);','ot_qwen_syscal32_and u_advance(.a(fire),.b(step),.y(adv[i]));',t,flags=re.S)
open(sys.argv[2],'w').write(t+'\n'+'\n')
P
"$Y" -Q -q -l $W/p2.log -p "read_verilog -sv $CAL; read_verilog -sv $W/alias.sv; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; design -save all; design -load all; hierarchy -top ot_qwen_d2d_cal_sysface32; design -stash gold; design -load all; hierarchy -top ot_qwen_d2d_cal_sysface32_alias; design -stash gate; design -copy-from gold -as gold ot_qwen_d2d_cal_sysface32; design -copy-from gate -as gate ot_qwen_d2d_cal_sysface32_alias; equiv_make gold gate eq; hierarchy -top eq; equiv_simple -undef; equiv_induct -undef; equiv_status -assert" >/dev/null 2>&1 || { tail -25 $W/p2.log; echo CAL23_P2_FAIL; exit 1; }
grep -a "equivalent\|Equivalence successfully" $W/p2.log | tail -2
echo CAL23_P2_PASS
echo CAL23_PROOF_PASS
