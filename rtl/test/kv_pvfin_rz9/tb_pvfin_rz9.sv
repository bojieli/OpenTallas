`timescale 1ns/1ps
// tb_pvfin_rz9 (KV-HG 2026-12-26): the pvfin pair with N registers per half must do exactly what the bound pair does when its three reciprocal inputs come N
// cycles later: every output equal in every cycle.  +n=8 / +n=10 (controls) must differ.  Random operands; the R slot of the calendar is hit in most services.
module tb_pvfin_rz9;
 reg ck=0; always #0.5 ck=~ck; reg rst_n=0; integer n=9, seed=1, t, k, bad=0, vld=0, flt=0, age=0, sv=0;
 reg start=0; reg [15:0] epoch=0; reg [47:0] cal=0; reg p0v=0,p1v=0; reg [4:0] p0b=0,p1b=0; reg [15:0] p0e=0,p1e=0; reg [511:0] p0d=0,p1d=0;
 reg rzv=0; reg [15:0] rze=0; reg [127:0] rz=0; reg [144:0] d [0:15];
 always @(posedge ck) begin d[0]<={rzv,rze,rz}; for(k=1;k<16;k=k+1) d[k]<=d[k-1]; end
 wire [144:0] x=d[n-1];
 wire av,bv,af,bf; wire [4:0] ab,bb; wire [15:0] ae,be; wire [511:0] ad,bd;
 qkd_pv_fin_s2x8_pin_i1_rst2     a(.ck(ck),.rst_n(rst_n),.start(start),.epoch(epoch),.cal(cal),.p0_valid(p0v),.p0_beat(p0b),.p0_epoch(p0e),.p0_data(p0d),.p1_valid(p1v),.p1_beat(p1b),.p1_epoch(p1e),.p1_data(p1d),
  .rz_valid(x[144]),.rz_epoch(x[143:128]),.rz(x[127:0]),.out_valid(av),.out_beat(ab),.out_epoch(ae),.out_data(ad),.fault(af));
 qkd_pv_fin_s2x8_pin_i1_rst2_rz9 b(.ck(ck),.rst_n(rst_n),.start(start),.epoch(epoch),.cal(cal),.p0_valid(p0v),.p0_beat(p0b),.p0_epoch(p0e),.p0_data(p0d),.p1_valid(p1v),.p1_beat(p1b),.p1_epoch(p1e),.p1_data(p1d),
  .rz_valid(rzv),.rz_epoch(rze),.rz(rz),.out_valid(bv),.out_beat(bb),.out_epoch(be),.out_data(bd),.fault(bf));
 function automatic [511:0] fp(input integer z); for(int i=0;i<16;i++) fp[32*i+:32]={1'b0,8'd120+8'($urandom%16),23'($urandom)}; endfunction
 localparam integer P=60,R=80;                                      // P0 = P1 = 60, R = 80 after start
 initial begin
  if(!$value$plusargs("n=%d",n)) n=9; if(!$value$plusargs("seed=%d",seed)) seed=1; t=$urandom(seed); for(k=0;k<16;k=k+1) d[k]=0;
  repeat(24) @(posedge ck); #0.1 rst_n=1; repeat(24) @(posedge ck);
  for(sv=0;sv<40;sv=sv+1) begin
   if(sv%8==0) begin @(negedge ck); rst_n=0; repeat(24) @(negedge ck); rst_n=1; repeat(24) @(negedge ck); end      // faults are sticky
   epoch=$urandom; cal={16'(R),16'(P),16'(P)};
   for(age=0;age<220;age=age+1) begin
    @(negedge ck); start=(age==0); p0v=(age>=P&&age<P+32); p1v=p0v; p0b=age-P; p1b=p0b; p0e=epoch; p1e=epoch; p0d=fp(0); p1d=fp(0);
    rzv=(age==R-9+((sv%5==4)?1:0)); rze=(sv%7==6)?~epoch:epoch; rz=fp(0);
    if({av,ab,ae,af}!=={bv,bb,be,bf} || (av&&ad!==bd)) begin bad=bad+1; if(bad<3) $display("DIFF service %0d age %0d v %b%b f %b%b",sv,age,av,bv,af,bf); end
    if(bv) vld=vld+1; if(bf) flt=flt+1;
   end
  end
  $display("PVFIN_RZ9 %s n=%0d seed=%0d out_beats=%0d fault_cycles=%0d differences=%0d",bad?"DIFFERENT":(vld==0||flt==0)?"NOTHING_TESTED":"EQUAL",n,seed,vld,flt,bad); $finish;
 end
endmodule
