`timescale 1ns/1ps
// KV-RTL 12-08: the hub_Wi parent's kvhw_vp / kvhw_cp credit-channel stages between the REAL channel ends.
//   chain: source (5 credits) -> [D_G] -> qkd_host_rx_pad5 -> [D_B] -> ot_qwen_die_cdc_ch (W546, IBUF4, OCRED4,
//          PIPE2, SAMECLK) -> [D_H] -> sink with a 4-word buffer that frees slots at random
// REF = all D 0 (plain wires).  Checks: every word once, in order, equal; no block fault; every credit comes home;
// a pipe never reports idle while it holds a beat or a credit.  Controls that must FAIL: -DNEG_VALID (valid one rank
// short of the data), -DNEG_CREDIT (the first stage returns every credit twice).
module path #(parameter integer DG=0,DB=0,DH=0,NEG=0,TOTAL=3000,SAT=0)(
 input wire clk,rst_n,output reg done,output integer errors,output integer cycles);
 reg sv=0;reg[1023:0]sd=0;wire scr;
 wire pv;wire[1023:0]pd;wire pcr_raw,pcr;
 wire ov;wire[545:0]od;wire ocr;
 wire cv;wire[545:0]cd;wire ccr;
 wire kv;wire[545:0]kd;wire kcr;
 reg rcr=0;wire rcr_c;
 wire pf,wf,rf;
 wire[5:0]bz;
 generate if(DG)begin:gG
  wire[1023:0]q;wire qv;
  kvhw_vp #(.W(1024),.D(DG))f(.clk(clk),.rst_n(rst_n),.v(sv),.d(sd),.qv(qv),.q(q),.busy(bz[0]));
  if(NEG==1)begin:gn
   wire qv1;wire[0:0]u;
   if(DG>1)begin:g2 kvhw_vp #(.W(1),.D(DG-1))s(.clk(clk),.rst_n(rst_n),.v(sv),.d(1'b0),.qv(qv1),.q(u),.busy());end
   else begin:g1 assign qv1=sv;end
   assign pv=qv1;
  end else begin:gp assign pv=qv;end
  assign pd=q;
  wire cq;
  kvhw_cp #(.D(DG))c(.clk(clk),.rst_n(rst_n),.p(pcr_raw),.q(cq),.busy(bz[1]));
  if(NEG==2)begin:gd reg again;always @(posedge clk)again<=cq;assign scr=cq|again;end
  else begin:gq assign scr=cq;end
 end else begin:gG0 assign pv=sv,pd=sd,scr=pcr_raw,bz[1:0]=0;end endgenerate
 qkd_host_rx_pad5 pad(.clk(clk),.rst_n(rst_n),.in_v(pv),.in_d(pd),.in_cr(pcr_raw),.out_v(ov),.out_d(od),.out_cr(ocr),.fault(pf));
 generate if(DB)begin:gB
  kvhw_vp #(.W(546),.D(DB))f(.clk(clk),.rst_n(rst_n),.v(ov),.d(od),.qv(cv),.q(cd),.busy(bz[2]));
  kvhw_cp #(.D(DB))c(.clk(clk),.rst_n(rst_n),.p(ccr),.q(ocr),.busy(bz[3]));
 end else begin:gB0 assign cv=ov,cd=od,ocr=ccr,bz[3:2]=0;end endgenerate
 ot_qwen_die_cdc_ch #(.W(546),.IBUF(4),.OCRED(4),.AD(8),.PIPE(2),.SAMECLK(1))ch(.wclk(clk),.wrst_n(rst_n),.i_v(cv),.i_d(cd),
  .i_cr(ccr),.w_fault(wf),.rclk(clk),.rrst_n(rst_n),.o_v(kv),.o_d(kd),.o_cr(rcr_c),.r_fault(rf));
 wire hv;wire[545:0]hd;
 generate if(DH)begin:gH
  kvhw_vp #(.W(546),.D(DH))f(.clk(clk),.rst_n(rst_n),.v(kv),.d(kd),.qv(hv),.q(hd),.busy(bz[4]));
  kvhw_cp #(.D(DH))c(.clk(clk),.rst_n(rst_n),.p(rcr),.q(rcr_c),.busy(bz[5]));
 end else begin:gH0 assign hv=kv,hd=kd,rcr_c=rcr,bz[5:4]=0;end endgenerate
 integer sent=0,got=0,scred=5,held=0,t=0,i,g_in=0,g_out=0,c_in=0,c_out=0,idle_bad=0;
 function [545:0] word(input integer n);
  integer k;reg[575:0]w;begin for(k=0;k<18;k=k+1)w[k*32+:32]=(n+1)*32'h9e3779b1^(k*32'h01000193);word={18'd0,w[527:0]};end
 endfunction
 // shadow occupancy of the first channel's forward and credit pipes
 always @(posedge clk)if(rst_n)begin
  if(sv)g_in=g_in+1; if(pv)g_out=g_out+1; if(pcr_raw)c_in=c_in+1; if(scr)c_out=c_out+1;
 end
 always @(negedge clk)if(rst_n&&DG!=0&&NEG==0)begin
  if(g_in!=g_out&&!bz[0])idle_bad=1;
  if(c_in!=c_out&&!bz[1])idle_bad=1;
 end
 initial begin
  errors=0;done=0;cycles=0;
  wait(rst_n);repeat(4)@(negedge clk);
  while(got<TOTAL&&t<TOTAL*60)begin
   @(negedge clk);t=t+1;
   if(scr)scred=scred+1;
   if(hv)begin
    if(hd!==word(got))begin errors=errors+1;if(errors<4)$display("%m word %0d wrong",got);end
    got=got+1;held=held+1;
    if(held>4)begin errors=errors+1;if(errors<4)$display("%m sink overflow");end
   end
   rcr=0;
   if(held>0&&(SAT||($urandom%100)<55))begin rcr=1;held=held-1;end
   sv=0;
   if(sent<TOTAL&&scred>0&&(SAT||($urandom%100)<70))begin sv=1;sd={478'd0,word(sent)}&{{478{1'b0}},{546{1'b1}}};sd[1023:528]=0;sent=sent+1;scred=scred-1;end
  end
  cycles=t;
  repeat(60)begin @(negedge clk);if(scr)scred=scred+1;sv=0;rcr=0;if(held>0)begin rcr=1;held=held-1;end if(hv)begin errors=errors+1;end end
  if(got!=TOTAL)begin errors=errors+1;$display("%m delivered %0d of %0d",got,TOTAL);end
  if(scred!=5)begin errors=errors+1;$display("%m source credits %0d of 5",scred);end
  if(pf||wf||rf)begin errors=errors+1;$display("%m fault pad=%b cdc_w=%b cdc_r=%b",pf,wf,rf);end
  if(idle_bad)begin errors=errors+1;$display("%m pipe read idle while occupied");end
  if(NEG==0&&|bz)begin errors=errors+1;$display("%m busy after drain %b",bz);end
  done=1;
 end
endmodule
module tb_kvhw_channel;
 parameter integer DG=1,DB=1,DH=3,SAT=0,TOTAL=3000;
`ifdef NEG_VALID
 localparam integer NEG=1;
`elsif NEG_CREDIT
 localparam integer NEG=2;
`else
 localparam integer NEG=0;
`endif
 reg clk=0;always #5 clk=~clk;reg rst_n=0;
 wire d0,d1;integer e0,e1,c0,c1;
 path #(.SAT(SAT),.TOTAL(TOTAL))r(.clk(clk),.rst_n(rst_n),.done(d0),.errors(e0),.cycles(c0));
 path #(.DG(DG),.DB(DB),.DH(DH),.NEG(NEG),.SAT(SAT),.TOTAL(TOTAL))d(.clk(clk),.rst_n(rst_n),.done(d1),.errors(e1),.cycles(c1));
 initial begin repeat(12)@(negedge clk);rst_n=1;wait(d0&&d1);
  $display("DG=%0d DB=%0d DH=%0d SAT=%0d NEG=%0d words=%0d ref_errors=%0d dut_errors=%0d ref_cycles=%0d dut_cycles=%0d",DG,DB,DH,SAT,NEG,TOTAL,e0,e1,c0,c1);
  if(e0==0&&e1==0)$display("TB_PASS");else $display("TB_FAIL");$finish;end
endmodule
