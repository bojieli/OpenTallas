#!/bin/bash
# prove_running_rep.sh REPAIR_DIR TREE : running_rep[i] == running at every cycle (temporal induction from the reset state)
set -eu
R=${1:?}; T=${2:?}
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
W=$(mktemp -d /srv/opentallas-scratch2/claude/QC-PIPE-RTL/rec32/prove.XXXXXX)
cat > $W/wrap.sv <<'V'
module prove_wrap #(parameter NE=32, G=NE/16, AW=5, NB=1)(input wire ck, input wire[3+2*G-1:0] rst_n, input wire cfg_we, input wire [AW:0] cfg_addr,
  input wire [NB*32-1:0] cfg_data_k, input wire [(3*G+1)*AW-1:0] cfg_seg_k, input wire [6+2*G-1:0] start_k, halt_k, input wire [4+G-1:0] seg_k);
  wire ev_v; wire[2:0] ev_port; wire[3:0] ev_kind; wire[4:0] ev_beat; wire running, fault; wire [4:0] rr;
  ot_qwen_d2d_cal_sysface32_rr #(.NE(NE)) u(.ck(ck),.rst_n(rst_n),.cfg_we(cfg_we),.cfg_addr(cfg_addr),.cfg_data_k(cfg_data_k),.cfg_seg_k(cfg_seg_k),
    .start_k(start_k),.halt_k(halt_k),.seg_k(seg_k),.ev_v(ev_v),.ev_port(ev_port),.ev_kind(ev_kind),.ev_beat(ev_beat),.running(running),.fault(fault),.running_rep(rr));
  always @* assert(rr=={5{running}});
endmodule
V
CAL=$T/rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_sysface32.sv
"$Y" -Q -q -l $W/y.log -p "read_verilog -sv -formal $R/ot_qwen_d2d_cal_sysface32_rr.sv; read_verilog -sv $CAL; read_verilog -sv -formal $W/wrap.sv; hierarchy -top prove_wrap; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; sat -tempinduct -prove-asserts -set-init-zero -seq 1 -show-ports -verify prove_wrap" >/dev/null 2>&1 || { tail -15 $W/y.log; echo RUNNING_REP_PROOF_FAIL; exit 1; }
grep -a "SUCCESS\|QED\|Induction step proven" $W/y.log | tail -3
echo RUNNING_REP_PROOF_PASS
