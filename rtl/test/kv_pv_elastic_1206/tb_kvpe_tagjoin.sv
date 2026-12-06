`timescale 1ns/1ps
// PV-ELASTIC 2026-12-06: a V piece on TWO sub-routes (64 b + its own valid copy each) into qkd_pv_el_tagjoin + the front.
// DA / DB = delay of sub-route A / B (edges).  Equal: every take carries the right word, no fault (PASS).  Unequal: the
// join must raise bad -> fault (printed FAULT; without the join a torn word would be taken silently: TORN counts takes
// whose word mixes two rows).  -Ptb.DA -Ptb.DB -Ptb.NOJOIN=1 (bad not connected: shows the silent torn words).
module tb;
 parameter integer DA=3,DB=3,NOJOIN=0;
 localparam integer MAXD=32,NROW=16;
 reg clk=0,rst_n=0;always #5 clk=~clk;
 reg[127:0] sv=0;reg svv=0;reg[15:0] se=0;reg sev=0;reg[22:0] bc=0;
 reg[64:0] qa[0:MAXD],qb[0:MAXD];reg[16:0] qe[0:MAXD];integer i;
 always @(posedge clk)begin qa[0]<={svv,sv[63:0]};qb[0]<={svv,sv[127:64]};qe[0]<={sev,se};
  for(i=1;i<=MAXD;i=i+1)begin qa[i]<=qa[i-1];qb[i]<=qb[i-1];qe[i]<=qe[i-1];end end
 wire[64:0] a=qa[DA],b=qb[DB];wire[16:0] e=qe[(DA>DB)?DA:DB];
 wire[1:0] tag;wire bad;
 qkd_pv_el_tagjoin #(.N(2)) j(.tags({1'b0,b[64],1'b0,a[64]}),.tag(tag),.bad(bad));
 wire[255:0] ov;wire[31:0] oe;wire[22:0] oc;wire sf;wire[5:0] ocx;
 qkd_pv_el_front #(.DEPTH(8),.HI(0)) dut(.clk(clk),.rst_n(rst_n),.pv2({128'd0,b[63:0],a[63:0]}),.pvt2({2'b00,tag}),
  .pe2({16'd0,e[15:0]}),.pet2({2'b00,1'b0,e[16]}),.bc(bc),.bank_fault((NOJOIN!=0)?1'b0:bad),.bcx(6'd0),.o_bcx(ocx),.o_pv2(ov),.o_pe2(oe),.o_bc(oc),.sf(sf));
 function automatic [127:0] fv(input integer n);fv={4{32'(n*40503+7)*32'h9e3779b1}};endfunction
 integer n,takes=0,torn=0,wrong=0,fault=0,x;reg[127:0] tw;
 always @(posedge clk)if(rst_n)begin
  if(sf)fault=1;
  if(oc[1])begin
   takes=takes+1;
   if(ov[127:0]!==fv(takes-1))begin wrong=wrong+1;
    for(x=0;x<NROW;x=x+1)begin tw=fv(x);if(ov[63:0]===tw[63:0]&&ov[127:64]!==tw[127:64])torn=torn+1;end end
  end
 end
 initial begin
  for(i=0;i<=MAXD;i=i+1)begin qa[i]=0;qb[i]=0;qe[i]=0;end
  repeat(8)@(negedge clk);rst_n=1;repeat(4)@(negedge clk);
  for(i=0;i<16;i=i+1)begin bc=0;bc[7]=1;bc[11:8]=4'(i);@(negedge clk);end
  bc=0;repeat(4)@(negedge clk);
  for(n=0;n<NROW;n=n+1)begin sv=fv(n);svv=1;se=16'(n);sev=1;@(negedge clk);end   // one block of 16 rows, back to back
  svv=0;sev=0;repeat(80)@(negedge clk);
  $display("KVPE_TAGJOIN da=%0d db=%0d nojoin=%0d takes=%0d wrong=%0d torn=%0d %s %s",DA,DB,NOJOIN,takes,wrong,torn,fault?"FAULT":"NOFAULT",
   (!fault&&wrong==0&&takes==NROW)?"PASS":"FAIL");
  $finish;
 end
endmodule
