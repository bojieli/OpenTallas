`timescale 1ns/1ps
// Bench for OT_S81_INBAND_HOST in dsdv_hostb_seqhost_mux (S81-RTL-MAIN 12-26).  Run: tb_dsdv_hostb_inband.sh
// The wrapper with its real source landing; only the sequencer core behind it is a stub: random status and KIT words out,
// host words and starts recorded.  Checked every edge:
//  a) nothing goes to s_7N (t_host, t_kd);  b) r_host carries the core's words (status bits [75:71] one edge later), r_kd holds the
//     last end report from one edge after it until a start reaches the core;
//  c) a ring host word / start reaches the core and the Engram copy one edge later, unchanged, once;
//  d) a word or start on the s_7N input is not taken and shows as a fault (own bit and fault bit) in r_host.
// +MODE=0 ring words only, 1 one host word on the s_7N input, 2 one start there.
module tb;
 parameter integer SEL=1;
 reg ck=0,rst_n=1;always #0.5 ck=~ck;
 reg [76:0] d=0;reg [53:0] k=0;reg [514:0] rh=0,fh=0;reg [52:0] rs=0,fs=0;
 wire [514:0] ih;wire [52:0] is,es;assign ih=dut.u_seqhost.f_host;assign is=dut.u_seqhost.f_ks;
 wire [76:0] t_host;wire [53:0] t_kd;
`ifdef OT_S81_INBAND_HOST
 wire [76:0] r_host;wire [53:0] r_kd;
`else
 wire [76:0] r_host=t_host;wire [53:0] r_kd=t_kd;   // switch off: one output for both ways, as before
`endif
 dsdv_hostb_seqhost_mux #(.HOSTB_ENABLE(`HBE)) dut(.ck(ck),.rst_n(rst_n),.f_host(fh),.f_ks(fs),.t_host(t_host),.t_kd(t_kd),
`ifdef OT_S81_INBAND_HOST
  .r_host(r_host),.r_kd(r_kd),
`endif
  .select_hbe(SEL!=0),.hbe_f_host(rh),.starter_f_ks(rs),.hbe_ks_slot(3'd0),.engram_f_ks(es),.sid_ri(1'b0),.vid_ri(1'b0),
  .tap_k(8'd0),.sink_k(8'd0),.vi_s(276'd0),.vi_n(276'd0),.f_lf(4'd0),.s_jd_w(2'd0),.s_jd_e(2'd0),.s_hc_w(9'd0),.s_hc_e(9'd0),
  .st_rg_w(2'd0),.st_rg_e(2'd0),.mu_rt_7n(32'd0),.mu_rt_0n(32'd0));
 integer MODE=0,t=0,north=0,ret=0,lost=0,nh=0,ns=0,flt=0,i;reg run=0;
 reg kv=0;reg [20:0] kt=0;integer held=0;reg [514:0] rh1=0;reg [52:0] rs1=0;reg [4:0] st1=0;
 function automatic [514:0] w515();reg [543:0] x;for(int j=0;j<17;j=j+1)x[32*j+:32]=$urandom;w515=x[514:0];endfunction
 always @(negedge ck) if(run) begin
  t=t+1;
  if(t_host!==0||t_kd!==0)north=north+1;
  if({r_host[76],r_host[70:0]}!=={d[76],d[70:0]})ret=ret+1;
  if(r_kd[53]!==kv||r_kd[31:0]!==0||(kv&&r_kd[52:32]!==kt))ret=ret+1;held=held+(kv&&!k[53]);
  if(MODE==0&&r_host[75:71]!==st1)ret=ret+1;
  if(MODE!=0&&r_host[75]&&r_host[72])flt=1;
  if(flt==0||MODE==0) begin
   if(ih[0]!==rh1[0]||(rh1[0]&&ih!==rh1))lost=lost+1;
   if(is[52]!==rs1[52]||(rs1[52]&&is!==rs1)||es!==is)lost=lost+1;end
  if(MODE!=0&&t>120&&(ih[0]||is[52]))lost=lost+1;
  nh=nh+(ih[0]===1);ns=ns+(is[52]===1);
  d={$urandom,$urandom,$urandom};k={$urandom,$urandom};k[53]=$urandom%7==0;if(MODE!=0)d[75:71]=0;
  rh=w515();rh[0]=(MODE==0)&&($urandom%4==0);rs={$urandom,$urandom};rs[52]=(MODE==0)&&($urandom%9==0);
  fh=w515();fh[0]=(MODE==1&&t==100);fs={$urandom,$urandom};fs[52]=(MODE==2&&t==100);
  rh1=rh;rs1=rs;st1={d[75],1'b0,1'b0,1'b0,|d[74:71]};
  if(k[53])kt=k[52:32];kv=(k[53]|kv)&!is[52];   // what the next edge makes of it; is[52] here is what the core gets at that edge
 end
 initial begin
  void'($value$plusargs("MODE=%d",MODE));#0.2 rst_n=0;repeat(20)@(negedge ck);rst_n=1;repeat(20)@(negedge ck);#0.1;run=1;
  repeat(3000)@(negedge ck);#0.1;
  $display("%s mode %0d: words at s_7N %0d, return differences %0d, input differences %0d, host words %0d, starts %0d, clocks held %0d, fault shown %0d",
   (held>300&&north==0&&ret==0&&lost==0&&(MODE==0?(nh>100&&ns>100):(nh==0&&ns==0&&flt==1)))?"PASS":"FAIL",MODE,north,ret,lost,nh,ns,held,flt);
  $finish;end
endmodule
module dsdv_seq_host_mux(input wire ck,rst_n,input wire [7:0] tap_k,sink_k,input wire [275:0] vi_s,vi_n,output wire [275:0] vo_s,vo_n,
 input wire [514:0] f_host,output wire [76:0] t_host,input wire [3:0] f_lf,input wire [52:0] f_ks,output wire [53:0] t_kd,
 output wire [3:0] t_mf,output wire [32:0] s_j,input wire [1:0] s_jd_w,s_jd_e,output wire [291:0] s_hw_w,s_hw_e,
 input wire [8:0] s_hc_w,s_hc_e,input wire [1:0] st_rg_w,st_rg_e,output wire cw_v,output wire [9:0] cw_a,output wire [255:0] cw_d,
 output wire [33:0] mu_c_7n,mu_c_7s,mu_c_0n,mu_c_0s,output wire [10:0] mu_rc_7n,mu_rc_7s,mu_rc_0n,mu_rc_0s,
 input wire [31:0] mu_rt_7n,mu_rt_0n);
 assign t_host=tb.d;assign t_kd=tb.k;assign t_mf=0;
endmodule
