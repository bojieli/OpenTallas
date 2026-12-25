`timescale 1ns/1ps
// Bench for dsdv_hostb_status_hold (S81-RTL-MAIN 12-25).  Run: tb_dsdv_hostb_status_hold.sh
// Two resets with GAP released clocks between them.  Checked every edge against a separate model of the rule:
//  a) no status bit between the resets; b) after the last release it opens after N clocks (N = 0: never) or after the first
//  host word; c) a bit that rose while held is there when it opens; d) t_v / t_d always pass unchanged.
module tb;
 parameter integer N=64;
 reg ck=0,rst_n=1,host_v=0;always #0.5 ck=~ck;reg [76:0] d=0;wire [76:0] q;
 dsdv_hostb_status_hold #(.N(N)) dut(.ck(ck),.rst_n(rst_n),.host_v(host_v),.d(d),.q(q));
 integer GAP=40,HOST=0,early=0,bad=0,pass=0,opened=-1,t=0,late=0;
 always @(posedge ck) begin d[64:0]<={$urandom,$urandom,$urandom};d[76]<=1'b1;d[75:71]<=(t>10)?5'h0a:5'd0;d[70:65]<=6'h21;end
 always @(negedge ck) begin t=t+1;if(q[64:0]!==d[64:0])pass=pass+1;end
 initial begin
  void'($value$plusargs("GAP=%d",GAP));void'($value$plusargs("HOST=%d",HOST));
  #0.2 rst_n=0;repeat(20)@(negedge ck);rst_n=1;
  repeat(GAP) begin @(negedge ck);if(q[76:65]!==12'd0)early=early+1;end
  rst_n=0;repeat(20)@(negedge ck);rst_n=1;t=0;
  repeat(3*N+400) begin @(negedge ck);
   host_v=(HOST!=0&&t==HOST);
   if(q[76:65]!==12'd0) begin
    if(opened<0) opened=t;
    if(q[76:65]!=={1'b1,5'h0a,6'h21}) bad=bad+1;end
   else if(opened>=0) bad=bad+1;
  end
  // relay release 3 edges, open flag 1, status register 1: allow 8 edges
  if(HOST!=0) late=!(opened>HOST&&opened<=HOST+8);
  else if(N==0) late=(opened!=-1); else late=!(opened>=N&&opened<=N+8);
  $display("%s N %0d GAP %0d HOST %0d: early %0d, opened at %0d, wrong bits %0d, data differences %0d",
   (early==0&&!late&&bad==0&&pass==0)?"PASS":"FAIL",N,GAP,HOST,early,opened,bad,pass);
  $finish;end
endmodule
