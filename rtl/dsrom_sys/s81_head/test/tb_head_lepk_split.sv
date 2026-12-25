`timescale 1ns/1ps
`default_nettype none
// tb_head_lepk_split: tb_head_lepk_stages of the HEAD W14a source set (same stimulus, peers, reference core, transaction
// compare and PASS rules) with (1) the DUT replaced by the real split pieces (tb_head_lepk_split_dut below) and (2) an
// added assertions: minimum A<->B pair release gap >= GAP_MIN_DUT (default 4, the W14a value); hoisted u_c0 equal to a
// COL0_DUT-stage delay every cycle.  Defines before the base
// bench (KRX_DUT = hub native KRX etc.) keep their meaning; module-level defaults of the base bench still apply.
// DIE-HEAD-84 11-07: transaction bench for the opt-in hd_lep0N leg stages (ot_s81hd_lep0N_core KS / PIN / POUT / PLW).
// Two cores with the real lane content (PAIR=0: lnland + safe8 coll lane per lane) run the same stimulus:
//   ref = all stages 0 (the built netlist), dut = the stage counts `KTX_DUT / `KRX_DUT / `TXI_DUT / `PIN_DUT / `POUT_DUT / `PLW_DUT
//   (+ `COL0_DUT, and `RXH_DUT = HEAD-PLAN-R4 NF15f RX head rank, `KCRED_DUT = K-link credit depth of both ends).
// LEPK_RTT lines (always printed): the MEASURED K-link credit round trip per lane at the u_lep boundary, from the credit
// pulses themselves (credits return in order): TX = min(credit j back - beat j out) + min(beat j+D out - credit j back),
// RX = min(credit j out - beat j in) + min(beat j+D in - credit j out); the second term is the turnaround only while the
// sender is credit-bound (bound=1), else the loop is an upper bound.  Full lane rate needs D >= the loop.
// Each coll lane talks to a peer e-lane whose core side echoes every received word back (credit-correct: 12 lane
// credits, a 16-deep echo FIFO, li_r per freed slot), so a ring beat goes ro -> TX FIFO -> K link -> lane -> peer ->
// echo -> lane -> K link -> RX pair release -> ri.  MU windows (pair A / pair B / landing) exercise lanes 2 / 3, the
// tag path (mu_c -> mu_rt) and the landing notification lw_o.
// PASS = the ri beat sequence, the mu_rt sequence and the lw_o sequence of dut equal ref (order and value, not time),
// both see the expected beat count, neither raises fault_o0.  Latency / drain differences are printed (declared cycles).
module tb_peer_echo(input wire ck, rs, input wire[511:0] dut_tx, output wire[513:0] dut_rx);
  wire [511:0] ptx; wire elo_r, eli_v; wire [552:0] eli_d; wire [2:0] pf;
  reg elo_v; reg [552:0] elo_d; reg eli_r;
  dsfd_coll_lane_e_safe8_ntf #(.CORE_CRED(12)) u_e(.ck(ck), .rs(rs), .chb(1'b1), .rx({1'b0, 1'b1, dut_tx, 1'b1}), .tx(ptx),
    .lo_v(elo_v), .lo_r(elo_r), .lo_d(elo_d), .li_v(eli_v), .li_r(eli_r), .li_d(eli_d), .flt(pf));
  assign dut_rx = {1'b1, 1'b0, ptx};                    // {live, fault, data}
  reg [552:0] q [0:15]; reg [4:0] n; reg [3:0] wp, rp; reg [4:0] cr;
  wire go = n != 0 && cr != 0;
  always @(posedge ck or negedge rs)
    if (!rs) begin n <= 0; wp <= 0; rp <= 0; cr <= 5'd12; elo_v <= 0; eli_r <= 0; end
    else begin
      if (eli_v) begin q[wp] <= eli_d; wp <= wp + 1'b1; end
      elo_v <= go; eli_r <= go;
      if (go) begin elo_d <= q[rp]; rp <= rp + 1'b1; end
      n <= n + (eli_v ? 5'd1 : 5'd0) - (go ? 5'd1 : 5'd0);
      cr <= cr + (elo_r ? 5'd1 : 5'd0) - (go ? 5'd1 : 5'd0);
      if (eli_v && n == 16) $fatal(1, "peer echo FIFO overflow (credit protocol broken)");
    end
endmodule

`ifndef KTX_DUT
`define KTX_DUT 16'h0000
`endif
`ifndef KRX_DUT
`define KRX_DUT 16'h1331
`endif
`ifndef TXI_DUT
`define TXI_DUT 16'h1331
`endif
`ifndef PIN_DUT
`define PIN_DUT 3
`endif
`ifndef POUT_DUT
`define POUT_DUT 3
`endif
`ifndef PLW_DUT
`define PLW_DUT 3
`endif
`ifndef COL0_DUT
`define COL0_DUT 0
`endif
`ifndef RXH_DUT
`define RXH_DUT 0
`endif
`ifndef KCRED_DUT
`define KCRED_DUT 12
`endif
// FABLE-CBC-HEAD-0130 row 5: K-link credit-return stage counts (default = KTX_DUT)
`ifndef KTR_DUT
`define KTR_DUT `KTX_DUT
`endif
// RST-FAN-1 11-20: the core reset fan (RFAN levels + maps) and u_lep's mapped reset tree (RTG ...); 0 = off.
`ifndef RFAN_DUT
`define RFAN_DUT 0
`endif
`ifndef RFN1_DUT
`define RFN1_DUT 1
`endif
`ifndef RFN2_DUT
`define RFN2_DUT 1
`endif
`ifndef RFMX_DUT
`define RFMX_DUT 0
`endif
`ifndef RFPL_DUT
`define RFPL_DUT 1024'd0
`endif
`ifndef RFPM_DUT
`define RFPM_DUT 512'd0
`endif
`ifndef RFN3_DUT
`define RFN3_DUT 1
`endif
`ifndef RFPQ_DUT
`define RFPQ_DUT 512'd0
`endif
`ifndef RTG_DUT
`define RTG_DUT 0
`endif
`ifndef RTR_DUT
`define RTR_DUT 1
`endif
`ifndef RTGS_DUT
`define RTGS_DUT 1024'd0
`endif
`ifndef RTRM_DUT
`define RTRM_DUT 256'd0
`endif
// ---------------------------------------------------------------------------------------------------------------------
// LEP0N-EAST-SPLIT-1: the DUT as the REAL split pieces, wired as the partition wrappers wire them.
//   u_core  hub (OT_LEPK_SPLIT_HOIST: ot_s81hd_lep0N_noidx_hubx; else ot_s81hd_lep0N_noidx_hubc with its own COL0)
//   u_c0    hoisted coll0 stages (OT_LEPK_SPLIT_HOIST only)
//   u_io    controller-facing stage banks            u_rg0 / u_rg3  East regions (reset leaves from the hub)
//   u_rg1 / u_rg2  West regions (local reset fan; W_KR_DUT = KR = RA)
// Die bus ranks between the hub and a region (face stations and seam ranks) are modelled as reset-less delay lines:
// SEAM12 = ranks per direction on lanes 1, 2 (h2r / r2h); SEAM03 on lanes 0, 3 (h2r / r2h / rs); SEAM_C3 on pair 3's
// coll pair; SEAM_C0I / SEAM_C0O on pair 0's coll legs (0 when coll0 is hoisted into the ring piece).
// Die-effective per lane: KRX = native KR + SEAM, TXI = native TXI + SEAM.
`ifndef W_KR_DUT
`define W_KR_DUT 4
`endif
`ifndef SEAM12
`define SEAM12 2
`endif
`ifndef SEAM03
`define SEAM03 0
`endif
`ifndef SEAM_C3
`define SEAM_C3 0
`endif
`ifndef SEAM_C0I
`define SEAM_C0I 0
`endif
`ifndef SEAM_C0O
`define SEAM_C0O 0
`endif
`ifndef RXA_DUT
`define RXA_DUT 16'h0440
`endif
// HEAD-PDN 12-05: per-bus seam ranks (a plan that seats relay stations per cut lane is not symmetric in h2r / r2h /
// rs).  Each defaults to the lumped SEAM12 / SEAM03 value, so the existing cases are unchanged.
`ifndef SEAM_H2R0
`define SEAM_H2R0 `SEAM03
`endif
`ifndef SEAM_H2R1
`define SEAM_H2R1 `SEAM12
`endif
`ifndef SEAM_H2R2
`define SEAM_H2R2 `SEAM12
`endif
`ifndef SEAM_H2R3
`define SEAM_H2R3 `SEAM03
`endif
`ifndef SEAM_R2H0
`define SEAM_R2H0 `SEAM03
`endif
`ifndef SEAM_R2H1
`define SEAM_R2H1 `SEAM12
`endif
`ifndef SEAM_R2H2
`define SEAM_R2H2 `SEAM12
`endif
`ifndef SEAM_R2H3
`define SEAM_R2H3 `SEAM03
`endif
`ifndef SEAM_RS0
`define SEAM_RS0 `SEAM03
`endif
`ifndef SEAM_RS3
`define SEAM_RS3 `SEAM03
`endif
module tb_split_dly #(parameter integer W=1, parameter integer N=0)(input wire ck, input wire[W-1:0]d, output wire[W-1:0]q);
  generate if (N == 0) begin : g_0 assign q = d; end else begin : g_n
    reg [W-1:0] s [0:N-1]; integer j;
    initial for (j = 0; j < N; j = j + 1) s[j] = '0;
    always @(posedge ck) begin s[0] <= d; for (j = 1; j < N; j = j + 1) s[j] <= s[j-1]; end
    assign q = s[N-1];
  end endgenerate
endmodule

module tb_head_lepk_split_dut(
  input wire ck, rst_n,
  input wire [513:0] coll_i0, coll_i1, coll_i2, coll_i3,
  output wire [511:0] coll_o0, coll_o1, coll_o2, coll_o3,
  input wire [1103:0] lepk_i0, output wire [1103:0] lepk_o0,
  input wire lepf_i0, input wire [44:0] unit_i0,
  output wire [31:0] ctrl_o0, output wire fault_o0, output wire [10:0] lw_o);
  localparam integer PIN = `PIN_DUT, POUT = `POUT_DUT, KCRED = `KCRED_DUT, WKR = `W_KR_DUT;
  wire [PIN+POUT-1:0] io_rs; wire [1149:0] pin_x; wire [1136:0] pout_x;
  wire [573:0] h2r_h [0:3], h2r_r [0:3]; wire [557:0] r2h_h [0:3], r2h_r [0:3];
  wire [122:0] rs0_h, rs0_r, rs3_h, rs3_r;
  wire [513:0] c0i, c0i_r; wire [511:0] c0o, c0o_r;
  wire [513:0] c3i_r; wire [511:0] c3o_r;
  genvar l;
  generate for (l = 0; l < 4; l = l + 1) begin : g_seam
    tb_split_dly #(.W(574), .N(l == 0 ? `SEAM_H2R0 : l == 1 ? `SEAM_H2R1 : l == 2 ? `SEAM_H2R2 : `SEAM_H2R3))
      u_h2r(.ck(ck), .d(h2r_h[l]), .q(h2r_r[l]));
    tb_split_dly #(.W(558), .N(l == 0 ? `SEAM_R2H0 : l == 1 ? `SEAM_R2H1 : l == 2 ? `SEAM_R2H2 : `SEAM_R2H3))
      u_r2h(.ck(ck), .d(r2h_r[l]), .q(r2h_h[l]));
  end endgenerate
  tb_split_dly #(.W(123), .N(`SEAM_RS0)) u_rs0d(.ck(ck), .d(rs0_h), .q(rs0_r));
  tb_split_dly #(.W(123), .N(`SEAM_RS3)) u_rs3d(.ck(ck), .d(rs3_h), .q(rs3_r));
  tb_split_dly #(.W(514), .N(`SEAM_C3)) u_c3i(.ck(ck), .d(coll_i3), .q(c3i_r));
  tb_split_dly #(.W(512), .N(`SEAM_C3)) u_c3o(.ck(ck), .d(c3o_r), .q(coll_o3));
`ifdef OT_LEPK_SPLIT_HOIST
  ot_s81hd_lep0N_noidx_hubx #(
`else
  ot_s81hd_lep0N_noidx_hubc #(.COL0(`COL0_DUT),
`endif
    .RXA(`RXA_DUT), .CH_B(4'b1111), .PAIR(1), .KTX(`KTX_DUT), .KRX(`KRX_DUT), .TXI(`TXI_DUT), .KTR(`KTR_DUT),
    .PIN(PIN), .POUT(POUT), .PLW(`PLW_DUT), .RXH(`RXH_DUT), .KCRED(KCRED),
    .RFAN(`RFAN_DUT), .RFN1(`RFN1_DUT), .RFN2(`RFN2_DUT), .RFMX(`RFMX_DUT), .RFPL(`RFPL_DUT), .RFPM(`RFPM_DUT),
    .RFN3(`RFN3_DUT), .RFPQ(`RFPQ_DUT), .RTG(`RTG_DUT), .RTR(`RTR_DUT), .RTGS(`RTGS_DUT), .RTRM(`RTRM_DUT)) u_core(
    .ck(ck), .rst_n(rst_n), .lw_o(lw_o), .io_rs(io_rs), .pin_x(pin_x), .pout_x(pout_x),
`ifndef OT_LEPK_SPLIT_HOIST
    .coll_i0(coll_i0), .coll_o0(coll_o0), .c0i_x(c0i), .c0o_x(c0o_r),
`endif
    .h2r0(h2r_h[0]), .rs0(rs0_h), .r2h0(r2h_h[0]), .h2r1(h2r_h[1]), .r2h1(r2h_h[1]),
    .h2r2(h2r_h[2]), .r2h2(r2h_h[2]), .h2r3(h2r_h[3]), .rs3(rs3_h), .r2h3(r2h_h[3]));
`ifdef OT_LEPK_SPLIT_HOIST
  ot_s81hd_lep0N_c0 #(.COL0(`COL0_DUT), .RFAN(`RFAN_DUT)) u_c0(.ck(ck), .rst_n(rst_n),
    .coll_i(coll_i0), .coll_ix(c0i_r), .coll_ox(c0o), .coll_o(coll_o0));
`else
  tb_split_dly #(.W(514), .N(`SEAM_C0I)) u_c0id(.ck(ck), .d(c0i), .q(c0i_r));
  tb_split_dly #(.W(512), .N(`SEAM_C0O)) u_c0od(.ck(ck), .d(c0o), .q(c0o_r));
`endif
  ot_s81hd_lep0N_io #(.PIN(PIN), .POUT(POUT), .RV(1)) u_io(.ck(ck), .rst_n(rst_n), .rs(io_rs),
    .lepk_i0(lepk_i0), .unit_i0(unit_i0), .lepf_i0(lepf_i0), .lepk_o0(lepk_o0), .ctrl_o0(ctrl_o0), .fault_o0(fault_o0),
    .pin_x(pin_x), .pout_x(pout_x));
  ot_s81hd_lep0N_rgn #(.K(0), .CHB(1'b1), .KCRED(KCRED), .IDX_EN(0), .TXI(16'h2222), .RXH(1), .KT(1), .KQ(2), .KR(0), .RA(0), .RV(1))
    u_rg0(.ck(ck), .rst_n(rst_n), .coll_i(c0i_r), .coll_o(c0o), .h2r(h2r_r[0]), .rs(rs0_r), .r2h(r2h_r[0]));
  ot_s81hd_lep0N_rgnl #(.K(1), .CHB(1'b1), .KCRED(KCRED), .IDX_EN(0), .TXI(16'h2222), .RXH(1), .KT(1), .KQ(1), .KR(WKR), .RA(WKR), .RV(1))
    u_rg1(.ck(ck), .rst_n(rst_n), .coll_i(coll_i1), .coll_o(coll_o1), .h2r(h2r_r[1]), .r2h(r2h_r[1]));
  ot_s81hd_lep0N_rgnl #(.K(2), .CHB(1'b1), .KCRED(KCRED), .IDX_EN(0), .TXI(16'h2222), .RXH(1), .KT(1), .KQ(1), .KR(WKR), .RA(WKR), .RV(1))
    u_rg2(.ck(ck), .rst_n(rst_n), .coll_i(coll_i2), .coll_o(coll_o2), .h2r(h2r_r[2]), .r2h(r2h_r[2]));
  ot_s81hd_lep0N_rgn #(.K(3), .CHB(1'b1), .KCRED(KCRED), .IDX_EN(0), .TXI(16'h2222), .RXH(1), .KT(1), .KQ(3), .KR(2), .RA(0), .RV(1))
    u_rg3(.ck(ck), .rst_n(rst_n), .coll_i(c3i_r), .coll_o(c3o_r), .h2r(h2r_r[3]), .rs(rs3_r), .r2h(r2h_r[3]));
`ifdef OT_S81HD_LEPK_MUT_VDEPTH
  defparam u_rg2.g_txf.MUTV = 1;                       // the existing mutation, same place: lane 2 lo_v one edge after lo_d
`endif
  wire [3:0] kv_w = {u_rg3.kv, u_rg2.kv, u_rg1.kv, u_rg0.kv};
  wire [3:0] kr_w = {u_rg3.kr, u_rg2.kr, u_rg1.kr, u_rg0.kr};
  // Hoisted coll0 cycle check (observer only): u_c0 must be exactly COL0_DUT registers on both legs, every bit, every
  // cycle (the transaction compare and the release gap tolerate 1 or 2 extra stages, so they cannot see them).
  integer c0lat_err = 0;
`ifdef OT_LEPK_SPLIT_HOIST
  reg [513:0] eci [0:`COL0_DUT-1]; reg [511:0] eco [0:`COL0_DUT-1]; integer c0n = 0, c0j;
  initial for (c0j = 0; c0j < `COL0_DUT; c0j = c0j + 1) begin eci[c0j] = '0; eco[c0j] = '0; end
  always @(posedge ck) begin
    eci[0] <= coll_i0; eco[0] <= c0o;
    for (c0j = 1; c0j < `COL0_DUT; c0j = c0j + 1) begin eci[c0j] <= eci[c0j-1]; eco[c0j] <= eco[c0j-1]; end
    if (rst_n && c0n < 32) c0n <= c0n + 1;
    if (c0n >= 32 && (c0i_r !== eci[`COL0_DUT-1] || coll_o0 !== eco[`COL0_DUT-1])) begin
      if (c0lat_err == 0) $display("FAIL hoisted coll0 differs from a %0d-stage delay: in=%0d out=%0d", `COL0_DUT,
        c0i_r !== eci[`COL0_DUT-1], coll_o0 !== eco[`COL0_DUT-1]);
      c0lat_err <= c0lat_err + 1;
    end
  end
`endif
endmodule

module tb_head_lepk_split;
`ifdef OT_LEPK_STATUS
  // HEAD-HL8 12-05: landing status collectors of the three split pieces, generated from the published wrappers
  // (tools/s81_head/head_lep_status_tb.py): per-leaf root depth, AND of delayed leaf readies, sticky fault.
  wire st_done; integer st_err;
  tb_lepk_status_check u_status(.ck(ck), .done(st_done), .errors(st_err));
`endif
`ifndef GAP_MIN_DUT
`define GAP_MIN_DUT 4
`endif
  reg ck = 0; always #1 ck = ~ck;
  reg rs = 0;
  reg [1103:0] ro; reg [44:0] unit; reg lepf;
  wire [1103:0] ri_r, ri_d; wire [31:0] rt_r, rt_d; wire f_r, f_d; wire [10:0] lw_r, lw_d;
  wire [511:0] co_r [0:3]; wire [513:0] ci_r [0:3]; wire [511:0] co_d [0:3]; wire [513:0] ci_d [0:3];
  ot_s81hd_lep0N_noidx_core #(.CH_B(4'b1111), .PAIR(0)) u_ref(.ck(ck), .rst_n(rs),
    .coll_i0(ci_r[0]), .coll_i1(ci_r[1]), .coll_i2(ci_r[2]), .coll_i3(ci_r[3]),
    .coll_o0(co_r[0]), .coll_o1(co_r[1]), .coll_o2(co_r[2]), .coll_o3(co_r[3]),
    .lepk_i0(ro), .lepk_o0(ri_r), .lepf_i0(lepf), .unit_i0(unit), .ctrl_o0(rt_r), .fault_o0(f_r), .lw_o(lw_r));
  tb_head_lepk_split_dut u_dut(
    .ck(ck), .rst_n(rs),
    .coll_i0(ci_d[0]), .coll_i1(ci_d[1]), .coll_i2(ci_d[2]), .coll_i3(ci_d[3]),
    .coll_o0(co_d[0]), .coll_o1(co_d[1]), .coll_o2(co_d[2]), .coll_o3(co_d[3]),
    .lepk_i0(ro), .lepk_o0(ri_d), .lepf_i0(lepf), .unit_i0(unit), .ctrl_o0(rt_d), .fault_o0(f_d), .lw_o(lw_d));
  genvar g;
  generate for (g = 0; g < 4; g = g + 1) begin : g_peer
    tb_peer_echo u_pr(.ck(ck), .rs(rs), .dut_tx(co_r[g]), .dut_rx(ci_r[g]));
    tb_peer_echo u_pd(.ck(ck), .rs(rs), .dut_tx(co_d[g]), .dut_rx(ci_d[g]));
  end endgenerate
  // ------------------------------------------------------------------ captured transaction streams
  localparam integer MAXE = 8192;
  reg [1103:0] ev_ri_r [0:MAXE-1]; reg [1103:0] ev_ri_d [0:MAXE-1];
  reg [31:0] ev_rt_r [0:MAXE-1]; reg [31:0] ev_rt_d [0:MAXE-1];
  reg [10:0] ev_lw_r [0:MAXE-1]; reg [10:0] ev_lw_d [0:MAXE-1];
  integer n_ri_r = 0, n_ri_d = 0, n_rt_r = 0, n_rt_d = 0, n_lw_r = 0, n_lw_d = 0;
  integer first_r = -1, first_d = -1, last_r = -1, last_d = -1, cyc = 0;
  always @(posedge ck) begin
    cyc <= cyc + 1;
    if (rs) begin
      if (ri_r != 0) begin ev_ri_r[n_ri_r] <= ri_r; n_ri_r <= n_ri_r + 1; if (first_r < 0) first_r <= cyc; last_r <= cyc; end
      if (ri_d != 0) begin ev_ri_d[n_ri_d] <= ri_d; n_ri_d <= n_ri_d + 1; if (first_d < 0) first_d <= cyc; last_d <= cyc; end
      if (rt_r[31]) begin ev_rt_r[n_rt_r] <= rt_r; n_rt_r <= n_rt_r + 1; end
      if (rt_d[31]) begin ev_rt_d[n_rt_d] <= rt_d; n_rt_d <= n_rt_d + 1; end
      if (lw_r[0]) begin ev_lw_r[n_lw_r] <= lw_r; n_lw_r <= n_lw_r + 1; end
      if (lw_d[0]) begin ev_lw_d[n_lw_d] <= lw_d; n_lw_d <= n_lw_d + 1; end
    end
  end
  // ------------------------------------------------------------------ RST-FAN-1 release edges
  // every core reset leaf (rfan_all / rfan_any: the fan leaves, or rst_n itself at RFAN 0) and every u_lep rr bit must
  // release on ONE edge: core leaves RFAN edges after rs, u_lep rr 3 more (its own tree3 / tree3m); ref: 0 and 3.
  integer rs_c = -1, cl_r = -1, cl_d = -1, rr_r = -1, rr_d = -1, rf_err = 0;
  always @(posedge ck) begin
    if (rs && rs_c < 0) rs_c <= cyc;
    if (u_ref.u.rfan_all && cl_r < 0) cl_r <= cyc;
    if (u_dut.u_core.u.rfan_all && cl_d < 0) cl_d <= cyc;
    if ((&u_ref.u.u_lep.u.rr) && rr_r < 0) rr_r <= cyc;
    if ((&u_dut.u_core.u.u_lep.u.rr) && rr_d < 0) rr_d <= cyc;
    if (u_dut.u_core.u.rfan_all != u_dut.u_core.u.rfan_any || u_ref.u.rfan_all != u_ref.u.rfan_any ||
        (&u_dut.u_core.u.u_lep.u.rr) != (|u_dut.u_core.u.u_lep.u.rr) || (&u_ref.u.u_lep.u.rr) != (|u_ref.u.u_lep.u.rr)) begin
      if (rf_err < 5) $display("FAIL reset leaves not uniform at cyc %0d", cyc); rf_err <= rf_err + 1;
    end
  end
  // ------------------------------------------------------------------ first-fault trace (which collector term, when)
  integer phase = 0; reg ftr_r = 0, ftr_d = 0;
`define LEPK_FT(T, P) \
  $display("LEPK_FAULT %s cyc=%0d phase=%0d ovf=%b perr=%b herr=%b slq=%b lfq=%b lfbq=%b mferr=%b(terr=%b mcol=%b mlf=%b) ie=%b merr=%b", T, cyc, phase, \
    P.ovf, P.perr, P.herr, P.slq, P.lfq, P.lfbq, P.mferr, P.terr, P.mcol_w, P.ml_f, P.ie, P.merr)
  always @(posedge ck) begin
    if (rs && !ftr_r && u_ref.u.u_lep.u.fault) begin ftr_r <= 1; `LEPK_FT("ref", u_ref.u.u_lep.u); end
    if (rs && !ftr_d && u_dut.u_core.u.u_lep.u.fault) begin ftr_d <= 1; `LEPK_FT("dut", u_dut.u_core.u.u_lep.u); end
  end
  // the collector registers its terms one cycle late: show the terms on the cycle before too
  always @(posedge ck) if (rs && !ftr_r && !u_ref.u.u_lep.u.fault && ((|u_ref.u.u_lep.u.ovf) || u_ref.u.u_lep.u.perr ||
      u_ref.u.u_lep.u.herr || u_ref.u.u_lep.u.slq || (|u_ref.u.u_lep.u.lfq) || (|u_ref.u.u_lep.u.lfbq) || u_ref.u.u_lep.u.mferr ||
      u_ref.u.u_lep.u.ie || u_ref.u.u_lep.u.merr)) `LEPK_FT("ref-pre", u_ref.u.u_lep.u);

  // HEAD-PLAN-R4 11-17 (FABLE-PLAN-HEAD-NF15F 1): measured K-link credit round trip per lane (see header).
  localparam integer RQ = 8192;
  integer q_s [0:3][0:RQ-1]; integer q_r [0:3][0:RQ-1]; integer q_a [0:3][0:RQ-1]; integer q_c [0:3][0:RQ-1];
  integer n_s [0:3]; integer n_r [0:3]; integer n_a [0:3]; integer n_c [0:3];
  initial for (int l = 0; l < 4; l++) begin n_s[l] = 0; n_r[l] = 0; n_a[l] = 0; n_c[l] = 0; end
  always @(posedge ck) if (rs) for (int l = 0; l < 4; l++) begin
    if (u_dut.kv_w[l]  && n_s[l] < RQ) begin q_s[l][n_s[l]] = cyc; n_s[l] = n_s[l] + 1; end
    if (u_dut.kr_w[l]  && n_r[l] < RQ) begin q_r[l][n_r[l]] = cyc; n_r[l] = n_r[l] + 1; end
    if (u_dut.u_core.u.kiv[l] && n_a[l] < RQ) begin q_a[l][n_a[l]] = cyc; n_a[l] = n_a[l] + 1; end
    if (u_dut.u_core.u.kir[l] && n_c[l] < RQ) begin q_c[l][n_c[l]] = cyc; n_c[l] = n_c[l] + 1; end
  end
  task automatic rtt_report;
    integer l, j, a, b, D;
    begin
      D = `KCRED_DUT;
      for (l = 0; l < 4; l = l + 1) begin
        a = 1 << 30; b = 1 << 30;
        for (j = 0; j < n_s[l] && j < n_r[l]; j = j + 1) if (q_r[l][j] - q_s[l][j] < a) a = q_r[l][j] - q_s[l][j];
        for (j = 0; j + D < n_s[l] && j < n_r[l]; j = j + 1) if (q_s[l][j + D] - q_r[l][j] < b) b = q_s[l][j + D] - q_r[l][j];
        $display("LEPK_RTT lane%0d TX beats=%0d credits=%0d out->back=%0d back->out=%0d loop=%0d bound=%0d D=%0d rate=%0.3f",
          l, n_s[l], n_r[l], a, b, a + b, b <= 2, D, (a + b) > 0 ? 1.0 * D / (a + b) : 0.0);
        a = 1 << 30; b = 1 << 30;
        for (j = 0; j < n_a[l] && j < n_c[l]; j = j + 1) if (q_c[l][j] - q_a[l][j] < a) a = q_c[l][j] - q_a[l][j];
        for (j = 0; j + D < n_a[l] && j < n_c[l]; j = j + 1) if (q_a[l][j + D] - q_c[l][j] < b) b = q_a[l][j + D] - q_c[l][j];
        $display("LEPK_RTT lane%0d RX beats=%0d credits=%0d in->out=%0d out->in=%0d loop=%0d bound=%0d D=%0d rate=%0.3f",
          l, n_a[l], n_c[l], a, b, a + b, -1, D, (a + b) > 0 ? 1.0 * D / (a + b) : 0.0);
      end
    end
  endtask
  // DIE-HEAD-85: a hang (e.g. the replay wait never satisfied) is a FAIL with its phase, not a 50-min timeout
  always @(posedge ck) if (cyc > 60000) begin
    $display("LEPK_SPLIT FAIL hang at cyc=%0d phase=%0d ri ref=%0d dut=%0d lw ref=%0d dut=%0d landed=%0d", cyc, phase,
      n_ri_r, n_ri_d, n_lw_r, n_lw_d, landed);
    $display("LEPK_SPLIT c0 cycle check mismatches %0d", u_dut.c0lat_err);
    rtt_report; $fflush; $finish;
  end
  // ------------------------------------------------------------------ stimulus
  localparam integer TG = 1045, NB = 80;
  integer sent = 0, landed = 0, i, w, k, seed = 7;
  task automatic beat(input [2:0] kind);
    begin
      ro = '0;
      for (k = 0; k < 35; k = k + 1) ro[32*k +: 32] = $urandom(seed + sent * 37 + k);
      ro[0] = 1'b1; ro[3:1] = kind; ro[TG +: 33] = '0;   // unstamped (a window stamps its own tag)
      sent = sent + 1;
    end
  endtask
  task automatic idle(input integer c); begin ro = '0; unit[44:11] = '0; repeat (c) @(negedge ck); end endtask
  task automatic window(input ab, input land, input [9:0] user);
    begin
      ro = '0; unit[44:11] = {21'(sent), user, land, ab, 1'b1}; @(negedge ck);
      unit[44:11] = '0; idle(3);
      for (w = 0; w < NB; w = w + 1) begin
        beat((w % 2) ? 3'd2 : 3'd1); if (land) landed = landed + 1; @(negedge ck);
        ro = '0; if ($urandom(seed + w) % 3 == 0) @(negedge ck);
      end
      idle(4);
    end
  endtask
  // DIE-HEAD-85: back-to-back windows at the tightest legal spacing.  The next window's command enters on the SAME input
  // cycle as the previous window's last beat (the core accepts that: `!(rov && wn == 1)`), so a mu_c that skips or adds
  // input stages relative to ro (MUT_MUSKEW) opens the next window while beats of the previous one are still counted
  // (tag error -> fault) or misses the first beat; with matched stages ref and dut stamp the same tags.
  task automatic windows_b2b(input integer nw, input [9:0] user0);
    integer x;
    begin
      ro = '0; unit[44:11] = {21'(sent), user0, 1'b0, 1'b0, 1'b1}; @(negedge ck); unit[44:11] = '0;
      for (x = 0; x < nw; x = x + 1) begin
        for (w = 0; w < NB; w = w + 1) begin
          beat((w % 2) ? 3'd2 : 3'd1);
          if (w == NB - 1 && x < nw - 1) unit[44:11] = {21'(sent), 10'(user0 + 2 * (x + 1)), 1'b0, 1'b0, 1'b1};   // same pair: alternating pairs b2b releases both pairs in one cycle (perr collision, ref too)
          @(negedge ck); ro = '0; unit[44:11] = '0;
          if (w < NB - 1 && $urandom(seed + 11 * w + x) % 3 == 0) @(negedge ck);
        end
      end
      idle(4);
    end
  endtask
  // DIE-HEAD-85 (COORD 22:4x): release-gap assert.  A pair release (relp[0] pair A, relp[1] pair B) that follows the
  // other pair's last release must leave >= 1 idle cycle; both in one cycle is the collision perr.  The minimum A<->B
  // handoff gap of ref and dut is printed so the schedule margin of the declared leg cycles is visible.
  integer gl_r = -1, gl_d = -1, gp_r = -1, gp_d = -1, gmin_r = 1 << 30, gmin_d = 1 << 30, gcol_d = 0;
  always @(posedge ck) if (rs) begin
    if (u_ref.u.u_lep.u.relp == 2'b11) gmin_r <= -1;
    else if (u_ref.u.u_lep.u.relp != 2'b00) begin
      if (gp_r >= 0 && u_ref.u.u_lep.u.relp[1] != gp_r[0] && cyc - gl_r - 1 < gmin_r) gmin_r <= cyc - gl_r - 1;
      gp_r <= u_ref.u.u_lep.u.relp[1]; gl_r <= cyc; end
    if (u_dut.u_core.u.u_lep.u.relp == 2'b11) begin gmin_d <= -1; gcol_d <= gcol_d + 1; end
    else if (u_dut.u_core.u.u_lep.u.relp != 2'b00) begin
      if (gp_d >= 0 && u_dut.u_core.u.u_lep.u.relp[1] != gp_d[0] && cyc - gl_d - 1 < gmin_d) gmin_d <= cyc - gl_d - 1;
      gp_d <= u_dut.u_core.u.u_lep.u.relp[1]; gl_d <= cyc; end
  end
  integer err = 0, ri_exp;
  initial begin
    ro = '0; unit = '0; lepf = 0;
    repeat (40) @(negedge ck); rs = 1; phase = 0;
    repeat (3000) @(negedge ck);                       // link bring-up
    phase = 1;
    // phase 1: plain ring beats (pair A), bursts at about 1/2 rate
    for (i = 0; i < 400; i = i + 1) begin
      beat(3'd0); @(negedge ck); ro = '0; if (i % 2 == 0) @(negedge ck);
    end
    idle(200);
    phase = 2;
    // phase 2: MU windows on pair A and pair B (copy select), one landing window
    window(1'b0, 1'b0, 10'd3);
    window(1'b1, 1'b0, 10'd5);
    window(1'b1, 1'b0, 10'd9);
    window(1'b0, 1'b0, 10'd17);
    phase = 5; windows_b2b(4, 10'd7); phase = 2;
    window(1'b1, 1'b1, 10'd21);
    // replay only after every landed beat is in the landing store (lw_o notification per beat on both cores): the land
    // faults by design on a replay of an incomplete slot
    phase = 3; idle(20); wait (n_lw_r >= landed && n_lw_d >= landed); idle(20);
    unit[10:0] = {10'd21, 1'b1}; @(negedge ck); unit[10:0] = '0; idle(300);   // replay the landed window
    phase = 4;
    // phase 3: back-to-back burst (TX FIFO absorbs; lanes drain at link rate)
    for (i = 0; i < 300; i = i + 1) begin beat(3'd0); @(negedge ck); end
    idle(1);
    repeat (6000) @(negedge ck);
    ri_exp = sent - landed;
    $display("LEPK_SPLIT hoist=%0d W_KR=%0d seam12=%0d seam03=%0d c3=%0d c0i=%0d c0o=%0d RXA=%h gap_min=%0d",
`ifdef OT_LEPK_SPLIT_HOIST
      1,
`else
      0,
`endif
      `W_KR_DUT, `SEAM12, `SEAM03, `SEAM_C3, `SEAM_C0I, `SEAM_C0O, 16'(`RXA_DUT), `GAP_MIN_DUT);
    $display("LEPK_SPLIT COL0=%0d RXH=%0d KCRED=%0d KTR=%h", `COL0_DUT, `RXH_DUT, `KCRED_DUT, 16'(`KTR_DUT));
    rtt_report;
    $display("LEPK_SPLIT release gap A<->B min ref=%0d dut=%0d (collisions dut %0d)", gmin_r, gmin_d, gcol_d);
    $display("LEPK_SPLIT RFAN=%0d RTG=%0d release (edges after rs): core ref %0d dut %0d, u_lep rr ref %0d dut %0d",
      `RFAN_DUT, `RTG_DUT, cl_r - rs_c, cl_d - rs_c, rr_r - rs_c, rr_d - rs_c);
    if (rf_err != 0 || cl_r - rs_c != 0 || cl_d - rs_c != `RFAN_DUT || rr_r - rs_c != 3 || rr_d - rs_c != `RFAN_DUT + 3) begin
      $display("FAIL reset release edges (expect core 0 / %0d, rr 3 / %0d, uniform)", `RFAN_DUT, `RFAN_DUT + 3); err = err + 1; end
    if (gmin_d < `GAP_MIN_DUT || (gmin_d == (1 << 30) && gmin_r != (1 << 30))) begin
      $display("FAIL release gap: dut A<->B min %0d < required %0d", gmin_d, `GAP_MIN_DUT); err = err + 1; end
    if (gcol_d != 0) begin $display("FAIL release gap: %0d dut cycles release both pairs", gcol_d); err = err + 1; end
    $display("LEPK_SPLIT KTX=%h KRX=%h TXI=%h PIN=%0d POUT=%0d PLW=%0d sent=%0d landed=%0d ri ref=%0d dut=%0d rt ref=%0d dut=%0d lw ref=%0d dut=%0d",
      16'(`KTX_DUT), 16'(`KRX_DUT), 16'(`TXI_DUT), `PIN_DUT, `POUT_DUT, `PLW_DUT, sent, landed, n_ri_r, n_ri_d, n_rt_r, n_rt_d, n_lw_r, n_lw_d);
    $display("LEPK_SPLIT first ri ref=%0d dut=%0d (+%0d)  last ri ref=%0d dut=%0d (+%0d)", first_r, first_d, first_d - first_r,
      last_r, last_d, last_d - last_r);
    $display("LEPK_SPLIT info: ref ri beats %0d, ring beats sent %0d (landed %0d, replayed on ri)", n_ri_r, sent, landed);
    if (n_ri_r < sent - landed) begin $display("FAIL ref lost beats: ri %0d < %0d", n_ri_r, sent - landed); err = err + 1; end
    if (n_ri_d != n_ri_r) begin $display("FAIL ri count dut %0d ref %0d", n_ri_d, n_ri_r); err = err + 1; end
    if (n_rt_d != n_rt_r) begin $display("FAIL mu_rt count dut %0d ref %0d", n_rt_d, n_rt_r); err = err + 1; end
    if (n_lw_d != n_lw_r) begin $display("FAIL lw count dut %0d ref %0d", n_lw_d, n_lw_r); err = err + 1; end
    if (n_rt_r == 0 || n_lw_r == 0) begin $display("FAIL bench did not exercise mu_rt (%0d) / lw (%0d)", n_rt_r, n_lw_r); err = err + 1; end
    for (i = 0; i < n_ri_r && i < n_ri_d; i = i + 1)
      if (ev_ri_r[i] !== ev_ri_d[i]) begin if (err < 20) $display("FAIL ri beat %0d differs", i); err = err + 1; end
    for (i = 0; i < n_rt_r && i < n_rt_d; i = i + 1)
      if (ev_rt_r[i] !== ev_rt_d[i]) begin if (err < 20) $display("FAIL mu_rt %0d differs %h %h", i, ev_rt_r[i], ev_rt_d[i]); err = err + 1; end
    for (i = 0; i < n_lw_r && i < n_lw_d; i = i + 1)
      if (ev_lw_r[i] !== ev_lw_d[i]) begin if (err < 20) $display("FAIL lw %0d differs", i); err = err + 1; end
    $display("LEPK_SPLIT c0 cycle check mismatches %0d", u_dut.c0lat_err);
    if (u_dut.c0lat_err != 0) begin $display("FAIL c0 cycle check"); err = err + 1; end
    if (f_r || f_d) begin $display("FAIL fault ref=%0d dut=%0d", f_r, f_d); err = err + 1; end
`ifdef OT_LEPK_STATUS
    wait (st_done === 1'b1);
    if (st_err != 0) begin $display("FAIL landing status collectors errors=%0d", st_err); err = err + st_err; end
`endif
    if (err == 0) $display("LEPK_SPLIT PASS");
    else $display("LEPK_SPLIT FAIL errors=%0d", err);
    $finish;
  end
`ifdef LEPK_DBG
  // DIE-HEAD-85 debug: which perr condition fires first in the dut (relp collision, full RX FIFO, pair parity)
  reg dbg_done = 0;
  always @(posedge ck) if (rs && !dbg_done && (u_dut.u_core.u.u_lep.u.relp == 2'b11 || |u_dut.u_core.u.u_lep.u.rxf ||
      (u_dut.u_core.u.u_lep.u.rel && u_dut.u_core.u.u_lep.u.h0[552] != u_dut.u_core.u.u_lep.u.h1[552]))) begin
    dbg_done <= 1;
    $display("LEPK_DBG cyc=%0d phase=%0d relp=%b rxf=%b rne=%b h0p=%b h1p=%b", cyc, phase, u_dut.u_core.u.u_lep.u.relp,
      u_dut.u_core.u.u_lep.u.rxf, u_dut.u_core.u.u_lep.u.rne, u_dut.u_core.u.u_lep.u.h0[552], u_dut.u_core.u.u_lep.u.h1[552]);
  end
  integer dbg_n = 0;
  always @(posedge ck) if (rs && dbg_n < 400 && cyc > 4700 && cyc < 4870) begin dbg_n <= dbg_n + 1;
    $display("LEPK_TR cyc=%0d rne_dut=%b rne_ref=%b", cyc, u_dut.u_core.u.u_lep.u.rne, u_ref.u.u_lep.u.rne); end
`endif
endmodule
`default_nettype wire
