`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81-SLICE (stream 0cm, 2026-10-17): the DV vector slice, one hardened CLUSTER (p4c-lanes; contract
// results/rtl/s81_slice_1017/SLICE_CONTRACT.md).  Wires and registered relay stages only; every function is in a hardened
// sub-leaf with its own clock root:
//   beat leaves k = 0..4 (0.95 x 0.92 mm each, N -> S stacked; k = 2 is the centre): ot_s81sl_leaf = ot_s81sl_vp + _vn +
//           _vq + _vs + _vsw + the hub RA lane pair (dsfd_su_t_rxsf / _rxsb)
//   centre: ot_s81sl_xg (ring stop + x streamer), ot_s81sl_xr1 / _xr3 (control plane), ot_s81sl_cap (capture root),
//           ot_s81dv_xfin (S81-DV: norm exchange + replicated finish; mode ENG = the Engram mix exchange of 12 vectors),
//           ot_s81sl_eg (Engram scalar finish: xfin's 4 copy sums -> 4 gates -> xr -> the 5 leaves' g ports)
// Glue: ot_s81sl_rly relay stages (registers only, <= 405 um a stage by the floorplan) on every leaf <-> centre link, EQUAL
// depth DL for all 5 leaves (the x beats and partials keep their compiled stagger), DR on the return lanes, DX on the x
// chains.  Straps: sid (die pins, captured in each sub-leaf), leaf index k (cluster constants at each vq's strap pins).
// Forwarded clocks (F1, die stations): one clock output per 276-b lane, a branch of the slice root (ck_*).
// HB = 1: the C3 variant (band port B on the S face: attention q / P.V); HB = 0: C1.
// ---------------------------------------------------------------------------------------------------------------------
module ot_s81sl_rly #(parameter integer W = 1, parameter integer D = 1) (
    input wire clk, input wire [W-1:0] d, output wire [W-1:0] q
);
    generate if (D == 0) begin : g0 assign q = d; end
    else begin : gd
        reg [W-1:0] r [0:D-1];
        integer i;
        always @(posedge clk) begin r[0] <= d; for (i = 1; i < D; i = i + 1) r[i] <= r[i - 1]; end
        assign q = r[D-1];
    end endgenerate
endmodule

// ---------------------------------------------------------------------------------------------------------------------
// D8E-RSTRELAY (S81-DIE-R3 11-18, FABLE-CLOSURE-STRATEGY 0320 lever 1.2): one registered reset relay per hard-core reset
// pin, sited by the plan (relay_sites) next to that pin, so the long leaf-reset net ends on a flop D (full cycle) and the
// core pin is a few-um hop.  Body identical to the bind cell ot_dp_rrelay (keep_hierarchy + keep: the copies share d and
// would be opt_merged; no reset of its own: assert and release both move one clk edge, the clock runs during reset).
// ---------------------------------------------------------------------------------------------------------------------
(* keep_hierarchy, keep *)
module ot_s81sl_crr #(parameter integer PRE = `ifdef OT_S81SL_CRR_PRE2 2 `else 0 `endif) (input wire clk, input wire d, output reg q);  // S81-CRR-PRE
    generate if (PRE == 0) begin : g_p0 always @(posedge clk) q <= d; end else begin : g_pre (* keep *) reg [PRE-1:0] s; integer i; always @(posedge clk) begin s[0] <= d; for (i = 1; i < PRE; i = i + 1) s[i] <= s[i - 1]; q <= s[PRE-1]; end end endgenerate
endmodule

// ---------------------------------------------------------------------------------------------------------------------
// One BEAT leaf (S81-TILES5 10-17): the hardened sub-leaves and their point-to-point seams, every port bound (no tie-off):
//   vp (leaf store + command port) -> vn (h / norm), vq (act-quant, first input y from vn, gather mode m_* from vp NORM)
//   vp vs seam (ops 8..15, leaf-store extension port) <-> vs (SU lane engine) -> vq second input u / um
//   vs <-> vsw (one hub SwiGLU lane) and vs <-> the closed hub RA lane pair dsfd_su_t_rxsf -> dsfd_su_t_rxsb.
//   vs <-> ve (RTL-BUILD-S81 10-18: the beat's Engram mix sub-leaf, fed by vs op 14 ENG); ve's beat partial triples
//   leave the leaf on e_* (vs pin flops) toward xr -> xfin ENG; the gates come back from the centre's eg on g_*.
// Each sub-leaf registers its pins on both sides, so the seams are wires.  AQ_XMEM is vq's wait-line build (kit: 2).
// ---------------------------------------------------------------------------------------------------------------------
module ot_s81sl_leaf #(
    parameter integer VP_XR = 0,  // S81-STRIP-XR: u_vp.XR (+1 write availability, +1 hc_post, +1 boot reset edge)
    parameter integer AQ_XMEM = 2,
    parameter integer KV_ENABLE = 0, // one production D512 bank in designated die slice/leaf only
    parameter integer KV_HARD_RQ = 0, // reuse CLOSED D512 reduce and quant views
    // kv_leaf t2 hard-master form (ot_s81sl_kv_bank XD / KST / XMRG / YBASE); all 0 = unchanged
    parameter [47:0] KV_XD = 48'd0, parameter [63:0] KV_KST = 64'd0, parameter integer KV_XMRG = 0, parameter integer KV_YBASE = 0, parameter [63:0] KV_XST = 64'd0, parameter [31:0] KV_SEAM = 32'd0, parameter [11:0] KV_XD2 = 12'd0, parameter integer KV_CPQ = 3,
    parameter integer KV_CNIK = 0,   // RTLGAP-SUKV: KV_ENABLE leaf also runs CN 12 / IK 13 on its bank (opt-in)
    parameter integer KV_CP = 0,     // RTLGAP-SUKV: KV_ENABLE leaf also has the compressor pool CP 14 (opt-in)
    parameter integer VS_MUT = 0,      // bench negative controls only (ot_s81sl_vs MUT); 0 in every build
    // S81-PLAN R3 (10-25): core<->core stations of the leaf plan (die_plan internal_stations), one depth per interface
    // group and direction, every signal of a group (data, valid, index, flags) the same depth; 0 = the pre-R3 netlist.
    // Stage j of class <c> is u_cst_<c>.gd.s[j].u (j = 0 nearest the launching sub-leaf); tools/die_plan/kit_istations.py
    // places them at the plan's regs_um and fails closed when a depth here differs from the plan's stage count.
    parameter integer CS_HI_D = 0,   // vp glue -> the 16 hc_post lanes (all lane inputs), tree: CS_HI_GS shared stages
    parameter integer CS_HI_GS = 0,  //   per CS_H_G lanes (u_vp.g_hig[g].u_cst), then per lane (u_vp.g_ln[l].u_cst_hi)
    parameter integer CS_HO_D = 0,   // lanes -> vp glue (vo, o, fault): per lane (u_vp.g_ln[l].u_cst_ho), then
    parameter integer CS_HO_GS = 0,  //   CS_HO_GS shared per group (u_vp.g_hog[g].u_cst)
    parameter integer CS_H_G = 4,    // lane group size of the h trees (divides 16)
    parameter integer VN_XRD = 0,    // vn x store read select (ot_s81sl_vn_ng4 XRD): 0 unchanged, 1 same edge, 2 = +1
                                     //   cycle on vn -> vq y_v / y_i / y; vp -> vq m_* then rides one more stage too
    parameter integer VN_CXS = 0,    // vn_a -> vn_b chain partial (u_vn.g_cx.u_cst_cx): p_v / p_d that many edges later; the
                                     //   slice centre joins the five leaf partials, so every leaf of a slice needs the same
    parameter integer CS_VNI_D = 0,  // vp -> vn (u_a + u_b): hw_*, hr_*, n_go / n_pre, wl_*           (u_cst_vni)
    parameter integer CS_VNO_D = 0,  // vn -> vp: hq_v / hq_d                                         (u_cst_vno)
    parameter integer CS_Y_D = 0,    // vn -> vq: y_v / y_i / y; vp -> vq m_* rides CS_VNI_D + CS_Y_D  (u_cst_y, u_cst_m)
    parameter integer CS_U_D = 0,    // vs -> vq: u_v / u_i / u, um_v / um_q / um_b / um_i            (u_cst_u)
    parameter integer CS_SW_D = 0,   // vs -> vsw: sw_v / sw_d / sw_w / sw_lim                         (u_cst_sw)
    parameter integer CS_SWR_D = 0,  // vsw -> vs: sw_vi / sw_ri / sw_fi                               (u_cst_swr)
    parameter integer CS_RA_D = 0,   // vs -> rxsf: ra_v / ra_x                                        (u_cst_ra)
    parameter integer CS_RAR_D = 0,  // rxsb -> vs: ra_vi / ra_ri / ra_fi                              (u_cst_rar)
    parameter integer CS_VE_D = 0,   // vs -> ve: ve_r* (reduce stream), ve_a* (add beats)            (u_cst_ve)
    parameter integer CS_VER_D = 0,  // ve -> vs: ve_p* (beat partials), ve_o*, ve_fi                  (u_cst_ver)
    parameter integer CS_PVS_D = 0,  // vp -> vs (and the KV bank): s_v / s_d, x_qv / x_qd            (u_cst_pvs)
    parameter integer CS_VSP_D = 0, parameter integer VP_CFR = 0   // vs (KV) -> vp: x_rv / x_ra, x_wv / x_wa / x_wm / x_wd          (u_cst_vsp); VP_CFR: u_vp.CFR (0 cycles)
) (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [3:0]    sid,
    input  wire [2:0]    k,
    input  wire          c_v,
    input  wire [159:0]  c_d,
    input  wire          sw_v,
    input  wire [9:0]    sw_a,
    input  wire [7:0]    sw_m,
    input  wire [255:0]  sw_d,
    input  wire [1:0]    cw_v,
    input  wire [23:0]   cw_a,
    input  wire [63:0]   cw_d,
    output wire          lo_v,
    output wire [255:0]  lo_d,
    input  wire          rb_v,
    input  wire [31:0]   rb_d,
    output wire          p_v,
    output wire [31:0]   p_d,
    output wire          xf_v,
    output wire          xf_s,
    output wire [275:0]  xf,
    output wire          e_v,
    output wire [1:0]    e_c,
    output wire [95:0]   e_d,
    input  wire          g_v,
    input  wire [1:0]    g_c,
    input  wire [31:0]   g_d,
    output wire          fault
);
    wire vr_v, vp_v, va_v, vo_v, vef; wire [1:0] vr_c, vp_c, va_c, vo_c; wire [63:0] vr_h; wire [127:0] vr_k, vr_w;
    wire [31:0] vp_hh, vp_kk, vp_dd, va_g; wire [127:0] va_h; wire [255:0] va_val; wire [127:0] vo_y;
    wire hw_v, hw_hf, hr_v, hr_hf, hq_v, n_go, m_v, m_q, m_b, wl_v, y_v;
    wire [2:0] hw_j, hr_j, wl_i, y_i; wire [255:0] hw_d, hq_d, wl_d; wire [127:0] y; wire [127:0] n_pre; wire [7:0] m_i;
    wire s_v; wire [159:0] s_d; wire x_rv, x_qv, x_wv; wire [9:0] x_ra, x_wa; wire [7:0] x_wm; wire [255:0] x_qd, x_wd;
    wire u_v, um_v, um_q, um_b; wire [2:0] u_i; wire [255:0] u; wire [7:0] um_i;
    wire swv, swvi, swfi; wire [255:0] swd; wire [31:0] sww, swl; wire [63:0] swri;
    wire rav, ravi, rafi, rfv, rff; wire [31:0] rax, rfmx; wire [30:0] rfu, rfu2, rari;
    wire f_vp, f_vn, f_vq, f_vs;
    wire vs_xrv,vs_xwv;wire [9:0]vs_xra,vs_xwa;wire[7:0]vs_xwm;wire[255:0]vs_xwd;
    wire kvbusy,kvdone,kvfault,kv_xrv,kv_xwv;wire[9:0]kv_xra,kv_xwa;wire[7:0]kv_xwm;wire[255:0]kv_xwd;
    initial if (KV_ENABLE != 0 && (CS_PVS_D != 0 || CS_VSP_D != 0))
        $fatal(1, "ot_s81sl_leaf: x-port stations (CS_PVS_D / CS_VSP_D) are not validated with the KV bank's fixed timeline");
    // ---- S81-PLAN R3 station chains (D = 0: wires).  Sub-leaf side names: *_p = the vp side, *_n = vn, *_q = vq,
    // *_s = vs, *_w = vsw, *_e = ve, *_r = rxsf / rxsb.
    wire hw_v_n, hw_hf_n, hr_v_n, hr_hf_n, n_go_n, wl_v_n; wire [2:0] hw_j_n, hr_j_n, wl_i_n; wire [255:0] hw_d_n, wl_d_n;
    wire [127:0] n_pre_n;
    wire hq_v_n; wire [255:0] hq_d_n;
    wire y_v_n; wire [2:0] y_i_n; wire [127:0] y_n;
    wire m_v_p, m_q_p, m_b_p; wire [7:0] m_i_p;
    wire u_v_s, um_v_s, um_q_s, um_b_s; wire [2:0] u_i_s; wire [255:0] u_s; wire [7:0] um_i_s;
    wire swv_s, swvi_w, swfi_w; wire [255:0] swd_s; wire [31:0] sww_s, swl_s; wire [63:0] swri_w;
    wire rav_s, ravi_r, rafi_r; wire [31:0] rax_s; wire [30:0] rari_r;
    wire vr_v_s, vp_v_e, va_v_s, vo_v_e, vef_e; wire [1:0] vr_c_s, vp_c_e, va_c_s, vo_c_e; wire [63:0] vr_h_s;
    wire [127:0] vr_k_s, vr_w_s, va_h_s, vo_y_e; wire [31:0] vp_hh_e, vp_kk_e, vp_dd_e, va_g_s; wire [255:0] va_val_s;
    wire s_v_p, x_qv_p; wire [159:0] s_d_p; wire [255:0] x_qd_p;
    wire x_rv_x, x_wv_x; wire [9:0] x_ra_x, x_wa_x; wire [7:0] x_wm_x; wire [255:0] x_wd_x;
    ot_s81sl_cst #(.W(3 + 1 + 256 + 3 + 1 + 128 + 3 + 256), .V(4), .D(CS_VNI_D)) u_cst_vni (.clk(clk), .rst_n(rst_n),
        .d({hw_j, hw_hf, hw_d, hr_j, hr_hf, n_pre, wl_i, wl_d}), .dv({hw_v, hr_v, n_go, wl_v}),
        .q({hw_j_n, hw_hf_n, hw_d_n, hr_j_n, hr_hf_n, n_pre_n, wl_i_n, wl_d_n}), .qv({hw_v_n, hr_v_n, n_go_n, wl_v_n}));
    ot_s81sl_cst #(.W(256), .V(1), .D(CS_VNO_D)) u_cst_vno (.clk(clk), .rst_n(rst_n), .d(hq_d_n), .dv(hq_v_n),
        .q(hq_d), .qv(hq_v));
    ot_s81sl_cst #(.W(3 + 128), .V(1), .D(CS_Y_D)) u_cst_y (.clk(clk), .rst_n(rst_n), .d({y_i_n, y_n}), .dv(y_v_n),
        .q({y_i, y}), .qv(y_v));
    ot_s81sl_cst #(.W(2 + 8), .V(1), .D(CS_VNI_D + CS_Y_D + (VN_XRD == 2 ? 1 : 0))) u_cst_m (.clk(clk), .rst_n(rst_n), .d({m_q_p, m_b_p, m_i_p}),
        .dv(m_v_p), .q({m_q, m_b, m_i}), .qv(m_v));
`ifndef OT_S81SL_CST_MUT_UV
    ot_s81sl_cst #(.W(3 + 256 + 2 + 8), .V(2), .D(CS_U_D)) u_cst_u (.clk(clk), .rst_n(rst_n),
        .d({u_i_s, u_s, um_q_s, um_b_s, um_i_s}), .dv({u_v_s, um_v_s}), .q({u_i, u, um_q, um_b, um_i}), .qv({u_v, um_v}));
`else
    // bench mutant: u_v one station deeper than the rest of its interface (u_i / u, um_*)
    wire u_v_m;
    ot_s81sl_cst #(.W(3 + 256 + 2 + 8), .V(2), .D(CS_U_D)) u_cst_u (.clk(clk), .rst_n(rst_n),
        .d({u_i_s, u_s, um_q_s, um_b_s, um_i_s}), .dv({u_v_s, um_v_s}), .q({u_i, u, um_q, um_b, um_i}), .qv({u_v_m, um_v}));
    ot_s81sl_cst #(.W(1), .V(1), .D(1)) u_cst_mut (.clk(clk), .rst_n(rst_n), .d(1'b0), .dv(u_v_m), .q(), .qv(u_v));
`endif
    ot_s81sl_cst #(.W(256 + 32 + 32), .V(1), .D(CS_SW_D)) u_cst_sw (.clk(clk), .rst_n(rst_n), .d({swd_s, sww_s, swl_s}),
        .dv(swv_s), .q({swd, sww, swl}), .qv(swv));
    ot_s81sl_cst #(.W(64), .V(2), .D(CS_SWR_D)) u_cst_swr (.clk(clk), .rst_n(rst_n), .d(swri_w), .dv({swvi_w, swfi_w}),
        .q(swri), .qv({swvi, swfi}));
    ot_s81sl_cst #(.W(32), .V(1), .D(CS_RA_D)) u_cst_ra (.clk(clk), .rst_n(rst_n), .d(rax_s), .dv(rav_s), .q(rax), .qv(rav));
    ot_s81sl_cst #(.W(31), .V(2), .D(CS_RAR_D)) u_cst_rar (.clk(clk), .rst_n(rst_n), .d(rari_r), .dv({ravi_r, rafi_r}),
        .q(rari), .qv({ravi, rafi}));
    ot_s81sl_cst #(.W(2 + 64 + 128 + 128 + 2 + 128 + 256 + 32), .V(2), .D(CS_VE_D)) u_cst_ve (.clk(clk),
        .rst_n(rst_n), .d({vr_c_s, vr_h_s, vr_k_s, vr_w_s, va_c_s, va_h_s, va_val_s, va_g_s}), .dv({vr_v_s, va_v_s}),
        .q({vr_c, vr_h, vr_k, vr_w, va_c, va_h, va_val, va_g}), .qv({vr_v, va_v}));
    ot_s81sl_cst #(.W(2 + 96 + 2 + 128), .V(3), .D(CS_VER_D)) u_cst_ver (.clk(clk), .rst_n(rst_n),
        .d({vp_c_e, vp_hh_e, vp_kk_e, vp_dd_e, vo_c_e, vo_y_e}), .dv({vp_v_e, vo_v_e, vef_e}),
        .q({vp_c, vp_hh, vp_kk, vp_dd, vo_c, vo_y}), .qv({vp_v, vo_v, vef}));
    ot_s81sl_cst #(.W(160 + 256), .V(2), .D(CS_PVS_D)) u_cst_pvs (.clk(clk), .rst_n(rst_n), .d({s_d_p, x_qd_p}),
        .dv({s_v_p, x_qv_p}), .q({s_d, x_qd}), .qv({s_v, x_qv}));
    ot_s81sl_cst #(.W(10 + 10 + 8 + 256), .V(2), .D(CS_VSP_D)) u_cst_vsp (.clk(clk), .rst_n(rst_n),
        .d({x_ra, x_wa, x_wm, x_wd}), .dv({x_rv, x_wv}), .q({x_ra_x, x_wa_x, x_wm_x, x_wd_x}), .qv({x_rv_x, x_wv_x}));

    wire kv_cmd=KV_ENABLE && s_d[3:0]==15;
    assign x_rv=kvbusy?kv_xrv:vs_xrv;assign x_ra=kvbusy?kv_xra:vs_xra;
    assign x_wv=kvbusy?kv_xwv:vs_xwv;assign x_wa=kvbusy?kv_xwa:vs_xwa;
    assign x_wm=kvbusy?kv_xwm:vs_xwm;assign x_wd=kvbusy?kv_xwd:vs_xwd;
    reg kv_conflict;
    always @(posedge clk or negedge rst_n)if(!rst_n)kv_conflict<=0;
      else if(kvbusy && (vs_xrv || vs_xwv || (s_v && !kv_cmd)))kv_conflict<=1;
    generate if(KV_ENABLE)begin:g_kv
      ot_s81sl_kv_leaf #(.CNIK(KV_CNIK),.CP(KV_CP),.HARD_RQ(KV_HARD_RQ),.KV_XD(KV_XD),.KV_KST(KV_KST),.KV_XMRG(KV_XMRG),.KV_YBASE(KV_YBASE), .KV_XST(KV_XST), .KV_SEAM(KV_SEAM), .KV_XD2(KV_XD2), .KV_CPQ(KV_CPQ)) u_kv(.clk(clk),.rst_n(rst_n),.c_v(s_v),.c_d(s_d),
       .busy(kvbusy),.done(kvdone),.fault(kvfault),.x_rv(kv_xrv),.x_ra(kv_xra),
       .x_qv(x_qv && kvbusy),.x_qd(x_qd),.x_wv(kv_xwv),.x_wa(kv_xwa),.x_wm(kv_xwm),.x_wd(kv_xwd));
    end else begin:g_no_kv
      assign kvbusy=0;assign kvdone=0;assign kvfault=0;
      assign kv_xrv=0;assign kv_xra=0;assign kv_xwv=0;assign kv_xwa=0;assign kv_xwm=0;assign kv_xwd=0;
    end endgenerate

    // D8E-RSTRELAY: one kept relay per hard-core reset pin (vs / vsw / vq / RA lane pair; vn and ve inside their _sp
    // wrappers, vp lanes via XR g_lane_reset).  +1 edge on reset assert / release at these cores, 0 on every data path.
`ifdef OT_S81SL_CRR
    wire rs_crr_vs, rs_crr_vsw, rs_crr_vq, rs_crr_rxsf, rs_crr_rxsb;
    ot_s81sl_crr u_crr_vs (.clk(clk), .d(rst_n), .q(rs_crr_vs));
    ot_s81sl_crr u_crr_vsw (.clk(clk), .d(rst_n), .q(rs_crr_vsw));
    ot_s81sl_crr u_crr_vq (.clk(clk), .d(rst_n), .q(rs_crr_vq));
    ot_s81sl_crr u_crr_rxsf (.clk(clk), .d(rst_n), .q(rs_crr_rxsf));
    ot_s81sl_crr u_crr_rxsb (.clk(clk), .d(rst_n), .q(rs_crr_rxsb));
`else
    wire rs_crr_vs = rst_n, rs_crr_vsw = rst_n, rs_crr_vq = rst_n, rs_crr_rxsf = rst_n, rs_crr_rxsb = rst_n;
`endif
    ot_s81sl_vp #(.XR(VP_XR), .CS_HI_D(CS_HI_D), .CS_HI_GS(CS_HI_GS), .CS_HO_D(CS_HO_D), .CS_HO_GS(CS_HO_GS), .CS_H_G(CS_H_G),
                  .HQX(CS_VNI_D + CS_VNO_D), .CFR(VP_CFR || VP_XR)) u_vp (
        .clk(clk), .rst_n(rst_n), .c_v(c_v), .c_d(c_d), .sw_v(sw_v), .sw_a(sw_a), .sw_m(sw_m), .sw_d(sw_d),
        .cw_v(cw_v), .cw_a(cw_a), .cw_d(cw_d), .lo_v(lo_v), .lo_d(lo_d),
        .s_v(s_v_p), .s_d(s_d_p), .x_rv(x_rv_x), .x_ra(x_ra_x), .x_qv(x_qv_p), .x_qd(x_qd_p),
        .x_wv(x_wv_x), .x_wa(x_wa_x), .x_wm(x_wm_x), .x_wd(x_wd_x),
        .hw_v(hw_v), .hw_j(hw_j), .hw_hf(hw_hf), .hw_d(hw_d), .hr_v(hr_v), .hr_j(hr_j), .hr_hf(hr_hf),
        .hq_v(hq_v), .hq_d(hq_d), .n_go(n_go), .n_pre(n_pre), .m_v(m_v_p), .m_q(m_q_p), .m_b(m_b_p), .m_i(m_i_p),
        .wl_v(wl_v), .wl_i(wl_i), .wl_d(wl_d), .fault(f_vp));
    ot_s81sl_vn_sp #(.XRD(VN_XRD), .CXS(VN_CXS)) u_vn (   // S81/RTLSPLIT: vn = u_a (ot_s81sl_vn_a) + u_b (ot_s81sl_vn_b), p +2 edges
   .clk(clk), .rst_n(rst_n), .hw_v(hw_v_n), .hw_j(hw_j_n), .hw_hf(hw_hf_n), .hw_d(hw_d_n),
        .hr_v(hr_v_n), .hr_j(hr_j_n), .hr_hf(hr_hf_n), .hq_v(hq_v_n), .hq_d(hq_d_n), .n_go(n_go_n), .n_pre(n_pre_n),
        .wl_v(wl_v_n), .wl_i(wl_i_n), .wl_d(wl_d_n), .rb_v(rb_v), .rb_d(rb_d),
        .p_v(p_v), .p_d(p_d), .y_v(y_v_n), .y_i(y_i_n), .y(y_n), .fault(f_vn));
`ifndef OT_S81SL_HARD
    ot_s81sl_vs #(.MUT(VS_MUT)) u_vs (
`else
    // Frozen hard child: its Liberty/blackbox has no parameters.
    ot_s81sl_vs u_vs (
`endif
        .clk(clk), .rst_n(rs_crr_vs), .s_v(s_v && !kv_cmd), .s_d({s_d[159:64], s_d[62], s_d[60:0]}),
        .x_rv(vs_xrv), .x_ra(vs_xra), .x_qv(x_qv && !kvbusy), .x_qd(x_qd), .x_wv(vs_xwv), .x_wa(vs_xwa), .x_wm(vs_xwm), .x_wd(vs_xwd),
        .u_v(u_v_s), .u_i(u_i_s), .u(u_s), .um_v(um_v_s), .um_q(um_q_s), .um_b(um_b_s), .um_i(um_i_s),
        .sw_v(swv_s), .sw_d(swd_s), .sw_w(sww_s), .sw_lim(swl_s), .sw_vi(swvi), .sw_ri(swri), .sw_fi(swfi),
        .ra_v(rav_s), .ra_x(rax_s), .ra_vi(ravi), .ra_ri(rari), .ra_fi(rafi),
        .ve_rv(vr_v_s), .ve_rc(vr_c_s), .ve_rh(vr_h_s), .ve_rk(vr_k_s), .ve_rw(vr_w_s),
        .ve_pv(vp_v), .ve_pc(vp_c), .ve_phh(vp_hh), .ve_pkk(vp_kk), .ve_pdd(vp_dd),
        .ve_av(va_v_s), .ve_ac(va_c_s), .ve_ah(va_h_s), .ve_aval(va_val_s), .ve_ag(va_g_s),
        .ve_ov(vo_v), .ve_oc(vo_c), .ve_oy(vo_y), .ve_fi(vef),
        .e_v(e_v), .e_c(e_c), .e_d(e_d), .g_v(g_v), .g_c(g_c), .g_d(g_d), .fault(f_vs));
    ot_s81sl_ve_sp u_ve (   // S81/RTLSPLIT: ve = u_m (ot_s81sl_ve_m) + u_s (ot_s81sl_ve_s), reduce stream +2 edges
   .clk(clk), .rst_n(rst_n), .r_v(vr_v), .r_c(vr_c), .r_h(vr_h), .r_k(vr_k), .r_w(vr_w),
        .p_v(vp_v_e), .p_c(vp_c_e), .p_hh(vp_hh_e), .p_kk(vp_kk_e), .p_dd(vp_dd_e),
        .a_v(va_v), .a_c(va_c), .a_h(va_h), .a_val(va_val), .a_g(va_g),
        .o_v(vo_v_e), .o_c(vo_c_e), .o_y(vo_y_e), .fault(vef_e));
    ot_s81sl_vsw u_vsw (.clk(clk), .rst_n(rs_crr_vsw), .i_v(swv), .i_d(swd), .i_w(sww), .i_lim(swl),
        .o_v(swvi_w), .o_d(swri_w), .o_f(swfi_w));
    dsfd_su_t_rxsf u_rxsf (.ck(clk), .rst(rs_crr_rxsf), .i_v(rav), .i_x(rax), .o_v(rfv), .o_u(rfu), .o_u2(rfu2), .o_mx(rfmx),
        .o_f(rff));
    dsfd_su_t_rxsb u_rxsb (.ck(clk), .rst(rs_crr_rxsb), .i_v(rfv), .i_u(rfu), .i_u2(rfu2), .i_mx(rfmx), .i_f(rff),
        .o_v(ravi_r), .o_r(rari_r), .o_f(rafi_r));
`ifndef OT_S81SL_HARD
    ot_s81sl_vq #(.AQ_XMEM(AQ_XMEM)) u_vq (
`else
    // Frozen hard child: its Liberty/blackbox has no parameters.
    ot_s81sl_vq u_vq (
`endif
        .clk(clk), .rst_n(rs_crr_vq), .y_v(y_v), .y_i(y_i), .y(y),
        .u_v(u_v), .u_i(u_i), .u(u), .sid(sid), .k(k), .m_v(m_v), .m_q(m_q), .m_b(m_b), .m_i(m_i),
        .um_v(um_v), .um_q(um_q), .um_b(um_b), .um_i(um_i), .xf_v(xf_v), .xf_s(xf_s), .xf(xf), .fault(f_vq));
    // vsw / RA lane / ve faults are sticky in their leaves and reach vs (sw_fi / ra_fi / ve_fi -> vs fault)
    // KVLEAF 12-26: with the seam stages (kv_leaf t2) the sources of the error flag lie up to 800 um apart: one register per source,
    // the flag comes one clock later.  KV_SEAM 0 is the direct OR as before.
    generate if (KV_SEAM != 32'd0) begin : g_flt
        (* keep *) reg [5:0] fq;
        always @(posedge clk or negedge rst_n) if (!rst_n) fq <= 6'd0; else fq <= {kv_conflict, kvfault, f_vs, f_vq, f_vn, f_vp};
        assign fault = |fq;
    end else begin : g_flt0
        assign fault = f_vp | f_vn | f_vq | f_vs | kvfault | kv_conflict;
    end endgenerate
endmodule

module ot_s81sl_slice #(
    parameter integer HB = 0,
    parameter integer DL = 4,        // leaf <-> centre relay stages (equal for every leaf: the farthest leaf, 1.84 mm)
    parameter integer DR = 6,        // frame return lanes -> capture root (worst entry face to the centre, 2.3 mm)
    parameter integer DX = 6,        // x streamer -> x-chain heads (centre to the bottom face)
    parameter integer VQ_XMEM = 2,   // vq's x wait line: 2 = the one-macro sub-beat SRAM ring (the s81sl_vq kit), 0 = flops
    parameter integer KV_ENABLE = 0, // opt-in production KV bank on leaf0; no view alias
    parameter integer KV_HARD_RQ = 0, // reuse CLOSED D512 reduce and quant views
    // kv_leaf t2 hard-master form (ot_s81sl_kv_bank XD / KST / XMRG / YBASE); all 0 = unchanged
    parameter [47:0] KV_XD = 48'd0, parameter [63:0] KV_KST = 64'd0, parameter integer KV_XMRG = 0, parameter integer KV_YBASE = 0, parameter [63:0] KV_XST = 64'd0, parameter [31:0] KV_SEAM = 32'd0, parameter [11:0] KV_XD2 = 12'd0, parameter integer KV_CPQ = 3,
    parameter integer KV_CNIK = 0,   // RTLGAP-SUKV: leaf0 bank also runs CN / IK (needs KV_ENABLE)
    parameter integer KV_CP = 0,     // RTLGAP-SUKV: leaf0 also hosts the compressor pool (needs KV_ENABLE)
    parameter integer VS_MUT = 0,    // bench negative controls only (ot_s81sl_vs MUT through the leaves); 0 in every build
    // PATH-S81 X2 (10-25): per-leaf S81-PLAN R3 core<->core station depths, forwarded to lf[k].u_lf.CS_<class>; 4 bits a
    // leaf, leaf k = LF_CS_<class>[4 k +: 4].  The die plan gives each leaf partition type its own depths (normal t7 / t55 /
    // t56 / t57: HI 2, HO 2, H_G 4, PVS / SWR / U / VNI / VSP / Y 1, the rest 0).  Every default = today's leaf (CS 0,
    // H_G 4), so a slice without overrides is the pre-R3 netlist exactly.  The KV_ENABLE leaf 0 must keep PVS / VSP 0
    // (ot_s81sl_leaf $fatal).
    parameter [4:0] LF_VP_XR = 5'd0, parameter [19:0] LF_CS_HI_D = 20'd0,
    parameter [19:0] LF_CS_HI_GS = 20'd0,
    parameter [19:0] LF_CS_HO_D = 20'd0,
    parameter [19:0] LF_CS_HO_GS = 20'd0,
    parameter [19:0] LF_CS_H_G = {5{4'd4}},
    parameter [19:0] LF_VN_XRD = 20'd0,     // per leaf k: VN_XRD
    parameter integer LF_VN_CXS = 0,        // all five leaves: VN_CXS (one number: their partials are joined on one edge)
    parameter [19:0] LF_CS_VNI_D = 20'd0,
    parameter [19:0] LF_CS_VNO_D = 20'd0,
    parameter [19:0] LF_CS_Y_D = 20'd0,
    parameter [19:0] LF_CS_U_D = 20'd0,
    parameter [19:0] LF_CS_SW_D = 20'd0,
    parameter [19:0] LF_CS_SWR_D = 20'd0,
    parameter [19:0] LF_CS_RA_D = 20'd0,
    parameter [19:0] LF_CS_RAR_D = 20'd0,
    parameter [19:0] LF_CS_VE_D = 20'd0,
    parameter [19:0] LF_CS_VER_D = 20'd0,
    parameter [19:0] LF_CS_PVS_D = 20'd0,
    parameter [19:0] LF_CS_VSP_D = 20'd0
) (
    input  wire            clk,
    input  wire            rst_n,
    input  wire [3:0]      sid,
    // tier line (4 x 276-b lanes each) and V rung
    input  wire [1103:0]   ri_w, input wire [1103:0] ri_e, output wire [1103:0] ro_e, output wire [1103:0] ro_w,
    input  wire [275:0]    vi,   output wire [275:0] vo,
    // band port (C3)
    input  wire [1103:0]   bi,   output wire [512:0] bo,
    // x chains: 0 / 1 = down (W / E frame of row 1), 2 / 3 = up (row 2)
    output wire [4*1104-1:0] xc,
    // frame return lanes (cfifo rd)
    input  wire [8*70-1:0] rt,
    // forwarded clocks: line E in/out, W in/out (4 lanes each), V in/out, x chains (4 x 4), returns (8)
    output wire [15:0]     ck_line,
    output wire [1:0]      ck_v,
    output wire [15:0]     ck_xc,
    output wire [7:0]      ck_rt,
    output wire            fault
);
    assign ck_line = {16{clk}}; assign ck_v = {2{clk}}; assign ck_xc = {16{clk}}; assign ck_rt = {8{clk}};
    // ---------------------------------------------------------------- beat leaves
    wire [4:0] c_v_x, c_v_l, sw_v_x, sw_v_l, lo_v_l, lo_v_x, p_v_l, p_v_x, rb_v_l;
    wire [799:0] c_d_l;
    // XR3 (10-18): xr drives ONE copy of c_d / rb_* / g_* (was 5 equal pin copies); the glue fans it out here into the 5
    // leaf relays (u_dn, same depth DL), so every leaf still sees the same bits on the same edge.
    wire [159:0] c_d_x; wire rb_v_x; wire [31:0] rb_d_x; wire gv_x; wire [1:0] gc_x; wire [31:0] gd_x;
`ifdef OT_S81SL_RBWAIT
    wire [4:0] rb_v_w; wire [31:0] rb_d_w; wire f_rbw;   // rstd wait per leaf (u_rbw)
`endif
    wire [49:0] sw_a_x, sw_a_l; wire [39:0] sw_m_x, sw_m_l; wire [1279:0] sw_d_x, sw_d_l;
    wire [1279:0] lo_d_l, lo_d_x; wire [159:0] p_d_l, p_d_x, rb_d_l;
    wire [9:0] cw_v_x, cw_v_l; wire [119:0] cw_a_x, cw_a_l; wire [319:0] cw_d_x, cw_d_l;
    wire [4:0] xfv_l, xfv_x, xfs_l, xfs_x; wire [5*276-1:0] xf_l, xf_x;
    wire [4:0] f_lf;
    wire [4:0] ev_l, ev_x, gv_l; wire [9:0] ec_l, ec_x, gc_l; wire [479:0] ed_l, ed_x; wire [159:0] gd_l;
`ifdef OT_RD_SLICE
    wire [4:0] f_dn;
`endif
    genvar k;
    generate for (k = 0; k < 5; k = k + 1) begin : lf
        ot_s81sl_leaf #(.AQ_XMEM(VQ_XMEM), .VS_MUT(VS_MUT), .KV_ENABLE(KV_ENABLE && k==0), .KV_CNIK(KV_CNIK), .KV_CP(KV_CP), .KV_HARD_RQ(KV_HARD_RQ), .KV_XD(KV_XD), .KV_KST(KV_KST), .KV_XMRG(KV_XMRG), .KV_YBASE(KV_YBASE), .KV_XST(KV_XST), .KV_SEAM(KV_SEAM), .KV_XD2(KV_XD2), .KV_CPQ(KV_CPQ),
            // PATH-S81 X2: this leaf's R3 station depths
            .VP_XR(LF_VP_XR[k]), .CS_HI_D(LF_CS_HI_D[4 * k +: 4]), .CS_HI_GS(LF_CS_HI_GS[4 * k +: 4]), .CS_HO_D(LF_CS_HO_D[4 * k +: 4]), .CS_HO_GS(LF_CS_HO_GS[4 * k +: 4]), .CS_H_G(LF_CS_H_G[4 * k +: 4]),
            .VN_XRD(LF_VN_XRD[4 * k +: 4]), .VN_CXS(LF_VN_CXS), .CS_VNI_D(LF_CS_VNI_D[4 * k +: 4]), .CS_VNO_D(LF_CS_VNO_D[4 * k +: 4]), .CS_Y_D(LF_CS_Y_D[4 * k +: 4]), .CS_U_D(LF_CS_U_D[4 * k +: 4]), .CS_SW_D(LF_CS_SW_D[4 * k +: 4]), .CS_SWR_D(LF_CS_SWR_D[4 * k +: 4]),
            .CS_RA_D(LF_CS_RA_D[4 * k +: 4]), .CS_RAR_D(LF_CS_RAR_D[4 * k +: 4]), .CS_VE_D(LF_CS_VE_D[4 * k +: 4]), .CS_VER_D(LF_CS_VER_D[4 * k +: 4]), .CS_PVS_D(LF_CS_PVS_D[4 * k +: 4]), .CS_VSP_D(LF_CS_VSP_D[4 * k +: 4])) u_lf (.clk(clk), .rst_n(rst_n), .sid(sid), .k(k[2:0]),
            .c_v(c_v_l[k]), .c_d(c_d_l[160 * k +: 160]),
            .sw_v(sw_v_l[k]), .sw_a(sw_a_l[10 * k +: 10]), .sw_m(sw_m_l[8 * k +: 8]), .sw_d(sw_d_l[256 * k +: 256]),
            .cw_v(cw_v_l[2 * k +: 2]), .cw_a(cw_a_l[24 * k +: 24]), .cw_d(cw_d_l[64 * k +: 64]),
            .lo_v(lo_v_l[k]), .lo_d(lo_d_l[256 * k +: 256]), .rb_v(rb_v_l[k]), .rb_d(rb_d_l[32 * k +: 32]),
            .p_v(p_v_l[k]), .p_d(p_d_l[32 * k +: 32]), .xf_v(xfv_l[k]), .xf_s(xfs_l[k]), .xf(xf_l[276 * k +: 276]),
            .e_v(ev_l[k]), .e_c(ec_l[2 * k +: 2]), .e_d(ed_l[96 * k +: 96]),
            .g_v(gv_l[k]), .g_c(gc_l[2 * k +: 2]), .g_d(gd_l[32 * k +: 32]), .fault(f_lf[k]));
        // leaf <-> centre glue: equal depth for every leaf
`ifdef OT_RD_SLICE
        ot_s81sl_dnsl #(.D(DL)) u_dn (.clk(clk), .rst_n(rst_n), .fault(f_dn[k]),
            .d({c_v_x[k], c_d_x, sw_v_x[k], sw_a_x[10 * k +: 10], sw_m_x[8 * k +: 8], sw_d_x[256 * k +: 256],
`ifdef OT_S81SL_RBWAIT
                cw_v_x[2 * k +: 2], cw_a_x[24 * k +: 24], cw_d_x[64 * k +: 64], rb_v_w[k], rb_d_w,
`else
                cw_v_x[2 * k +: 2], cw_a_x[24 * k +: 24], cw_d_x[64 * k +: 64], rb_v_x, rb_d_x,
`endif
                gv_x, gc_x, gd_x}),
            .q({c_v_l[k], c_d_l[160 * k +: 160], sw_v_l[k], sw_a_l[10 * k +: 10], sw_m_l[8 * k +: 8], sw_d_l[256 * k +: 256],
                cw_v_l[2 * k +: 2], cw_a_l[24 * k +: 24], cw_d_l[64 * k +: 64], rb_v_l[k], rb_d_l[32 * k +: 32],
                gv_l[k], gc_l[2 * k +: 2], gd_l[32 * k +: 32]}));
`else
        ot_s81sl_rly #(.W(1 + 160 + 1 + 10 + 8 + 256 + 2 + 24 + 64 + 1 + 32 + 1 + 2 + 32), .D(DL)) u_dn (.clk(clk),
            .d({c_v_x[k], c_d_x, sw_v_x[k], sw_a_x[10 * k +: 10], sw_m_x[8 * k +: 8], sw_d_x[256 * k +: 256],
`ifdef OT_S81SL_RBWAIT
                cw_v_x[2 * k +: 2], cw_a_x[24 * k +: 24], cw_d_x[64 * k +: 64], rb_v_w[k], rb_d_w,
`else
                cw_v_x[2 * k +: 2], cw_a_x[24 * k +: 24], cw_d_x[64 * k +: 64], rb_v_x, rb_d_x,
`endif
                gv_x, gc_x, gd_x}),
            .q({c_v_l[k], c_d_l[160 * k +: 160], sw_v_l[k], sw_a_l[10 * k +: 10], sw_m_l[8 * k +: 8], sw_d_l[256 * k +: 256],
                cw_v_l[2 * k +: 2], cw_a_l[24 * k +: 24], cw_d_l[64 * k +: 64], rb_v_l[k], rb_d_l[32 * k +: 32],
                gv_l[k], gc_l[2 * k +: 2], gd_l[32 * k +: 32]}));
`endif
        ot_s81sl_rly #(.W(1 + 256 + 1 + 32 + 2 + 276 + 1 + 2 + 96), .D(DL)) u_up (.clk(clk),
            .d({lo_v_l[k], lo_d_l[256 * k +: 256], p_v_l[k], p_d_l[32 * k +: 32], xfv_l[k], xfs_l[k], xf_l[276 * k +: 276],
                ev_l[k], ec_l[2 * k +: 2], ed_l[96 * k +: 96]}),
            .q({lo_v_x[k], lo_d_x[256 * k +: 256], p_v_x[k], p_d_x[32 * k +: 32], xfv_x[k], xfs_x[k], xf_x[276 * k +: 276],
                ev_x[k], ec_x[2 * k +: 2], ed_x[96 * k +: 96]}));
    end endgenerate

    // ---------------------------------------------------------------- centre
    wire dl_ev, dl_wv, dl_vv, is_v, cfg_v, x_go, x_sv, x_rbv, f_xg, f_xr, f_cap, f_xf, xw_v;
    wire [1103:0] dl_e, dl_w, ci_b; wire [275:0] dl_vb; wire [2:0] ci_dir; wire [159:0] is_d, cfg_d;
    wire [31:0] x_eps, x_s, x_rbd, x_scale; wire x_mode;
`ifdef OT_S81SL_RBWAIT
    // rstd wait per leaf (u_rbw, ot_s81sl_slice_glue.sv): between xrt and the leaf relays
    ot_s81sl_rbw u_rbw (.clk(clk), .rst_n(rst_n), .go(x_go), .mode(x_mode), .w(c_d_x[145:96]), .i_v(rb_v_x), .i_d(rb_d_x),
        .o_v(rb_v_w), .o_d(rb_d_w), .fault(f_rbw));
`endif
    wire xe_v, eg_v, f_eg; wire [1:0] xe_c, eg_c; wire [31:0] xe_hh, xe_kk, xe_dd, eg_d; wire [7:0] x_si; wire [172:0] nx_wi, nx_ei, nx_eo, nx_wo; wire [1100:0] xw_d;
    ot_s81sl_xg u_xg (.clk(clk), .rst_n(rst_n), .sid(sid), .ri_w(ri_w), .ri_e(ri_e), .ro_e(ro_e), .ro_w(ro_w),
        .vi(vi), .vo(vo), .xf_v(xfv_x), .xf_s(xfs_x), .xf(xf_x), .nx_wi(nx_wi), .nx_ei(nx_ei), .nx_eo(nx_eo), .nx_wo(nx_wo),
        .dl_ev(dl_ev), .dl_e(dl_e), .dl_wv(dl_wv), .dl_w(dl_w), .dl_vv(dl_vv), .dl_vb(dl_vb), .ci_dir(ci_dir), .ci_b(ci_b),
        .is_v(is_v), .is_d(is_d), .xw_v(xw_v), .xw_d(xw_d), .fault(f_xg));
    generate if (HB != 0) begin : g_c3
`ifdef OT_S81SL_KV_TRANSPORT
        // S81-KITS-RTLC 10-24 (OWNER DECISION 8): xrt3 ring / band ports carry only read / non-constant bits; the parent
        // zero-fills ci_b[1103:1076] and x_si[7] (plain logic) and packs the B word (bits 7..36 / 1076.. are not read)
        assign ci_b[1103:1076] = 28'd0; assign x_si[7] = 1'b0;
        ot_s81sl_xrt3 u_xr (
            .clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(dl_ev), .dl_e(dl_e[1075:1]), .dl_wv(dl_wv), .dl_w(dl_w[1075:1]),
            .dl_vv(dl_vv), .dl_vb(dl_vb[275:1]), .ci_dir(ci_dir), .ci_b(ci_b[1075:0]), .bi({bi[1075:37], bi[6:0]}), .bo(bo),
            .c_v(c_v_x), .c_d(c_d_x), .sw_v(sw_v_x), .sw_a(sw_a_x), .sw_m(sw_m_x), .sw_d(sw_d_x), .lo_v(lo_v_x), .lo_d(lo_d_x),
            .p_v(p_v_x), .p_d(p_d_x), .rb_v(rb_v_x), .rb_d(rb_d_x),
            .e_v(ev_x), .e_c(ec_x), .e_d(ed_x), .eg_v(eg_v), .eg_c(eg_c), .eg_d(eg_d), .g_v(gv_x), .g_c(gc_x), .g_d(gd_x),
            .x_go(x_go), .x_mode(x_mode), .x_eps(x_eps), .x_scale(x_scale), .x_sv(x_sv), .x_si(x_si[6:0]),
            .x_s(x_s), .x_rbv(x_rbv), .x_rbd(x_rbd), .is_v(is_v), .is_d(is_d), .cfg_v(cfg_v), .cfg_d(cfg_d), .fault(f_xr));
`else
        ot_s81sl_xr3 u_xr (
            .clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(dl_ev), .dl_e(dl_e), .dl_wv(dl_wv), .dl_w(dl_w),
            .dl_vv(dl_vv), .dl_vb(dl_vb), .ci_dir(ci_dir), .ci_b(ci_b), .bi(bi), .bo(bo),
            .c_v(c_v_x), .c_d(c_d_x), .sw_v(sw_v_x), .sw_a(sw_a_x), .sw_m(sw_m_x), .sw_d(sw_d_x), .lo_v(lo_v_x), .lo_d(lo_d_x),
            .p_v(p_v_x), .p_d(p_d_x), .rb_v(rb_v_x), .rb_d(rb_d_x),
            .e_v(ev_x), .e_c(ec_x), .e_d(ed_x), .eg_v(eg_v), .eg_c(eg_c), .eg_d(eg_d), .g_v(gv_x), .g_c(gc_x), .g_d(gd_x),
            .x_go(x_go), .x_mode(x_mode), .x_eps(x_eps), .x_scale(x_scale), .x_sv(x_sv), .x_si(x_si),
            .x_s(x_s), .x_rbv(x_rbv), .x_rbd(x_rbd), .is_v(is_v), .is_d(is_d), .cfg_v(cfg_v), .cfg_d(cfg_d), .fault(f_xr));
`endif
    end else begin : g_c1
`ifdef OT_S81SL_KV_TRANSPORT
        // S81-KITS-RTLC 10-24 (OWNER DECISION 8): see the C3 branch
        assign ci_b[1103:1076] = 28'd0; assign x_si[7] = 1'b0;
        ot_s81sl_xrt1 u_xr (
            .clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(dl_ev), .dl_e(dl_e[1075:1]), .dl_wv(dl_wv), .dl_w(dl_w[1075:1]),
            .dl_vv(dl_vv), .dl_vb(dl_vb[275:1]), .ci_dir(ci_dir), .ci_b(ci_b[1075:0]),
            .c_v(c_v_x), .c_d(c_d_x), .sw_v(sw_v_x), .sw_a(sw_a_x), .sw_m(sw_m_x), .sw_d(sw_d_x), .lo_v(lo_v_x), .lo_d(lo_d_x),
            .p_v(p_v_x), .p_d(p_d_x), .rb_v(rb_v_x), .rb_d(rb_d_x),
            .e_v(ev_x), .e_c(ec_x), .e_d(ed_x), .eg_v(eg_v), .eg_c(eg_c), .eg_d(eg_d), .g_v(gv_x), .g_c(gc_x), .g_d(gd_x),
            .x_go(x_go), .x_mode(x_mode), .x_eps(x_eps), .x_scale(x_scale), .x_sv(x_sv), .x_si(x_si[6:0]),
            .x_s(x_s), .x_rbv(x_rbv), .x_rbd(x_rbd), .is_v(is_v), .is_d(is_d), .cfg_v(cfg_v), .cfg_d(cfg_d), .fault(f_xr));
`else
        ot_s81sl_xr1 u_xr (
            .clk(clk), .rst_n(rst_n), .sid(sid), .dl_ev(dl_ev), .dl_e(dl_e), .dl_wv(dl_wv), .dl_w(dl_w),
            .dl_vv(dl_vv), .dl_vb(dl_vb), .ci_dir(ci_dir), .ci_b(ci_b),
            .c_v(c_v_x), .c_d(c_d_x), .sw_v(sw_v_x), .sw_a(sw_a_x), .sw_m(sw_m_x), .sw_d(sw_d_x), .lo_v(lo_v_x), .lo_d(lo_d_x),
            .p_v(p_v_x), .p_d(p_d_x), .rb_v(rb_v_x), .rb_d(rb_d_x),
            .e_v(ev_x), .e_c(ec_x), .e_d(ed_x), .eg_v(eg_v), .eg_c(eg_c), .eg_d(eg_d), .g_v(gv_x), .g_c(gc_x), .g_d(gd_x),
            .x_go(x_go), .x_mode(x_mode), .x_eps(x_eps), .x_scale(x_scale), .x_sv(x_sv), .x_si(x_si),
            .x_s(x_s), .x_rbv(x_rbv), .x_rbd(x_rbd), .is_v(is_v), .is_d(is_d), .cfg_v(cfg_v), .cfg_d(cfg_d), .fault(f_xr));
`endif
        assign bo = 513'd0;      // C1 has no band port: the C1 cluster master does not expose bi / bo
    end endgenerate
    // xfin (S81-DV leaf): sid = the slice strap (RTL-BUILD-S81: was unconnected); mode ENG -> e_* -> eg
    ot_s81dv_xfin u_xf (.clk(clk), .rst_n(rst_n), .go(x_go), .mode(x_mode), .sid(sid), .eps(x_eps), .s_v(x_sv),
        .s_i(x_si[6:0]), .s(x_s),
        .wi_v(nx_wi[172]), .wi_h(nx_wi[171:168]), .wi_b(nx_wi[167:160]), .wi_d(nx_wi[159:0]),
        .ei_v(nx_ei[172]), .ei_h(nx_ei[171:168]), .ei_b(nx_ei[167:160]), .ei_d(nx_ei[159:0]),
        .eo_v(nx_eo[172]), .eo_h(nx_eo[171:168]), .eo_b(nx_eo[167:160]), .eo_d(nx_eo[159:0]),
        .wo_v(nx_wo[172]), .wo_h(nx_wo[171:168]), .wo_b(nx_wo[167:160]), .wo_d(nx_wo[159:0]),
        .rb_v(x_rbv), .rb_d(x_rbd), .e_v(xe_v), .e_c(xe_c), .e_hh(xe_hh), .e_kk(xe_kk), .e_dd(xe_dd), .fault(f_xf));
    // eg (Engram scalar finish, replicated in every slice: same operands, same order, same bits)
    ot_s81sl_eg u_eg (.clk(clk), .rst_n(rst_n), .eps(x_eps), .scale(x_scale), .i_v(xe_v), .i_c(xe_c), .i_hh(xe_hh),
        .i_kk(xe_kk), .i_dd(xe_dd), .g_v(eg_v), .g_c(eg_c), .g(eg_d), .fault(f_eg));
    // capture root: return lanes through DR relay stages
    wire [8*70-1:0] rt_q;
    ot_s81sl_rly #(.W(8 * 70), .D(DR)) u_rt (.clk(clk), .d(rt), .q(rt_q));
    // cap ports (e979ee6a7): rt_w = lanes 0..3 (W frame column), rt_e = lanes 4..7; capture writes to leaves 0..2 on its
    // S face and leaves 3, 4 on its N face, 2 ports a leaf (leaf-major, as cw_*_x)
    ot_s81sl_capc2 u_cap (.clk(clk), .rst_n(rst_n), .rt_w(rt_q[279:0]), .rt_e(rt_q[559:280]), .cfg_v(cfg_v), .cfg_d(cfg_d),
        .cw_s_v(cw_v_x[5:0]), .cw_s_a(cw_a_x[71:0]), .cw_s_d(cw_d_x[191:0]),
        .cw_n_v(cw_v_x[9:6]), .cw_n_a(cw_a_x[119:72]), .cw_n_d(cw_d_x[319:192]), .fault(f_cap));
    // x chains: the frame cfifo ingress word (dsfd_cfifo_crs): xd = {record xw[564:0], marker} (566 b, lanes 0..2),
    // xd2 = {record xw[1100:565], valid copy xw[0], marker} (538 b); marker = the slice's released reset (the forwarded
    // epoch marker of ot_s81_static_column_ingress_hr), from a registered relay of rst_n
    reg [1:0] mkq;
    always @(posedge clk or negedge rst_n) if (!rst_n) mkq <= 2'b00; else mkq <= {mkq[0], 1'b1};
    wire [1103:0] xw4 = {xw_d[1100:565], xw_d[0], mkq[1], xw_d[564:0], mkq[1]};
    genvar c;
    generate for (c = 0; c < 4; c = c + 1) begin : g_xc
        ot_s81sl_rly #(.W(1104), .D(DX)) u_x (.clk(clk), .d(xw4), .q(xc[1104 * c +: 1104]));
    end endgenerate
    // slice fault (sticky in every sub-leaf), registered
`ifdef OT_RD_SLICE
    wire f_leafs = (|f_lf) | (|f_dn);
`else
    wire f_leafs = |f_lf;
`endif
    reg flt;
`ifdef OT_S81SL_RBWAIT
    always @(posedge clk) flt <= f_leafs | f_xg | f_xr | f_cap | f_xf | f_eg | f_rbw;
`else
    always @(posedge clk) flt <= f_leafs | f_xg | f_xr | f_cap | f_xf | f_eg;
`endif
    assign fault = flt;
endmodule
