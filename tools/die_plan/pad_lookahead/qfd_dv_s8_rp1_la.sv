`timescale 1ns/1ps
// SLE-CTL-RTL 12-22: look-ahead form of qfd_dv_s8_rp1 for a bound partition (QC sle_ctl__cla4f6f12f, TT -401 ps).
//
// Same function, same cycle, same ports as qfd_dv_s8_rp1 (USE_W_COPIES=0).  The only difference is WHEN some inputs
// are presented: chd_q[PRE_NC-1:0] and tw_we/tw_kind/tw_addr/tw_data arrive PRE cycles EARLY, and this module holds the
// last PRE alignment stages itself.  The caller removes PRE stages from the R8 alignment pad in front of exactly those
// bits (tools/die_plan/kit_pad_lookahead.py does that in the private kit copy of the bound module, opt-in), so the
// total depth of every bit is unchanged: 0 added cycles, nothing outside the leaf sees a different latency.
// cmd_q and chd_q[1037:PRE_NC] are read as before (aligned).
//
// What owning the last stages buys (measured path of the routed unit, 6_finish.rpt):
//   pad flop -> 7:1 strap tap mux (125 ps) -> chd_q[519]/[518] broadcast to 89 AND3 over the block (381 ps) -> AND3 (86)
//   -> select to the 12 mux bits (191) -> mux + wire to the first lane station (277)   = 1131 ps of data.
// Here every vtw mux bit reads only flops of its own:
//   * select: per chunk one arm copy A (as before) and one registered copy P of (chd_q[519] & chd_q[518]); the
//     broadcast of that product travels in its own cycle(s) before P;
//   * rope data: one kept copy chain per vtw_data bit (the payload feeds two mux bits and the ctl pass-through, which
//     are far apart; each reader gets its own chain instead of one flop driving all three);
//   * tw_*: the same PRE stages the pad had, now free to sit at the mux.
// rp_arm / rp_k / rp_base / sid, ctl_cmd, ctl_chd and fault are the rp1 equations on the aligned values.
// Reset: A is the kept arm copy of rp1 (same next state, same reset synchroniser form); P and the data chains are
// reset-less like the pad stages they replace, so vtw_* equals rp1's at every time, also under reset.
`default_nettype none

// PRE reset-less kept stages; one instance per reader so that opt_merge does not fold the copies (they share a D).
(* keep_hierarchy = "yes" *)
module qfd_s8k_la_dly #(parameter integer W = 1, parameter integer D = 1) (
    input  wire         ck,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    (* keep = 1 *) reg [W-1:0] r [0:D-1];
    integer i;
    always @(posedge ck) begin
        r[0] <= d;
        for (i = 1; i < D; i = i + 1) r[i] <= r[i-1];
    end
    assign q = r[D-1];
endmodule

// One select chunk: kept arm copy (== qfd_s8k_rp_wbit arm) and the registered product copy.
(* keep_hierarchy = "yes" *)
module qfd_s8k_la_wbit (input wire ck, rst, d, p_d, output wire w);
    (* keep = 1 *) reg arm;
    (* keep = 1 *) reg p;
    always @(posedge ck or negedge rst) if (!rst) arm <= 1'b0; else arm <= d;
    always @(posedge ck) p <= p_d;
    assign w = arm & p;
endmodule

// N <= 24 chunks: own reset synchroniser and next state as qfd_s8k_rp_wgrp; p1 = chd_q[519] & chd_q[518] one cycle
// early.  REG_P = 1: the group registers its own copy of the product two cycles early first (p1 is then ignored).
(* keep_hierarchy = "yes" *)
module qfd_s8k_la_wgrp #(parameter integer N = 24, parameter integer REG_P = 0) (
    input wire ck, rst_n, c_rpa, w_m, k7, arm_m,
    input wire p1, p2,
    output wire [N-1:0] w
);
    wire rst;
    qfd_dv_s5_rst2 u_rl (.ck(ck), .rst_n(rst_n), .rst(rst));
    wire nx = c_rpa | (arm_m & ~(w_m & k7));
    wire pg;
    generate if (REG_P) begin : g_rp
        (* keep = 1 *) reg pq;
        always @(posedge ck) pq <= p2;
        assign pg = pq;
    end else begin : g_np
        assign pg = p1;
    end endgenerate
    generate for (genvar c = 0; c < N; c = c + 1) begin : g_b
        (* keep_hierarchy = "yes" *) qfd_s8k_la_wbit u_b (.ck(ck), .rst(rst), .d(nx), .p_d(pg), .w(w[c]));
    end endgenerate
endmodule

module qfd_dv_s8_rp1_la #(parameter integer PRE = 2, parameter integer PRE_NC = 536, parameter integer NW = 89) (
 input wire ck,rst_n,
 input wire[115:0]cmd_q,input wire[1037:0]chd_q,
 input wire tw_we,input wire[1:0]tw_kind,input wire[23:0]tw_addr,input wire[1023:0]tw_data,
 output wire[115:0]ctl_cmd,output wire[1037:0]ctl_chd,
 output wire vtw_we,output wire[1:0]vtw_kind,output wire[23:0]vtw_addr,output wire[1023:0]vtw_data,
 output wire fault
);
 // elaboration guard: a wrong parameter must not build (an undefined module stops every frontend)
 generate if (PRE < 1 || PRE_NC < 520 || PRE_NC > 1038) begin : g_bad_param
  qfd_dv_s8_rp1_la_BAD_PARAMETER bad_parameter ();
 end endgenerate
 wire rst;
 qfd_dv_s5_rst2 u_rl(.ck(ck),.rst_n(rst_n),.rst(rst));
 // ---- aligned copies (the last PRE pad stages)
 wire[PRE_NC-1:0]ce=chd_q[PRE_NC-1:0];               // PRE cycles early
 wire[PRE_NC-1:0]ca;                                 // aligned: ctl pass-through + state equations
 qfd_s8k_la_dly #(.W(PRE_NC),.D(PRE)) u_ca(.ck(ck),.d(ce),.q(ca));
 wire[1037:0]chd_a;                                  // == rp1 chd_q
 generate if (PRE_NC < 1038) begin : g_hi
  assign chd_a={chd_q[1037:PRE_NC],ca};
 end else begin : g_all
  assign chd_a=ca;
 end endgenerate
 wire tw_we_a;wire[1:0]tw_kind_a;wire[23:0]tw_addr_a;wire[1023:0]tw_data_a;
 qfd_s8k_la_dly #(.W(27),.D(PRE)) u_twc(.ck(ck),.d({tw_we,tw_kind,tw_addr}),.q({tw_we_a,tw_kind_a,tw_addr_a}));
 qfd_s8k_la_dly #(.W(1024),.D(PRE)) u_twd(.ck(ck),.d(tw_data),.q(tw_data_a));
 wire[1023:0]rp_data;                                // == {dd_q[511:0],dd_q[511:0]}, one chain per reader bit
 qfd_s8k_la_dly #(.W(512),.D(PRE)) u_dlo(.ck(ck),.d(ce[511:0]),.q(rp_data[511:0]));
 qfd_s8k_la_dly #(.W(512),.D(PRE)) u_dhi(.ck(ck),.d(ce[511:0]),.q(rp_data[1023:512]));
 // ---- rp1 state and ctl adapter, on the aligned values
 reg[3:0]sid_q;reg sid_ok;
 wire setid=cmd_q[0] && cmd_q[3:1]==3'd7;
 always @(posedge ck or negedge rst)
  if(!rst)begin sid_q<=0;sid_ok<=0;end
  else if(setid)begin sid_q<=cmd_q[7:4];sid_ok<=1;end
 wire go=cmd_q[0] && sid_ok && (cmd_q[115:112]==sid_q || cmd_q[115:112]==4'hf) && cmd_q[3:1]!=3'd7;
 wire[519:0]dd_q=chd_a[519:0];
 reg rp_arm;reg[9:0]rp_base;reg[2:0]rp_k;
 wire c_rpa=go && cmd_q[3:1]==0 && cmd_q[5:4]==1;
 wire rp_w=rp_arm && dd_q[519] && dd_q[518];
 wire rp_bk=rp_k[0];
 wire rp_bad=(c_rpa && rp_arm) || (rp_w && dd_q[514:512]!=rp_k) || (rp_w && tw_we_a);
 always @(posedge ck or negedge rst)
  if(!rst)begin rp_arm<=0;rp_base<=0;rp_k<=0;end
  else if(c_rpa)begin rp_arm<=1;rp_base<=cmd_q[15:6];rp_k<=0;end
  else if(rp_w)begin rp_k<=rp_k+3'd1;if(rp_k==7)rp_arm<=0;end
 // ---- write select: product of chd_q[519] & chd_q[518], early
 //  p2 = the product two cycles before it is used (PRE >= 2), p1 = one cycle before (PRE == 1)
 wire p1=ce[519] & ce[518];                          // PRE == 1: ce is one cycle early
 wire p2;                                            // PRE >= 2
 generate if (PRE > 2) begin : g_pch
  wire[1:0]pe;
  qfd_s8k_la_dly #(.W(2),.D(PRE-2)) u_pe(.ck(ck),.d(ce[519:518]),.q(pe));
  assign p2=pe[1] & pe[0];
 end else begin : g_pin
  assign p2=ce[519] & ce[518];
 end endgenerate
 wire[NW-1:0]wk;
 wire k7=rp_k==3'd7;
 generate for(genvar g=0;g<(NW+23)/24;g=g+1)begin:g_wgrp
  localparam integer GN=(NW-g*24<24)?NW-g*24:24;
  (* keep_hierarchy = "yes" *) qfd_s8k_la_wgrp #(.N(GN),.REG_P(PRE>=2)) u_g(.ck(ck),.rst_n(rst_n),.c_rpa(c_rpa),.w_m(rp_w),.k7(k7),.arm_m(rp_arm),
   .p1(p1),.p2(p2),.w(wk[g*24+:GN]));
 end endgenerate
 wire[23:0]rp_addr={12'd0,1'b1,rp_bk,rp_base+{8'd0,rp_k[2:1]}};
 generate for(genvar i=0;i<1024;i=i+1)begin:g_vd
  assign vtw_data[i]=wk[i/12] ? rp_data[i] : tw_data_a[i];
 end
 for(genvar i=0;i<24;i=i+1)begin:g_va
  assign vtw_addr[i]=wk[86+i/12] ? rp_addr[i] : tw_addr_a[i];
 end endgenerate
 assign vtw_we=tw_we_a || wk[88];
 assign vtw_kind=wk[88] ? 2'd1 : tw_kind_a;
 assign ctl_cmd={cmd_q[115:1],cmd_q[0] && !c_rpa};
 assign ctl_chd={chd_a[1037:520],chd_a[519] && !rp_w,chd_a[518:0]};
 assign fault=rp_bad;
endmodule
`default_nettype wire
