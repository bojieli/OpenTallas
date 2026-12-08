`timescale 1ns/1ps
// KV-RTL 12-08: the generated FIFO-port chains (cells copied from the generated parent): order and value kept under
// random stalls, "all empty" / "busy" never idle while a word is inside, one word per cycle when nothing stalls,
// the producer ready flop equals !full.
module rchain #(parameter integer W=289,SEL=0,TOTAL=4000,SAT=0)(input wire clk,rst_n,output reg done,output integer errors,output integer cycles);
 wire rd;reg rempty=1;reg[W-1:0]rdata=0;reg crd=0;wire cempty,aempty,pre;wire[W-1:0]cq;
 generate
  if(SEL==0)begin:g0 dut_kvhw_fpr_hx u(.clk(clk),.rst_n(rst_n),.kvhw_fpr_hx_rd(rd),.kvhw_fpr_hx_rempty(rempty),.kvhw_fpr_hx_rdata(rdata),.crd(crd),.cempty(cempty),.cq(cq),.kvhw_fpr_hx_all_empty(aempty),.precomputed(pre));end
  if(SEL==1)begin:g1 dut_kvhw_fpr_ox u(.clk(clk),.rst_n(rst_n),.kvhw_fpr_ox_rd(rd),.kvhw_fpr_ox_rempty(rempty),.kvhw_fpr_ox_rdata(rdata),.crd(crd),.cempty(cempty),.cq(cq),.kvhw_fpr_ox_all_empty(aempty),.precomputed(pre));end
  if(SEL==2)begin:g2 dut_kvhw_fpr_rx u(.clk(clk),.rst_n(rst_n),.kvhw_fpr_rx_rd(rd),.kvhw_fpr_rx_rempty(rempty),.kvhw_fpr_rx_rdata(rdata),.crd(crd),.cempty(cempty),.cq(cq),.kvhw_fpr_rx_all_empty(aempty),.precomputed(pre));end
 endgenerate
 function [W-1:0] word(input integer n);integer k;reg[575:0]w;begin for(k=0;k<18;k=k+1)w[k*32+:32]=(n+1)*32'h9e3779b1^(k*32'h01000193);word=w[W-1:0];end endfunction
 integer src=0,got=0,t=0;
 initial begin errors=0;done=0;wait(rst_n);repeat(3)@(negedge clk);
  while(got<TOTAL&&t<TOTAL*20)begin
   // source FIFO head and consumer read are set at negedge, both sides advance at the posedge
   rempty=!(src<TOTAL&&(SAT||($urandom%100)<65));rdata=word(src);crd=!cempty&&(SAT||($urandom%100)<60);
   #1;
   if(crd&&!cempty)begin if(cq!==word(got))begin errors=errors+1;if(errors<4)$display("%m word %0d wrong",got);end got=got+1;end
   if(rd&&!rempty)src=src+1;
   @(negedge clk);t=t+1;
   if(src!=got&&aempty&&rempty)begin errors=errors+1;if(errors<4)$display("%m reads empty with %0d words inside",src-got);end
  end
  cycles=t;rempty=1;crd=0;repeat(20)@(negedge clk);
  if(got!=TOTAL||!cempty)begin errors=errors+1;$display("%m got %0d of %0d",got,TOTAL);end
  done=1;
 end
endmodule
module wchain #(parameter integer TOTAL=4000,SAT=0)(input wire clk,rst_n,output reg done,output integer errors,output integer cycles);
 localparam integer W=289;
 reg pwr=0;reg[W-1:0]pd=0;wire pfull,pready,wr,busy;wire[W-1:0]wd;reg wfull=0;
 dut_kvhw_fpw_ox u(.clk(clk),.rst_n(rst_n),.pwr(pwr),.pd(pd),.pfull(pfull),.kvhw_fpw_ox_ready(pready),.kvhw_fpw_ox_wr(wr),.kvhw_fpw_ox_wdata(wd),.kvhw_fpw_ox_wfull(wfull),.kvhw_fpw_ox_busy(busy));
 function [W-1:0] word(input integer n);integer k;reg[319:0]w;begin for(k=0;k<10;k=k+1)w[k*32+:32]=(n+1)*32'h9e3779b1^(k*32'h01000193);word=w[W-1:0];end endfunction
 integer src=0,got=0,t=0;
 initial begin errors=0;done=0;wait(rst_n);repeat(3)@(negedge clk);
  while(got<TOTAL&&t<TOTAL*20)begin
   wfull=!SAT&&($urandom%100)<40;pwr=src<TOTAL&&pready&&(SAT||($urandom%100)<65);pd=word(src);
   #1;
   if(pready!==!pfull)begin errors=errors+1;if(errors<4)$display("%m ready != !full");end
   if(pwr)src=src+1;
   if(wr&&!wfull)begin if(wd!==word(got))begin errors=errors+1;if(errors<4)$display("%m word %0d wrong",got);end got=got+1;end
   @(negedge clk);t=t+1;
   if(src!=got&&!busy&&!pwr)begin errors=errors+1;if(errors<4)$display("%m idle with %0d words inside",src-got);end
  end
  cycles=t;pwr=0;wfull=0;repeat(20)@(negedge clk);
  if(got!=TOTAL||busy)begin errors=errors+1;$display("%m got %0d of %0d",got,TOTAL);end
  done=1;
 end
endmodule
module tb_kvhw_fifo_chain;
 parameter integer SAT=0,TOTAL=4000;
 reg clk=0;always #5 clk=~clk;reg rst_n=0;
 wire d0,d1,d2,d3;integer e0,e1,e2,e3,c0,c1,c2,c3;
 rchain #(.W(514),.SEL(0),.SAT(SAT),.TOTAL(TOTAL))hx(.clk(clk),.rst_n(rst_n),.done(d0),.errors(e0),.cycles(c0));
 rchain #(.W(289),.SEL(1),.SAT(SAT),.TOTAL(TOTAL))ox(.clk(clk),.rst_n(rst_n),.done(d1),.errors(e1),.cycles(c1));
 rchain #(.W(256),.SEL(2),.SAT(SAT),.TOTAL(TOTAL))rx(.clk(clk),.rst_n(rst_n),.done(d2),.errors(e2),.cycles(c2));
 wchain #(.SAT(SAT),.TOTAL(TOTAL))ow(.clk(clk),.rst_n(rst_n),.done(d3),.errors(e3),.cycles(c3));
 initial begin repeat(8)@(negedge clk);rst_n=1;wait(d0&&d1&&d2&&d3);
  $display("SAT=%0d words=%0d errors hx_read4=%0d ox_read3=%0d rx_read3=%0d ox_write3=%0d cycles=%0d,%0d,%0d,%0d",SAT,TOTAL,e0,e1,e2,e3,c0,c1,c2,c3);
  if(e0+e1+e2+e3==0)$display("TB_PASS");else $display("TB_FAIL");$finish;end
 initial begin #4000000;$display("TB_FAIL timeout");$finish;end
endmodule
