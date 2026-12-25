`timescale 1ns/1ps
// every depth: q equals d delayed by n + F edges (OFF 1: control, expects another delay and must fail)
module tb_lane_ring #(parameter integer W=258,NB=6,OFF=0);
 localparam integer F=(NB+1)/2,H=1024;
 reg ck=0;always #1 ck=~ck;reg[NB-1:0]n=0;reg[W-1:0]d;wire[W-1:0]q;reg[W-1:0]h[0:H-1];integer i,k,bad=0,chk=0;
 qkd_kv_lane_ring #(.W(W),.NB(NB)) u(.ck(ck),.n(n),.d(d),.q(q));
 initial begin for(k=0;k<(1<<NB);k=k+1)begin n=k;for(i=0;i<(1<<NB)+60;i=i+1)begin
   for(int w=0;w<W;w=w+1)d[w]=$urandom;h[i%H]=d;@(posedge ck);#0.1;
   if(i>(1<<NB)+10)begin chk=chk+1;if(q!==h[(i-(k+F-1)-OFF+H)%H])bad=bad+1;end @(negedge ck);end end
  $display("LANE_RING %s W=%0d NB=%0d checks=%0d bad=%0d",bad==0?"PASS":"FAIL",W,NB,chk,bad);$finish;end
endmodule
