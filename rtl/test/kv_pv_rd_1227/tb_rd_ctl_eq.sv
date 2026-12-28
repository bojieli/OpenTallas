`timescale 1ns/1ps
// II=1 of ot_qwen_tp8_pv_wide_ctl_tbf_ii against ot_qwen_tp8_pv_wide_ctl_tbf, all outputs every cycle, random inputs:
// random starts / contexts / arrivals (mostly the expected ones, sometimes wrong) / column flags.  +NEG: II=2 DUT must differ.
module tb_rd_ctl_eq #(parameter integer II=1);
 reg clk=0;always #1 clk=~clk;
 reg rst_n=0,pair_id=0,start=0;reg[7:0] cfg_fia=8'd20;reg[13:0] context_len=0;reg[15:0] epoch=16'd5;
 reg[7:0] in_valid=0;reg[111:0] in_t=0;reg[127:0] in_epoch={8{16'd5}};reg[31:0] col_valid=0,col_fault=0;
 wire[7:0] rv0,rv1;wire[111:0] rt0,rt1;wire[59:0] c0,c1;wire[15:0] oe0,oe1,oa0,oa1;wire f0,f1,b0,b1;
 ot_qwen_tp8_pv_wide_ctl_tbf u0(.clk,.rst_n,.cfg_fia,.pair_id,.start,.context_len,.epoch,.in_valid,.in_t,.in_epoch,
  .req_valid(rv0),.req_t(rt0),.cmd(c0),.col_valid,.col_fault,.out_epoch(oe0),.fault(f0),.busy(b0),.out_age(oa0));
 ot_qwen_tp8_pv_wide_ctl_tbf_ii #(.II(II)) u1(.clk,.rst_n,.cfg_fia,.pair_id,.start,.context_len,.epoch,.in_valid,.in_t,.in_epoch,
  .req_valid(rv1),.req_t(rt1),.cmd(c1),.col_valid,.col_fault,.out_epoch(oe1),.fault(f1),.busy(b1),.out_age(oa1));
 reg[7:0] qv[0:19];reg[111:0] qt[0:19];integer i,n,run,cyc,age,diffs=0,done_runs=0,takes=0,cv_seen=0;
 wire[31:0] good_col={32{u0.state==3'd7&&u0.wage==u0.COL_CHK}};
 initial begin
  for(run=0;run<200;run=run+1)begin
   rst_n=0;pair_id=$urandom&1;start=0;in_valid=0;col_valid=0;col_fault=0;for(i=0;i<20;i=i+1)begin qv[i]=0;qt[i]=0;end
   context_len=(run%7==0)?14'($urandom%9000):14'(1+$urandom%1500);
   repeat(4)@(negedge clk);rst_n=1;repeat(6)@(negedge clk);
   start=1;@(negedge clk);start=0;
   for(cyc=0;cyc<2500;cyc=cyc+1)begin
    // request seen now is answered cfg_fia cycles later
    in_valid=qv[18];in_t=qt[18];for(i=19;i>0;i=i-1)begin qv[i]=qv[i-1];qt[i]=qt[i-1];end qv[0]=rv0;qt[0]=rt0;
    col_valid=good_col;col_fault=0;
    if(run%5==1&&$urandom%700==0)in_valid=in_valid^8'(1<<($urandom%8));
    if(run%5==2&&$urandom%900==0)col_fault=32'(1<<($urandom%32));
    if(run%5==3&&$urandom%400==0)start=1; else start=0;
    if(col_valid!=0)cv_seen=cv_seen+1;
    @(negedge clk);
    if({rv0,c0,oe0,oa0,f0,b0}!=={rv1,c1,oe1,oa1,f1,b1}||(rv0!=0&&rt0!==rt1))diffs=diffs+1;
    if(c0[8:1]!=0)takes=takes+1;
   end
   done_runs=done_runs+1;
  end
  $display("CTL_EQ II=%0d runs=%0d take_cycles=%0d column_outputs=%0d diff_cycles=%0d %s",II,done_runs,takes,cv_seen,diffs,diffs==0?"SAME":"DIFFER");
  $finish;
 end
endmodule
