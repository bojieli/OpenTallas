`timescale 1ns/1ps
// self test of hbm_cmd_chk: each rule at its limit (no finding) and one edge below (this rule and no other; one edge below tRC also breaks
// PRE-ACT, one below tRRD_L also breaks tRRD_S, so these two must report both)
module tb_chk; reg ck=0; always #0.5 ck=~ck; reg [327:0] po=0; integer t=0,fail=0,r,d,x,L;
 hbm_cmd_chk #(.SHOW(0)) u(.ck(ck),.po(po));
 localparam PRE=0,ACT=1,REF=6;
 reg [40:0] q[integer];   // edge -> commands {row_v,op,bank ; col_v,we,bank}
 task row(input integer at,op,bk); begin if(!q.exists(at)) q[at]=0; q[at][8:0]={5'(bk),3'(op),1'b1}; end endtask
 task col(input integer at,we,bk); begin if(!q.exists(at)) q[at]=0; q[at][26:20]={5'(bk),1'(we),1'b1}; end endtask
 task go(input integer n); integer k; begin for(k=0;k<n;k=k+1) begin @(negedge ck); po=0; if(q.exists(k)) begin po[8:0]=q[k][8:0]; po[34:28]=q[k][26:20]; end end @(negedge ck); po=0; repeat(400) @(negedge ck); q.delete(); end endtask
 // returns the earliest legal distance and plays the pair at distance d
 task play(input integer r,d); begin case(r)
  0: begin row(0,ACT,0);row(100,PRE,0);row(100+d,ACT,0);row(300,PRE,0); end
  1: begin row(0,ACT,0);row(34,PRE,0);row(d,ACT,0);row(300,PRE,0); end
  2: begin row(0,REF,0);row(d,ACT,0);row(300,PRE,0); end
  3: begin row(0,REF,5);row(d,ACT,0);row(300,PRE,0); end
  4: begin row(0,ACT,0);row(d,ACT,1);row(300,PRE,0);row(302,PRE,1); end
  5: begin row(0,ACT,0);row(d,ACT,4);row(300,PRE,0);row(302,PRE,4); end
  6: begin row(0,ACT,0);row(4,ACT,1);row(8,ACT,2);row(12,ACT,3);row(d,ACT,4);for(x=0;x<5;x=x+1) row(300+2*x,PRE,x); end
  7: begin row(0,ACT,0);row(d,PRE,0); end
  8: begin row(0,ACT,0);col(100,0,0);row(100+d,PRE,0); end
  9: begin row(0,ACT,0);col(100,1,0);row(100+d,PRE,0); end
  10: begin row(0,ACT,0);row(100,PRE,0);row(100+d,REF,0); end
  11: begin row(0,ACT,0);row(10,ACT,1);col(100,0,0);col(100+d,0,1);row(300,PRE,0);row(302,PRE,1); end
  12: begin row(0,ACT,0);col(100,0,0);col(100+d,0,0);row(300,PRE,0); end
  13: begin row(0,ACT,0);col(d,1,0);row(300,PRE,0); end
  14: begin row(0,ACT,0);row(10,ACT,1);col(100,0,0);col(100+d,1,1);row(300,PRE,0);row(302,PRE,1); end
  15: begin row(0,ACT,0);col(d,0,0);row(300,PRE,0); end
  16: begin row(0,ACT,0);row(10,ACT,1);col(100,1,0);col(100+d,0,1);row(300,PRE,0);row(302,PRE,1); end
  17: begin row(0,ACT,0);col(100,1,0);col(100+d,0,0);row(300,PRE,0); end
  18: begin row(0,ACT,0);row(d,REF,5);row(300,PRE,0); end
  19: begin row(0,REF,0);row(d,REF,5); end
  20: begin row(0,REF,0);row(d,REF,0); end
  endcase go(320); end endtask
 integer b0,c0,oth,k;
 initial begin repeat(4) @(negedge ck);
  for(r=0;r<21;r=r+1) begin L=(u.lim(r)+832)/833;
   b0=u.bad; play(r,L); if(u.bad!=b0) begin fail=fail+1; $display("FAIL %s at the limit %0d reported",u.nm(r),L); end
   b0=u.bad; c0=u.cn[r]; play(r,L-1); if(u.cn[r]!=c0+1||u.bad!=b0+((r==1||r==5)?2:1)) begin fail=fail+1; $display("FAIL %s one edge below: own %0d all %0d",u.nm(r),u.cn[r]-c0,u.bad-b0); end end
  c0=u.cn[21]; col(0,0,0); go(10); row(0,ACT,0);row(100,ACT,0);row(200,REF,0);row(300,PRE,0); go(320); row(0,ACT,0);row(100,PRE,0);col(150,0,0); go(200); row(0,2,0); go(5);
  if(u.cn[21]!=c0+5) begin fail=fail+1; $display("FAIL bank state: %0d of 5",u.cn[21]-c0); end
  // the last command of every kind lies 2,600,000 edges back (more than 2^31 ps): legal, no finding
  b0=u.bad; u.e=u.e+2600000; row(0,ACT,0);row(10,ACT,1);col(50,0,0);col(100,1,1);row(200,PRE,0);row(202,PRE,1);row(300,REF,0); go(320);
  if(u.bad!=b0) begin fail=fail+1; $display("FAIL far commands: %0d findings",u.bad-b0); end
  $display("%s self test: 21 distances at the limit and one edge below, 5 state errors, far commands, wrong %0d",fail==0?"PASS":"FAIL",fail); $finish; end
endmodule
