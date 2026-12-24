#!/bin/bash
# prove_cal23.sh REPAIR_DIR CAL_COUNTED_SV [NE=16|64] [--mutate=A|C|D|E|F]
# P1 (invariant): running_rep == {5{running}} at every cycle (temporal induction), module ot_qwen_d2d_cal_sysface32_rr2.
# P2 (alias equivalence, KEEPS the new gates): rr2 with every running replica replaced by `running` -- the five cnt==1 comparators and the
#     ra/cb/and3 advance gates are KEPT -- is the counted calendar (yosys equiv_make + equiv_induct).  P1 + P2 => rr2 behaves as the counted calendar.
# P3: ot_qwen_cnt1_cmp (14 bit) and ot_qwen_syscal32_and3 exhaustive; P4: RUNDUP!=0 must not elaborate (rr2 is proved at RUNDUP 0 only).
# Mutants (red tests): A replica without clear; C counter enable cnt!=2; D cnt1 compare ==2; E and3 without its c input; F advance gate .c(1'b1).
set -eu
R=${1:?}; CAL=${2:?}; NE=${3:-16}; MUT=${4:-}
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
W=$(mktemp -d /tmp/prove_cal23.XXXXXX)
cp $R/ot_qwen_d2d_cal_sysface32_rr2.sv $W/rr2.sv
case "$MUT" in
 --mutate=A) sed -i 's/    else if(clr) q<=1.b0;/    \/\/ MUT/' $W/rr2.sv;;
 --mutate=C) sed -i 's/running_rep\[0\]&&cnt!=1/running_rep[0]\&\&cnt!=2/' $W/rr2.sv;;
 --mutate=D) sed -i "s/assign y=(cnt==14'd1);/assign y=(cnt==14'd2);/" $W/rr2.sv;;
 --mutate=E) sed -i 's/assign y=a&b&c;/assign y=a\&b;/' $W/rr2.sv;;
 --mutate=F) sed -i "s/\.c(step)/.c(1'b1)/" $W/rr2.sv;;
esac
if [ -n "$MUT" ] && cmp -s $R/ot_qwen_d2d_cal_sysface32_rr2.sv $W/rr2.sv; then echo "CAL23_MUTANT_NOT_APPLIED $MUT"; exit 2; fi
cat > $W/wrap.sv <<V
module prove_wrap #(parameter NE=$NE, G=NE/16, AW=\$clog2(NE), NB=(NE+31)/32)(input wire ck, input wire[3+2*G-1:0] rst_n, input wire cfg_we, input wire [AW:0] cfg_addr,
  input wire [NB*32-1:0] cfg_data_k, input wire [(3*G+1)*AW-1:0] cfg_seg_k, input wire [6+2*G-1:0] start_k, halt_k, input wire [4+G-1:0] seg_k);
  wire ev_v; wire[2:0] ev_port; wire[3:0] ev_kind; wire[4:0] ev_beat, rr; wire running, fault;
  ot_qwen_d2d_cal_sysface32_rr2 #(.NE(NE)) u(.ck(ck),.rst_n(rst_n),.cfg_we(cfg_we),.cfg_addr(cfg_addr),.cfg_data_k(cfg_data_k),.cfg_seg_k(cfg_seg_k),
    .start_k(start_k),.halt_k(halt_k),.seg_k(seg_k),.ev_v(ev_v),.ev_port(ev_port),.ev_kind(ev_kind),.ev_beat(ev_beat),.running(running),.fault(fault),.running_rep(rr));
  always @* assert(rr=={5{running}});
endmodule
V
"$Y" -Q -q -l $W/p1.log -p "read_verilog -sv -formal $W/rr2.sv; read_verilog -sv $CAL; read_verilog -sv -formal $W/wrap.sv; hierarchy -top prove_wrap; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; sat -tempinduct -prove-asserts -set-init-zero -seq 1 -show-ports -verify prove_wrap" >/dev/null 2>&1 || { tail -12 $W/p1.log; echo CAL23_P1_FAIL; exit 1; }
echo CAL23_P1_PASS
# P2 alias: only the replica flops go; comparators + and3 advance gates stay
python3 -I - $W/rr2.sv $W/alias.sv <<'P'
import re,sys
s=open(sys.argv[1]).read()
m=re.search(r'^module ot_qwen_d2d_cal_sysface32_rr2\b.*?^endmodule',s,re.S|re.M); t=m.group(0)
t=t.replace('ot_qwen_d2d_cal_sysface32_rr2','ot_qwen_d2d_cal_sysface32_alias',1)
t=t.replace('output reg running, fault,\n  output wire [4:0] running_rep','output reg running, fault')
t,n=re.subn(r'generate for\(gr=0;gr<5;gr=gr\+1\) begin: g_run_rep.*?endgenerate','',t,flags=re.S); assert n==1,'g_run_rep'
t=re.sub(r'running_rep\[\d\]','running',t)
t=re.sub(r'generate if\(RUNDUP!=0\) begin: g_rr2_needs_rundup0.*?endgenerate','',t,flags=re.S)
defs=''.join(re.search(r'^\(\* keep_hierarchy="yes" \*\)\s*\nmodule %s\b.*?^endmodule'%nm,s,re.S|re.M).group(0)+'\n' for nm in ('ot_qwen_cnt1_cmp','ot_qwen_syscal32_and3'))
assert 'cnt1_r' in t and 'ot_qwen_syscal32_and3 u_advance' in t,'alias lost the new gates'
t=t.replace('g_advance','g_adv3').replace('u_advance','u_adv3')   # distinct names: equiv_make pairs same-named wires of the counted and/and3 gates otherwise
open(sys.argv[2],'w').write(t+'\n'+defs)
P
"$Y" -Q -q -l $W/p2.log -p "read_verilog -sv $CAL; read_verilog -sv $W/alias.sv; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; design -save all; design -load all; hierarchy -top ot_qwen_d2d_cal_sysface32; design -stash gold; design -load all; hierarchy -top ot_qwen_d2d_cal_sysface32_alias; design -stash gate; design -copy-from gold -as gold ot_qwen_d2d_cal_sysface32; design -copy-from gate -as gate ot_qwen_d2d_cal_sysface32_alias; equiv_make gold gate eq; hierarchy -top eq; equiv_simple -undef; equiv_induct -undef; equiv_status -assert" >/dev/null 2>&1 || { tail -12 $W/p2.log; echo CAL23_P2_FAIL; exit 1; }
echo CAL23_P2_PASS
# P3: exhaustive comparator and and3 (taken from the generated file)
python3 -I - $W/rr2.sv $W/p3.sv <<'P'
import re,sys
s=open(sys.argv[1]).read()
defs=''.join(re.search(r'^\(\* keep_hierarchy="yes" \*\)\s*\nmodule %s\b.*?^endmodule'%nm,s,re.S|re.M).group(0)+'\n' for nm in ('ot_qwen_cnt1_cmp','ot_qwen_syscal32_and3'))
defs+='''module p3(input [13:0] cnt, input a,b,c); wire y1,y3; ot_qwen_cnt1_cmp u1(.cnt(cnt),.y(y1)); ot_qwen_syscal32_and3 u3(.a(a),.b(b),.c(c),.y(y3));
  wire ok = (y1==(cnt==14'd1)) && (y3==(a&&b&&c)); endmodule\n'''
open(sys.argv[2],'w').write(defs)
P
"$Y" -Q -q -p "read_verilog -sv -formal $W/p3.sv; hierarchy -top p3; proc; setattr -mod -unset keep_hierarchy =*; flatten; sat -prove ok 1 -verify" >/dev/null 2>&1 || { echo CAL23_P3_FAIL; exit 1; }
echo CAL23_P3_PASS
# P4: RUNDUP=1 must not elaborate
if "$Y" -Q -q -p "read_verilog -sv $CAL; read_verilog -sv $W/rr2.sv; chparam -set RUNDUP 1 ot_qwen_d2d_cal_sysface32_rr2; hierarchy -check -top ot_qwen_d2d_cal_sysface32_rr2; proc" >/dev/null 2>&1; then echo CAL23_P4_FAIL_RUNDUP1_ELABORATES; exit 1; fi
echo CAL23_P4_PASS
echo CAL23_PROOF_PASS
