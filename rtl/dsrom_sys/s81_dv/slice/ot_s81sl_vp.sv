`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81-SLICE (stream 0cm, 2026-10-17): vp = the store + hc_post sub-leaf of one BEAT of a DV vector slice (x5 per slice,
// own clock root).  It owns the beat leaf's control (one command word a cycle from the slice centre, fixed latency, no
// handshake) and drives its vn (h store / norm) over registered seams.
//
//   leaf store  2 x ot_sram_1r1w_512x128_m4 (16 KiB): row r (128 b = 4 FP32 words) in bank r[0] at r >> 1; one read and
//               one write per bank per cycle.  Writers: capture (2 word ports, from the centre's return decode), row
//               writes from the centre (ring / config / collective), the h store-out.  Readers: gain load, hc_post
//               coefficients and y, h load, row reads to the centre.  Two accesses to one bank port in a cycle are a
//               schedule violation (sticky fault), never arbitrated.
//   hc_post     16 x ot_dsrom_su_hcpost_lane_pr (the closed pin-registered HC lane, ML 7 / AL 6: the golden
//               out[k][e] = BF16(y*post[k] + (r3*c[3][k] + (r2*c[2][k] + (r0*c[0][k] + r1*c[1][k]))))); lane 4k + i
//               computes copy k of element i of a half sub-beat: 16 cycles for the beat's 4 x 64 outputs, written back
//               in place into vn's h store.
// Commands (c_d): [3:0] op, [13:4] a0, [23:14] a1, [31:24] n, [159:32] imm.
//   1 GAIN  a0: 16 rows (64 FP32 gains, element order) -> vn wl rows 0..7
//   2 POST  a0: coefficient rows in the G-unit's order (dsdv_gunit_l5 CTL rows R .. R + 5 = pre, post, comb rows 0..3):
//           row a0 = post[k] at word k, rows a0 + 1 + j = comb[j][k] at word k (so POST a0 = R + 1); a1: y rows (element
//           order).  (S81-SLICE 10-18: was comb rows a0..a0+3 then post a0+4; changed on the vp side only, the G-unit
//           write order is unchanged.)
//   3 HLOAD a0: 32 rows (half row i = sub-beat i>>1, half i&1: rows a0 + 2i, a0 + 2i + 1 = vn's 256-b half-row layout)
//   4 HSTORE a0: the inverse of HLOAD (h -> leaf store)
//   5 NORM  imm[127:0] = the hc_pre coefficients -> vn n_go; n[0] / n[1] = gather the q / BF16 family, a1[7:0] = the
//           vector's global beat index (5 sid + k for h vectors) -> vq mode.  n_go one edge after the command flop.
//   7 NORMR as NORM, but hc_pre = leaf row a0 (pre[k] at word k: the G-unit's CTL row R, written at runtime by
//           dsdv_gunit_l5 via the centre's row writes) -- the compiler-visible static-row form; imm unused.  A one-step
//           sequencer op (one bank read): n_go / m_v leave 3 edges later than NORM's (command flop + 1: read address,
//           macro output register, step register, output flop), so it obeys the one-op-at-a-time rule and the bank-port
//           rules like any read op.  A NORM issued in the cycle NORMR completes is a schedule violation (sticky fault).
//   6 RDOUT a0, n: n row pairs (a0 + 2i, a0 + 2i + 1) -> lo (to the centre: ring / collective sends)
//   8..15  SU ops: forwarded unchanged to the beat's vs sub-leaf (s_v / s_d, one edge), which runs them on its own
//          fixed timeline through the extension port: row-pair reads (x_rv / x_ra -> x_qv / x_qd, 4 edges: vp pin flop,
//          macro, output register, vp output flop) and row-pair writes (x_wv / x_wa / x_wm / x_wd).  vs never
//          overlaps a vp op on a bank port (compiler slots); an overlap is a sticky fault here.
// Every input lands in a flop; every output leaves a flop.
//
// SR (DIE-S81-85 2026-11-09, COORD pin-cycle ruling for the S81 leaf G2 setup class t16 / t27 / t42; default 0 = the
// netlist above exactly; OT_S81SL_VP_SRAMREG sets 1): one register stage between the vp logic and the leaf store.
// Every leaf-store pin (r_ce / r_addr / w_ce / w_addr / wd / w_mask of u_b0 and u_b1) is driven by a flop, the read
// step tags wait one more edge, the hc_post write-back waits one more edge (one more per-lane output station), and the
// NORM / SU pass-through outputs wait one more edge.  Contract: ot_s81sl_vp #(.SR(1)) == ot_s81sl_vp #(.SR(0)) with
// every output except the vn read request (hr_v / hr_j / hr_hf, unchanged so the hq return is unchanged) exactly one
// clk later, for any input sequence whose POSTs do not overwrite the coefficient rows (cf) while an earlier POST's
// lanes still read them (already a schedule violation at SR 0: the cf write lands one edge later at SR 1, so only such
// overlapping-POST streams can differ).  Store order is preserved: every read and every write moves by the same edge.
// The parent pays the cycle on the vp ops (compiler pin-cycle table: vp read / NORM / SU-forward latency + 1).
// ---------------------------------------------------------------------------------------------------------------------
`ifdef OT_S81SL_VP_SRAMREG
`define OT_S81SL_VP_SR_DEFAULT 1
`else
`define OT_S81SL_VP_SR_DEFAULT 0
`endif
// WRP (TL-LEAF42SETUP 11-14, 0 cycles): the leaf-store WRITE port is decoded before its flops (g_wr1 / ot_s81sl_vpw below)
// instead of muxed after the pin flops.  OT_S81SL_VP_WRITEPORT sets the default 1; 0 = the netlist above exactly.
// The routed S81 leaves were built from a copy of this file whose default was 1: their rebuilds need OT_S81SL_VP_WRITEPORT.
`ifdef OT_S81SL_VP_WRITEPORT
`define OT_S81SL_VP_WRP_DEFAULT 1
`else
`define OT_S81SL_VP_WRP_DEFAULT 0
`endif
`ifdef OT_S81SL_VP_XR
`define OT_S81SL_VP_XR_DEFAULT 1
`else
`define OT_S81SL_VP_XR_DEFAULT 0
`endif
// S81-STRIP-XR: XR = write-port input stage (see ot_s81sl_vpw)
// CFX (FABLE-FIX-S81-LEAF 11-19 / 11-20 overlay, r713 close by construction; S81 leaf vp-glue TT class): ONE more cycle on the
// hc_post POST path so the coefficient rows are written register to register.  With CFX = 1:
//   cf is written one edge later, from yrow_d[0] (= q1r one edge later, a flop beside the store) under cfs one edge later;
//   the POST lanes issue one edge later (lane_v, ly from the y-row line one stage deeper, lr from hq held one edge);
//   the write-back tag waits one edge more.  hr (the vn read request) and the pin-time fault terms keep their cycle.
// Contract: ot_s81sl_vp #(.CFX(1)) == ot_s81sl_vp #(.CFX(0)) with the hc_post write-back (hw_v / hw_j / hw_hf / hw_d of a lane
// result) exactly one clk later and every other output in the same cycle.  The parent pays the cycle on the POST write-back.
`ifdef OT_S81SL_VP_CFX
`define OT_S81SL_VP_CFX_DEFAULT 1
`else
`define OT_S81SL_VP_CFX_DEFAULT 0
`endif
// RQ (S81-SVC-FORM 12-05, t24 leaf post-place cone driver_sa0_q -> ra_e_r: sa0 + 2 si, + 1, bank swap mux and the sequencer case in ONE cycle,
// 11 gates, TT -365.7 ps): the read-row address is kept in two registers (rwa0 = sa0 + step, rwa1 = rwa0 + 1) stepped incrementally, so the
// adder leaves the cone (flop -> bank-swap mux -> ra_e_r).  Zero cycles: ot_s81sl_vp #(.RQ(1)) == ot_s81sl_vp #(.RQ(0)) on every output,
// every cycle, for any input stream (tb_vp_rq.sv, run_vp_rq_bench.sh).  Default 0 = the netlist above exactly; OT_S81SL_VP_RQ sets 1.
`ifdef OT_S81SL_VP_RQ
`define OT_S81SL_VP_RQ_DEFAULT 1
`else
`define OT_S81SL_VP_RQ_DEFAULT 0
`endif
module ot_s81sl_vp #(
    parameter integer XR = `OT_S81SL_VP_XR_DEFAULT,
    parameter integer ML = 7,
    parameter integer AL = 6,
    parameter integer HPL = 1 + ML + 4 * AL + 1,     // lane_pr latency: pin flop + mul + 4 adds + BF16 output register
    // S81-PLAN R3 (10-25): core<->core stations of the leaf plan (die_plan internal_stations, class h = vn <-> the 16
    // hc_post lanes), every one 0 by default (= the pre-R3 netlist exactly).  All signals of one interface get the SAME
    // depth, every lane the same depth (static schedule: the compiler sees one fixed latency):
    //   CS_HI_D   stations on every lane input (v, r0..r3, y, c0..c3, p), tree form: the first CS_HI_GS stages are shared
    //             by a group of CS_H_G lanes (u_cst_hi_g<g> = g_hig[g].u_cst), the remaining CS_HI_D - CS_HI_GS are per
    //             lane (g_ln[l].u_cst_hi)
    //   CS_HO_D   stations on every lane output (vo, o, fault): CS_HO_D - CS_HO_GS per lane (g_ln[l].u_cst_ho) first,
    //             then CS_HO_GS shared per group (g_hog[g].u_cst)
    //   HQX       extra edges of the leaf's vn seam round trip hr -> hq (the leaf passes CS_VNI_D + CS_VNO_D)
    // Every fixed vp timeline that crosses these seams is derived from them: hc_post write-back = HPL + CS_HI_D +
    // CS_HO_D (+ HQX on the half-row tag), POST lane issue and HSTORE capture + HQX.
    parameter integer CS_HI_D = 0,
    parameter integer CS_HI_GS = 0,
    parameter integer CS_HO_D = 0,
    parameter integer CS_HO_GS = 0,
    parameter integer CS_H_G = 4,
    parameter integer HQX = 0,
    parameter integer RQ = `OT_S81SL_VP_RQ_DEFAULT,   // read-row address registers, 0 cycles (see RQ above)
    parameter integer CFX = `OT_S81SL_VP_CFX_DEFAULT,  // +1 cycle on the hc_post POST path, cf written register to register (see CFX above)
    parameter integer SR = `OT_S81SL_VP_SR_DEFAULT, parameter integer CFR = 0, parameter integer WRP = `OT_S81SL_VP_WRP_DEFAULT, parameter integer SELREP = `ifdef OT_S81SL_VP_SELREP 1 `else 0 `endif  // WRP: see g_wr1; CFR (TYPE-SAFE-5 11-10): the SR cf row-select flops alone (0 cycles; see g_cfs)
) (
    input  wire          clk,
    input  wire          rst_n,
    input  wire          c_v,
    input  wire [159:0]  c_d,
    // row-pair writes from the centre: rows sw_a (sw_d[127:0], word mask sw_m[3:0]) and sw_a + 1 ([255:128], sw_m[7:4])
    input  wire          sw_v,
    input  wire [9:0]    sw_a,
    input  wire [7:0]    sw_m,
    input  wire [255:0]  sw_d,
    // capture word writes (2 ports): word address [11:0] = {row 10, word 2}
    input  wire [1:0]    cw_v,
    input  wire [23:0]   cw_a,
    input  wire [63:0]   cw_d,
    // row-pair reads to the centre
    output reg           lo_v,
    output reg  [255:0]  lo_d,
    // vs seam (SU ops): command pass-through and the leaf-store extension port
    output reg           s_v,
    output reg  [159:0]  s_d,
    input  wire          x_rv,
    input  wire [9:0]    x_ra,
    output reg           x_qv,
    output reg  [255:0]  x_qd,
    input  wire          x_wv,
    input  wire [9:0]    x_wa,
    input  wire [7:0]    x_wm,
    input  wire [255:0]  x_wd,
    // vn seam
    output reg           hw_v, output reg [2:0] hw_j, output reg hw_hf, output reg [255:0] hw_d,
    output reg           hr_v, output reg [2:0] hr_j, output reg hr_hf,
    input  wire          hq_v, input wire [255:0] hq_d,
    output reg           n_go, output reg [127:0] n_pre,
    output reg           m_v, output reg m_q, output reg m_b, output reg [7:0] m_i,
    output reg           wl_v, output reg [2:0] wl_i, output reg [255:0] wl_d,
    output reg           fault
);
    // XR delays the store write by the input stage of ot_s81sl_vpw; without WRP the write would not move while the lanes do.
    generate if (XR != 0 && WRP == 0) begin : g_bad_xr $error("ot_s81sl_vp: XR needs WRP (OT_S81SL_VP_WRITEPORT)"); end endgenerate
    localparam [3:0] OP_GAIN = 4'd1, OP_POST = 4'd2, OP_HLOAD = 4'd3, OP_HSTORE = 4'd4, OP_NORM = 4'd5, OP_RDOUT = 4'd6, OP_NORMR = 4'd7;
    // XR: one more local HI stage per lane and one more reset relay stage.
    localparam integer CS_HI_E = CS_HI_D + XR;
    localparam integer RREG = (XR != 0) ? 20 : 4;
    wire [RREG-1:0] rsv;
    ot_rst_relay #(.REGIONS(RREG), .SYNC_STAGES(2), .TREE_STAGES(1 + XR)) u_rr (.clk(clk), .rst_n_in(rst_n), .rst_n(rsv));
    wire rs_c = rsv[0], rs_s = rsv[1], rs_p = rsv[2], rs_o = rsv[3];
    // Same reset edge as rs_p, one kept driver per lane at XR1.
    wire [15:0] rs_ln;
    generate if (XR != 0) begin : g_lane_reset
        assign rs_ln = rsv[19:4];
    end else begin : g_common_reset
        assign rs_ln = {16{rs_p}};
    end endgenerate
    // PATH-S81 (10-25): loop / temp integers are block-local (one module-scope i, k was written by four always blocks:
    // a multiply-driven variable for slang -> 12,800 MULTI_DRIVEN bits in the v10 strict bind, 160 a leaf)

    // ---------------------------------------------------------------- input pin flops
    reg cv_c, swv_c, hqv_c, xrv_c, xwv_c; reg [1:0] cwv_c; reg [9:0] xra_c, xwa_c; reg [7:0] xwm_c; reg [255:0] xwd_c;
    reg [159:0] cd_c; reg [9:0] swa_c; reg [7:0] swm_c; reg [255:0] swd_c; reg [23:0] cwa_c; reg [63:0] cwd_c;
    reg [255:0] hqd_c;
    always @(posedge clk or negedge rs_c)
        if (!rs_c) begin cv_c <= 1'b0; swv_c <= 1'b0; cwv_c <= 2'b00; hqv_c <= 1'b0; xrv_c <= 1'b0; xwv_c <= 1'b0; end
        else begin cv_c <= c_v; swv_c <= sw_v; cwv_c <= cw_v; hqv_c <= hq_v; xrv_c <= x_rv; xwv_c <= x_wv; end
    always @(posedge clk) begin
        xra_c <= x_ra; xwa_c <= x_wa; xwm_c <= x_wm; xwd_c <= x_wd;
        cd_c <= c_d; swa_c <= sw_a; swm_c <= sw_m; swd_c <= sw_d; cwa_c <= cw_a; cwd_c <= cw_d; hqd_c <= hq_d;
    end
    wire [3:0] op = cd_c[3:0]; wire [9:0] a0 = cd_c[13:4], a1 = cd_c[23:14]; wire [7:0] cn = cd_c[31:24];

    // ---------------------------------------------------------------- sequencer (one op at a time; fixed timelines)
    reg [3:0] sop; reg [7:0] si, sn; reg [9:0] sa0, sa1; reg [1:0] sqb; reg srun;
    always @(posedge clk or negedge rs_s)
        if (!rs_s) begin srun <= 1'b0; si <= 8'd0; sop <= 4'd0; end
        else if (cv_c && op != OP_NORM && !op[3]) begin
            srun <= 1'b1; sop <= op; si <= 8'd0; sa0 <= a0; sa1 <= a1; sqb <= cn[1:0];
            sn <= (op == OP_GAIN) ? 8'd8 : (op == OP_POST) ? 8'd21 : (op == OP_HLOAD || op == OP_HSTORE) ? 8'd16 :
                  (op == OP_NORMR) ? 8'd1 : cn;
        end else if (srun) begin
            si <= si + 8'd1;
            if (si == sn - 8'd1) srun <= 1'b0;
        end
    wire busy_hit = cv_c && op != OP_NORM && !op[3] && srun;     // an op issued over a running op: schedule violation

    // per-cycle leaf-store reads (bank 0 / bank 1 row) and their purpose, by op and step
    //   GAIN   step i: rows a0 + 2i, a0 + 2i + 1 -> wl row i
    //   POST   steps 0..4: coefficient row a0 + s (one bank: s 0 = post, 1..4 = comb rows 0..3); steps 5..20: y row
    //          a1 + (s - 5) and h half row (s - 5)
    //   NORMR  step 0: row a0 (one bank) = hc_pre
    //   HLOAD  step i: rows a0 + 2i, + 1 -> hw half row i
    //   HSTORE step i: h half row i read (vn) -> written two edges + vn latency later
    //   RDOUT  step i: rows a0 + 2i, + 1 -> lo
    reg [9:0] ra_e, ra_o; reg re_e, re_o;
    reg [9:0] rr0, rr1;
    reg [9:0] rwa0, rwa1;     // RQ: rwa0 = the row address of step si (sa0 + 2 si / sa0 + si / sa1 + si - 5), rwa1 = rwa0 + 1 (GAIN / HLOAD / RDOUT)
    always @(posedge clk) begin
        if (cv_c && op != OP_NORM && !op[3]) begin rwa0 <= a0; rwa1 <= a0 + 10'd1; end
        else if (srun) begin
            if (sop == OP_POST || sop == OP_NORMR) rwa0 <= (si == 8'd255) ? sa0 : (si == 8'd4) ? sa1 : rwa0 + 10'd1;
            else begin
`ifdef OT_S81SL_VP_MUT_RQ
                rwa0 <= (si[6:0] == 7'd127) ? sa0 : rwa0 + 10'd3;     // bench mutant (must FAIL)
`else
                rwa0 <= (si[6:0] == 7'd127) ? sa0 : rwa0 + 10'd2;
`endif
                rwa1 <= (si[6:0] == 7'd127) ? sa0 + 10'd1 : rwa1 + 10'd2;
            end
        end
    end
    always @(*) begin
        re_e = 1'b0; re_o = 1'b0; ra_e = 10'd0; ra_o = 10'd0;
        rr0 = (RQ != 0) ? rwa0 : sa0 + {si[6:0], 1'b0}; rr1 = (RQ != 0) ? rwa1 : rr0 + 10'd1;
        if (xrv_c) begin re_e = 1'b1; re_o = 1'b1; ra_e = xra_c[0] ? xra_c + 10'd1 : xra_c; ra_o = xra_c[0] ? xra_c : xra_c + 10'd1; end
        if (srun) case (sop)
            OP_GAIN, OP_HLOAD, OP_RDOUT: begin re_e = 1'b1; re_o = 1'b1; ra_e = rr0[0] ? rr1 : rr0; ra_o = rr0[0] ? rr0 : rr1; end
            OP_POST, OP_NORMR: begin
                if (si < 8'd5) begin rr0 = (RQ != 0) ? rwa0 : sa0 + si[2:0]; if (rr0[0]) begin re_o = 1'b1; ra_o = rr0; end
                                                       else begin re_e = 1'b1; ra_e = rr0; end end
                else begin rr0 = (RQ != 0) ? rwa0 : sa1 + (si - 8'd5); if (rr0[0]) begin re_o = 1'b1; ra_o = rr0; end
                                                    else begin re_e = 1'b1; ra_e = rr0; end end
            end
            default: ;
        endcase
    end
    // GAIN / HLOAD / RDOUT need an even base: an odd a0 swaps the banks (rows a0 + 2i even/odd fixed by a0[0])
    wire swp = sa0[0] && (sop == OP_GAIN || sop == OP_HLOAD || sop == OP_RDOUT);
    wire xrcol = xrv_c && srun && sop != OP_HSTORE;   // the extension read shares the sequencer's read ports

    // ---------------------------------------------------------------- leaf store: write port selection per bank
    // writers: row write (sw), capture port 0 / 1, HSTORE (two rows a cycle)
    reg [1:0] wv; reg [8:0] wa [0:1]; reg [127:0] wd [0:1]; reg [127:0] wm [0:1]; reg wcol;
    reg hs_v; reg [9:0] hs_a; reg [255:0] hs_d;    // HSTORE write-back (registered from hq)
    reg [2:0] nw [0:1];
    generate if (WRP == 0) begin : g_wr0
    always @(*) begin : b_wr
        integer i, k;
        wv = 2'b00; wcol = 1'b0;
        for (k = 0; k < 2; k = k + 1) begin wa[k] = 9'd0; wd[k] = 128'd0; wm[k] = 128'd0; nw[k] = 3'd0; end
        if (swv_c) begin
            // row a -> bank a[0] at a >> 1; row a + 1 -> the other bank at (a + 1) >> 1 (a word mask of 0 skips a row)
            k = swa_c[0];
            if (|swm_c[3:0]) begin wv[k] = 1'b1; wa[k] = swa_c[9:1]; wd[k] = swd_c[127:0]; nw[k] = nw[k] + 3'd1;
                for (i = 0; i < 4; i = i + 1) wm[k][32 * i +: 32] = {32{swm_c[i]}}; end
            if (|swm_c[7:4]) begin wv[1 - k] = 1'b1; wa[1 - k] = swa_c[9:1] + {8'd0, swa_c[0]}; wd[1 - k] = swd_c[255:128];
                nw[1 - k] = nw[1 - k] + 3'd1;
                for (i = 0; i < 4; i = i + 1) wm[1 - k][32 * i +: 32] = {32{swm_c[4 + i]}}; end
        end
        for (i = 0; i < 2; i = i + 1)
            if (cwv_c[i]) begin
                k = cwa_c[12 * i + 2]; wv[k] = 1'b1; wa[k] = cwa_c[12 * i + 3 +: 9];
                wd[k] = {4{cwd_c[32 * i +: 32]}}; wm[k] = 128'd0; wm[k][32 * cwa_c[12 * i +: 2] +: 32] = {32{1'b1}};
                nw[k] = nw[k] + 3'd1;
            end
        if (xwv_c) begin
            k = xwa_c[0];
            if (|xwm_c[3:0]) begin wv[k] = 1'b1; wa[k] = xwa_c[9:1]; wd[k] = xwd_c[127:0]; nw[k] = nw[k] + 3'd1;
                for (i = 0; i < 4; i = i + 1) wm[k][32 * i +: 32] = {32{xwm_c[i]}}; end
            if (|xwm_c[7:4]) begin wv[1 - k] = 1'b1; wa[1 - k] = xwa_c[9:1] + {8'd0, xwa_c[0]}; wd[1 - k] = xwd_c[255:128];
                nw[1 - k] = nw[1 - k] + 3'd1;
                for (i = 0; i < 4; i = i + 1) wm[1 - k][32 * i +: 32] = {32{xwm_c[4 + i]}}; end
        end
        if (hs_v) begin
            wv = 2'b11; wa[0] = hs_a[9:1]; wa[1] = hs_a[9:1];
            wd[hs_a[0]] = hs_d[127:0]; wd[!hs_a[0]] = hs_d[255:128];
            wm[0] = {128{1'b1}}; wm[1] = {128{1'b1}}; nw[0] = nw[0] + 3'd1; nw[1] = nw[1] + 3'd1;
        end
        wcol = (nw[0] > 3'd1) || (nw[1] > 3'd1);
    end
    end endgenerate
    wire [127:0] rq0, rq1;
    // SR: the store pins leave flops (m_* = what the macros see); SR 0: wires
    wire m_re_e, m_re_o, m_wv0, m_wv1; wire [8:0] m_ra_e, m_ra_o, m_wa0, m_wa1; wire [127:0] m_wd0, m_wd1, m_wm0, m_wm1;
    generate if (SR != 0) begin : g_sr
        reg re_e_r, re_o_r; reg [1:0] wv_r; reg [8:0] ra_e_r, ra_o_r, wa0_r, wa1_r; reg [127:0] wd0_r, wd1_r, wm0_r, wm1_r;
        always @(posedge clk or negedge rs_s) if (!rs_s) begin re_e_r <= 1'b0; re_o_r <= 1'b0; wv_r <= 2'b00; end
            else begin re_e_r <= re_e; re_o_r <= re_o; wv_r <= wv; end
        always @(posedge clk) begin
            ra_e_r <= ra_e[9:1]; ra_o_r <= ra_o[9:1]; wa0_r <= wa[0]; wa1_r <= wa[1];
            wd0_r <= wd[0]; wd1_r <= wd[1]; wm0_r <= wm[0]; wm1_r <= wm[1];
        end
        assign m_re_e = re_e_r; assign m_re_o = re_o_r; assign m_wv0 = wv_r[0]; assign m_wv1 = wv_r[1];
        assign m_ra_e = ra_e_r; assign m_ra_o = ra_o_r; assign m_wa0 = wa0_r; assign m_wa1 = wa1_r;
        assign m_wd0 = wd0_r; assign m_wd1 = wd1_r; assign m_wm0 = wm0_r; assign m_wm1 = wm1_r;
    end else begin : g_nsr
        assign m_re_e = re_e; assign m_re_o = re_o; assign m_wv0 = wv[0]; assign m_wv1 = wv[1];
        assign m_ra_e = ra_e[9:1]; assign m_ra_o = ra_o[9:1]; assign m_wa0 = wa[0]; assign m_wa1 = wa[1];
        assign m_wd0 = wd[0]; assign m_wd1 = wd[1]; assign m_wm0 = wm[0]; assign m_wm1 = wm[1];
    end endgenerate
    ot_sram_1r1w_512x128_m4_r0c0 u_b0 (.clk(clk), .r_ce_in(m_re_e), .r_addr_in(m_ra_e), .rd_out(rq0),
        .w_ce_in(m_wv0), .w_addr_in(m_wa0), .wd_in(m_wd0), .w_mask_in(m_wm0));
    ot_sram_1r1w_512x128_m4_r0c0 u_b1 (.clk(clk), .r_ce_in(m_re_o), .r_addr_in(m_ra_o), .rd_out(rq1),
        .w_ce_in(m_wv1), .w_addr_in(m_wa1), .wd_in(m_wd1), .w_mask_in(m_wm1));
    // macro output registers + the step that launched the read (2 edges: address edge, output register)
    reg [127:0] q0, q1; reg [3:0] dop; reg [7:0] dsi; reg dv, dodd, dswp;
    reg [3:0] dop1; reg [7:0] dsi1; reg dv1, dodd1, dswp1;
    reg [9:0] dmq1, dmq;                                      // NORMR: {n[1:0], a1[7:0]} riding with the read step
    reg xr1, xr2, xsw1, xsw2;
    // SR: the step that launched the read waits one more edge with the store-pin flops (t_* = the tag at the pins)
    wire t_srun, t_xrv, t_xsw, t_odd, t_swp; wire [3:0] t_op; wire [7:0] t_si; wire [9:0] t_mq;
    generate if (SR != 0) begin : g_srt
        reg srun_r, xrv_r; reg [3:0] op_r; reg [7:0] si_r; reg xsw_r, odd_r, swp_r; reg [9:0] mq_r;
        always @(posedge clk or negedge rs_s) if (!rs_s) begin srun_r <= 1'b0; xrv_r <= 1'b0; end
            else begin srun_r <= srun; xrv_r <= xrv_c; end
        always @(posedge clk) begin op_r <= sop; si_r <= si; xsw_r <= xra_c[0]; odd_r <= re_o && !re_e; swp_r <= swp;
            mq_r <= {sqb, sa1[7:0]}; end
        assign t_srun = srun_r; assign t_xrv = xrv_r; assign t_op = op_r; assign t_si = si_r; assign t_xsw = xsw_r;
        assign t_odd = odd_r; assign t_swp = swp_r; assign t_mq = mq_r;
    end else begin : g_nsrt
        assign t_srun = srun; assign t_xrv = xrv_c; assign t_op = sop; assign t_si = si; assign t_xsw = xra_c[0];
        assign t_odd = re_o && !re_e; assign t_swp = swp; assign t_mq = {sqb, sa1[7:0]};
    end endgenerate
    always @(posedge clk) begin q0 <= rq0; q1 <= rq1; xsw1 <= t_xsw; xsw2 <= xsw1; end  localparam integer XSWPRE = `ifdef OT_S81SL_VP_XSWPRE 1 `else 0 `endif ; wire [255:0] xq_pre; generate if (XSWPRE != 0) begin : g_xqp wire [255:0] xqp_a = {rq0, rq1}, xqp_b = {rq1, rq0}; for (genvar gp = 0; gp < 8; gp = gp + 1) begin : g_b (* keep *) reg s; reg [31:0] r; always @(posedge clk) begin s <= t_xsw; r <= s ? xqp_a[32 * gp +: 32] : xqp_b[32 * gp +: 32]; end assign xq_pre[32 * gp +: 32] = r; end end else begin : g_nxqp assign xq_pre = 256'd0; end endgenerate  /* S81-VP-XSWPRE */  wire [255:0] xq_sel; generate if (SELREP != 0) begin : g_xsr (* keep *) reg [7:0] q; always @(posedge clk) q <= {8{xsw1}}; wire [255:0] xq_a = {q0, q1}, xq_b = {q1, q0}; genvar gx; for (gx = 0; gx < 8; gx = gx + 1) begin : g_x assign xq_sel[32 * gx +: 32] = q[gx] ? xq_a[32 * gx +: 32] : xq_b[32 * gx +: 32]; end end else begin : g_nxsr assign xq_sel = 256'd0; end endgenerate  // S81-VP-SELREP
    always @(posedge clk or negedge rs_s) if (!rs_s) begin xr1 <= 1'b0; xr2 <= 1'b0; end else begin xr1 <= t_xrv; xr2 <= xr1; end
    always @(posedge clk or negedge rs_s)
        if (!rs_s) begin dv1 <= 1'b0; dv <= 1'b0; end
        else begin dv1 <= t_srun; dv <= dv1; end
    always @(posedge clk) begin
        dop1 <= t_op; dsi1 <= t_si; dodd1 <= t_odd; dswp1 <= t_swp; dmq1 <= t_mq;
        dop <= dop1; dsi <= dsi1; dodd <= dodd1; dswp <= dswp1; dmq <= dmq1;
    end
    // S81-STRIP-XR DSR (FABLE-PD-S81-STRIP fix 3, t62 dswp -> hw_d -548 ps): dswp selects all 3 x 256 output
    // register bits (hw_d / wl_d / lo_d).  With XR the select is DSR kept copies of the dswp flop, one per
    // 128 / DSR bits of qe / qo, loaded from dswp1 like dswp itself: dswp_q[g](t) == dswp(t), cycle-exact.
    localparam integer DSR = (XR != 0) ? 16 : 1;
    wire [127:0] qe, qo;
    generate if (DSR > 1) begin : g_dsr
        (* keep *) reg [DSR-1:0] dswp_q;
        always @(posedge clk) dswp_q <= {DSR{dswp1}};
        for (genvar g = 0; g < DSR; g = g + 1) begin : g_g
            assign qe[g * (128 / DSR) +: 128 / DSR] = dswp_q[g] ? q1[g * (128 / DSR) +: 128 / DSR] : q0[g * (128 / DSR) +: 128 / DSR];
            assign qo[g * (128 / DSR) +: 128 / DSR] = dswp_q[g] ? q0[g * (128 / DSR) +: 128 / DSR] : q1[g * (128 / DSR) +: 128 / DSR];
        end
    end else begin : g_ndsr
        assign qe = dswp ? q1 : q0; assign qo = dswp ? q0 : q1;
    end endgenerate   // rows a0 + 2i (first) / a0 + 2i + 1 (second)
    wire [127:0] q1r; generate if (XSWPRE != 0) begin : g_q1p for (genvar go = 0; go < 8; go = go + 1) begin : g_b (* keep *) reg s; reg [15:0] r; always @(posedge clk) begin s <= t_odd; r <= s ? rq1[16 * go +: 16] : rq0[16 * go +: 16]; end assign q1r[16 * go +: 16] = r; end end else begin : g_nq1p assign q1r = dodd ? q1 : q0; end endgenerate                        // POST: the one row read this step

    // ---------------------------------------------------------------- hc_post: coefficients, operands, lanes
    reg [31:0] cf [0:19];
    reg [31:0] yv [0:3];
`ifndef OT_S81SL_VP_MUT_POSTLAST
    // cf row select (one-hot: [0] = post row -> cf[16 + k], [j] = comb row j - 1 -> cf[4 (j - 1) + k]).  SR: decoded one
    // edge early from the dv1 stage into 5 flops, so the dv / dop / dsi flops do not drive the 640-bit decode (G2 path)
    wire [4:0] cfs;
    generate if (SR != 0 || CFR != 0) begin : g_cfs  // CFR at SR 0: cfs_r(t) = f(dv1, dop1, dsi1)(t-1) = f(dv, dop, dsi)(t), cycle-exact
        reg [4:0] cfs_r;
        always @(posedge clk or negedge rs_s) if (!rs_s) cfs_r <= 5'd0;
            else for (int j = 0; j < 5; j = j + 1) cfs_r[j] <= dv1 && dop1 == OP_POST && dsi1 == j;
        assign cfs = cfs_r;
    end else begin : g_ncfs
        for (genvar j = 0; j < 5; j = j + 1) begin : g_j
            assign cfs[j] = dv && dop == OP_POST && dsi == j;
        end
    end endgenerate
    wire [4:0] cfw; wire [127:0] cfd;                         // CFX: the select and the row one edge later (g_cfx below)
`ifdef OT_S81SL_VP_SETUPREG
    // S81-VP-SETUPREG: one kept copy of the row select per 32-bit word, so one select flop drives 32 cf D pins, not 128
    // (t58 -79.5 ps: cfs_x -> 640 cf flops).  cfw4[5 i + j](t) == cfw[j](t).
    wire [19:0] cfw4;
    for (genvar wi = 0; wi < 4; wi = wi + 1) begin : g_cfw
        (* keep *) reg [4:0] q;
        always @(posedge clk or negedge rs_s) if (!rs_s) q <= 5'd0; else q <= cfs;
        if (CFX != 0) begin : g_x assign cfw4[5 * wi +: 5] = q; end
        else begin : g_nx assign cfw4[5 * wi +: 5] = cfw; end
    end
    always @(posedge clk)
        for (int i = 0; i < 4; i = i + 1) begin
            if (cfw4[5 * i]) cf[16 + i] <= cfd[32 * i +: 32];
            for (int j = 1; j < 5; j = j + 1) if (cfw4[5 * i + j]) cf[4 * (j - 1) + i] <= cfd[32 * i +: 32];
        end
`else
    always @(posedge clk)
        for (int i = 0; i < 4; i = i + 1) begin
            if (cfw[0]) cf[16 + i] <= cfd[32 * i +: 32];
            for (int j = 1; j < 5; j = j + 1) if (cfw[j]) cf[4 * (j - 1) + i] <= cfd[32 * i +: 32];
        end
`endif
`else
    always @(posedge clk)
        if (dv && dop == OP_POST && dsi < 8'd5)
            for (int i = 0; i < 4; i = i + 1)
                cf[4 * dsi + i] <= q1r[32 * i +: 32];   // bench mutant: the old order (comb rows a0..a0+3, post a0+4)
`endif
    // POST step s >= 5 (cycle T): the y row read and the h half-row request (hr) leave together; the y row is at q in
    // T + 2 (macro + output register) and at yrow_d[2] in T + 5, the h half row at hqd_c in T + 5 (hr out flop, vn pin
    // flop, vn h macro edge, vn output flop, this leaf's pin flop): the lanes issue in T + 5.
    // S81-PLAN R3: the leaf's vn seam stations add HQX edges to the hr -> hq trip: the y row waits HQX more (YA)
    // SR: the y row is at q one edge later while hq is unchanged (hr is not delayed): it waits one edge less
    localparam integer YA = 2 + HQX - (SR != 0 ? 1 : 0);
    localparam integer YL = YA + (CFX != 0 ? 1 : 0);         // CFX: the lanes issue one edge later (hq still arrives with ydv[YA])
    reg [127:0] yrow_d [0:YL]; reg [YL:0] ydv;
    integer yj;
    always @(posedge clk or negedge rs_p) if (!rs_p) ydv <= {(YL + 1){1'b0}};
        else ydv <= {ydv[YL - 1:0], dv && dop == OP_POST && dsi >= 8'd5};
    always @(posedge clk) begin
        yrow_d[0] <= q1r; for (yj = 1; yj <= YL; yj = yj + 1) yrow_d[yj] <= yrow_d[yj - 1];
    end
    initial if (CFX != 0 && CFX != 1) $fatal(1, "ot_s81sl_vp: CFX must be 0 or 1");
    wire [255:0] hqd_l;                                       // the h half row the lanes capture (CFX: held one edge)
`ifndef OT_S81SL_VP_MUT_POSTLAST
    generate if (CFX != 0) begin : g_cfx
        reg [4:0] cfs_x; reg [255:0] hqd_x;
        always @(posedge clk or negedge rs_s) if (!rs_s) cfs_x <= 5'd0; else cfs_x <= cfs;
        always @(posedge clk) hqd_x <= hqd_c;
        assign cfw = cfs_x; assign cfd = yrow_d[0];
`ifndef OT_S81SL_VP_MUT_CFXHQ
        assign hqd_l = hqd_x;
`else
        assign hqd_l = hqd_c;                  // bench mutant: the h half row is not held with the later lane issue
`endif
    end else begin : g_ncfx
        assign cfw = cfs; assign cfd = q1r; assign hqd_l = hqd_c;
    end endgenerate
`else
    assign hqd_l = hqd_c;
`endif
    // lanes: r0..r3 = h copies (BF16 -> FP32 pattern), y = y[e], c_j = comb[j][k] (word 4j + k), p = post[k]
    wire [15:0] lv, lf; wire [31:16] lo [0:15];   // lane o[15:0] is constant 0: not a lane pin (OWNER DECISION 8)
    reg  lane_v; reg [31:0] lr [0:15][0:3]; reg [31:0] ly [0:15];
    // S81-PLAN R3: lane station trees (see CS_HI_* / CS_HO_*).  Lane bundle (256 b): {p, c3, c2, c1, c0, y, r3..r0 high
    // halves} (r*[15:0] are constant 0 at the lane: not carried).
    localparam integer NG = 16 / CS_H_G, GW = 256 * CS_H_G;
    localparam integer SRO = (SR != 0) ? 1 : 0;              // SR: one more per-lane output station (write-back + 1)
    initial begin
        if (CS_H_G < 1 || 16 % CS_H_G != 0) $fatal(1, "ot_s81sl_vp: CS_H_G must divide 16");
        if (CS_HI_GS < 0 || CS_HI_GS > CS_HI_D || CS_HO_GS < 0 || CS_HO_GS > CS_HO_D || HQX < 0)
            $fatal(1, "ot_s81sl_vp: station depths must satisfy 0 <= CS_H*_GS <= CS_H*_D, HQX >= 0");
        if (SR != 0 && SR != 1) $fatal(1, "ot_s81sl_vp: SR must be 0 or 1");
        if (WRP != 0 && WRP != 1) $fatal(1, "ot_s81sl_vp: WRP must be 0 or 1");
    end
    wire [4095:0] hi_s, hi_g; wire [NG-1:0] hiv_g;            // lane input bundles at the glue / after the group stages
    wire [16 * 18 - 1:0] ho_l;                               // lane output bundles {fault, vo, o[31:16]} after the per-lane stages
    wire [16 * 18 - 1:0] ho_g;                               // ... after the group stages (= what the glue reads)
    genvar gl, gg;
    generate for (gg = 0; gg < NG; gg = gg + 1) begin : g_hig
        ot_s81sl_cst #(.W(GW), .V(1), .D(CS_HI_GS)) u_cst (.clk(clk), .rst_n(rs_p), .d(hi_s[GW * gg +: GW]), .dv(lane_v),
            .q(hi_g[GW * gg +: GW]), .qv(hiv_g[gg]));
    end endgenerate
    generate for (gg = 0; gg < NG; gg = gg + 1) begin : g_hog
        // per group: data o (16 b a lane), valid/control {fault, vo} (2 b a lane)
        wire [16 * CS_H_G - 1:0] od, oq; wire [2 * CS_H_G - 1:0] ov, oqv;
        for (gl = 0; gl < CS_H_G; gl = gl + 1) begin : g_m
            assign od[16 * gl +: 16] = ho_l[18 * (CS_H_G * gg + gl) +: 16];
            assign ov[2 * gl +: 2] = ho_l[18 * (CS_H_G * gg + gl) + 16 +: 2];
            assign ho_g[18 * (CS_H_G * gg + gl) +: 18] = {oqv[2 * gl +: 2], oq[16 * gl +: 16]};
        end
        ot_s81sl_cst #(.W(16 * CS_H_G), .V(2 * CS_H_G), .D(CS_HO_GS)) u_cst (.clk(clk), .rst_n(rs_p), .d(od), .dv(ov),
            .q(oq), .qv(oqv));
    end endgenerate
    generate for (gl = 0; gl < 16; gl = gl + 1) begin : g_ln
        localparam integer KK = gl / 4, II = gl % 4;
        wire [255:0] li; wire liv, lvn, lfn; wire [31:16] lon; wire [15:0] lq; wire [1:0] lqv;
        assign hi_s[256 * gl +: 256] = {cf[16 + KK], cf[12 + KK], cf[8 + KK], cf[4 + KK], cf[KK], ly[gl],
                                        lr[gl][3][31:16], lr[gl][2][31:16], lr[gl][1][31:16], lr[gl][0][31:16]};
`ifndef OT_S81SL_CST_MUT_LANE
        localparam integer HIM = 0;
`else
        localparam integer HIM = (gl == 5) ? 1 : 0;   // bench mutant: lane 5 one input station deeper than its peers
`endif
        ot_s81sl_cst #(.W(256), .V(1), .D(CS_HI_E - CS_HI_GS + HIM)) u_cst_hi (.clk(clk), .rst_n(rs_ln[gl]),
            .d(hi_g[256 * gl +: 256]), .dv(hiv_g[gl / CS_H_G]), .q(li), .qv(liv));
`ifndef OT_S81SL_VP_HARD
        ot_dsrom_su_hcpost_lane_pr #(.ML(ML), .AL(AL)) u_l (.clk(clk), .rst_n(rs_ln[gl]), .v(liv),
`else
        // hardened cluster: the closed s81sl_hcpl view (its kit fixes ML 7 / AL 6; no #() on a hard child)
        ot_dsrom_su_hcpost_lane_pr u_l (.clk(clk), .rst_n(rs_ln[gl]), .v(liv),
`endif
            .r0(li[15:0]), .r1(li[31:16]), .r2(li[47:32]), .r3(li[63:48]),   // V1: BF16 rows, width-exact pins
            .y(li[95:64]), .c0(li[127:96]), .c1(li[159:128]), .c2(li[191:160]), .c3(li[223:192]), .p(li[255:224]),
            .vo(lvn), .o(lon), .fault(lfn));
        ot_s81sl_cst #(.W(16), .V(2), .D(CS_HO_D - CS_HO_GS + SRO)) u_cst_ho (.clk(clk), .rst_n(rs_ln[gl]), .d(lon), .dv({lfn, lvn}),
            .q(lq), .qv(lqv));
        assign ho_l[18 * gl +: 18] = {lqv, lq};
        assign lo[gl] = ho_g[18 * gl +: 16]; assign lv[gl] = ho_g[18 * gl + 16]; assign lf[gl] = ho_g[18 * gl + 17];
    end endgenerate
    // the h half row of POST step s (requested with the y read: hq arrives aligned with ydv[2])
    always @(posedge clk or negedge rs_p) if (!rs_p) lane_v <= 1'b0; else lane_v <= ydv[YL];
    always @(posedge clk) begin : b_lr
        integer i, k;
        for (k = 0; k < 4; k = k + 1)
            for (i = 0; i < 4; i = i + 1) begin
                lr[4 * k + i][0] <= {hqd_l[(4 * 0 + i) * 16 +: 16], 16'd0};
                lr[4 * k + i][1] <= {hqd_l[(4 * 1 + i) * 16 +: 16], 16'd0};
                lr[4 * k + i][2] <= {hqd_l[(4 * 2 + i) * 16 +: 16], 16'd0};
                lr[4 * k + i][3] <= {hqd_l[(4 * 3 + i) * 16 +: 16], 16'd0};
                ly[4 * k + i] <= yrow_d[YL][32 * i +: 32];
            end
    end
    // write-back tag: the half-row index rides a delay line of the lane latency
    reg [3:0] pidx_q [0:4]; reg [3:0] pidx;
    always @(posedge clk) begin
        pidx_q[0] <= si[3:0] - 4'd5; pidx_q[1] <= pidx_q[0]; pidx_q[2] <= pidx_q[1]; pidx_q[3] <= pidx_q[2];
        pidx_q[4] <= pidx_q[3]; pidx <= pidx_q[4];
    end
    wire [3:0] widx; wire wvl;
    // S81-PLAN R3: + the lane station depths (both directions); the tag also waits the vn seam's HQX (lane_v does)
    ot_hdc_delay #(.W(4), .D(HPL + HQX + CS_HI_E + CS_HO_D + SRO + (CFX != 0 ? 1 : 0))) u_wi (.clk(clk), .rst_n(rs_p), .d(pidx), .q(widx));
    ot_hdc_delay #(.W(1), .D(HPL + CS_HI_E + CS_HO_D + SRO), .RESET(1)) u_wv (.clk(clk), .rst_n(rs_p), .d(lane_v), .q(wvl));

    // ---------------------------------------------------------------- vn seam (registered outputs)
    reg hrq_v; reg [3:0] hrq_i;                  // h read request this cycle (POST / HSTORE)
    always @(*) begin
        hrq_v = 1'b0; hrq_i = 4'd0;
        if (srun && sop == OP_POST && si >= 8'd5) begin hrq_v = 1'b1; hrq_i = si[3:0] - 4'd5; end
        if (srun && sop == OP_HSTORE) begin hrq_v = 1'b1; hrq_i = si[3:0]; end
    end
    // HSTORE: the half row returns from vn three edges after hr, plus this leaf's input flop
    // S81-PLAN R3: + HQX (the leaf's vn seam stations on hr and hq)
    localparam integer HA = 4 + HQX;
    reg [3:0] hsi_q [0:HA];
    reg [HA:0] hsv_q;
    integer hj;
    always @(posedge clk or negedge rs_o) if (!rs_o) hsv_q <= {(HA + 1){1'b0}};
        else hsv_q <= {hsv_q[HA - 1:0], srun && sop == OP_HSTORE};
    always @(posedge clk) begin
        hsi_q[0] <= si[3:0]; for (hj = 1; hj <= HA; hj = hj + 1) hsi_q[hj] <= hsi_q[hj - 1];
    end
    reg [9:0] hs_base;
    always @(posedge clk) if (cv_c && op == OP_HSTORE) hs_base <= a0;
    always @(posedge clk or negedge rs_o) if (!rs_o) hs_v <= 1'b0; else hs_v <= hsv_q[HA] && hqv_c;
    always @(posedge clk) begin hs_a <= hs_base + {hsi_q[HA], 1'b0}; hs_d <= hqd_c; end
    // WRP = 1: the write port (wv / wa / wd / wm / wcol) comes from ot_s81sl_vpw's flops (writers decoded + merged before the
    // register, hs_* are the D inputs of the hs_v / hs_a / hs_d flops above); the sw / cw / xw pin flops above and hs_* have
    // no load and are removed by synthesis, x_wd keeps its pin flop (xwd_c).
    generate if (WRP != 0) begin : g_wr1
        wire [1:0] p_wv; wire [8:0] p_wa0, p_wa1; wire [127:0] p_wd0, p_wd1, p_wm0, p_wm1; wire p_wcol;
        ot_s81sl_vpw #(.XR(XR)) u_w (.clk(clk), .rst_n(rs_c), .sw_v(sw_v), .sw_a(sw_a), .sw_m(sw_m), .sw_d(sw_d), .cw_v(cw_v), .cw_a(cw_a),
            .cw_d(cw_d), .x_wv(x_wv), .x_wa(x_wa), .x_wm(x_wm), .xwd(xwd_c), .hs_v(hsv_q[HA] && hqv_c),
            .hs_a(hs_base + {hsi_q[HA], 1'b0}), .hs_d(hqd_c), .wv(p_wv), .wa0(p_wa0), .wa1(p_wa1), .wd0(p_wd0), .wd1(p_wd1),
            .wm0(p_wm0), .wm1(p_wm1), .wcol(p_wcol));
        always @(*) begin
            wv = p_wv; wa[0] = p_wa0; wa[1] = p_wa1; wd[0] = p_wd0; wd[1] = p_wd1; wm[0] = p_wm0; wm[1] = p_wm1; wcol = p_wcol;
        end
    end endgenerate

    // S81-VP-SETUPREG (S81 leaf t58 routed TT setup -87.8 ps: dop flop -> NORMR decode -> fanout tree -> n_pre / m_* D):
    // decode one edge early from the dv1 stage into kept flops, nr_q(t) == dv(t) && dop(t) == OP_NORMR (cycle-exact, as
    // cfs_r above).  [7:0] select one 16-bit word of n_pre each, [8] loads the scalars.  Off by default.
`ifdef OT_S81SL_VP_SETUPREG
    (* keep *) reg [8:0] nr_q;
`ifndef OT_S81SL_VP_MUT_SETUPREG
    always @(posedge clk or negedge rs_s) if (!rs_s) nr_q <= 9'd0; else nr_q <= {9{dv1 && dop1 == OP_NORMR}};
`else
    always @(posedge clk or negedge rs_s) if (!rs_s) nr_q <= 9'd0; else nr_q <= {9{dv && dop == OP_NORMR}};  // bench mutant: one edge late
`endif
    wire nr_done = nr_q[8];                          // NORMR: the hc_pre row is at q this cycle
    wire [7:0] nr_sel = nr_q[7:0];
`else
    wire nr_done = dv && dop == OP_NORMR;          // NORMR: the hc_pre row is at q this cycle
    wire [7:0] nr_sel = {8{nr_done}};
`endif
    // SR: the command-flop outputs (NORM n_go / m_v / n_pre, SU s_v / s_d) and the pin-time fault terms wait one edge
    wire e_nm, e_su, e_flt; wire [159:0] e_cd; wire [127:0] npre_d; localparam integer SRP = (SELREP != 0 && SR != 0) ? 1 : 0;  // S81-VP-SELREP
    wire flt_pin = wcol | busy_hit | xrcol | (hsv_q[HA] && !hqv_c) | (ydv[YA] && !hqv_c);
    generate if (SR != 0) begin : g_sre
        reg nm_r, su_r, flt_r; reg [159:0] cd_r;  if (SRP != 0) begin : g_nmr (* keep *) reg [7:0] q; always @(posedge clk or negedge rs_o) if (!rs_o) q <= 8'd0; else q <= {8{cv_c && op == OP_NORM}}; genvar gq; for (gq = 0; gq < 8; gq = gq + 1) begin : g_q assign npre_d[16 * gq +: 16] = q[gq] ? e_cd[32 + 16 * gq +: 16] : nr_sel[gq] ? q1r[16 * gq +: 16] : n_pre[16 * gq +: 16]; end end else begin : g_nnmr assign npre_d = 128'd0; end  // S81-VP-SELREP
        always @(posedge clk or negedge rs_o) if (!rs_o) begin nm_r <= 1'b0; su_r <= 1'b0; flt_r <= 1'b0; end
            else begin nm_r <= cv_c && op == OP_NORM; su_r <= cv_c && op[3]; flt_r <= flt_pin; end
        always @(posedge clk) cd_r <= cd_c;
`ifndef OT_S81SL_VP_MUT_SRAMREG
        assign e_nm = nm_r;
`else
        assign e_nm = cv_c && op == OP_NORM;     // bench mutant: NORM n_go not delayed with the rest
`endif
        assign e_su = su_r; assign e_flt = flt_r; assign e_cd = cd_r;
    end else begin : g_nsre
        assign e_nm = cv_c && op == OP_NORM; assign e_su = cv_c && op[3]; assign e_flt = flt_pin; assign e_cd = cd_c; assign npre_d = 128'd0;
    end endgenerate
    always @(posedge clk or negedge rs_o)
        if (!rs_o) begin hw_v <= 1'b0; hr_v <= 1'b0; n_go <= 1'b0; m_v <= 1'b0; wl_v <= 1'b0; lo_v <= 1'b0; s_v <= 1'b0; x_qv <= 1'b0; end
        else begin
            hw_v <= wvl || (dv && dop == OP_HLOAD);
            hr_v <= hrq_v;
            n_go <= e_nm || nr_done;
            m_v <= e_nm || nr_done;
            wl_v <= dv && dop == OP_GAIN;
            lo_v <= dv && dop == OP_RDOUT;
            s_v <= e_su;
            x_qv <= xr2;
        end
    always @(posedge clk) begin : b_hw
        integer i, k;
        if (wvl) begin
            hw_j <= widx[3:1]; hw_hf <= widx[0];
            for (k = 0; k < 4; k = k + 1) for (i = 0; i < 4; i = i + 1)
                hw_d[(4 * k + i) * 16 +: 16] <= lo[4 * k + i][31:16];
        end else begin
            hw_j <= dsi[3:1]; hw_hf <= dsi[0]; hw_d <= {qo, qe};
        end
        hr_j <= hrq_i[3:1]; hr_hf <= hrq_i[0];
        if (SRP != 0) n_pre <= npre_d; if (e_nm) begin if (SRP == 0) n_pre <= e_cd[159:32]; m_q <= e_cd[24]; m_b <= e_cd[25]; m_i <= e_cd[21:14]; end
        else if (nr_done) begin
`ifndef OT_S81SL_VP_MUT_NORMIMM
`ifndef OT_S81SL_VP_SETUPREG
            if (SRP == 0) n_pre <= q1r;
`endif
`else
            n_pre <= 128'd0;                       // bench mutant: NORMR ignores the row (the old imm-only NORM)
`endif
            m_q <= dmq[8]; m_b <= dmq[9]; m_i <= dmq[7:0];
        end
`ifdef OT_S81SL_VP_SETUPREG
`ifndef OT_S81SL_VP_MUT_NORMIMM
        // the NORMR row load, one kept select per 16-bit word (e_nm keeps its priority)
        if (SRP == 0 && !e_nm) for (k = 0; k < 8; k = k + 1) if (nr_sel[k]) n_pre[16 * k +: 16] <= q1r[16 * k +: 16];
`endif
`endif
        wl_i <= dsi[2:0]; wl_d <= {qo, qe};
        lo_d <= {qo, qe};
        s_d <= e_cd;
        x_qd <= (XSWPRE != 0) ? xq_pre : (SELREP != 0) ? xq_sel : xsw2 ? {q0, q1} : {q1, q0};
    end

    // ---------------------------------------------------------------- faults
    reg lvbad;
    always @(posedge clk or negedge rs_o)
        if (!rs_o) begin fault <= 1'b0; lvbad <= 1'b0; end
        else begin
            lvbad <= (lv[0] != wvl) || (|lv != &lv);
            fault <= fault | e_flt | (|lf) | lvbad | (wvl && dv && dop == OP_HLOAD) | (e_nm && nr_done);
        end
endmodule

// ---------------------------------------------------------------------------------------------------------------------
// S81-PLAN R3 (10-25): core<->core plan stations.  ot_s81sl_cst1 = ONE station stage (kept as its own module so the kit
// can place each stage at its plan site): W data bits with NO reset (flushed by the producer under the static schedule,
// the ot_dp_st rule) and V valid / control / fault bits asynchronously cleared by the region reset.  ot_s81sl_cst = D
// such stages in a chain (s[0] nearest the launch side), D = 0 is a wire (the pre-R3 netlist exactly).
// ---------------------------------------------------------------------------------------------------------------------
(* keep_hierarchy *)
module ot_s81sl_cst1 #(parameter integer W = 1, parameter integer V = 1) (
    input wire clk, input wire rst_n, input wire [W-1:0] d, input wire [V-1:0] dv, output reg [W-1:0] q, output reg [V-1:0] qv
);
    always @(posedge clk) q <= d;
    always @(posedge clk or negedge rst_n) if (!rst_n) qv <= {V{1'b0}}; else qv <= dv;
endmodule

/* verilator lint_off UNUSEDSIGNAL */   // D = 0: clk / rst_n unused (a wire)
module ot_s81sl_cst #(parameter integer W = 1, parameter integer V = 1, parameter integer D = 0) (
    input wire clk, input wire rst_n, input wire [W-1:0] d, input wire [V-1:0] dv, output wire [W-1:0] q, output wire [V-1:0] qv
);
    generate if (D <= 0) begin : g0
        assign q = d; assign qv = dv;
    end else begin : gd
        wire [W-1:0] cd [0:D]; wire [V-1:0] cv [0:D];
        assign cd[0] = d; assign cv[0] = dv;
        genvar j;
        for (j = 0; j < D; j = j + 1) begin : s
            ot_s81sl_cst1 #(.W(W), .V(V)) u (.clk(clk), .rst_n(rst_n), .d(cd[j]), .dv(cv[j]), .q(cd[j + 1]), .qv(cv[j + 1]));
        end
        assign q = cd[D];
`ifndef OT_S81SL_CST_MUT_LATEV
        assign qv = cv[D];
`else
        // bench mutant (AUTOLOOP leaf check): valid leaves one station after its data on every staged chain
        reg [V-1:0] lv;
        always @(posedge clk or negedge rst_n) if (!rst_n) lv <= {V{1'b0}}; else lv <= cv[D];
        assign qv = lv;
`endif
    end endgenerate
endmodule
// S81-VPW-XRB (tools/die_plan/s81_vpw_xrb_overlay.py): per-bank XR write-port copies, 0 cycles; opt-in by OT_S81SL_VP_XRB.
`ifndef OT_S81SL_VP_XRB_DEFAULT
`ifdef OT_S81SL_VP_XRB
`define OT_S81SL_VP_XRB_DEFAULT 1
`else
`define OT_S81SL_VP_XRB_DEFAULT 0
`endif
`endif
/* verilator lint_on UNUSEDSIGNAL */

// ---------------------------------------------------------------------------------------------------------------------
// ot_s81sl_vpw (TL-LEAF42SETUP 11-14): the registered, pre-decoded leaf-store write port of ot_s81sl_vp (WRP = 1), 0 cycles.
// Old form: every writer's pins were flopped and muxed AFTER the flops (last writer wins a bank: sw < cw0 < cw1 < xw < hs);
// the select cone (xwa_c[0], the masks) fanned out to 2 x 266 macro inputs, 1,066 ps of data into u_b0 wd_in at routed TT
// (-260.6 ps on S81 ot_s81sl_leaf__t42, 185 of 220 endpoints below -42 ps at window 0; t6 the same, LEAF-HOLD-1).
// New form: valid / address / mask (control only) and the sw / cw / hs data are decoded and merged BEFORE the register, with the
// SAME last-writer priority and the same collision flag; the macro sees the same write in the same cycle.  Only x_wd (pin flop
// xwd, slack 38 ps behind the vs macro) takes one AND-OR level after its flop, its two half-selects registered and replicated.
// ---------------------------------------------------------------------------------------------------------------------
module ot_s81sl_vpw #(parameter integer REP = 8, parameter integer XR = 0, parameter integer SLR = XR,
                       parameter integer XRB = `OT_S81SL_VP_XRB_DEFAULT) (
    input  wire clk, input wire rst_n,
    input  wire sw_v, input wire [9:0] sw_a, input wire [7:0] sw_m, input wire [255:0] sw_d,
    input  wire [1:0] cw_v, input wire [23:0] cw_a, input wire [63:0] cw_d,
    input  wire x_wv, input wire [9:0] x_wa, input wire [7:0] x_wm, input wire [255:0] xwd,
    input  wire hs_v, input wire [9:0] hs_a, input wire [255:0] hs_d,
    output wire [1:0] wv, output wire [8:0] wa0, output wire [8:0] wa1,
    output wire [127:0] wd0, output wire [127:0] wd1, output wire [127:0] wm0, output wire [127:0] wm1, output wire wcol
);
    // S81-STRIP-XR: XR adds exactly one edge to every writer and its payload (priorities and collisions unchanged).
    wire [0:0] sw_v_i;
    wire [9:0] sw_a_i;
    wire [7:0] sw_m_i;
    wire [255:0] sw_d_i;
    wire [1:0] cw_v_i;
    wire [23:0] cw_a_i;
    wire [63:0] cw_d_i;
    wire [0:0] x_wv_i;
    wire [9:0] x_wa_i;
    wire [7:0] x_wm_i;
    wire [255:0] xwd_i;
    wire [0:0] hs_v_i;
    wire [9:0] hs_a_i;
    wire [255:0] hs_d_i;
    generate if (XR != 0) begin : g_xr
        reg [0:0] sw_v_q;
        always @(posedge clk or negedge rst_n) if (!rst_n) sw_v_q <= 1'd0; else sw_v_q <= sw_v;
        assign sw_v_i = sw_v_q;
        reg [9:0] sw_a_q;
        always @(posedge clk) sw_a_q <= sw_a;
        assign sw_a_i = sw_a_q;
        reg [7:0] sw_m_q;
        always @(posedge clk) sw_m_q <= sw_m;
        assign sw_m_i = sw_m_q;
        reg [255:0] sw_d_q;
        always @(posedge clk) sw_d_q <= sw_d;
        assign sw_d_i = sw_d_q;
        reg [1:0] cw_v_q;
        always @(posedge clk or negedge rst_n) if (!rst_n) cw_v_q <= 2'd0; else cw_v_q <= cw_v;
        assign cw_v_i = cw_v_q;
        reg [23:0] cw_a_q;
        always @(posedge clk) cw_a_q <= cw_a;
        assign cw_a_i = cw_a_q;
        reg [63:0] cw_d_q;
        always @(posedge clk) cw_d_q <= cw_d;
        assign cw_d_i = cw_d_q;
        reg [0:0] x_wv_q;
        always @(posedge clk or negedge rst_n) if (!rst_n) x_wv_q <= 1'd0; else x_wv_q <= x_wv;
        assign x_wv_i = x_wv_q;
        reg [9:0] x_wa_q;
        always @(posedge clk) x_wa_q <= x_wa;
        assign x_wa_i = x_wa_q;
        reg [7:0] x_wm_q;
        always @(posedge clk) x_wm_q <= x_wm;
        assign x_wm_i = x_wm_q;
        reg [255:0] xwd_q;
        always @(posedge clk) xwd_q <= xwd;
        assign xwd_i = xwd_q;
        reg [0:0] hs_v_q;
        always @(posedge clk or negedge rst_n) if (!rst_n) hs_v_q <= 1'd0; else hs_v_q <= hs_v;
        assign hs_v_i = hs_v_q;
        reg [9:0] hs_a_q;
        always @(posedge clk) hs_a_q <= hs_a;
        assign hs_a_i = hs_a_q;
        reg [255:0] hs_d_q;
        always @(posedge clk) hs_d_q <= hs_d;
        assign hs_d_i = hs_d_q;
    end else begin : g_nxr
        assign sw_v_i = sw_v;
        assign sw_a_i = sw_a;
        assign sw_m_i = sw_m;
        assign sw_d_i = sw_d;
        assign cw_v_i = cw_v;
        assign cw_a_i = cw_a;
        assign cw_d_i = cw_d;
        assign x_wv_i = x_wv;
        assign x_wa_i = x_wa;
        assign x_wm_i = x_wm;
        assign xwd_i = xwd;
        assign hs_v_i = hs_v;
        assign hs_a_i = hs_a;
        assign hs_d_i = hs_d;
    end endgenerate
    // S81-VPW-XRB: bank k's b_dec iteration, slice muxes and x-data AND-OR read bank k's own copy of every XR write-port
    // input (see tools/die_plan/s81_vpw_xrb_overlay.py).  The copies load from the raw pins on the XR edge, so they
    // equal the g_xr flops in every cycle.
    wire [0:0] sw_v_b [0:1];
    wire [9:0] sw_a_b [0:1];
    wire [7:0] sw_m_b [0:1];
    wire [255:0] sw_d_b [0:1];
    wire [1:0] cw_v_b [0:1];
    wire [23:0] cw_a_b [0:1];
    wire [63:0] cw_d_b [0:1];
    wire [0:0] x_wv_b [0:1];
    wire [9:0] x_wa_b [0:1];
    wire [7:0] x_wm_b [0:1];
    wire [255:0] xwd_b [0:1];
    wire [0:0] hs_v_b [0:1];
    wire [9:0] hs_a_b [0:1];
    wire [255:0] hs_d_b [0:1];
    generate if (XR != 0 && SLR != 0 && XRB != 0) begin : g_xrb
        genvar kb;
        for (kb = 0; kb < 2; kb = kb + 1) begin : g_b
            (* keep *) reg [0:0] sw_v_q;
            always @(posedge clk or negedge rst_n) if (!rst_n) sw_v_q <= 1'd0; else sw_v_q <= sw_v;
            (* keep *) reg [9:0] sw_a_q;
            always @(posedge clk) sw_a_q <= sw_a;
            (* keep *) reg [7:0] sw_m_q;
            always @(posedge clk) sw_m_q <= sw_m;
            (* keep *) reg [255:0] sw_d_q;
            always @(posedge clk) sw_d_q <= sw_d;
            (* keep *) reg [1:0] cw_v_q;
            always @(posedge clk or negedge rst_n) if (!rst_n) cw_v_q <= 2'd0; else cw_v_q <= cw_v;
            (* keep *) reg [23:0] cw_a_q;
            always @(posedge clk) cw_a_q <= cw_a;
            (* keep *) reg [63:0] cw_d_q;
            always @(posedge clk) cw_d_q <= cw_d;
            (* keep *) reg [0:0] x_wv_q;
            always @(posedge clk or negedge rst_n) if (!rst_n) x_wv_q <= 1'd0; else x_wv_q <= x_wv;
            (* keep *) reg [9:0] x_wa_q;
            always @(posedge clk) x_wa_q <= x_wa;
            (* keep *) reg [7:0] x_wm_q;
            always @(posedge clk) x_wm_q <= x_wm;
            (* keep *) reg [255:0] xwd_q;
            always @(posedge clk) xwd_q <= xwd;
            (* keep *) reg [0:0] hs_v_q;
            always @(posedge clk or negedge rst_n) if (!rst_n) hs_v_q <= 1'd0; else hs_v_q <= hs_v;
            (* keep *) reg [9:0] hs_a_q;
            always @(posedge clk) hs_a_q <= hs_a;
            (* keep *) reg [255:0] hs_d_q;
            always @(posedge clk) hs_d_q <= hs_d;
            assign sw_v_b[kb] = sw_v_q;
            assign sw_a_b[kb] = sw_a_q;
            assign sw_m_b[kb] = sw_m_q;
            assign sw_d_b[kb] = sw_d_q;
            assign cw_v_b[kb] = cw_v_q;
            assign cw_a_b[kb] = cw_a_q;
            assign cw_d_b[kb] = cw_d_q;
            assign x_wv_b[kb] = x_wv_q;
            assign x_wa_b[kb] = x_wa_q;
            assign x_wm_b[kb] = x_wm_q;
            assign xwd_b[kb] = xwd_q;
            assign hs_v_b[kb] = hs_v_q;
            assign hs_a_b[kb] = hs_a_q;
            assign hs_d_b[kb] = hs_d_q;
        end
    end else begin : g_nxrb
        assign sw_v_b[0] = sw_v_i; assign sw_v_b[1] = sw_v_i;
        assign sw_a_b[0] = sw_a_i; assign sw_a_b[1] = sw_a_i;
        assign sw_m_b[0] = sw_m_i; assign sw_m_b[1] = sw_m_i;
        assign sw_d_b[0] = sw_d_i; assign sw_d_b[1] = sw_d_i;
        assign cw_v_b[0] = cw_v_i; assign cw_v_b[1] = cw_v_i;
        assign cw_a_b[0] = cw_a_i; assign cw_a_b[1] = cw_a_i;
        assign cw_d_b[0] = cw_d_i; assign cw_d_b[1] = cw_d_i;
        assign x_wv_b[0] = x_wv_i; assign x_wv_b[1] = x_wv_i;
        assign x_wa_b[0] = x_wa_i; assign x_wa_b[1] = x_wa_i;
        assign x_wm_b[0] = x_wm_i; assign x_wm_b[1] = x_wm_i;
        assign xwd_b[0] = xwd_i; assign xwd_b[1] = xwd_i;
        assign hs_v_b[0] = hs_v_i; assign hs_v_b[1] = hs_v_i;
        assign hs_a_b[0] = hs_a_i; assign hs_a_b[1] = hs_a_i;
        assign hs_d_b[0] = hs_d_i; assign hs_d_b[1] = hs_d_i;
    end endgenerate
    localparam integer SL = 128 / REP;
    reg [1:0] n_wv; reg [8:0] n_wa [0:1]; reg [3:0] n_wm [0:1]; reg [127:0] n_wdo [0:1]; reg n_xl [0:1]; reg n_xh [0:1];
    reg n_wcol;
    always @(*) begin : b_dec
        integer b;
        reg bb, a_sw, a_c0, a_c1, a_xw, a_hs, hi_sw, hi_xw, hi_hs, s_sw, s_c0, s_c1, s_xw, s_hs;
        reg [2:0] cnt;
        n_wcol = 1'b0;
        for (b = 0; b < 2; b = b + 1) begin
            bb = (b == 1);
            hi_sw = (sw_a_b[b][0] != bb); hi_xw = (x_wa_b[b][0] != bb); hi_hs = (hs_a_b[b][0] != bb);
            a_sw = sw_v_b[b] && (hi_sw ? |sw_m_b[b][7:4] : |sw_m_b[b][3:0]);       // lo row -> bank a[0], hi row -> the other bank
            a_c0 = cw_v_b[b][0] && (cw_a_b[b][2] == bb);
            a_c1 = cw_v_b[b][1] && (cw_a_b[b][14] == bb);
            a_xw = x_wv_b[b] && (hi_xw ? |x_wm_b[b][7:4] : |x_wm_b[b][3:0]);
            a_hs = hs_v_b[b];
            s_hs = a_hs;
            s_xw = a_xw && !a_hs;
            s_c1 = a_c1 && !a_xw && !a_hs;
            s_c0 = a_c0 && !a_c1 && !a_xw && !a_hs;
            s_sw = a_sw && !a_c0 && !a_c1 && !a_xw && !a_hs;
            cnt = {2'b00, a_sw} + {2'b00, a_c0} + {2'b00, a_c1} + {2'b00, a_xw} + {2'b00, a_hs};
            if (cnt > 3'd1) n_wcol = 1'b1;                           // two writers on one bank port: schedule violation
            n_wv[b] = a_sw || a_c0 || a_c1 || a_xw || a_hs;
            n_wa[b] = 9'd0; n_wm[b] = 4'd0; n_wdo[b] = 128'd0; n_xl[b] = 1'b0; n_xh[b] = 1'b0;
            if (s_sw) begin
                n_wa[b] = hi_sw ? sw_a_b[b][9:1] + {8'd0, sw_a_b[b][0]} : sw_a_b[b][9:1];
                n_wdo[b] = hi_sw ? sw_d_b[b][255:128] : sw_d_b[b][127:0];
                n_wm[b] = hi_sw ? sw_m_b[b][7:4] : sw_m_b[b][3:0];
            end
            if (s_c0) begin n_wa[b] = cw_a_b[b][3 +: 9]; n_wdo[b] = {4{cw_d_b[b][31:0]}}; n_wm[b][cw_a_b[b][1:0]] = 1'b1; end
            if (s_c1) begin n_wa[b] = cw_a_b[b][15 +: 9]; n_wdo[b] = {4{cw_d_b[b][63:32]}}; n_wm[b][cw_a_b[b][13:12]] = 1'b1; end
            if (s_xw) begin
                n_wa[b] = hi_xw ? x_wa_b[b][9:1] + {8'd0, x_wa_b[b][0]} : x_wa_b[b][9:1];
                n_wm[b] = hi_xw ? x_wm_b[b][7:4] : x_wm_b[b][3:0];
                n_xl[b] = !hi_xw; n_xh[b] = hi_xw;                   // data: x_wd after its pin flop (xl_q / xh_q)
            end
            if (s_hs) begin n_wa[b] = hs_a_b[b][9:1]; n_wdo[b] = hi_hs ? hs_d_b[b][255:128] : hs_d_b[b][127:0]; n_wm[b] = 4'hF; end
        end
    end
    // S81-VPW-SLR: per (bank, slice) kept copies of the 14 writer-control bits and their own select decode (0 cycles; see
    // tools/die_plan/s81_vpw_slr_overlay.py).  sv_q / sa_q load from the raw pins on the XR edge, so they equal the g_xr flops.
    wire [127:0] n_wdo_s [0:1];
    generate if (XR != 0 && SLR != 0) begin : g_slr
        wire [4:0] sv_d = {hs_v, x_wv, cw_v[1], cw_v[0], sw_v};
        wire [8:0] sa_d = {hs_a[0], |x_wm[3:0], |x_wm[7:4], x_wa[0], cw_a[14], cw_a[2], |sw_m[3:0], |sw_m[7:4], sw_a[0]};
        genvar sb, sr;
        for (sb = 0; sb < 2; sb = sb + 1) begin : g_b
            for (sr = 0; sr < REP; sr = sr + 1) begin : g_r
                (* keep *) reg [4:0] sv_q;
                (* keep *) reg [8:0] sa_q;
                always @(posedge clk or negedge rst_n) if (!rst_n) sv_q <= 5'd0; else sv_q <= sv_d;
                always @(posedge clk) sa_q <= sa_d;
                wire bb = (sb == 1);
                wire hi_sw = (sa_q[0] != bb), hi_xw = (sa_q[5] != bb), hi_hs = (sa_q[8] != bb);
                wire a_sw = sv_q[0] && (hi_sw ? sa_q[1] : sa_q[2]);
                wire a_c0 = sv_q[1] && (sa_q[3] == bb);
                wire a_c1 = sv_q[2] && (sa_q[4] == bb);
                wire a_xw = sv_q[3] && (hi_xw ? sa_q[6] : sa_q[7]);
                wire a_hs = sv_q[4];
                wire s_hs = a_hs;
                wire s_c1 = a_c1 && !a_xw && !a_hs;
                wire s_c0 = a_c0 && !a_c1 && !a_xw && !a_hs;
                wire s_sw = a_sw && !a_c0 && !a_c1 && !a_xw && !a_hs;
                wire [127:0] c0_w = {4{cw_d_b[sb][31:0]}}, c1_w = {4{cw_d_b[sb][63:32]}};
                // the b_dec if-chain: sw, then c0, then c1 override; xw leaves the data; hs last (the selects are one-hot)
                assign n_wdo_s[sb][SL * sr +: SL] =
                    s_hs ? (hi_hs ? hs_d_b[sb][128 + SL * sr +: SL] : hs_d_b[sb][SL * sr +: SL]) :
                    s_c1 ? c1_w[SL * sr +: SL] :
                    s_c0 ? c0_w[SL * sr +: SL] :
                    s_sw ? (hi_sw ? sw_d_b[sb][128 + SL * sr +: SL] : sw_d_b[sb][SL * sr +: SL]) : {SL{1'b0}};
            end
        end
    end else begin : g_nslr
        assign n_wdo_s[0] = n_wdo[0]; assign n_wdo_s[1] = n_wdo[1];
    end endgenerate
    reg [1:0] wv_q; reg wcol_q; reg [8:0] wa_q [0:1]; reg [3:0] wmw_q [0:1]; reg [127:0] wdo_q [0:1];
    (* keep *) reg [REP-1:0] xl_q [0:1];                             // bank b takes xwd_i[127:0]
    (* keep *) reg [REP-1:0] xh_q [0:1];                             // bank b takes xwd_i[255:128]
    always @(posedge clk or negedge rst_n) if (!rst_n) begin wv_q <= 2'b00; wcol_q <= 1'b0; end
        else begin wv_q <= n_wv; wcol_q <= n_wcol; end
    integer k;
    always @(posedge clk)
        for (k = 0; k < 2; k = k + 1) begin
            wa_q[k] <= n_wa[k]; wmw_q[k] <= n_wm[k]; wdo_q[k] <= n_wdo_s[k];
            xl_q[k] <= {REP{n_xl[k]}}; xh_q[k] <= {REP{n_xh[k]}};
        end
    genvar gb, gr;
    wire [127:0] wdx [0:1]; wire [127:0] wmx [0:1];
    generate for (gb = 0; gb < 2; gb = gb + 1) begin : g_b
        for (gr = 0; gr < REP; gr = gr + 1) begin : g_r
            assign wdx[gb][SL * gr +: SL] = ({SL{xl_q[gb][gr]}} & xwd_b[gb][SL * gr +: SL]) | ({SL{xh_q[gb][gr]}} & xwd_b[gb][128 + SL * gr +: SL]) |
                                            wdo_q[gb][SL * gr +: SL];
        end
        for (gr = 0; gr < 4; gr = gr + 1) begin : g_m
            assign wmx[gb][32 * gr +: 32] = {32{wmw_q[gb][gr]}};
        end
    end endgenerate
    assign wv = wv_q; assign wcol = wcol_q; assign wa0 = wa_q[0]; assign wa1 = wa_q[1];
    assign wd0 = wdx[0]; assign wd1 = wdx[1]; assign wm0 = wmx[0]; assign wm1 = wmx[1];
endmodule
