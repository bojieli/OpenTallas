// Issue-phase bench (from TOKEN KV-C3-BOOT-COST 12-03): stock vs phase issuer, default-off equal, wrong-phase mutant caught.
`timescale 1ns/1ps
module phase_arm #(parameter bit PAIR=0, parameter [39:0] PHASE=0, parameter [4:0] MAX_PHASE=0)
 (input wire clk,rst,start,input wire[13:0] ctx);
 wire [7:0] stock_v,cand_v,mut_v,zero_v;
 wire [111:0] stock_t,cand_t,mut_t,zero_t;
 `define IO .clk(clk),.rst_n(rst),.pair_id(PAIR),.start_q(start),.start_l(start),.start_n(start),.context_len(ctx)
 ot_qwen_tp8_pv_wide_ctl_tbf_vrow ref0(`IO,.req_valid(stock_v),.req_t(stock_t));
 ot_qwen_tp8_pv_wide_ctl_tbf_vrow_phase zero0(`IO,.req_valid(zero_v),.req_t(zero_t));
 ot_qwen_tp8_pv_wide_ctl_tbf_vrow_phase #(.ISSUE_PHASE(PHASE),.MAX_PHASE(MAX_PHASE)) candidate(`IO,.req_valid(cand_v),.req_t(cand_t));
 ot_qwen_tp8_pv_wide_ctl_tbf_vrow_mutant #(.ISSUE_PHASE(PHASE),.MAX_PHASE(MAX_PHASE)) mut(`IO,.req_valid(mut_v),.req_t(mut_t));
 `undef IO
 for(genvar p=0;p<8;p=p+1) begin:g_port
  localparam integer D=PHASE[p*5+:5];
  reg [14:0] refline[0:31];
  integer i, hits=0, caught=0;
  wire [14:0] stock={stock_v[p],stock_t[p*14+:14]};
  wire [14:0] want=D==0?stock:refline[D-1];
  always @(posedge clk) begin
   refline[0]<=rst?stock:15'd0;
   for(i=1;i<32;i=i+1) refline[i]<=rst?refline[i-1]:15'd0;
  end
  always @(negedge clk) if(rst) begin
   if ({zero_v[p],zero_t[p*14+:14]} !== stock) $fatal(1,"default mismatch pair=%0d port=%0d",PAIR,p);
   if ({cand_v[p],cand_t[p*14+:14]} !== want) $fatal(1,"appointment mismatch pair=%0d port=%0d delay=%0d",PAIR,p,D);
   if ({mut_v[p],mut_t[p*14+:14]} !== want) caught=caught+1;
   if(want[14]) hits=hits+1;
  end
  final begin
   if (hits<1200 || (p==3 ? caught==0 : caught!=0)) $fatal(1,"pair=%0d port=%0d inadequate stimulus hits=%0d caught=%0d",PAIR,p,hits,caught);
   $display("ISSUE_PHASE pair=%0d port=%0d delay=%0d exact=%0d caught=%0d",PAIR,p,D,hits,caught);
  end
 end
endmodule
module tb;
 reg clk=0,rst=0,start=0;
 reg [13:0] ctx=0;
 always #5 clk=!clk;
 `include "schedules.svh"
 task run(input [13:0] n);
  @(negedge clk); #1; ctx=n;start=1;
  @(negedge clk); #1; start=0;
  repeat(1130) @(negedge clk);
 endtask
 initial begin
  repeat(35) @(negedge clk); #1; rst=1;
  run(1); run(129); run(255); run(257); run(1024); run(4095); run(8192); run(16383);
  #1; $finish;
 end
endmodule
