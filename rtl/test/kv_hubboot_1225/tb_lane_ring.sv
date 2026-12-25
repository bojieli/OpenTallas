`timescale 1ns/1ps
// every depth 0..63: q equals d delayed by n + 3 edges (OFF: control, expects another delay and must fail)
module tb_lane_ring #(parameter integer W=258,OFF=0);
 reg ck=0;always #1 ck=~ck;reg[5:0]n=0;reg[W-1:0]d;wire[W-1:0]q;reg[W-1:0]h[0:127];integer i,k,bad=0,chk=0;
 qkd_kv_lane_ring #(.W(W)) u(.ck(ck),.n(n),.d(d),.q(q));
 initial begin for(k=0;k<64;k=k+1)begin n=k;for(i=0;i<260;i=i+1)begin
   for(int w=0;w<W;w=w+1)d[w]=$urandom;h[i%128]=d;@(posedge ck);#0.1;
   if(i>90)begin chk=chk+1;if(q!==h[(i-(k+3-1)-OFF+128)%128])bad=bad+1;end @(negedge ck);end end
  $display("LANE_RING %s W=%0d checks=%0d bad=%0d",bad==0?"PASS":"FAIL",W,chk,bad);$finish;end
endmodule
