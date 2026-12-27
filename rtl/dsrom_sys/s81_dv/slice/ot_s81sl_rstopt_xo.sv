`timescale 1ns/1ps
// RTL-RSTOP4 (12-27): bare define OT_S81SL_RSTOP_LANES4 splits the line data path into 4 lane sub-modules of 276 b
// (ot_s81sl_rstopt_xo_lane, u_ln[0..3].u_lane) so the ring stop's ~13.7k signal pins no longer meet in one block.  Same ports, same
// outputs on every edge; default (define absent) = the monolithic form, unchanged.  Needs W == 4 * V.
// ---------------------------------------------------------------------------------------------------------------------
// S81-FIX2/XG (10-21): ot_s81sl_rstopt_xo = ot_s81sl_rstopt (RG-FFN 00f45f497, structurally safe ring stop: kept one-hot
// DKS selects, regional reset leaves, unreset datapath) + the HEAD XB EGRESS of ot_s81sl_rstop_xo (RG-HEAD c2fa3f9b3),
// merged semantically (not textually: rstop_xo adds its egress to the old rstop body, rstopt rewrites that body).
// Same ports as ot_s81sl_rstop / rstopt / rstop_xo.  0 added edges (as both parents).
//   egress  sid == XO_SID = 1 (s_0N), outward port W (ro_w), hops 1: (xl) a flagged (hdr[20]) XB line beat from E that is
//           delivered here (hops 1) -> ro_w = that beat unchanged; (xo) the flagged own beat -> hdr(own, 1, sid);
//           (xa) the flagged V-assembled beat -> hdr(asm_b, 1, sid).  Local delivery unchanged.  Exactly the rules of
//           ot_s81sl_rstop_xo (see its header for the head-producer contract: flag = vq a1 bit 7, MU window, exactly once).
//   DKS     xl is decided by the ri_e pins -> decoded at the input and registered as kept copies on the input edge
//           (xl_c); xo / xa are known one edge early (own_v_nx / asm_v_nx, and slot 0 of the 4-slot fragment buffer
//           already holds the header in that cycle) -> kept copies of the next state (xo_c / xa_c).  One copy per <= 30
//           bits, each copy group fed by decode AND a kept split leaf (<= 30 copies per node), as every rstopt select.
//   faults  an egress beat in the same cycle as another ro_w source, or two egress sources, is the same sticky fault as
//           rstop_xo (master terms from the master flops).
// Mutants (bench only): OT_S81SL_RSTOP_MUT_XOOFF / _XOALL / _XONOFLAG (as rstop_xo), _TIERCOL / _CIXB (as rstopt).
// Benches: tools/s81_slice/rstop_xo_bench.sh (tb_s81sl_rstop_sid + tb_s81sl_rstop_xo), RTL=ot_s81sl_rstopt_xo.
// ---------------------------------------------------------------------------------------------------------------------
// Original ot_s81sl_rstopt header:
// ---------------------------------------------------------------------------------------------------------------------
// S81-RTLGAP / RG-FFN (10-21, TOK.DS.BENCH.4.2): ot_s81sl_rstopt -- the slice ring stop (data plane) rebuilt structurally
// safe.  Drop-in successor of ot_s81sl_rstop: SAME ports, SAME beat formats, SAME edges (line in pin -> line out pin 2
// edges; V fragment -> assembled beat on the line 2 edges after the 4th fragment's input flop; ci / own / NX / V paths
// unchanged).  0 added data cycles.  ab64fc0bc census of ot_s81sl_rstop (mapped, kept copies): max 1,896-2,935 loads,
// 57-61 drivers > 32, raw rst_n on 2,505-2,507 flops.  What changed (behaviour of every valid beat is unchanged):
//
//  * Reset (SAFE 1): rst_n drives only an ot_rst_relay (2 sync + 1 kept leaf stage, the xr convention: release 3 edges after
//    the port).  Leaves rr[0..1] clear ONLY the control / valid state (26 flops: fragment / assembly / train counters,
//    own_v / asm_v, ro_e[0] / ro_w[0] / vo[0], g_v, dl_*v, nx*_v, fault).  The 1,104 / 276-b data words are unreset.
//  * Wide selects (SAFE 3): every select that drove a 1,104 / 1,024 / 276-b word is now a set of KEPT one-hot select
//    registers, one per <= 30 bits ("DKS" = decoded kept select).  A select whose decision is known one edge early (own /
//    assembled / train / slot writes) is registered from its next state; a select that is decided by a pin (line header,
//    ci, xfin NX valid, fragment valid) is decoded at the input and registered on the same edge as the input flops, so it
//    equals the old select every cycle.  Each copy group is fed by its own node (decode AND a kept split leaf rr[2..7],
//    which is 1 after reset release and 0 in reset), so no node drives more than 30 copies and no copy more than 30 bits.
//  * own / assembled beats: the 1,104-b own / asm_b capture registers (one enable on 1,104 flops) are gone.  The fragment
//    buffers are 4 slots (on_b / fr_b, slot 3 = the 4th fragment), written per slot under kept slot enables; in the
//    own_v / asm_v cycle the 4-slot buffer IS the old own / asm_b word (slots 0..2 are never written on the 4th-fragment
//    edge), so own / asm_b become wires.  -1,104 x 2 flops.
//  * V train: the 828-b shifter (one select on 828 flops) is a 3-slot capture under kept enables + kept phase one-hots.
//  * Line / V / gather outputs are an AND-OR of the one-hot sources.  Two sources in one cycle are the SAME sticky fault as
//    before (fault terms unchanged, taken from the master flops); the word after a fault is undefined (was: priority).
//  * Static straps (sid -> col / tier / map / line-default hops) are decoded once into static registers and fanned out
//    as kept static copies (sid is a strap, stable long before reset release).
// Bench: the ot_s81sl_rstop benches run unchanged against this module (tb_s81sl_rstop_sid, slice / L0 layer replay).
// ---------------------------------------------------------------------------------------------------------------------
// FAM-S81-LEPE-4 11-22 XG-1 (XMID, shared C-layer J8 form lanes/handoff/FAM-S81-LEPE-4-xgxf-form.json): XMID 1 adds ONE
// register stage on every input port (ri_w / ri_e / vi / xf* / nx_eo / nx_wo / ci_* / sid) in front of the existing input
// flops, so the face flops sit at their pins and the existing input flops (iw / ie / iv ...) can sit at the stop centre next
// to the logic that mixes both faces.  Every output moves by exactly +1 edge; nothing else changes (bench
// tb_s81sl_rstop_xmid: XMID 1 outputs == XMID 0 outputs one edge later, all four stop variants).  Default 0 = unchanged.
// Bare plan define OT_S81SL_RSTOP_XMID1 selects XMID 1 for a type.
`ifdef OT_S81SL_RSTOP_XMID1
`ifndef OT_S81SL_RSTOP_XMID
`define OT_S81SL_RSTOP_XMID 1
`endif
`endif
`ifndef OT_S81SL_RSTOP_XMID
`define OT_S81SL_RSTOP_XMID 0
`endif
// XOUT (lane S81-DSDV-OUTLINE 12-17; structural fix "register relays" for the E / W line out legs): XOUT plain flops on
// ro_e / ro_w (1,104 b each) after the output registers, so the 1.0-1.1 mm leg from the stop centre to the E / W pin
// registers (xring_o0 / xring_o1) is cut into <= 405 um hops (reach 405).  Bit 0 of each word (the valid bit) keeps the
// async reset of the output register; the 1,103 data bits are unreset, as roe_d / row_d.  Opt-in, default 0 = byte-identical
// logic.  Bare plan defines OT_S81SL_RSTOP_XOUT1 .. OT_S81SL_RSTOP_XOUT4 (or +define+OT_S81SL_RSTOP_XOUT=n).
// Latency: ro_e / ro_w = the default form XOUT edges later; every other output (vo, nx_*, g_*, dl_*, fault) is NOT delayed, so
// the line hop time becomes 2 + XOUT edges against an unchanged V rung / own-beat schedule: bench tb_s81sl_rstop_xout
// proves the per-port delay only, the ring-level schedule is not re-proved (equivalence PENDING, owner 12-09).
// Mutants (negative controls): OT_S81SL_RSTOP_MUT_XOUT = the chain has XOUT - 1 stages; OT_S81SL_RSTOP_MUT_XORST = the chain valid bits have no reset.
`ifndef OT_S81SL_RSTOP_XOUT
`ifdef OT_S81SL_RSTOP_XOUT4
`define OT_S81SL_RSTOP_XOUT 4
`elsif OT_S81SL_RSTOP_XOUT3
`define OT_S81SL_RSTOP_XOUT 3
`elsif OT_S81SL_RSTOP_XOUT2
`define OT_S81SL_RSTOP_XOUT 2
`elsif OT_S81SL_RSTOP_XOUT1
`define OT_S81SL_RSTOP_XOUT 1
`else
`define OT_S81SL_RSTOP_XOUT 0
`endif
`endif
module ot_s81sl_rstopt_xo #(
    parameter integer W = 1104,
    parameter integer V = 276,
    parameter integer XMID = `OT_S81SL_RSTOP_XMID,  // XG-1: +1 input face stage (see the note above the module)
    parameter integer XOUT = `OT_S81SL_RSTOP_XOUT   // XOUT: extra flops on ro_e / ro_w (see the note above the module)
) (
    input  wire            clk,
    input  wire            rst_n,
    input  wire [3:0]      sid,          // 2 * col + tier
    input  wire [W-1:0]    ri_w,
    input  wire [W-1:0]    ri_e,
    output wire [W-1:0]    ro_e,
    output wire [W-1:0]    ro_w,
    input  wire [V-1:0]    vi,
    output wire [V-1:0]    vo,
    input  wire [4:0]      xf_v,
    input  wire [4:0]      xf_s,
    input  wire [5*V-1:0]  xf,
    output wire [172:0]    nx_wi,
    output wire [172:0]    nx_ei,
    input  wire [172:0]    nx_eo,
    input  wire [172:0]    nx_wo,
    output reg  [2:0]      g_v,
    output reg  [2:0]      g_fam,
    output reg  [20:0]     g_idx,
`ifdef OT_S81SL_RSTOP_LANES4
    output wire [3071:0]   g_d,
`else
    output reg  [3071:0]   g_d,
`endif
`ifdef OT_S81SL_RSTOP_LANES4
    output reg             dl_ev, output wire [W-1:0] dl_e,
`else
    output reg             dl_ev, output reg [W-1:0] dl_e,
`endif
`ifdef OT_S81SL_RSTOP_LANES4
    output reg             dl_wv, output wire [W-1:0] dl_w,
`else
    output reg             dl_wv, output reg [W-1:0] dl_w,
`endif
    output reg             dl_vv, output reg [V-1:0] dl_vb,
    input  wire [2:0]      ci_dir,
    input  wire [W-1:0]    ci_b,
    output reg             fault
);
    localparam [2:0] K_CTL = 3'd0, K_XQ = 3'd1, K_XB = 3'd2, K_NX = 3'd3;
    // group geometry: line words (header group 0 = bits 0..20, then 30-bit groups), V words (15-bit groups),
    // gather data (30-bit groups of the 1,024 data bits), xfin deliveries (30-bit groups of 172)
    localparam integer LG = 30, NGL = 1 + (W - 21 + LG - 1) / LG, NGLX = 1 + (180 - 21) / LG + 1;
    localparam integer VG = 15, NGV = (V + VG - 1) / VG, NGVX = 180 / VG + 1;   // V words: 15-b groups (hold enables: 2 pins / bit)
    localparam integer GG = 30, NGG = (1024 + GG - 1) / GG;
    localparam integer NG = 30, NGN = (172 + NG - 1) / NG;
    localparam integer NSP = 6;
    integer i, k, s;

    // ---------------------------------------------------------------- reset relay: rr[0..1] control clears, rr[2..7] split
`ifdef OT_S81SL_RSTOP_LANES4
    wire [11:0] rr;                              // rr[8..11]: the control copies of lanes 0..3
    ot_rst_relay #(.REGIONS(12), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rr (.clk(clk), .rst_n_in(rst_n), .rst_n(rr));
`else
    wire [7:0] rr;
    ot_rst_relay #(.REGIONS(8), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rr (.clk(clk), .rst_n_in(rst_n), .rst_n(rr));
`endif
    wire rs_a = rr[0], rs_b = rr[1];
    wire [NSP-1:0] sp = rr[7:2];

    // ---------------------------------------------------------------- XG-1 XMID input face stage (default 0: wires)
    wire [W-1:0] ri_w_x;
    wire [W-1:0] ri_e_x;
    wire [W-1:0] ci_b_x;
    wire [V-1:0] vi_x;
    wire [4:0] xf_v_x;
    wire [4:0] xf_s_x;
    wire [5*V-1:0] xf_x;
    wire [172:0] nx_eo_x;
    wire [172:0] nx_wo_x;
    wire [2:0] ci_dir_x;
    wire [3:0] sid_x;
    generate if (XMID != 0) begin : g_xmid
        (* keep = "true" *) reg [W-1:0] ri_w_f;
        (* keep = "true" *) reg [W-1:0] ri_e_f;
        (* keep = "true" *) reg [W-1:0] ci_b_f;
        (* keep = "true" *) reg [V-1:0] vi_f;
        (* keep = "true" *) reg [4:0] xf_s_f;
        (* keep = "true" *) reg [5*V-1:0] xf_f;
        (* keep = "true" *) reg [172:0] nx_eo_f;
        (* keep = "true" *) reg [172:0] nx_wo_f;
        (* keep = "true" *) reg [2:0] ci_dir_f;
        (* keep = "true" *) reg [3:0] sid_f;
        (* keep = "true" *) reg [4:0] xf_v_f;
        always @(posedge clk) begin
            ri_w_f <= ri_w;
            ri_e_f <= ri_e;
            ci_b_f <= ci_b;
            vi_f <= vi;
            xf_s_f <= xf_s;
            xf_f <= xf;
            nx_eo_f <= nx_eo;
            nx_wo_f <= nx_wo;
            ci_dir_f <= ci_dir;
            sid_f <= sid;
        end
        always @(posedge clk or negedge rs_a) if (!rs_a) xf_v_f <= 5'd0; else xf_v_f <= xf_v;   // valid: reset like xfv_q
        assign ri_w_x = ri_w_f;
        assign ri_e_x = ri_e_f;
`ifdef OT_S81SL_RSTOP_MUT_XMIDSKIP
        assign ci_b_x = ci_b;     // MUTANT: ci_b skips the face stage, ci_dir does not
`else
        assign ci_b_x = ci_b_f;
`endif
        assign vi_x = vi_f;
        assign xf_v_x = xf_v_f;
        assign xf_s_x = xf_s_f;
        assign xf_x = xf_f;
        assign nx_eo_x = nx_eo_f;
        assign nx_wo_x = nx_wo_f;
        assign ci_dir_x = ci_dir_f;
        assign sid_x = sid_f;
    end else begin : g_xm0
        assign ri_w_x = ri_w;
        assign ri_e_x = ri_e;
        assign ci_b_x = ci_b;
        assign vi_x = vi;
        assign xf_v_x = xf_v;
        assign xf_s_x = xf_s;
        assign xf_x = xf;
        assign nx_eo_x = nx_eo;
        assign nx_wo_x = nx_wo;
        assign ci_dir_x = ci_dir;
        assign sid_x = sid;
    end endgenerate
    // ---------------------------------------------------------------- input flops (data: no reset)
`ifdef OT_S81SL_RSTOP_LANES4
    wire [W-1:0] iw, ie, ci_q;                   // held in the lanes
    wire [4 * V - 1:0] on_b, fr_b;               // own / V-assembly 4-slot buffers: slot L in lane L
    reg [V-1:0] iv; reg [4:0] xfs_q; reg [5*V-1:0] xf_q; reg [172:0] neo_q, nwo_q; reg [2:0] cid_q;
    reg [3:0] sid_c;
    always @(posedge clk) begin
        iv <= vi_x; xfs_q <= xf_s_x; xf_q <= xf_x; neo_q <= nx_eo_x; nwo_q <= nx_wo_x;
        cid_q <= ci_dir_x; sid_c <= sid_x;
    end
`else
    reg [W-1:0] iw, ie, ci_q; reg [V-1:0] iv; reg [4:0] xfs_q; reg [5*V-1:0] xf_q; reg [172:0] neo_q, nwo_q; reg [2:0] cid_q;
    reg [3:0] sid_c;
    always @(posedge clk) begin
        iw <= ri_w_x; ie <= ri_e_x; iv <= vi_x; xfs_q <= xf_s_x; xf_q <= xf_x; neo_q <= nx_eo_x; nwo_q <= nx_wo_x; ci_q <= ci_b_x;
        cid_q <= ci_dir_x; sid_c <= sid_x;
    end
`endif
    reg [4:0] xfv_q;
    always @(posedge clk or negedge rs_a) if (!rs_a) xfv_q <= 5'd0; else xfv_q <= xf_v_x;

    // ---------------------------------------------------------------- static straps (level 1 decode, level 2 kept copies)
`ifdef OT_S81SL_RSTOP_MUT_TIERCOL
    wire [2:0] col_c = sid_c[2:0]; wire tier_c = sid_c[3];
`else
    wire [2:0] col_c = sid_c[3:1]; wire tier_c = sid_c[0];
`endif
    reg tier, map_e, map_w, he_nz, hw_nz; reg [4:0] h_e, h_w; reg [3:0] sid1;
    // ---------------------------------------------------------------- RG-HEAD: head XB egress stop (s_0N -> ro_w, hops 1)
    localparam [3:0] XO_SID = 4'd1;                              // s_0N: column 0, tier N (stage NEXT circuit, pair A)
`ifdef OT_S81SL_RSTOP_MUT_XOOFF
    wire xo_here_c = 1'b0;                                        // mutant: no egress
`elsif OT_S81SL_RSTOP_MUT_XOALL
    wire xo_here_c = 1'b1;                                        // mutant: egress at every stop
`else
    wire xo_here_c = sid_c == XO_SID;
`endif
    reg xoh;
    always @(posedge clk) begin
        tier <= tier_c;
        map_e <= tier_c ? col_c == 3'd0 : col_c == 3'd7;
        map_w <= tier_c ? col_c == 3'd7 : col_c == 3'd0;
        h_e <= 5'd7 - {2'd0, col_c}; h_w <= {2'd0, col_c};
        he_nz <= col_c != 3'd7; hw_nz <= col_c != 3'd0;
        sid1 <= sid_c;
        xoh <= xo_here_c;
    end
    // xfin delivery selects (172 b): v = from V (map end), i = from ie, w = from iw (xwb = tier ? ie : iw, xeb = tier ? iw : ie)
    (* keep *) reg [NGN-1:0] dwv_c, dwi_c, dww_c, dev_c, dei_c, dew_c;
    always @(posedge clk)
        for (k = 0; k < NGN; k = k + 1) begin
            dwv_c[k] <= map_w; dwi_c[k] <= !map_w && tier;  dww_c[k] <= !map_w && !tier;
            dev_c[k] <= map_e; dei_c[k] <= !map_e && !tier; dew_c[k] <= !map_e && tier;
        end

    // ---------------------------------------------------------------- master decodes (fault terms, small loads)
    wire iw_v = iw[0], ie_v = ie[0];
    wire [2:0] iw_k = iw[3:1], ie_k = ie[3:1];
    wire [4:0] iw_h = iw[8:4], ie_h = ie[8:4];
    wire fe = iw_v && iw_k != K_NX && iw_h > 5'd1;
    wire fw = ie_v && ie_k != K_NX && ie_h > 5'd1;
    wire ne = tier ? (nwo_q[172] && !map_w) : (neo_q[172] && !map_e);
    wire nw = tier ? (neo_q[172] && !map_e) : (nwo_q[172] && !map_w);
    wire ce = ci_q[0] && cid_q[0], cw = ci_q[0] && cid_q[1], civ_m = ci_q[0] && cid_q[2];
    wire ci_xb = ci_q[0] && ci_q[3:1] == K_XB;
`ifdef OT_S81SL_RSTOP_MUT_CIXB
    wire cxo = 1'b0;
`else
    wire cxo = ci_xb && (cid_q[0] || cid_q[1]);
`endif
    wire nxv_out = (map_e && neo_q[172]) || (map_w && nwo_q[172]);
    reg ofv, ofs; reg [2:0] nown;
    always @(*) begin
        ofv = |xfv_q; ofs = |(xfv_q & xfs_q); nown = 3'd0;
        for (k = 0; k < 5; k = k + 1) nown = nown + {2'd0, xfv_q[k]};
    end

    // ---------------------------------------------------------------- control state (reset leaves rs_a / rs_b)
    reg [1:0] on_n; reg own_v; reg fr_on; reg [1:0] fr_n; reg asm_v; reg [1:0] vt_n;
    wire iv_v = iv[0]; wire [2:0] iv_k = iv[3:1];
    wire fr_start = iv_v && (iv_k == K_XQ || iv_k == K_XB);
    wire own_v_nx = ofv && !ofs && on_n == 2'd3;
    wire asm_v_nx = fr_on && fr_n == 2'd3;
    wire fr_on_nx = fr_on ? (fr_n != 2'd3) : fr_start;
    wire [1:0] fr_n_nx = fr_on ? fr_n + 2'd1 : (fr_start ? 2'd1 : fr_n);
    wire [1:0] on_n_nx = ofv ? (ofs ? 2'd1 : on_n + 2'd1) : on_n;
    wire vt_go = ci_xb && cid_q[2];
    always @(posedge clk or negedge rs_a)
        if (!rs_a) begin on_n <= 2'd0; own_v <= 1'b0; fr_on <= 1'b0; fr_n <= 2'd0; asm_v <= 1'b0; vt_n <= 2'd0; end
        else begin
            own_v <= own_v_nx; on_n <= on_n_nx;
            fr_on <= fr_on_nx; fr_n <= fr_n_nx; asm_v <= asm_v_nx;
            vt_n <= vt_go ? 2'd3 : (vt_n != 2'd0) ? vt_n - 2'd1 : 2'd0;
        end
    wire vt_on = vt_n != 2'd0;

`ifndef OT_S81SL_RSTOP_LANES4
    reg [4 * V - 1:0] on_b, fr_b;                // own / V-assembly 4-slot fragment buffers (written below)
`endif
    // ---------------------------------------------------------------- pin-decoded kept selects (same edge as the inputs)
    wire fe_p = ri_w_x[0] && ri_w_x[3:1] != K_NX && ri_w_x[8:4] > 5'd1;
    wire fw_p = ri_e_x[0] && ri_e_x[3:1] != K_NX && ri_e_x[8:4] > 5'd1;
    wire ce_p = ci_b_x[0] && ci_dir_x[0], cw_p = ci_b_x[0] && ci_dir_x[1], cv_p = ci_b_x[0] && ci_dir_x[2];
    wire hz_p = ci_b_x[8:4] == 5'd0;
    wire cxb_p = ci_b_x[0] && ci_b_x[3:1] == K_XB;
`ifdef OT_S81SL_RSTOP_MUT_CIXB
    wire cxo_p = 1'b0;
`else
    wire cxo_p = cxb_p && (ci_dir_x[0] || ci_dir_x[1]);
`endif
    wire vtc_p = cxb_p && ci_dir_x[2];
    wire nE_p = !tier && nx_eo_x[172] && !map_e, nW_p = tier && nx_wo_x[172] && !map_w;    // E line NX from eo / wo
    wire wE_p = tier && nx_eo_x[172] && !map_e, wW_p = !tier && nx_wo_x[172] && !map_w;    // W line NX from eo / wo
    wire vE_p = map_e && nx_eo_x[172], vW_p = !(map_e && nx_eo_x[172]) && map_w && nx_wo_x[172];  // V-mapped NX
    wire ofv_p = |xf_v_x, ofs_p = |(xf_v_x & xf_s_x);
    // head egress selects: xl from the ri_e pins (line beat delivered here, hops 1), xo / xa from the next state (slot 0 of
    // the fragment buffers holds the beat header in the own_v_nx / asm_v_nx cycle: slot 0 is not written on that edge)
`ifdef OT_S81SL_RSTOP_MUT_XONOFLAG
    wire xfl_p = 1'b1, xfo_n = 1'b1, xfa_n = 1'b1;                // mutant: the flag is ignored
`else
    wire xfl_p = ri_e_x[20], xfo_n = on_b[20], xfa_n = fr_b[20];
`endif
    wire xl_p = xoh && ri_e_x[0] && ri_e_x[3:1] == K_XB && ri_e_x[8:4] == 5'd1 && xfl_p;
    wire xo_n = xoh && own_v_nx && on_b[3:1] == K_XB && xfo_n;
    wire xa_n = xoh && asm_v_nx && fr_b[3:1] == K_XB && xfa_n;
`ifndef OT_S81SL_RSTOP_LANES4
    // line E / W selects (group 0 = header)
    (* keep *) reg [NGL-1:0] fe_c, fw_c, ce_c, cw_c, oe_c, ow_c, ae_c, aw_c;
    (* keep *) reg [NGLX-1:0] neE_c, neW_c, nwE_c, nwW_c;
    (* keep *) reg cze_c, czw_c, cne_c, cnw_c;
`endif
`ifndef OT_S81SL_RSTOP_LANES4
    (* keep *) reg [NGL-1:0] xl_c, xo_c, xa_c;     // head egress (W line only)
`endif
    // V selects
    (* keep *) reg [NGV-1:0] ofv_c, ofs_c, civ_c; (* keep *) reg [NGVX-1:0] vxE_c, vxW_c;
`ifdef OT_S81SL_RSTOP_LANES4
    (* keep *) reg [3*NGV-1:0] vph_c;            // train phase one-hots (capture enables: in the lanes)
`else
    (* keep *) reg [3*NGV-1:0] vtc_c, vph_c;     // train capture enables (slot s group g at s*NGV+g) / phase one-hots
`endif
    (* keep *) reg [5*NGV-1:0] xfv_c;            // fragment valid copies per V group (fragment merge)
    // gather selects
`ifndef OT_S81SL_RSTOP_LANES4
    (* keep *) reg [NGG-1:0] gas_c, gcs_c, gos_c;
`endif
    // slot write enables of the assembly buffer (next state) and on_n copies
`ifndef OT_S81SL_RSTOP_LANES4
    (* keep *) reg [4*NGV-1:0] frw_c; (* keep *) reg [2*NGV-1:0] onn_c;
`endif
    always @(posedge clk) begin
`ifndef OT_S81SL_RSTOP_LANES4
        for (k = 0; k < NGL; k = k + 1) begin
            fe_c[k] <= fe_p && sp[(k / 30 + 0) % NSP];
            fw_c[k] <= fw_p && sp[(k / 30 + 1) % NSP];
            ce_c[k] <= ce_p && sp[(k / 30 + 2) % NSP];
            cw_c[k] <= cw_p && sp[(k / 30 + 3) % NSP];
            oe_c[k] <= own_v_nx && he_nz && sp[(k / 30 + 4) % NSP];
            ow_c[k] <= own_v_nx && hw_nz && sp[(k / 30 + 5) % NSP];
            ae_c[k] <= asm_v_nx && he_nz && sp[(k / 30 + 0 + 2) % NSP];
            aw_c[k] <= asm_v_nx && hw_nz && sp[(k / 30 + 1 + 2) % NSP];
            xl_c[k] <= xl_p && sp[(k / 30 + 2 + 3) % NSP];
            xo_c[k] <= xo_n && sp[(k / 30 + 3 + 3) % NSP];
            xa_c[k] <= xa_n && sp[(k / 30 + 4 + 3) % NSP];
        end
        for (k = 0; k < NGLX; k = k + 1) begin
            neE_c[k] <= nE_p && sp[1]; neW_c[k] <= nW_p && sp[2]; nwE_c[k] <= wE_p && sp[3]; nwW_c[k] <= wW_p && sp[4];
        end
        cze_c <= ce_p && hz_p && sp[5]; cne_c <= ce_p && !hz_p && sp[5];
        czw_c <= cw_p && hz_p && sp[0]; cnw_c <= cw_p && !hz_p && sp[0];
`endif
        for (k = 0; k < NGV; k = k + 1) begin
            ofv_c[k] <= ofv_p && sp[1]; ofs_c[k] <= ofs_p && sp[2]; civ_c[k] <= cv_p && sp[3];
        end
        for (k = 0; k < NGVX; k = k + 1) begin vxE_c[k] <= vE_p && sp[4]; vxW_c[k] <= vW_p && sp[5]; end
        // S81-TYPES-7-LEC J3: the train capture enables are also 1 while the leaf is in reset (sp = 0), so vts reloads
        // ci_q every reset edge.  vts is read only under vph_c (0 in reset, set by a vt_go after release), so reads are
        // unchanged; a vts bit whose ci_b source is tied in the parent is then a constant proved in the reset window
        // (was: free power-up value until the first train, folded by synthesis -> gold_only, NOT EQUIVALENT).
`ifndef OT_S81SL_RSTOP_LANES4
        for (k = 0; k < 3 * NGV; k = k + 1) vtc_c[k] <= vtc_p || !sp[(k / 30 + 0) % NSP];
`endif
        for (k = 0; k < NGV; k = k + 1) begin                       // train phases: 1 on the edge after the ci edge
            vph_c[k] <= vt_go && sp[(k / 30 + 3) % NSP];
            vph_c[NGV + k] <= vph_c[k];
            vph_c[2 * NGV + k] <= vph_c[NGV + k];
        end
        for (k = 0; k < 5 * NGV; k = k + 1) xfv_c[k] <= xf_v_x[k / NGV];
`ifndef OT_S81SL_RSTOP_LANES4
        for (k = 0; k < NGG; k = k + 1) begin
            gas_c[k] <= asm_v_nx && sp[(k / 30 + 1) % NSP];
            gcs_c[k] <= cxo_p && sp[(k / 30 + 4) % NSP];
            gos_c[k] <= own_v_nx && sp[(k / 30 + 5) % NSP];
        end
        for (k = 0; k < NGV; k = k + 1) begin
            frw_c[k]           <= !fr_on_nx && sp[0];
            frw_c[NGV + k]     <= fr_on_nx && fr_n_nx == 2'd1 && sp[1];
            frw_c[2 * NGV + k] <= fr_on_nx && fr_n_nx == 2'd2 && sp[2];
            frw_c[3 * NGV + k] <= fr_on_nx && fr_n_nx == 2'd3 && sp[3];
            onn_c[2 * k +: 2]  <= on_n_nx;
        end
`endif
    end
    function automatic integer gl(input integer b); gl = (b < 21) ? 0 : 1 + (b - 21) / LG; endfunction
    function automatic integer gvf(input integer b); gvf = b / VG; endfunction

    // ---------------------------------------------------------------- own fragments: per-group merge + 4-slot buffer
    reg [V-1:0] of;
    always @(*)
        for (i = 0; i < V; i = i + 1) begin
            of[i] = 1'b0;
            for (k = 0; k < 5; k = k + 1) of[i] = of[i] | (xfv_c[k * NGV + gvf(i)] & xf_q[k * V + i]);
        end
`ifdef OT_S81SL_RSTOP_LANES4
    // ---------------------------------------------------------------- the 4 line lanes (own / assembly slot L in lane L)
    wire [V-1:0] vt_w [0:3];
    wire [3 * V - 1:0] vts = {vt_w[3], vt_w[2], vt_w[1]};
    wire [W-1:0] ro_e_l, ro_w_l;
    wire [180:0] nbe_l, nbw_l;
    wire [3:0] nx_p = {wW_p, wE_p, nW_p, nE_p};
    wire [1023:0] gd_o, gd_w, gd_e;
    assign g_d = {gd_e, gd_w, gd_o};
    genvar ln;
    generate for (ln = 0; ln < 4; ln = ln + 1) begin : u_ln
        localparam integer GLO = (ln == 0) ? 21 : 0;
        localparam integer GHI = (V < 1045 - ln * V) ? V : 1045 - ln * V;
        ot_s81sl_rstopt_xo_lane #(.LANE(ln), .V(V)) u_lane (.clk(clk), .rs_c(rr[8 + ln]), .rs_b(rs_b), .sp(sp),
            .hp_w(ri_w_x[8:0]), .hp_e(ri_e_x[8:0]), .hp_c(ci_b_x[8:0]), .hp_cd(ci_dir_x), .hp_v(vi_x[3:0]),
            .hp_xfv(xf_v_x), .hp_xfs(xf_s_x), .he_nz(he_nz), .hw_nz(hw_nz),
            .hp_ef(ri_e_x[20]), .xoh(xoh), .xo_ok(on_b[3:1] == K_XB && xfo_n), .xa_ok(fr_b[3:1] == K_XB && xfa_n),
            .h_e(h_e), .h_w(h_w), .sid1(sid1), .nx_p(nx_p), .nbe(nbe_l), .nbw(nbw_l),
            .di_w(ri_w_x[ln * V +: V]), .di_e(ri_e_x[ln * V +: V]), .di_c(ci_b_x[ln * V +: V]), .of(of), .iv(iv),
            .iw(iw[ln * V +: V]), .ie(ie[ln * V +: V]), .ci_q(ci_q[ln * V +: V]),
            .on_s(on_b[ln * V +: V]), .fr_s(fr_b[ln * V +: V]), .vts_s(vt_w[ln]),
            .ro_e(ro_e_l[ln * V +: V]), .ro_w(ro_w_l[ln * V +: V]),
            .dl_e(dl_e[ln * V +: V]), .dl_w(dl_w[ln * V +: V]),
            .gd_o(gd_o[ln * V + GLO - 21 +: GHI - GLO]), .gd_w(gd_w[ln * V + GLO - 21 +: GHI - GLO]),
            .gd_e(gd_e[ln * V + GLO - 21 +: GHI - GLO]));
    end endgenerate
    wire [W-1:0] own = on_b, asm_b = fr_b;
`else
    always @(posedge clk)
        for (i = 0; i < V; i = i + 1) begin
            // slot 0: a start fragment (any count) or count 0; slot s = 1..3: count s without start
            if (ofv_c[gvf(i)] && (ofs_c[gvf(i)] || onn_c[2 * gvf(i) +: 2] == 2'd0)) on_b[i] <= of[i];
            for (s = 1; s < 4; s = s + 1)
                if (ofv_c[gvf(i)] && !ofs_c[gvf(i)] && onn_c[2 * gvf(i) +: 2] == s) on_b[s * V + i] <= of[i];
        end
    wire [W-1:0] own = on_b;                     // == the old own register in the own_v cycle
`endif

    // ---------------------------------------------------------------- V receive: 4-slot assembly buffer
`ifndef OT_S81SL_RSTOP_LANES4
    always @(posedge clk)
        for (i = 0; i < V; i = i + 1)
            for (s = 0; s < 4; s = s + 1) if (frw_c[s * NGV + gvf(i)]) fr_b[s * V + i] <= iv[i];
    wire [W-1:0] asm_b = fr_b;                   // == the old asm_b register in the asm_v cycle
`endif
    wire v_nx = iv_v && iv_k == K_NX && !fr_on, v_cs = iv_v && iv_k != K_XQ && iv_k != K_XB && iv_k != K_NX && !fr_on;

    // ---------------------------------------------------------------- V train capture (fragments 1..3 of a ci XB beat)
`ifndef OT_S81SL_RSTOP_LANES4
    reg [3 * V - 1:0] vts;
    always @(posedge clk)
        for (i = 0; i < V; i = i + 1)
            for (s = 0; s < 3; s = s + 1) if (vtc_c[s * NGV + gvf(i)]) vts[s * V + i] <= ci_q[V + s * V + i];
`endif

    // ---------------------------------------------------------------- source words
    function automatic [W-1:0] hdr(input [W-1:0] b, input [4:0] h, input [3:0] sd);
        begin hdr = b; hdr[8:4] = h; hdr[12:9] = sd; end
    endfunction
    function automatic [W-1:0] nxb(input [172:0] f, input [3:0] sd);
        begin nxb = {W{1'b0}}; nxb[0] = 1'b1; nxb[3:1] = K_NX; nxb[8:4] = {1'b0, f[171:168]}; nxb[12:9] = sd;
              nxb[20:13] = f[167:160]; nxb[21 +: 160] = f[159:0]; end
    endfunction
`ifndef OT_S81SL_RSTOP_LANES4
    wire [W-1:0] fwe = hdr(iw, iw_h - 5'd1, iw[12:9]), fww = hdr(ie, ie_h - 5'd1, ie[12:9]);
`endif
    wire [W-1:0] nbE = nxb(neo_q, sid1), nbW = nxb(nwo_q, sid1);
`ifdef OT_S81SL_RSTOP_LANES4
    assign nbe_l = nbE[180:0], nbw_l = nbW[180:0];
`endif
`ifndef OT_S81SL_RSTOP_LANES4
    wire [W-1:0] oee = hdr(own, h_e, sid1), oew = hdr(own, h_w, sid1);
    wire [W-1:0] aee = hdr(asm_b, h_e, sid1), aew = hdr(asm_b, h_w, sid1);
    wire [W-1:0] cze = hdr(ci_q, h_e, sid1), czw = hdr(ci_q, h_w, sid1);
`endif
`ifndef OT_S81SL_RSTOP_LANES4
    wire [W-1:0] oex = hdr(own, 5'd1, sid1), aex = hdr(asm_b, 5'd1, sid1);   // egress (xl: ie unchanged, hops already 1)
`endif

`ifndef OT_S81SL_RSTOP_LANES4
    // ---------------------------------------------------------------- line outputs (AND-OR of one-hot kept selects)
    reg [W-1:0] e_nx, w_nx;
    always @(*)
        for (i = 0; i < W; i = i + 1) begin
            if (i < 21) begin
                e_nx[i] = (fe_c[0] & fwe[i]) | (neE_c[0] & nbE[i]) | (neW_c[0] & nbW[i]) | (oe_c[0] & oee[i]) |
                          (ae_c[0] & aee[i]) | (cze_c & cze[i]) | (cne_c & ci_q[i]);
                w_nx[i] = (fw_c[0] & fww[i]) | (nwE_c[0] & nbE[i]) | (nwW_c[0] & nbW[i]) | (ow_c[0] & oew[i]) |
                          (aw_c[0] & aew[i]) | (czw_c & czw[i]) | (cnw_c & ci_q[i]) |
                          (xl_c[0] & ie[i]) | (xo_c[0] & oex[i]) | (xa_c[0] & aex[i]);
            end else begin
                e_nx[i] = (fe_c[gl(i)] & iw[i]) | (oe_c[gl(i)] & own[i]) | (ae_c[gl(i)] & asm_b[i]) | (ce_c[gl(i)] & ci_q[i]);
                w_nx[i] = (fw_c[gl(i)] & ie[i]) | (ow_c[gl(i)] & own[i]) | (aw_c[gl(i)] & asm_b[i]) | (cw_c[gl(i)] & ci_q[i]) |
                          (xl_c[gl(i)] & ie[i]) | (xo_c[gl(i)] & own[i]) | (xa_c[gl(i)] & asm_b[i]);
                if (i <= 180) begin
                    e_nx[i] = e_nx[i] | (neE_c[gl(i)] & nbE[i]) | (neW_c[gl(i)] & nbW[i]);
                    w_nx[i] = w_nx[i] | (nwE_c[gl(i)] & nbE[i]) | (nwW_c[gl(i)] & nbW[i]);
                end
            end
        end
    reg roe0, row0; reg [W-1:1] roe_d, row_d;
    always @(posedge clk or negedge rs_b)
        if (!rs_b) begin roe0 <= 1'b0; row0 <= 1'b0; end
        else begin roe0 <= e_nx[0]; row0 <= w_nx[0]; end
    always @(posedge clk) begin roe_d <= e_nx[W-1:1]; row_d <= w_nx[W-1:1]; end
`endif
`ifdef OT_S81SL_RSTOP_MUT_XOUT
    localparam integer XO_N = (XOUT > 0) ? XOUT - 1 : 0;
`else
    localparam integer XO_N = XOUT;
`endif
    // XOUT chain: one named register per stage (valid bit reset, data unreset); XO_N = 0 is the plain wires
    wire [W-1:0] xe_c [0:XO_N];
    wire [W-1:0] xw_c [0:XO_N];
`ifdef OT_S81SL_RSTOP_LANES4
    assign xe_c[0] = ro_e_l;
    assign xw_c[0] = ro_w_l;
`else
    assign xe_c[0] = {roe_d, roe0};
    assign xw_c[0] = {row_d, row0};
`endif
    genvar xs;
    generate for (xs = 0; xs < XO_N; xs = xs + 1) begin : g_xo
        (* keep = "true" *) reg xe_v, xw_v;
        (* keep = "true" *) reg [W-1:1] xe_d, xw_d;
`ifdef OT_S81SL_RSTOP_MUT_XORST
        always @(posedge clk) begin xe_v <= xe_c[xs][0]; xw_v <= xw_c[xs][0]; end
`else
        always @(posedge clk or negedge rs_b)
            if (!rs_b) begin xe_v <= 1'b0; xw_v <= 1'b0; end
            else begin xe_v <= xe_c[xs][0]; xw_v <= xw_c[xs][0]; end
`endif
        always @(posedge clk) begin xe_d <= xe_c[xs][W-1:1]; xw_d <= xw_c[xs][W-1:1]; end
        assign xe_c[xs+1] = {xe_d, xe_v};
        assign xw_c[xs+1] = {xw_d, xw_v};
    end endgenerate
    assign ro_e = xe_c[XO_N]; assign ro_w = xw_c[XO_N];

    // ---------------------------------------------------------------- V output
    reg [V-1:0] v_nxw;
    always @(*)
        for (i = 0; i < V; i = i + 1) begin
            v_nxw[i] = (ofv_c[gvf(i)] & of[i]) | (civ_c[gvf(i)] & ci_q[i]);
            for (s = 0; s < 3; s = s + 1) v_nxw[i] = v_nxw[i] | (vph_c[s * NGV + gvf(i)] & vts[s * V + i]);
            if (i <= 180) v_nxw[i] = v_nxw[i] | (vxE_c[gvf(i)] & nbE[i]) | (vxW_c[gvf(i)] & nbW[i]);
        end
    reg vo0; reg [V-1:1] vo_d;
    always @(posedge clk or negedge rs_b) if (!rs_b) vo0 <= 1'b0; else vo0 <= v_nxw[0];
    always @(posedge clk) vo_d <= v_nxw[V-1:1];
    assign vo = {vo_d, vo0};

    // ---------------------------------------------------------------- faults (master terms, unchanged)
    wire oe = own_v && he_nz, ow = own_v && hw_nz, ae = asm_v && he_nz, aw = asm_v && hw_nz;
`ifdef OT_S81SL_RSTOP_MUT_XONOFLAG
    wire fl_l = 1'b1, fl_o = 1'b1, fl_a = 1'b1;
`else
    wire fl_l = ie[20], fl_o = own[20], fl_a = asm_b[20];
`endif
    wire xl = xoh && ie_v && ie_k == K_XB && ie_h == 5'd1 && fl_l;      // line beat from E, delivered here
    wire xo = xoh && own_v && own[3:1] == K_XB && fl_o;                 // own beat (h_w = 0 at column 0)
    wire xa = xoh && asm_v && asm_b[3:1] == K_XB && fl_a;               // V-assembled beat (from s_0S)
    wire [1:0] sx = xl + xo + xa;
    wire [2:0] se = fe + ne + oe + ae + ce, sw_ = fw + nw + ow + aw + cw + (|sx);
    wire [2:0] sv = ofv + nxv_out + civ_m + vt_on;
    always @(posedge clk or negedge rs_b)
        if (!rs_b) fault <= 1'b0;
        else if (se > 3'd1 || sw_ > 3'd1 || sx > 2'd1 || nown > 3'd1 || sv > 3'd1 || (own_v && asm_v) || (cxo && (own_v || asm_v)))
            fault <= 1'b1;

    // ---------------------------------------------------------------- deliveries
    reg nxw_v, nxe_v; reg [171:0] nxw_d, nxe_d;
    assign nx_wi = {nxw_v, nxw_d}; assign nx_ei = {nxe_v, nxe_d};
    wire xw_nx = tier ? (ie_v && ie_k == K_NX) : (iw_v && iw_k == K_NX);
    wire xe_nx = tier ? (iw_v && iw_k == K_NX) : (ie_v && ie_k == K_NX);
    always @(posedge clk or negedge rs_b)
        if (!rs_b) begin g_v <= 3'b000; dl_ev <= 1'b0; dl_wv <= 1'b0; dl_vv <= 1'b0; nxw_v <= 1'b0; nxe_v <= 1'b0; end
        else begin
            g_v <= {ie_v && (ie_k == K_XQ || ie_k == K_XB), iw_v && (iw_k == K_XQ || iw_k == K_XB),
                    (own_v && (own[3:1] == K_XQ || own[3:1] == K_XB)) || asm_v || cxo};
            dl_ev <= iw_v && iw_k != K_XQ && iw_k != K_XB && iw_k != K_NX;
            dl_wv <= ie_v && ie_k != K_XQ && ie_k != K_XB && ie_k != K_NX;
            dl_vv <= v_cs;
            nxw_v <= map_w ? v_nx : xw_nx;
            nxe_v <= map_e ? v_nx : xe_nx;
        end
    // xfin delivery word {h 4 = [7:4], b 8 = [20:13], d 160 = [21 +: 160]} of a source beat
    function automatic [171:0] nxf(input [W-1:0] b); nxf = {b[7:4], b[20:13], b[21 +: 160]}; endfunction
    wire [171:0] fv = {iv[7:4], iv[20:13], iv[21 +: 160]}, fi = nxf(ie), fwd = nxf(iw);
    wire [W-1:0] g0h = asm_v ? asm_b : cxo ? ci_q : own;              // header fields only (g_fam / g_idx)
    always @(posedge clk) begin
`ifndef OT_S81SL_RSTOP_LANES4
        for (i = 0; i < 1024; i = i + 1)
            g_d[i] <= (gas_c[i / GG] & asm_b[21 + i]) | (gcs_c[i / GG] & ci_q[21 + i]) | (gos_c[i / GG] & own[21 + i]);
        g_d[3071:1024] <= {ie[21 +: 1024], iw[21 +: 1024]};
`endif
        g_fam <= {ie_k == K_XB, iw_k == K_XB, g0h[3:1] == K_XB};
        g_idx <= {ie[19:13], iw[19:13], g0h[19:13]};
`ifdef OT_S81SL_RSTOP_LANES4
        dl_vb <= iv;
`else
        dl_e <= iw; dl_w <= ie; dl_vb <= iv;
`endif
        for (i = 0; i < 172; i = i + 1) begin
            nxw_d[i] <= (dwv_c[i / NG] & fv[i]) | (dwi_c[i / NG] & fi[i]) | (dww_c[i / NG] & fwd[i]);
            nxe_d[i] <= (dev_c[i / NG] & fv[i]) | (dei_c[i / NG] & fi[i]) | (dew_c[i / NG] & fwd[i]);
        end
    end
endmodule

`ifdef OT_S81SL_RSTOP_LANES4
// ---------------------------------------------------------------------------------------------------------------------
// RTL-RSTOP4: one 276-b lane of the ring stop.  Lane L holds line bits [L*276 +: 276] of ri_w / ri_e / ci_b / ro_e / ro_w /
// dl_e / dl_w, fragment slot L of the own and V-assembled beats, train fragment L (L = 1..3) and its contiguous part of the
// three 1,024-b gather words.  It has its own copies of the line / ci / V header pin state and of the fragment counters and
// decodes its own kept selects, on the same edges as the monolithic form.  Lane 0 also has the header group (bits 0..20)
// and the NX words (bits 0..180).  keep_hierarchy stops synthesis merging the per-lane copies again.
// ---------------------------------------------------------------------------------------------------------------------
(* keep_hierarchy = "yes" *)
module ot_s81sl_rstopt_xo_lane #(
    parameter integer LANE = 0,
    parameter integer V = 276
) (
    input  wire            clk,
    input  wire            rs_c,         // reset leaf of this lane's control copies
    input  wire            rs_b,         // reset of the line valid bits (lane 0)
    input  wire [5:0]      sp,           // split leaves of the select decodes
    // header pins (after the XMID stage)
    input  wire [8:0]      hp_w,         // ri_w[8:0]
    input  wire [8:0]      hp_e,         // ri_e[8:0]
    input  wire            hp_ef,        // ri_e[20] (head egress flag)
    input  wire [8:0]      hp_c,         // ci_b[8:0]
    input  wire [2:0]      hp_cd,        // ci_dir
    input  wire [3:0]      hp_v,         // vi[3:0]
    input  wire [4:0]      hp_xfv,
    input  wire [4:0]      hp_xfs,
    // static straps and lane-0 header inputs
    input  wire            he_nz,
    input  wire            hw_nz,
    input  wire            xoh,          // this stop is the head egress stop
    input  wire            xo_ok,        // own-buffer header is a flagged XB beat
    input  wire            xa_ok,        // assembly-buffer header is a flagged XB beat
    input  wire [4:0]      h_e,
    input  wire [4:0]      h_w,
    input  wire [3:0]      sid1,
    input  wire [3:0]      nx_p,         // {wW_p, wE_p, nW_p, nE_p}
    input  wire [180:0]    nbe,
    input  wire [180:0]    nbw,
    // data
    input  wire [V-1:0]    di_w,
    input  wire [V-1:0]    di_e,
    input  wire [V-1:0]    di_c,
    input  wire [V-1:0]    of,           // merged own fragment
    input  wire [V-1:0]    iv,           // V input flops
    output reg  [V-1:0]    iw,
    output reg  [V-1:0]    ie,
    output reg  [V-1:0]    ci_q,
    output reg  [V-1:0]    on_s,         // own buffer, slot LANE
    output reg  [V-1:0]    fr_s,         // V-assembly buffer, slot LANE
    output wire [V-1:0]    vts_s,        // V train fragment LANE (0 in lane 0)
    output wire [V-1:0]    ro_e,
    output wire [V-1:0]    ro_w,
    output reg  [V-1:0]    dl_e,
    output reg  [V-1:0]    dl_w,
    // gather part: line bits [GLO, GHI) of this lane; lane widths 255 / 276 / 276 / 217
    output reg  [((V < 1045 - LANE * V) ? V : 1045 - LANE * V) - ((LANE == 0) ? 21 : 0) - 1:0] gd_o,
    output reg  [((V < 1045 - LANE * V) ? V : 1045 - LANE * V) - ((LANE == 0) ? 21 : 0) - 1:0] gd_w,
    output reg  [((V < 1045 - LANE * V) ? V : 1045 - LANE * V) - ((LANE == 0) ? 21 : 0) - 1:0] gd_e
);
    localparam [2:0] K_XQ = 3'd1, K_XB = 3'd2, K_NX = 3'd3;
    localparam integer LG = 30;
    localparam integer NL = (LANE == 0) ? 1 + (V - 21 + LG - 1) / LG : (V + LG - 1) / LG;   // line select groups
    localparam integer NLX = 1 + (180 - 21) / LG + 1;                                       // lane-0 NX groups
    localparam integer VG = 15, NGV = (V + VG - 1) / VG;
    localparam integer GLO = (LANE == 0) ? 21 : 0;
    localparam integer GHI = (V < 1045 - LANE * V) ? V : 1045 - LANE * V;
    localparam integer NGL = (GHI - GLO + LG - 1) / LG;
    localparam integer HDR = (LANE == 0) ? 21 : 0;
    integer i, k;
    function automatic integer gl(input integer b); gl = (LANE == 0) ? ((b < 21) ? 0 : 1 + (b - 21) / LG) : b / LG; endfunction

    always @(posedge clk) begin iw <= di_w; ie <= di_e; ci_q <= di_c; end

    // ---- own copy of the fragment / assembly state
    reg [4:0] xfv_l, xfs_l; reg [3:0] ivh; reg [1:0] on_n, fr_n; reg fr_on;
    always @(posedge clk) begin xfs_l <= hp_xfs; ivh <= hp_v; end
    wire ofv = |xfv_l, ofs = |(xfv_l & xfs_l);
    wire own_v_nx = ofv && !ofs && on_n == 2'd3;
    wire asm_v_nx = fr_on && fr_n == 2'd3;
    wire fr_start = ivh[0] && (ivh[3:1] == K_XQ || ivh[3:1] == K_XB);
    wire fr_on_nx = fr_on ? (fr_n != 2'd3) : fr_start;
    wire [1:0] fr_n_nx = fr_on ? fr_n + 2'd1 : (fr_start ? 2'd1 : fr_n);
    wire [1:0] on_n_nx = ofv ? (ofs ? 2'd1 : on_n + 2'd1) : on_n;
    always @(posedge clk or negedge rs_c)
        if (!rs_c) begin xfv_l <= 5'd0; on_n <= 2'd0; fr_on <= 1'b0; fr_n <= 2'd0; end
        else begin xfv_l <= hp_xfv; on_n <= on_n_nx; fr_on <= fr_on_nx; fr_n <= fr_n_nx; end

    // ---- own pin decodes
`ifdef OT_S81SL_RSTOP_MUT_LANE2
    // MUTANT (negative control): lane 2 also forwards the E-bound beats that end here (hops 1)
    wire fe_p = hp_w[0] && hp_w[3:1] != K_NX && hp_w[8:4] > ((LANE == 2) ? 5'd0 : 5'd1);
`else
    wire fe_p = hp_w[0] && hp_w[3:1] != K_NX && hp_w[8:4] > 5'd1;
`endif
    wire fw_p = hp_e[0] && hp_e[3:1] != K_NX && hp_e[8:4] > 5'd1;
    wire ce_p = hp_c[0] && hp_cd[0], cw_p = hp_c[0] && hp_cd[1];
    wire hz_p = hp_c[8:4] == 5'd0;
    wire cxb_p = hp_c[0] && hp_c[3:1] == K_XB;
`ifdef OT_S81SL_RSTOP_MUT_CIXB
    wire cxo_p = 1'b0;
`else
    wire cxo_p = cxb_p && (hp_cd[0] || hp_cd[1]);
`endif
    wire vtc_p = cxb_p && hp_cd[2];
    wire xl_p = xoh && hp_e[0] && hp_e[3:1] == K_XB && hp_e[8:4] == 5'd1 && hp_ef;
    wire xo_n = xoh && own_v_nx && xo_ok;
    wire xa_n = xoh && asm_v_nx && xa_ok;
    wire won_p = (|hp_xfv) && ((LANE == 0) ? (|(hp_xfv & hp_xfs)) || on_n_nx == 2'd0 : !(|(hp_xfv & hp_xfs)) && on_n_nx == LANE);
    wire frw_p = (LANE == 0) ? !fr_on_nx : fr_on_nx && fr_n_nx == LANE;

    // ---- kept one-hot selects (<= 30 bits a copy)
    (* keep *) reg [NL-1:0] fe_c, fw_c, ce_c, cw_c, oe_c, ow_c, ae_c, aw_c;
    (* keep *) reg [NL-1:0] xl_c, xo_c, xa_c;     // head egress (W line only)
    (* keep *) reg [NGV-1:0] won_c, frw_c, vtc_c;
    (* keep *) reg [NGL-1:0] gas_c, gcs_c, gos_c;
    always @(posedge clk) begin
        for (k = 0; k < NL; k = k + 1) begin
            fe_c[k] <= fe_p && sp[(k + LANE + 0) % 6];
            fw_c[k] <= fw_p && sp[(k + LANE + 1) % 6];
            ce_c[k] <= ce_p && sp[(k + LANE + 2) % 6];
            cw_c[k] <= cw_p && sp[(k + LANE + 3) % 6];
            oe_c[k] <= own_v_nx && he_nz && sp[(k + LANE + 4) % 6];
            ow_c[k] <= own_v_nx && hw_nz && sp[(k + LANE + 5) % 6];
            ae_c[k] <= asm_v_nx && he_nz && sp[(k + LANE + 2) % 6];
            aw_c[k] <= asm_v_nx && hw_nz && sp[(k + LANE + 3) % 6];
            xl_c[k] <= xl_p && sp[(k + LANE + 5) % 6];
            xo_c[k] <= xo_n && sp[(k + LANE + 0) % 6];
            xa_c[k] <= xa_n && sp[(k + LANE + 1) % 6];
        end
        for (k = 0; k < NGV; k = k + 1) begin
            won_c[k] <= won_p && sp[(LANE + 1) % 6];
            frw_c[k] <= frw_p && sp[LANE];
            vtc_c[k] <= vtc_p || !sp[(LANE + 2) % 6];     // J3: also loads while in reset
        end
        for (k = 0; k < NGL; k = k + 1) begin
            gas_c[k] <= asm_v_nx && sp[(k + LANE + 1) % 6];
            gcs_c[k] <= cxo_p && sp[(k + LANE + 4) % 6];
            gos_c[k] <= own_v_nx && sp[(k + LANE + 5) % 6];
        end
    end

    // ---- fragment slot LANE of the own / assembled / train words
    always @(posedge clk)
        for (i = 0; i < V; i = i + 1) begin
            if (won_c[i / VG]) on_s[i] <= of[i];
            if (frw_c[i / VG]) fr_s[i] <= iv[i];
        end
    generate if (LANE != 0) begin : g_vts
        reg [V-1:0] vts;
        integer j;
        always @(posedge clk) for (j = 0; j < V; j = j + 1) if (vtc_c[j / VG]) vts[j] <= ci_q[j];
        assign vts_s = vts;
    end else begin : g_novts
        assign vts_s = {V{1'b0}};
    end endgenerate

    // ---- line outputs: AND-OR of the one-hot sources
    reg [V-1:0] e_nx, w_nx;
    generate if (LANE == 0) begin : g_hdr
        (* keep *) reg [NLX-1:0] neE_c, neW_c, nwE_c, nwW_c;
        (* keep *) reg cze_c, czw_c, cne_c, cnw_c;
        integer j;
        always @(posedge clk) begin
            for (j = 0; j < NLX; j = j + 1) begin
                neE_c[j] <= nx_p[0] && sp[1]; neW_c[j] <= nx_p[1] && sp[2]; nwE_c[j] <= nx_p[2] && sp[3]; nwW_c[j] <= nx_p[3] && sp[4];
            end
            cze_c <= ce_p && hz_p && sp[5]; cne_c <= ce_p && !hz_p && sp[5];
            czw_c <= cw_p && hz_p && sp[0]; cnw_c <= cw_p && !hz_p && sp[0];
        end
        function automatic [V-1:0] hdr(input [V-1:0] b, input [4:0] h, input [3:0] sd);
            begin hdr = b; hdr[8:4] = h; hdr[12:9] = sd; end
        endfunction
        wire [V-1:0] fwe = hdr(iw, iw[8:4] - 5'd1, iw[12:9]), fww = hdr(ie, ie[8:4] - 5'd1, ie[12:9]);
        wire [V-1:0] oee = hdr(on_s, h_e, sid1), oew = hdr(on_s, h_w, sid1);
        wire [V-1:0] aee = hdr(fr_s, h_e, sid1), aew = hdr(fr_s, h_w, sid1);
        wire [V-1:0] cze = hdr(ci_q, h_e, sid1), czw = hdr(ci_q, h_w, sid1);
        wire [V-1:0] oex = hdr(on_s, 5'd1, sid1), aex = hdr(fr_s, 5'd1, sid1);
        always @(*)
            for (j = 0; j < V; j = j + 1) begin
                if (j < 21) begin
                    e_nx[j] = (fe_c[0] & fwe[j]) | (neE_c[0] & nbe[j]) | (neW_c[0] & nbw[j]) | (oe_c[0] & oee[j]) |
                              (ae_c[0] & aee[j]) | (cze_c & cze[j]) | (cne_c & ci_q[j]);
                    w_nx[j] = (fw_c[0] & fww[j]) | (nwE_c[0] & nbe[j]) | (nwW_c[0] & nbw[j]) | (ow_c[0] & oew[j]) |
                              (aw_c[0] & aew[j]) | (czw_c & czw[j]) | (cnw_c & ci_q[j]) |
                              (xl_c[0] & ie[j]) | (xo_c[0] & oex[j]) | (xa_c[0] & aex[j]);
                end else begin
                    e_nx[j] = (fe_c[gl(j)] & iw[j]) | (oe_c[gl(j)] & on_s[j]) | (ae_c[gl(j)] & fr_s[j]) | (ce_c[gl(j)] & ci_q[j]);
                    w_nx[j] = (fw_c[gl(j)] & ie[j]) | (ow_c[gl(j)] & on_s[j]) | (aw_c[gl(j)] & fr_s[j]) | (cw_c[gl(j)] & ci_q[j]) |
                              (xl_c[gl(j)] & ie[j]) | (xo_c[gl(j)] & on_s[j]) | (xa_c[gl(j)] & fr_s[j]);
                    if (j <= 180) begin
                        e_nx[j] = e_nx[j] | (neE_c[gl(j)] & nbe[j]) | (neW_c[gl(j)] & nbw[j]);
                        w_nx[j] = w_nx[j] | (nwE_c[gl(j)] & nbe[j]) | (nwW_c[gl(j)] & nbw[j]);
                    end
                end
            end
        reg roe0, row0; reg [V-1:1] roe_d, row_d;
        always @(posedge clk or negedge rs_b)
            if (!rs_b) begin roe0 <= 1'b0; row0 <= 1'b0; end
            else begin roe0 <= e_nx[0]; row0 <= w_nx[0]; end
        always @(posedge clk) begin roe_d <= e_nx[V-1:1]; row_d <= w_nx[V-1:1]; end
        assign ro_e = {roe_d, roe0}; assign ro_w = {row_d, row0};
    end else begin : g_body
        integer j;
        always @(*)
            for (j = 0; j < V; j = j + 1) begin
                e_nx[j] = (fe_c[gl(j)] & iw[j]) | (oe_c[gl(j)] & on_s[j]) | (ae_c[gl(j)] & fr_s[j]) | (ce_c[gl(j)] & ci_q[j]);
                w_nx[j] = (fw_c[gl(j)] & ie[j]) | (ow_c[gl(j)] & on_s[j]) | (aw_c[gl(j)] & fr_s[j]) | (cw_c[gl(j)] & ci_q[j]) |
                              (xl_c[gl(j)] & ie[j]) | (xo_c[gl(j)] & on_s[j]) | (xa_c[gl(j)] & fr_s[j]);
            end
        reg [V-1:0] roe_d, row_d;
        always @(posedge clk) begin roe_d <= e_nx; row_d <= w_nx; end
        assign ro_e = roe_d; assign ro_w = row_d;
    end endgenerate

    // ---- deliveries and gather part
    always @(posedge clk) begin
        dl_e <= iw; dl_w <= ie;
        for (i = 0; i < GHI - GLO; i = i + 1)
            gd_o[i] <= (gas_c[i / LG] & fr_s[GLO + i]) | (gcs_c[i / LG] & ci_q[GLO + i]) | (gos_c[i / LG] & on_s[GLO + i]);
        gd_w <= iw[GHI-1:GLO];
        gd_e <= ie[GHI-1:GLO];
    end
endmodule
`endif
