`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81U-1 / S81U-GUNIT2 (2026-10-17): dsdv_gunit -- the S81-DV G-unit (column 3, 680 x 4035 um): SIX stacked hardened
// leaves and their abutted wiring, nothing else.
//
//   N face  s_3N rung (vi_n / vo_n)
//   L5  dsdv_gunit_l5  exact HC tail (sigmoid, exp, Sinkhorn on the ICG-gated stream clock) + coefficient CTL rows
//   L4  dsdv_gunit_l4  HC finish: golden tree above the slice roots, rsqrt, 24 mixes, tail launch
//   L0  dsdv_gunit_l0  HP root store, windows, HC job hand-over, group stream
//   L2  dsdv_gunit_l2  ot_dsdv_vstop (tap + sink SC 5 / HP 7, CTL inject), cw / sid / fault (E face)
//   L1  dsdv_gunit_l1  router: score store, bias, top-6 select, ids CTL row, merge of the weight rows
//   L3  dsdv_gunit_l3  routing weights (ot_s81_su_rw), weight CTL rows
//   S face  s_3S rung (vi_s / vo_s)
// Every leaf is flop-first / flop-last; a bus a leaf only carries crosses it in 2 edges (dsdv_gunit_pass).  The rung
// therefore costs 6 edges through L5 / L4 / L0 above the stop and 4 through L1 / L3 below it, each way: wire stages
// the compiler counts in the column's rung time of flight (static).
// Interfaces (p4i adopts): HP beat kind 7 (dsdv_gunit_l0), cw table / job layout (dsdv_gunit_l1 / _l0 / _l4 / _l5),
// CTL rows: router R (ids, mask 0011), R+1 (w0..3), R+2 (w4, w5, mask 0011); HC R..R+5 (pre, post, comb).
// MUT (bench only) reaches the leaves only when the leaves are soft (`ifndef DSDV_GUNIT_HARD).
// S81U-GUNIT3 (10-17): three E-side leaves beside the stack (W-E registered seams; the rung, cw, CTL and sid passes
// stay in the stack, so the rung time of flight is unchanged): L5f (exp / fdiv, E of L5), L4r (r chain, E of L4),
// L0r (root store + group stream, E of L0).  Each side leaf talks only to its stack partner.
// S81U-GUNIT-L1 (10-17): L1's select moved to five E-side leaves: four identical fronts L1f (q-agnostic: their
// q-specific enables / hits arrive on their own wires) and the collector L1c; bias table in 8 SRAM macros (2 per front).
// ---------------------------------------------------------------------------------------------------------------------
// S81-GUNIT-REGEN 12-29: the collector's gather reply leaves a hardened child on its FALLING edge (OLAT 2), so L1
// sampled it half a cycle later (TT -69 ps at gs_d).  One parent falling-edge stage gives a full cycle from the child;
// L1 then captures on the next rising edge: +1 cycle on the gather reply (s_v / s_d).  No reset: the source flops are
// in reset for several edges first.  Off unless OT_S81_GUNIT_GSNEG.
module dsdv_gunit_gsneg #(parameter integer W = 192) (
    input  wire         clk,
    input  wire         v_i, input wire [W-1:0] d_i,
    output wire         v_o, output wire [W-1:0] d_o
);
    (* keep = "true" *) reg v_r; (* keep = "true" *) reg [W-1:0] d_r;
    always @(negedge clk) begin v_r <= v_i; d_r <= d_i; end
`ifdef OT_S81_GUNIT_GSNEG_MUT   // planted bug: the valid skips the stage, the data does not (misaligned by one cycle)
    assign v_o = v_i;
`else
    assign v_o = v_r;
`endif
    assign d_o = d_r;
endmodule
// S81-GUNIT-REGEN 12-31 (kit4 routed): every other bus into u_l1 from the falling-edge collector (ids, their valid,
// fault, and the gather reply) was a half-cycle path, and u_gsneg -> u_l1 is one too (TT -27 ps).  dsdv_gunit_f2r gives
// a full cycle from the child (falling-edge stage) AND a full cycle into u_l1 (rising-edge stage): +2 cycles on the ids
// row and on the gather reply.  Under OT_S81_GUNIT_L1IN it replaces dsdv_gunit_gsneg.  No reset, as dsdv_gunit_gsneg.
module dsdv_gunit_f2r #(parameter integer W = 248) (
    input  wire         clk,
    input  wire [W-1:0] d_i,
    output wire [W-1:0] d_o
);
    (* keep = "true" *) reg [W-1:0] d_n;
    (* keep = "true" *) reg [W-1:0] d_r;
    always @(negedge clk) d_n <= d_i;
    always @(posedge clk) d_r <= d_n;
    assign d_o = d_r;
endmodule
module dsdv_gunit #(
    parameter integer V    = 276,
    parameter integer MUT  = 0
) (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [3:0]    sid,
    input  wire [V-1:0]  vi_s, output wire [V-1:0] vo_s,      // from / to s_3S
    input  wire [V-1:0]  vi_n, output wire [V-1:0] vo_n,      // from / to s_3N
    input  wire          cw_v, input wire [9:0] cw_a, input wire [255:0] cw_d,
    output wire          fault
);
`ifndef DSDV_GUNIT_HARD
  `define DSDV_GU_MUT #(.MUT(MUT))
  // STW-S81-COLLA-GUNIT 10-21: u_l5 is the CLOSED native-32 L5 (dsdv_gunit_l5_n32-n32-1766568f0, l5 blob dac0785b):
  // PIN_COPY / CONTROL_SAFE / Q4 / FANOUT_SAFE / NAT32 = 1 (its kit PARAMS) + -DOT_S81_VE_LOADSAFE5 (its kit define).
  // Hardened (DSDV_GUNIT_HARD) the parent carries no #() on hard children: the macro view IS that configuration and
  // RTL benches of the landed form pass the same values as -DOT_S81_GUNIT_*=1 (lp spec "defines").
  // S81-GUNIT 12-25: the l1c database in use (c295dfdfac28) was built with OLAT 2 (falling-edge output flops), the module default is 1.
  `define DSDV_GU_L1C #(.MUT(MUT), .OLAT(2))
  `define DSDV_GU_L5 #(.MUT(MUT), .PIN_COPY(1), .CONTROL_SAFE(1), .Q4(1), .FANOUT_SAFE(1), .NAT32(1))
`else
  `define DSDV_GU_MUT
  `define DSDV_GU_L5
  `define DSDV_GU_L1C
`endif
    // S81-KITS-RTLC 10-24 (OWNER DECISION 8): leaf seams carry no constant / unread bits -- CTL rows packed to 170 bits
    // (h5_b, h4_b, h0_b, r_b, w_b), hp_a / hp_b [243:40], dl_a / dl_b packed 237, c45_a / c21_a packed 8, rw_x [191:0],
    // L1f o_d 245 per front; L1c reads f_v / f_f / f_l / f_g of front 0 only (fronts 1..3 leave them open).
    // rung segments: d_* southbound (from N), u_* northbound (from S)
    wire [275:0] d54, u45, d40, u04, d02, u20, d21, u12, d13, u31;
    // L5 <-> L4
    wire l_launch, l_tset, l_tw, l_mv; wire [4:0] l_mi; wire [31:0] l_my; wire [9:0] l_trow; wire [4:0] l_tlm; wire [15:0] l_tsm;
    wire c45_v; wire [7:0] c45_a; wire [255:0] c45_d; wire [3:0] s45; wire h5_v; wire [169:0] h5_b; wire f5;
    // L4 <-> L0
    wire g_v, j_v, j_set, j_w; wire [3:0] g_i; wire [4:0] g_acc, j_lm; wire [319:0] g_d; wire [9:0] j_row; wire [15:0] j_sm;
    wire c04_v; wire [7:0] c04_a; wire [255:0] c04_d; wire [3:0] s04; wire h4_v; wire [169:0] h4_b; wire mix_go, launch_s, f4;
    // L0 <-> L2
    wire hp_av, hp_bv; wire [243:40] hp_a, hp_b; wire c20_v; wire [7:0] c20_a; wire [255:0] c20_d; wire [3:0] s20;
    wire h0_v; wire [169:0] h0_b; wire f0;
    // L2 <-> L1
    wire dl_av, dl_bv; wire [236:0] dl_a, dl_b; wire c21_v; wire [7:0] c21_a; wire [255:0] c21_d; wire [3:0] s21;
    wire r_v; wire [169:0] r_b; wire f1;
    // L1 <-> L3
    // side leaves
    wire xe_v, ye_v, ye_f, xd_v, yd_v, yd_f; wire [31:0] xe_x, ye_y, xd_b, yd_y;
    wire ss_v, r4_v, r4_f; wire [31:0] ss, eps_c, r4_y;
    wire wr_av, wr_bv, wr_b, go_a, go_b, r0_v, r0_f; wire [4:0] wr_agh, wr_bgh, go_acc, r0_acc; wire [191:0] wr_ad, wr_bd;
    wire [3:0] r0_i; wire [319:0] r0_d;
    wire rw_st, rw_v, rw_l; wire [191:0] rw_x; wire [31:0] rw_scale; wire [9:0] rw_row; wire [4:0] rw_lm;
    wire [15:0] rw_sm; wire [3:0] s13; wire w_v; wire [169:0] w_b; wire f3;

    dsdv_gunit_l5 `DSDV_GU_L5 u_l5 (.clk(clk), .rst_n(rst_n), .rs_i(u45), .rs_o(d54), .launch(l_launch), .mx_v(l_mv), .mx_i(l_mi), .mx_y(l_my),
        .t_set(l_tset), .t_w(l_tw), .t_row(l_trow), .t_lm(l_tlm), .t_sm(l_tsm), .cw_v(c45_v), .cw_a(c45_a), .cw_d(c45_d),
        .sid_i(s45), .ct_v(h5_v), .ct_b(h5_b), .fault(f5), .vo_n(vo_n), .vi_n(vi_n),
        .xe_v(xe_v), .xe_x(xe_x), .ye_v(ye_v), .ye_y(ye_y), .ye_f(ye_f), .xd_v(xd_v), .xd_b(xd_b), .yd_v(yd_v), .yd_y(yd_y),
        .yd_f(yd_f));
    dsdv_gunit_l5f `DSDV_GU_MUT u_l5f (.clk(clk), .rst_n(rst_n), .xe_v(xe_v), .xe_x(xe_x), .ye_v(ye_v), .ye_y(ye_y),
        .ye_f(ye_f), .xd_v(xd_v), .xd_b(xd_b), .yd_v(yd_v), .yd_y(yd_y), .yd_f(yd_f));
    dsdv_gunit_l4 `DSDV_GU_MUT u_l4 (.clk(clk), .rst_n(rst_n), .rs_i(u04), .rs_o(d40), .g_v(g_v), .g_i(g_i),
        .g_acc(g_acc), .g_d(g_d), .j_v(j_v), .j_set(j_set), .j_w(j_w), .j_row(j_row), .j_lm(j_lm), .j_sm(j_sm),
        .cw_v(c04_v), .cw_a(c04_a), .cw_d(c04_d), .sid_i(s04), .hct_v(h4_v), .hct_b(h4_b), .mix_go_s(mix_go),
        .launch_s(launch_s), .fault(f4), .rn_o(u45), .rn_i(d54), .launch(l_launch), .mx_v(l_mv), .mx_i(l_mi), .mx_y(l_my), .t_set(l_tset),
        .t_w(l_tw), .t_row(l_trow), .t_lm(l_tlm), .t_sm(l_tsm), .cwo_v(c45_v), .cwo_a(c45_a), .cwo_d(c45_d),
        .sid_o(s45), .hct5_v(h5_v), .hct5_b(h5_b), .f5(f5), .ss_v(ss_v), .ss(ss), .eps_c(eps_c), .r_v(r4_v), .r_y(r4_y),
        .r_f(r4_f));
    dsdv_gunit_l4r `DSDV_GU_MUT u_l4r (.clk(clk), .rst_n(rst_n), .ss_v(ss_v), .ss(ss), .eps_c(eps_c), .r_v(r4_v),
        .r_y(r4_y), .r_f(r4_f));
    dsdv_gunit_l0 `DSDV_GU_MUT u_l0 (.clk(clk), .rst_n(rst_n), .rs_i(u20), .rs_o(d02), .hp_av(hp_av), .hp_a(hp_a),
        .hp_bv(hp_bv), .hp_b(hp_b), .cw_v(c20_v), .cw_a(c20_a), .cw_d(c20_d), .sid_i(s20), .hct_v(h0_v), .hct_b(h0_b),
        .fault(f0), .rn_o(u04), .rn_i(d40), .g_v(g_v), .g_i(g_i), .g_acc(g_acc), .g_d(g_d), .j_v(j_v), .j_set(j_set),
        .j_w(j_w), .j_row(j_row), .j_lm(j_lm), .j_sm(j_sm), .cwo_v(c04_v), .cwo_a(c04_a), .cwo_d(c04_d), .sid_o(s04),
        .hct4_v(h4_v), .hct4_b(h4_b), .mix_go(mix_go), .launch(launch_s), .f4(f4),
        .wr_av(wr_av), .wr_agh(wr_agh), .wr_ad(wr_ad), .wr_bv(wr_bv), .wr_bgh(wr_bgh), .wr_bd(wr_bd), .wr_b(wr_b),
        .go_a(go_a), .go_acc(go_acc), .go_b(go_b), .r_v(r0_v), .r_i(r0_i), .r_acc(r0_acc), .r_d(r0_d), .r_f(r0_f));
    dsdv_gunit_l0r `DSDV_GU_MUT u_l0r (.clk(clk), .rst_n(rst_n), .wr_av(wr_av), .wr_agh(wr_agh), .wr_ad(wr_ad),
        .wr_bv(wr_bv), .wr_bgh(wr_bgh), .wr_bd(wr_bd), .wr_b(wr_b), .go_a(go_a), .go_acc(go_acc), .go_b(go_b),
        .r_v(r0_v), .r_i(r0_i), .r_acc(r0_acc), .r_d(r0_d), .r_f(r0_f));
    dsdv_gunit_l2 `DSDV_GU_MUT u_l2 (.clk(clk), .rst_n(rst_n), .rn_i(d02), .rn_o(u20), .hp_av(hp_av), .hp_a(hp_a), .hp_bv(hp_bv),
        .hp_b(hp_b), .cwn_v(c20_v), .cwn_a(c20_a), .cwn_d(c20_d), .sidn(s20), .hct_v(h0_v), .hct_b(h0_b), .hf(f0),
        .rs_i(u12), .rs_o(d21), .dl_av(dl_av), .dl_a(dl_a), .dl_bv(dl_bv), .dl_b(dl_b), .cws_v(c21_v), .cws_a(c21_a),
        .cws_d(c21_d), .sids(s21), .rct_v(r_v), .rct_b(r_b), .rf(f1), .sid(sid), .cw_v(cw_v), .cw_a({cw_a[9:8], cw_a[5:0]}),
        .cw_d(cw_d), .fault(fault));
    // L1 <-> the router select leaves (S81U-GUNIT-L1): four fronts L1f0..3 + the collector L1c, E of L1
    wire [5:0] sa_r, sb_r; wire [223:0] sa_d, sb_d; wire [55:0] f_we; wire c_go, c_fw, c_l, f_re; wire [2:0] c_bn;
    wire [19:0] c_lvn; wire [3:0] f_ra, bw_a; wire [7:0] bw_e; wire [255:0] bw_d;
    wire [3:0] fo_v, fo_f, fo_l, fo_g, fo_flt; wire [4*245-1:0] fo_d; wire g_go; wire [23:0] g_hit; wire [41:0] g_a;
    wire i_v, gs_v, f1c; wire [53:0] i_ids; wire [191:0] gs_d;
    wire gs_v_l1; wire [191:0] gs_d_l1;
    wire i_v_l1, f1c_l1; wire [53:0] i_ids_l1;
`ifdef OT_S81_GUNIT_L1IN
  `ifdef OT_S81_GUNIT_L1IN_MUT   // planted bug: the gather valid skips the stage (early by two cycles), its data does not
    wire gs_v_drop;
    dsdv_gunit_f2r #(.W(249)) u_l1in (.clk(clk), .d_i({f1c, i_v, i_ids, gs_v, gs_d}),
        .d_o({f1c_l1, i_v_l1, i_ids_l1, gs_v_drop, gs_d_l1}));
    assign gs_v_l1 = gs_v;
  `else
    dsdv_gunit_f2r #(.W(249)) u_l1in (.clk(clk), .d_i({f1c, i_v, i_ids, gs_v, gs_d}),
        .d_o({f1c_l1, i_v_l1, i_ids_l1, gs_v_l1, gs_d_l1}));
  `endif
`else
    assign i_v_l1 = i_v; assign i_ids_l1 = i_ids; assign f1c_l1 = f1c;
`ifdef OT_S81_GUNIT_GSNEG
    dsdv_gunit_gsneg #(.W(192)) u_gsneg (.clk(clk), .v_i(gs_v), .d_i(gs_d), .v_o(gs_v_l1), .d_o(gs_d_l1));
`else
    assign gs_v_l1 = gs_v; assign gs_d_l1 = gs_d;
`endif
`endif
    // S81-GUNIT-REGEN 12-31: the gather request leaves the collector on its falling edge and the first crossing relay
    // sampled it half a cycle later (TT -91 ps on g_a).  A falling-edge stage alone only moves the half cycle to the
    // hop stage -> relay (the four fronts' first relays are 140..380 um from the collector pins, so no single flop
    // position is close to all of them), so dsdv_gunit_f2r (falling then rising edge) is used: full cycles into and out
    // of it, +2 cycles on the gather request, so +2 on the gather reply.  Off unless OT_S81_GUNIT_GREQ.
    wire g_go_f; wire [23:0] g_hit_f; wire [41:0] g_a_f;
`ifdef OT_S81_GUNIT_GREQ
    wire g_go_q;
    dsdv_gunit_f2r #(.W(67)) u_greq (.clk(clk), .d_i({g_go, g_hit, g_a}), .d_o({g_go_q, g_hit_f, g_a_f}));
  `ifdef OT_S81_GUNIT_GREQ_MUT   // planted bug: the request valid skips the two stages (two cycles early), hits / addresses do not
    assign g_go_f = g_go;
  `else
    assign g_go_f = g_go_q;
  `endif
`else
    assign g_go_f = g_go; assign g_hit_f = g_hit; assign g_a_f = g_a;
`endif
    dsdv_gunit_l1 `DSDV_GU_MUT u_l1 (.clk(clk), .rst_n(rst_n), .rn_i(d21), .rn_o(u12), .dl_av(dl_av), .dl_a(dl_a),
        .dl_bv(dl_bv), .dl_b(dl_b), .cw_v(c21_v), .cw_a(c21_a), .cw_d(c21_d), .sid_i(s21), .ct_v(r_v), .ct_b(r_b),
        .fault(f1), .rs_o(d13), .rs_i(u31), .rw_st(rw_st), .rw_v(rw_v), .rw_l(rw_l), .rw_x(rw_x), .rw_scale(rw_scale),
        .rw_row(rw_row), .rw_lm(rw_lm), .rw_sm(rw_sm), .sid_o(s13), .w_v(w_v), .w_b(w_b), .f3(f3),
        .sa_r(sa_r), .sa_d(sa_d), .sb_r(sb_r), .sb_d(sb_d), .we(f_we), .c_go(c_go), .c_fw(c_fw), .c_l(c_l), .c_bn(c_bn),
        .c_lvn(c_lvn), .re(f_re), .ra(f_ra), .bw_e(bw_e), .bw_a(bw_a), .bw_d(bw_d),
        .i_v(i_v_l1), .i_ids(i_ids_l1), .gs_v(gs_v_l1), .gs_d(gs_d_l1), .fc(f1c_l1));
    genvar gq;
    generate
        for (gq = 0; gq < 4; gq = gq + 1) begin : g_l1f
            dsdv_gunit_l1f `DSDV_GU_MUT u_l1f (.clk(clk), .rst_n(rst_n), .sa_r(sa_r), .sa_d(sa_d), .sb_r(sb_r), .sb_d(sb_d),
                .we(f_we[14 * gq +: 14]), .c_go(c_go), .c_fw(c_fw), .c_l(c_l), .c_bn(c_bn), .c_lvn(c_lvn[5 * gq +: 5]),
                .re(f_re), .ra(f_ra), .bw_e(bw_e[2 * gq +: 2]), .bw_a(bw_a), .bw_d(bw_d),
                .g_go(g_go_f), .g_hit(g_hit_f[6 * gq +: 6]), .g_a(g_a_f),
                .o_v(fo_v[gq]), .o_f(fo_f[gq]), .o_l(fo_l[gq]), .o_g(fo_g[gq]), .o_d(fo_d[245 * gq +: 245]), .o_flt(fo_flt[gq]));
        end
    endgenerate
    dsdv_gunit_l1c `DSDV_GU_L1C u_l1c (.clk(clk), .rst_n(rst_n), .f_v(fo_v[0]), .f_f(fo_f[0]), .f_l(fo_l[0]), .f_g(fo_g[0]),
        .f_d(fo_d), .f_flt(fo_flt), .g_go(g_go), .g_hit(g_hit), .g_a(g_a), .i_v(i_v), .i_ids(i_ids), .s_v(gs_v),
        .s_d(gs_d), .fault(f1c));
    dsdv_gunit_l3 `DSDV_GU_MUT u_l3 (.clk(clk), .rst_n(rst_n), .rn_i(d13), .rn_o(u31), .rw_st(rw_st), .rw_v(rw_v),
        .rw_l(rw_l), .rw_x(rw_x), .rw_scale(rw_scale), .rw_row(rw_row), .rw_lm(rw_lm), .rw_sm(rw_sm), .sid_i(s13),
        .w_v(w_v), .w_b(w_b), .fault(f3), .vo_s(vo_s), .vi_s(vi_s));
`undef DSDV_GU_MUT
`undef DSDV_GU_L1C
endmodule
