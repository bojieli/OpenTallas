`timescale 1ns/1ps
// Bench for the status hold in dsdv_hostb_seqhost_mux (S81-RTL-MAIN 12-25).  Run: tb_dsdv_hostb_status_hold.sh
// Two resets with GAP released clocks between them.  Checked every edge against a separate model of the rule:
//  a) no status bit between the resets; b) after the last release it opens after N clocks (N = 0: never) or after the first
//  host word (ARM > 0: words in the first ARM clocks are ignored); c) a bit that rose while held is there when it opens; d) t_v / t_d always pass unchanged.
module tb;
 parameter integer N=64,ARM=0;
 reg ck=0,rst_n=1,host_v=0;always #0.5 ck=~ck;reg [76:0] d=0;wire [76:0] q;
 // the whole unit wrapper with its real define switches; the two units inside it are stubs (below), so d is seqhost's t_host
 dsdv_hostb_seqhost_mux dut(.ck(ck),.rst_n(rst_n),.f_host({514'd0,host_v}),.t_host(q),.sid_ri(1'b0),.vid_ri(1'b0),
  .tap_k(8'd0),.sink_k(8'd0),.vi_s(276'd0),.vi_n(276'd0),.select_hbe(1'b0),.hbe_f_host(515'd0),.starter_f_ks(53'd0),
  .hbe_ks_slot(3'd0),.f_lf(4'd0),.f_ks(53'd0),.s_jd_w(2'd0),.s_jd_e(2'd0),.s_hc_w(9'd0),.s_hc_e(9'd0),.st_rg_w(2'd0),
  .st_rg_e(2'd0),.mu_rt_7n(32'd0),.mu_rt_0n(32'd0));
 integer GAP=40,HOST=0,RND=0,early=0,bad=0,pass=0,opened=-1,t=0,late=0;
 always @(posedge ck) begin d[64:0]<={$urandom,$urandom,$urandom};d[76]<=1'b1;d[75:71]<=(t>10)?5'h0a:5'd0;d[70:65]<=6'h21;end
 always @(negedge ck) begin t=t+1;if(q[64:0]!==d[64:0])pass=pass+1;end
 initial begin
  void'($value$plusargs("GAP=%d",GAP));void'($value$plusargs("HOST=%d",HOST));void'($value$plusargs("RND=%d",RND));
  #0.2 rst_n=0;repeat(20)@(negedge ck);rst_n=1;
  host_v=RND!=0;   // RND: a landing ring shows a random word with its valid bit set until the second reset
  repeat(GAP) begin @(negedge ck);if(q[76:65]!==12'd0)early=early+1;end
  rst_n=0;host_v=0;repeat(20)@(negedge ck);rst_n=1;t=0;
  repeat(3*N+400+(HOST>ARM?HOST:ARM)) begin @(negedge ck);
   host_v=(HOST!=0&&t==HOST);
   if(q[76:65]!==12'd0) begin
    if(opened<0) opened=t;
    if(q[76:65]!=={1'b1,5'h01,6'h21}) bad=bad+1;end
   else if(opened>=0) bad=bad+1;
  end
  // relay release 3 edges, open flag 1, status register 1: allow 8 edges; the wrapper folds the core's four wf bits into one: status 0a -> 01
  if(HOST!=0&&HOST<ARM) late=(opened!=-1);
  else if(HOST!=0) late=!(opened>HOST&&opened<=HOST+8);
  else if(N==0) late=(opened!=-1); else late=!(opened>=N&&opened<=N+8);
  $display("%s N %0d ARM %0d random %0d GAP %0d HOST %0d: early %0d, opened at %0d, wrong bits %0d, data differences %0d",
   (early==0&&!late&&bad==0&&pass==0)?"PASS":"FAIL",N,ARM,RND,GAP,HOST,early,opened,bad,pass);
  $finish;end
endmodule
module dsdv_hostb_source #(parameter integer HOSTB_ENABLE=0,STATIC_KS6=0,STATIC_KS_SPAN=0,parameter [31:0] STATIC_KS_GRAPH_TAG=0)(
 input wire ck,rst_n,select_hbe,upstream_fault,input wire [514:0] f_host,hbe_f_host,input wire [52:0] f_ks,starter_f_ks,
 input wire [2:0] hbe_ks_slot,output wire [514:0] issue_host,output wire [52:0] issue_ks,engram_f_ks,
 output wire [2:0] hostb_fault,output wire hb_starter_armed);
 assign issue_host=f_host;assign issue_ks=0;assign engram_f_ks=0;assign hostb_fault=0;assign hb_starter_armed=0;
endmodule
module dsdv_seq_host_mux(input wire ck,rst_n,input wire [7:0] tap_k,sink_k,input wire [275:0] vi_s,vi_n,output wire [275:0] vo_s,vo_n,
 input wire [514:0] f_host,output wire [76:0] t_host,input wire [3:0] f_lf,input wire [52:0] f_ks,output wire [53:0] t_kd,
 output wire [3:0] t_mf,output wire [32:0] s_j,input wire [1:0] s_jd_w,s_jd_e,output wire [291:0] s_hw_w,s_hw_e,
 input wire [8:0] s_hc_w,s_hc_e,input wire [1:0] st_rg_w,st_rg_e,output wire cw_v,output wire [9:0] cw_a,output wire [255:0] cw_d,
 output wire [33:0] mu_c_7n,mu_c_7s,mu_c_0n,mu_c_0s,output wire [10:0] mu_rc_7n,mu_rc_7s,mu_rc_0n,mu_rc_0s,
 input wire [31:0] mu_rt_7n,mu_rt_0n);
 assign t_host=tb.d;assign t_mf=0;
endmodule
