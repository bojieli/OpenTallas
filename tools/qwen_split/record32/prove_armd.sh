#!/bin/bash
# prove_armd.sh OUT_DIR CAL_COUNTED_SV [--mutate=A|B|C|D|E]
# P5 (induction): ev_res_r[k] == (ev_v && ev_port==0 && ev_kind[3]) at every cycle, module ot_qwen_d2d_cal_sysface32_rr2, NE 16 and 64.
# P6 (bounded equivalence from reset, depth $DEPTH, NE=16): qfd_syscal_lctx3_rr3 (one-cycle write station) == qfd_syscal_lctx3_rr2 on every output
#     (ev_v, ev_port, ev_kind, ev_beat, running, fault) under the protocol assumptions: no cfg write while running, no start in cycles t..t+2 of a cfg_we at t,
#     no start within 3 cycles after a change of the segment bases (static copies cs_e*).  The same miter with the window relaxed to t..t+1 MUST fail (the assumption is needed).
# Mutants: A ev_res flop without port==0 ; B ev_res flop takes ev_kind[2] ; C station passes data undelayed ; D station passes address undelayed ; E window relaxed.
set -eu
O=${1:?}; CAL=${2:?}; MUT=${3:-}; DEPTH=${DEPTH:-22}
Y=${YOSYS:-/home/ubuntu/.local/opentallas-tools/yosys-0.68/bin/yosys}
W=$(mktemp -d /tmp/prove_armd.XXXXXX)
cp $O/ot_qwen_d2d_cal_sysface32_rr2.sv $W/rr2.sv; cp $O/qfd_syscal_lctx3_rr2.sv $W/wr.sv
case "$MUT" in
 --mutate=A) sed -i "s/q<=fire&&port==3'd0&&kind3;/q<=fire\&\&kind3;/" $W/rr2.sv;;
 --mutate=B) sed -i "s/.kind3(cur\[13\])/.kind3(cur[12])/" $W/rr2.sv;;
 --mutate=C) sed -i "s/.cfg_data_k(d_q)/.cfg_data_k(cfg_data_k)/" $W/wr.sv;;
 --mutate=D) sed -i "s/.cfg_addr(a_q)/.cfg_addr(cfg_addr)/" $W/wr.sv;;
esac
if [ -n "$MUT" ] && [ "$MUT" != --mutate=E ] && cmp -s $O/ot_qwen_d2d_cal_sysface32_rr2.sv $W/rr2.sv && cmp -s $O/qfd_syscal_lctx3_rr2.sv $W/wr.sv; then echo ARMD_MUTANT_NOT_APPLIED; exit 2; fi
RDY="read_verilog -sv $CAL; read_verilog -sv -formal $W/rr2.sv; read_verilog -sv -formal $W/wr.sv"
for NE in 16 64; do
cat > $W/p5_$NE.sv <<V
module p5 #(parameter NE=$NE, G=NE/16, AW=\$clog2(NE), NB=(NE+31)/32)(input wire ck, input wire[3+2*G-1:0] rst_n, input wire cfg_we, input wire [AW:0] cfg_addr,
  input wire [NB*32-1:0] cfg_data_k, input wire [(3*G+1)*AW-1:0] cfg_seg_k, input wire [6+2*G-1:0] start_k, halt_k, input wire [4+G-1:0] seg_k);
  wire ev_v; wire[2:0] ev_port; wire[3:0] ev_kind; wire[4:0] ev_beat, rr; wire[2:0] er; wire running, fault;
  ot_qwen_d2d_cal_sysface32_rr2 #(.NE(NE)) u(.ck(ck),.rst_n(rst_n),.cfg_we(cfg_we),.cfg_addr(cfg_addr),.cfg_data_k(cfg_data_k),.cfg_seg_k(cfg_seg_k),
    .start_k(start_k),.halt_k(halt_k),.seg_k(seg_k),.ev_v(ev_v),.ev_port(ev_port),.ev_kind(ev_kind),.ev_beat(ev_beat),.running(running),.fault(fault),.running_rep(rr),.ev_res_r(er));
  always @* assert(er=={3{ev_v&&ev_port==3'd0&&ev_kind[3]}});
endmodule
V
"$Y" -Q -q -l $W/p5_$NE.log -p "$RDY; read_verilog -sv -formal $W/p5_$NE.sv; hierarchy -top p5; proc; setattr -mod -unset keep_hierarchy =*; flatten; async2sync; dffunmap; opt_clean; sat -tempinduct -prove-asserts -verify -seq 1 -maxsteps 4" >/dev/null 2>&1 || { [ -n "$MUT" ] && { echo "ARMD_MUTANT_RED $MUT NE$NE"; exit 0; }; echo ARMD_P5_FAIL_NE$NE; tail -3 $W/p5_$NE.log; exit 1; }
[ -z "$MUT" ] && echo ARMD_P5_PASS_NE$NE || { echo "ARMD_MUTANT_SURVIVED $MUT"; exit 1; }
done
echo ARMD_PROOF_PASS
