`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81U-2 (2026-10-17, S81-DV p4h): ONE HEAD of the S81 SU softmax (SE / SO), the per-head share that sits in each of the
// 16 regional service slices (1/16 of the SM tiles; the old 2-head SM stop on the 16-slot spine is gone).
//
//   ot_s81_su_smh = the lane subtree of one head of the dsfd_sp_su_h SM stop (g_sm.g_h), unchanged leaf for leaf:
//     16 x ot_s81_su_sml (lane), 1 x ot_s81_su_smc (sum), 1 x ot_s81_su_smr (root), 8 x ot_s81_su_smd (divide), and the
//     SRL equal-depth relay stations on every link between them (lanes in lockstep).
//   The tap side (job, parameters, cos / sin stream, result rows) is outside: in the slab it is ot_s81_su_smt (one per
//   2-head stop, -DSU_SMU embedding); in the DV slice it is the per-head tap ot_s81_su_smq.
//   DOP: stations on the operand row before the lanes.  The slab's spine row is SRL + 2 behind the tap's valids (the
//   tap's pin + valid registers); the smq tap forwards its registered row with the valids, so DOP = SRL there.
// Values and cycles are those of the slab's head h (bit-exact gate: tools/s81_suhc/su_gate.py run --hier --smu).
// ---------------------------------------------------------------------------------------------------------------------
module ot_s81_su_smh_fold2 #(
    parameter integer SM_NVMAX = 40, LM = 5, LA = 4, SRL = 2, MUT = 0,
    parameter integer DOP = SRL + 2,
    // SVC-LO-LDX (SVC-LO-RTL 12-24, opt-in; 0 = as built): LDX extra stations on the lane OUTPUT link only (u_lv / u_ld:
    // max, e rows, their valids / marks), i.e. on the way lanes -> sum / root / tap.  Values and order unchanged; the max pass
    // and the e pass both cross this link, so den and the e rows come later (compiler SE dates).
    parameter integer LDX = 0
) (
    input  wire          clk,
    input  wire          rst_in,                       // the stop's reset (each leaf has its own two-flop relay)
    // from the tap (registered there)
    input  wire          s_v,                          // a score vector (SE)
    input  wire          p_v,                          // a PV vector (SO)
    input  wire          c_v,                          // SE configuration pulse
    input  wire [6:0]    c_nv,
    input  wire [2:0]    c_lt,
    input  wire [31:0]   c_scale,
    input  wire [31:0]   c_sink,                       // this head's sink
    input  wire          cs_v,                         // cos / sin pair cs_i
    input  wire [4:0]    cs_i,
    input  wire [63:0]   cs_d,
    input  wire [511:0]  d,                            // this head's operand row (16 lanes x 32 b)
    // to the tap
    output wire          e_v,                          // e vector (16 lanes)
    output wire [511:0]  e_d,
    output wire          o_v,                          // o vector (16 lanes BF16)
    output wire [255:0]  o_d,
    output wire          den_v,                        // den reached the divide engines
    output wire [7:0]    f                             // the divide engines' sticky faults
);
    // relayed copies (SRL stations) of the tap's outputs
    wire rs_v, rp_v, rc_v, rcs_v; wire [511:0] rd_d; wire [6:0] rc_nv; wire [2:0] rc_lt; wire [31:0] rc_scale;
    wire [31:0] rc_sink; wire [4:0] rcs_i; wire [63:0] rcs_d;
    ot_hdc_delay #(.W(4), .D(SRL), .RESET(1)) u_tv (.clk(clk), .rst_n(rst_in), .d({s_v, p_v, c_v, cs_v}),
        .q({rs_v, rp_v, rc_v, rcs_v}));
    ot_hdc_delay #(.W(7 + 3 + 32 + 32 + 5 + 64), .D(SRL)) u_td (.clk(clk), .rst_n(rst_in),
        .d({c_nv, c_lt, c_scale, c_sink, cs_i, cs_d}), .q({rc_nv, rc_lt, rc_scale, rc_sink, rcs_i, rcs_d}));
    ot_hdc_delay #(.W(512), .D(DOP)) u_tdd (.clk(clk), .rst_n(rst_in), .d(d), .q(rd_d));

    wire [7:0] l_mxv, l_ev, l_es, l_el;wire[7:0] lane_fault; wire [511:0] l_mx, l_e;
    wire mv, dv0; wire [31:0] nmb, den;
    wire rmv, rdv; wire [31:0] rnmb, rden;
    ot_hdc_delay #(.W(2), .D(SRL), .RESET(1)) u_rv (.clk(clk), .rst_n(rst_in), .d({mv, dv0}), .q({rmv, rdv}));
    ot_hdc_delay #(.W(64), .D(SRL)) u_rd (.clk(clk), .rst_n(rst_in), .d({nmb, den}), .q({rnmb, rden}));
    // SVC-LO-SRL: the last two stations are one copy per lane core (8) and per divide core (4), in kept registers, because one
    // shared last station would have to reach all of them in one hop.  Same depth, 0 cycles; the shared chains above still feed
    // the root and den_v.  Undefined = as built: the shared last station drives every core.
    wire [7:0] b_cv, b_sv, b_mv; wire [7*8-1:0] b_nv; wire [32*8-1:0] b_scale, b_sink, b_nmb;
    wire [3:0] b_pv, b_csv, b_dv; wire [5*4-1:0] b_csi; wire [64*4-1:0] b_csd; wire [32*4-1:0] b_den; wire [511:0] b_pd;
    genvar ln, pp;
`ifdef OT_SVC_SRL
    generate if (SRL < 4 || DOP < 4) begin : g_bad_srl $error("OT_SVC_SRL must be 4 or more"); end endgenerate
    // SVC-SRLO (SVC-RTL 12-25, -DOT_SVC_SRLO=n; undefined = the 2 above): the last n of the SRL stations are one copy per lane core /
    // divide core, the first SRL - n are shared.  Same depth, 0 cycles, no port.  For rows whose 12 cores do not all lie within
    // three hops of one point (n + 1 hops from the branch).  Extra own stations: g_kl[lane].g_o[k].u_v / u_d and
    // g_kp[pair].g_o[k].u_v / u_d, k = 0 (at the branch) .. n - 3, then u_v1 / u_d1, u_v2 / u_d2 as before.
    // Price per station moved: 1,776 own registers instead of 722 shared ones.
`ifdef OT_SVC_SRLO
    localparam integer SRLO = `OT_SVC_SRLO;
    generate if (SRLO < 2 || SRLO > SRL - 1 || SRLO > DOP - 1) begin : g_bad_srlo $error("OT_SVC_SRLO must be 2 .. SRL - 1"); end endgenerate
`else
    localparam integer SRLO = 2;
`endif
    wire m_sv, m_pv, m_cv, m_csv, m_mv, m_dv; wire [6:0] m_nv; wire [31:0] m_scale, m_sink, m_nmb, m_den; wire [4:0] m_csi;
    wire [63:0] m_csd; wire [511:0] m_pd;
    ot_hdc_delay #(.W(6), .D(SRL - SRLO), .RESET(1)) u_mv (.clk(clk), .rst_n(rst_in), .d({s_v, p_v, c_v, cs_v, mv, dv0}),
        .q({m_sv, m_pv, m_cv, m_csv, m_mv, m_dv}));
    ot_hdc_delay #(.W(7 + 32 + 32 + 5 + 64 + 64), .D(SRL - SRLO)) u_md (.clk(clk), .rst_n(rst_in),
        .d({c_nv, c_scale, c_sink, cs_i, cs_d, nmb, den}), .q({m_nv, m_scale, m_sink, m_csi, m_csd, m_nmb, m_den}));
    ot_hdc_delay #(.W(512), .D(DOP - SRLO)) u_mp (.clk(clk), .rst_n(rst_in), .d(d), .q(m_pd));
    generate for (ln = 0; ln < 8; ln = ln + 1) begin : g_kl
        wire [2:0] v1; wire [102:0] d1;
        wire [2:0] v0; wire [102:0] d0;
`ifdef OT_SVC_SRLO
`ifdef OT_SVC_SRLO_MUT      // bench negative control: core 3 has one own station less
        localparam integer OX = (ln == 3) ? SRLO - 3 : SRLO - 2;
`else
        localparam integer OX = SRLO - 2;
`endif
        wire [3*(SRLO-1)-1:0] vc; wire [103*(SRLO-1)-1:0] dc;
        assign vc[2:0] = {m_cv, m_sv, m_mv}; assign dc[102:0] = {m_nv, m_scale, m_sink, m_nmb};
        for (genvar go = 0; go < SRLO - 2; go = go + 1) begin : g_o
            ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v (.clk(clk), .rst_n(rst_in), .d(vc[3*go +: 3]), .q(vc[3*(go+1) +: 3]));
            ot_hdc_v41x_kreg #(.W(103)) u_d (.clk(clk), .rst_n(1'b1), .d(dc[103*go +: 103]), .q(dc[103*(go+1) +: 103]));
        end
        assign v0 = vc[3*OX +: 3]; assign d0 = dc[103*OX +: 103];
`else
        assign v0 = {m_cv, m_sv, m_mv}; assign d0 = {m_nv, m_scale, m_sink, m_nmb};
`endif
        ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v1 (.clk(clk), .rst_n(rst_in), .d(v0), .q(v1));
        ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v2 (.clk(clk), .rst_n(rst_in), .d(v1), .q({b_cv[ln], b_sv[ln], b_mv[ln]}));
        ot_hdc_v41x_kreg #(.W(103)) u_d1 (.clk(clk), .rst_n(1'b1), .d(d0), .q(d1));
        ot_hdc_v41x_kreg #(.W(103)) u_d2 (.clk(clk), .rst_n(1'b1), .d(d1),
            .q({b_nv[7*ln +: 7], b_scale[32*ln +: 32], b_sink[32*ln +: 32], b_nmb[32*ln +: 32]}));
    end
    for (pp = 0; pp < 4; pp = pp + 1) begin : g_kp
        wire [2:0] v1; wire [228:0] d1;
        wire [2:0] v0; wire [228:0] d0;
`ifdef OT_SVC_SRLO
`ifdef OT_SVC_SRLO_MUT      // bench negative control: core 2 has one own station less
        localparam integer OX = (pp == 2) ? SRLO - 3 : SRLO - 2;
`else
        localparam integer OX = SRLO - 2;
`endif
        wire [3*(SRLO-1)-1:0] vc; wire [229*(SRLO-1)-1:0] dc;
        assign vc[2:0] = {m_pv, m_csv, m_dv}; assign dc[228:0] = {m_csi, m_csd, m_den, m_pd[64*(pp+4) +: 64], m_pd[64*pp +: 64]};
        for (genvar go = 0; go < SRLO - 2; go = go + 1) begin : g_o
            ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v (.clk(clk), .rst_n(rst_in), .d(vc[3*go +: 3]), .q(vc[3*(go+1) +: 3]));
            ot_hdc_v41x_kreg #(.W(229)) u_d (.clk(clk), .rst_n(1'b1), .d(dc[229*go +: 229]), .q(dc[229*(go+1) +: 229]));
        end
        assign v0 = vc[3*OX +: 3]; assign d0 = dc[229*OX +: 229];
`else
        assign v0 = {m_pv, m_csv, m_dv}; assign d0 = {m_csi, m_csd, m_den, m_pd[64*(pp+4) +: 64], m_pd[64*pp +: 64]};
`endif
        ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v1 (.clk(clk), .rst_n(rst_in), .d(v0), .q(v1));
        ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v2 (.clk(clk), .rst_n(rst_in), .d(v1), .q({b_pv[pp], b_csv[pp], b_dv[pp]}));
        ot_hdc_v41x_kreg #(.W(229)) u_d1 (.clk(clk), .rst_n(1'b1), .d(d0), .q(d1));
        ot_hdc_v41x_kreg #(.W(229)) u_d2 (.clk(clk), .rst_n(1'b1), .d(d1),
            .q({b_csi[5*pp +: 5], b_csd[64*pp +: 64], b_den[32*pp +: 32], b_pd[64*(pp+4) +: 64], b_pd[64*pp +: 64]}));
    end endgenerate
`else
    assign b_cv = {8{rc_v}}; assign b_sv = {8{rs_v}}; assign b_mv = {8{rmv}}; assign b_nv = {8{rc_nv}};
    assign b_scale = {8{rc_scale}}; assign b_sink = {8{rc_sink}}; assign b_nmb = {8{rnmb}};
    assign b_pv = {4{rp_v}}; assign b_csv = {4{rcs_v}}; assign b_dv = {4{rdv}}; assign b_csi = {4{rcs_i}};
    assign b_csd = {4{rcs_d}}; assign b_den = {4{rden}}; assign b_pd = rd_d;
`endif
    generate for(ln=0;ln<8;ln=ln+1)begin:g_l
        wire[63:0] mxpair,epair;
        ot_s81_su_sml_fold2 #(.NVMAX(SM_NVMAX),.LM(LM),.LA(LA),.MUT(MUT==7?1:0)) u_sml(
            .clk(clk),.rst_in(rst_in),.sk_en(ln==0),.i_cv(b_cv[ln]),.i_nv(b_nv[7*ln+:7]),.i_scale(b_scale[32*ln+:32]),.i_sink(b_sink[32*ln+:32]),
            .i_sv(b_sv[ln]),.i_s({rd_d[32*(ln+8)+:32],rd_d[32*ln+:32]}),.i_mv(b_mv[ln]),.i_nmb(b_nmb[32*ln+:32]),
            .o_mxv(l_mxv[ln]),.o_mx(mxpair),.o_ev(l_ev[ln]),.o_es(l_es[ln]),.o_el(l_el[ln]),.o_e(epair),.o_fault(lane_fault[ln]));
        assign l_mx[32*ln+:32]=mxpair[31:0];assign l_mx[32*(ln+8)+:32]=mxpair[63:32];
        assign l_e[32*ln+:32]=epair[31:0];assign l_e[32*(ln+8)+:32]=epair[63:32];
    end endgenerate
    // lane outputs relayed to the sum / root / tap
    wire rl_mxv, rl_ev, rl_el, rl_skv; wire [511:0] rl_mx, rl_e; wire [31:0] rl_sk;
    ot_hdc_delay #(.W(4), .D(SRL + LDX), .RESET(1)) u_lv (.clk(clk), .rst_n(rst_in),
        .d({l_mxv[1], l_ev[1], l_el[1], l_ev[0] && l_es[0]}), .q({rl_mxv, rl_ev, rl_el, rl_skv}));
`ifdef OT_SVC_SRL
    // the skip word is a second copy of l_e[31:0] with its own route to the root: kept-hierarchy registers, because synthesis
    // folds it into the first copy otherwise (seen in the routed rs t2 and t4)
    localparam integer LDD = (MUT == 8) ? SRL + LDX + 1 : SRL + LDX;
    ot_hdc_delay #(.W(512 + 512), .D(LDD)) u_ld (.clk(clk), .rst_n(rst_in), .d({l_mx, l_e}), .q({rl_mx, rl_e}));
    wire [32*(LDD+1)-1:0] skc; assign skc[31:0] = l_e[31:0]; assign rl_sk = skc[32*LDD +: 32];
    generate for (genvar gk = 1; gk <= LDD; gk = gk + 1) begin : g_skc
        ot_hdc_v41x_kreg #(.W(32)) u_r (.clk(clk), .rst_n(1'b1), .d(skc[32*(gk-1) +: 32]), .q(skc[32*gk +: 32]));
    end endgenerate
`else
    ot_hdc_delay #(.W(512 + 512 + 32), .D((MUT == 8) ? SRL + LDX + 1 : SRL + LDX)) u_ld (.clk(clk), .rst_n(rst_in), .d({l_mx, l_e, l_e[31:0]}),
        .q({rl_mx, rl_e, rl_sk}));
`endif
    wire c_ov, c_ol; wire [31:0] c_os; wire rc_ov, rc_ol; wire [31:0] rc_os;
    ot_s81_su_smc #(.LPH(16), .LA(LA)) u_smc (.clk(clk), .rst_in(rst_in), .i_v(rl_ev), .i_l(rl_el), .i_e(rl_e),
        .o_v(c_ov), .o_l(c_ol), .o_s(c_os));
    ot_hdc_delay #(.W(2), .D(SRL), .RESET(1)) u_cv (.clk(clk), .rst_n(rst_in), .d({c_ov, c_ol}), .q({rc_ov, rc_ol}));
    ot_hdc_delay #(.W(32), .D(SRL)) u_cd (.clk(clk), .rst_n(rst_in), .d(c_os), .q(rc_os));
    ot_s81_su_smr #(.LPH(16), .LA(LA)) u_smr (.clk(clk), .rst_in(rst_in), .i_cv(rc_v), .i_lt(rc_lt),
        .i_mxv(rl_mxv), .i_mx(rl_mx), .i_skv(rl_skv), .i_sk(rl_sk), .i_vv(rc_ov), .i_vl(rc_ol), .i_vs(rc_os),
        .o_mv(mv), .o_nmb(nmb), .o_dv(dv0), .o_den(den));
    assign den_v = rdv;
    // divide engines (one RoPE pair each)
    wire[3:0]d_ov;wire[255:0]d_o;wire[7:0]df;
    generate for(pp=0;pp<4;pp=pp+1)begin:g_p
        wire[63:0]opair;wire[1:0]pf;
        ot_s81_su_smd_fold2 #(.LPH(16),.LM(LM),.LA(LA),.STALEDEN(MUT==5))u_smd(
            .clk(clk),.rst_in(rst_in),.cfg_p(2'(pp)),.i_pv(b_pv[pp]),
            .i_pa({b_pd[64*(pp+4)+:64],b_pd[64*pp+:64]}),.i_dv(b_dv[pp]),.i_den(b_den[32*pp+:32]),
            .i_csv(b_csv[pp]),.i_csi(b_csi[5*pp+:5]),.i_csd(b_csd[64*pp+:64]),.o_ov(d_ov[pp]),.o_o(opair),.o_f(pf));
        assign d_o[32*pp+:32]=opair[31:0];assign d_o[32*(pp+4)+:32]=opair[63:32];
        assign df[pp]=pf[0];assign df[pp+4]=pf[1];
    end endgenerate
    wire [7:0] f0 = df | {7'd0, (|lane_fault)};
    // SVC-LO-SRL (SVC-RTL 12-24, -DOT_SVC_SRL=n; undefined = as built, f unregistered): the sticky faults reach the tap through
    // the same number of stations as every other link; a fault is seen SRL edges later, never lost (sticky in the lanes / smd)
`ifdef OT_SVC_SRL
    ot_hdc_delay #(.W(8), .D((MUT == 9) ? 0 : SRL), .RESET(1)) u_fv (.clk(clk), .rst_n(rst_in), .d(f0), .q(f));
`else
    assign f = f0;
`endif
    // e / o rows to the tap
    ot_hdc_delay #(.W(1), .D(SRL), .RESET(1)) u_ov (.clk(clk), .rst_n(rst_in), .d(d_ov[0]), .q(o_v));
    ot_hdc_delay #(.W(256), .D(SRL)) u_od (.clk(clk), .rst_n(rst_in), .d(d_o), .q(o_d));
    assign e_d = rl_e;
    assign e_v = rl_ev;
endmodule
