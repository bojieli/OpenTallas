// SVC-SE-TAP (S10-SVC 12-02): the tap stages exist only when a depth is given (-DOT_SVC_SETAP_D=n and / or -DOT_SVC_PTAP_D=n);
// with neither define the preprocessed text of this file is the pre-patch text (inert by construction).
`ifdef OT_SVC_SETAP_D
`define OT_SVC_TAPS
`endif
`ifdef OT_SVC_PTAP_D
`define OT_SVC_TAPS
`endif
`ifdef OT_SVC_TAPS
`ifndef OT_SVC_SETAP_D
`define OT_SVC_SETAP_D 0
`endif
`ifndef OT_SVC_PTAP_D
`define OT_SVC_PTAP_D 0
`endif
`endif
`timescale 1ns/1ps
`ifndef OT_SVC_HV
// S81-SVCRS R5 (11-08): heads per svc engine pass; -DOT_SVC_H8 builds the half-width (8-head, two-pass) slice
`ifdef OT_SVC_H8
`define OT_SVC_HV 8
`else
`define OT_SVC_HV 16
`endif
`endif
// ---------------------------------------------------------------------------------------------------------------------
// S81U-SVC (2026-10-17, S81-DV p4h; S81U-SVC4: p4j): dsdv_svc_rs, the REGIONAL SERVICE SLICE (x16 on the 2 x 8 grid above
// the regional controllers dsfd_ctrl_rg2; sid = rsv_NN = 2 column + row, row 1 upper).  One master core dsdv_svc_rs_c;
// two port variants (p4b rule: no open or tied ports on a hardened slice):
//   dsdv_svc_rs_entry the p4j q / P.V ENTRY slices rsv_05 (W half, columns 0-3) and rsv_11 (E half, columns 4-7), under
//                     the slice-column voids: the host endpoint of the half -- job descriptor j / jd, q stream, host
//                     writes hw / hc, the half's fault and its P.V words (pv) come in / go out here (ot_s81_svc_job)
//   dsdv_svc_rs       the other 14 slices (incl. the chain roots rsv_07 / rsv_09, where the q.k fold sits): the stream
//                     arrives on the parent face, status and P.V leave on it
// p4j edges (svc_rs_tree.py): tq = dn stream parent -> child (incl. entry -> chain root 05 -> 07, 11 -> 09); tp = up +
// P.V return child -> parent; tr_07_05 / tr_09_11 = the return lane on the chain-root -> entry edge (`ro` on 07 / 09,
// `ri` on 05 / 11); the q.k partials entry -> root and the fold 07 <-> 09 ride the score exchange (svc_rs_embed.py).
// Content of a slice (one regional clock; every input lands in a flop, every output leaves one):
//   2 x dsfd_svc_pc    (closed, unchanged) the slice's two pseudo-channel faces, abutted to its dsfd_ctrl_rg2
//   dsdv_svc_att       the attention share of head-dim tile t (D = 32 engine, S = 1) + its 2-PC HBM service
//                      (window writer / reader, owned-row fetch, host sector writes, slot-addressed landing)
//   dsdv_svc_sx        the score exchange (q.k balanced 16-tile tree node, scatter, SM-head tap)
//   SE row assembler   the tap's 4 rows x 1 head a beat -> 16-score SE operand rows for the head's SM
//   ot_s81_su_sms     the slice's SM share (S81U-2 smq tap + head subtree; head = tile t): SE rows from the assembler,
//                      parameter / SO rows from SMJ frames, its write rows leave on the SM face
//   dn / up trees      neighbour-only broadcast of {q, hw} from the half's entry (upper row both ways, down each column)
//                      and the reduce of {all done, fault, host credits, host acks} back to it (svc_rs_tree.py role ROM:
//                      parent face, child faces, compiled GO delay gd); 5 cycles a hop (centre register, relay, out pin
//                      flop | in pin flop, relay), as the score exchange
//   hs status          the controller status face hs of the slice's ctrl_rg2 (dsfd_svc_hs's rule, fault half)
// Ports per lanes/S81U-SVC.md: HBM rq 2 x 341 / rk, wd, rv 2 / r_data 2 x 256, r_tag 2 x 17, r_beat 2 x 4 / hs 2;
// score lanes (gather 2,132 b + v, scatter 1,076 b + v) and stream lanes (dn 805 b, up 14 b) on N / E / S / W;
//   P.V return tree    ri / ro (513 b + v a face): the owner slices' P.V words travel child -> parent to the entry in
//                      compiled windows (att drain slot rs_pvslot); every hop 5 cycles; two valid words in one cycle or a
//                      word on a face that is not a child are sticky faults (never arbitrated)
// SM face w_v / w_a 14 / w_m 16 / w_d 512 + status.
// P PATH (TOK-S81-GAPS/SVCP 10-19, die gap G9; GO frame [47:32] PIO != 0, else legacy = PV frame from the host q):
//   the SM's SE e rows (16 FP32 exp of head g = tile, one per 16 positions) are rounded to BF16 (RNE, hdc_golden.to_bf16)
//   into pbuf (40 x 256 b) as they leave the SM.  From share cycle PIO the slice injects one P BEAT every 2 cycles into its
//   score-exchange leaf (beat k = rows 4k .. 4k + 3: head lane g = {P bf16, 16'h0}, every other lane +0, flags 0, row
//   mask = rows < T); the exchange's balanced gather adds x + 0 (exact), so the fold root rsv_09 sees all 16 heads x 4
//   rows a beat (rt).  The root packs the PV frame (header type 5, len ceil(T / 2), the job tag, then word w = rows 2w,
//   2w + 1 x 16 heads BF16) -- one word a cycle -- into its P.V return node: up to its entry rsv_11 (tr_09_11) and across
//   the centre (pout = W face, the abutted lane pr_09_07) to the W chain root rsv_07 (pin = E face), which forwards it to
//   rsv_05 (tr_07_05).  In the P window (share cycles [PIO, PVO)) an entry puts the return-tree words on its dn stream
//   instead of its pv pins: every slice of both halves receives the PV frame exactly as from the host (the owners'
//   p FIFO / static p feed are unchanged).  The tap beats of the P window do not enter the SE assembler.  Static: no
//   credit / ready; sticky fault (lf) on a P beat whose e row is not in pbuf at its cycle, a P beat colliding with an
//   engine score beat, a root beat off the 2-cycle cadence or with a non-BF16 / flagged lane, a pbuf overflow, an
//   injected word colliding with a host q word.  The SO (normalised o) rows go to the on-die SO target (S81-SMWIRE below).
// S81-SMWIRE (10-19): the face is INTERNAL -- the slice's SO target
//   dsdv_sm_so_target (4 SRAM 32x64, tools/s81_dv/sm_target/MODEL.md) takes it; its config comes from the job's SOT
//   q frame (dsdv_svc_sot, type 14), its gather beats leave as 3 words each on this slice's P.V return tree (dsdv_sm_gw,
//   merged with the P.V words: two words in one cycle is the existing fault), its fault joins the slice fault and its
//   booked retire joins the slice done (no END before every configured head retired cleanly).  The entry stamps
//   the booked gather window on the 48 spare bits of its pv lane (pv_x, dsdv_sm_gx).  The w_* ports stay on the core
//   for bench observation only (wrappers expose them under RS_OBS); SMT = 0 builds the pre-SMWIRE slice.
// Entry only: j 33 in, jd 2 out, q 515 in, hw 292 in, hc 9 out, fault out, P.V pv_v + pv_d 513 out.
// ---------------------------------------------------------------------------------------------------------------------
module dsdv_svc_rs_c #(
    parameter bit ENTRY = 0,
    parameter integer MUT = 0,
    parameter integer DIE_ID = 0,
    parameter integer ST = 0,
    parameter bit SRAM_MACRO = 0,
    parameter integer PV_IDENTITY = 0, parameter bit SMT = 1,
    // S81-P9-FACE (10-23): face mask {SO, SI, GO, GI, RO, RI, UO, UI, DO, DI}, 4 b each, bit f = face N / E / S / W
    // (tools/s81_dv/svc_rs/svc_rs_faces.py from the role ROMs).  A face whose bit is 0 has no flop, relay or logic in
    // this core (generate): its input is never read, its output is constant 0 and the port variant
    // (dsdv_svc_rs_fv.sv) does not carry it.  All ones (default) = the pre-mask slice, unchanged.
    parameter logic [39:0] FM = {40{1'b1}},
    // S81-SVCRS R5 (11-08): heads per engine pass (dsdv_svc_att H).  16 = today's slice; 8 = the half-width slice
    // (32 hcores, 8-head merges, gather lanes 1,076 b, two passes per 16-head op; dsdv_svc_att header).  The default
    // comes from `OT_SVC_HV (-DOT_SVC_H8 = 8, else 16), so every port variant / wrapper builds either form unchanged.
    parameter integer H = `OT_SVC_HV
) (
    input  wire              ck,
    input  wire              rst,
    input  wire [3:0]        sid,
    // half host endpoint (ENTRY only)
    input  wire [32:0]       j,
    output wire [1:0]        jd,
    input  wire [514:0]      q,
    input  wire [291:0]      hw,
    output reg  [8:0]        hc,
    output wire              fault,
    output reg  [1:0]        st_rg,        // region status {fault, live} of the half's controllers (ENTRY only)
    // stream tree faces {W, S, E, N} = [3:0]
    input  wire [4*805-1:0]  dn_i,
    output wire [4*805-1:0]  dn_o,
    input  wire [4*16-1:0]   up_i,         // {rg fault, rg live, done, fault, cr 6, ack 6} a face
    output wire [4*16-1:0]   up_o,
    // P.V return tree faces {W, S, E, N}: {d 513, v}
    input  wire [4*514-1:0]  ri,
    output wire [4*514-1:0]  ro,
    // score lanes
    input  wire [3:0]        gi_v,
    input  wire [4*(H*132+20)-1:0] gi_d,
    output wire [3:0]        go_v,
    output wire [4*(H*132+20)-1:0] go_d,
    input  wire [3:0]        si_v,
    input  wire [4*1076-1:0] si_d,
    output wire [3:0]        so_v,
    output wire [4*1076-1:0] so_d,
    // HBM faces (2 PCs)
    output wire [2*341-1:0]  rq,
    input  wire [1:0]        rk, wd, rv,
    input  wire [2*256-1:0]  r_data,
    input  wire [2*17-1:0]   r_tag,
    input  wire [2*4-1:0]    r_beat,
    input  wire [1:0]        hs,
    // P.V out (ENTRY only: the half's return tree root)
    output reg               pv_v,
    output reg  [512:0]      pv_d,
    output wire [47:0]       pv_x,         // S81-SMWIRE: SO gather-word stamp of the pv word (ENTRY only, else 0)
    // SM face
    output wire              w_v,
    output wire [13:0]       w_a,
    output wire [15:0]       w_m,
    output wire [511:0]      w_d,
    output wire [11:0]       w_st              // {o_rjid 8, o_den, o_alive, o_fo, o_fu}
`ifdef RS_OBS
    // bench observation only (hierarchical bench build: the slice is a hier block): {rt_v, rt_d, se_v, se_d, a_fc, lf}
    , output wire [H*132+566:0] obs
`endif
);
`include "dsdv_svc_rs_roles.svh"
`include "dsdv_svc_rs_faces.svh"
    localparam integer DW = 805, UW = 16;
    localparam integer LW = H * 132 + 20;             // score lane {row 16, mask 4, 4 x H FP32, 4 x H flags}: 2,132 at H 16
    localparam bit P2 = H < 16;                       // R5 two-pass slice
    localparam logic [3:0] FM_DI = FM[3:0], FM_DO = FM[7:4], FM_UI = FM[11:8], FM_UO = FM[15:12], FM_RI = FM[19:16],
                           FM_RO = FM[23:20], FM_GI = FM[27:24], FM_GO = FM[31:28], FM_SI = FM[35:32], FM_SO = FM[39:36];
`ifdef OT_SVC_BCAST
    // SVC-BCAST-STAGE (rc16, 11-23, -DOT_SVC_BCAST, opt-in): the synchroniser as KEPT flops (ot_hdc_v41x_kreg).  Synthesis
    // merged the identical 2-flop synchronisers of every block of the slice (rs_c, sx_hrow, smq, SO target, PC faces:
    // same D, same clock, same async clear) into ONE pair, so one flop reset ~10k flops over the 2 mm piece; kept, each
    // block keeps its own pair beside its logic.  Same edges, same values; LEC maps every copy by name.  Stage 2 is
    // built as 3 copies with the same D (rs0): rn (this core), rn_up (up / reduce tree), rn_z (SO target / gather / den
    // stamp).  The attention share takes rs0 and builds its own stage-2 copies (dsdv_svc_att SVC-BCAST-STAGE), so its
    // reset releases on the same edge as rn.
    wire rs0, rn, rn_up, rn_z;
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rs0 (.clk(ck), .rst_n(rst), .d(1'b1), .q(rs0));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn (.clk(ck), .rst_n(rst), .d(rs0), .q(rn));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn_up (.clk(ck), .rst_n(rst), .d(rs0), .q(rn_up));
    ot_hdc_v41x_kreg #(.W(1), .R(1)) u_rn_z (.clk(ck), .rst_n(rst), .d(rs0), .q(rn_z));
    wire rn_att = rs0;
`else
    reg [1:0] rs;
    always @(posedge ck or negedge rst) if (!rst) rs <= 2'b00; else rs <= {rs[0], 1'b1};
    wire rn = rs[1];
    wire rn_up = rn, rn_z = rn, rn_att = rn;
`endif
`ifdef OT_SVC_ALLQ
    wire [1:0] a_st;                                  // stack position (dsdv_svc_att: CFG [31:30] or the parameter ST)
    // RTLGAP-SO (10-21): CFG [54] ALLQ -> every slice drains its tile's P.V in its all-owner window (rs_pvslot_all)
    reg [21:0] role; reg [9:0] pvs; reg [7:0] pf; wire a_allq;
`ifdef OT_SVC_RS_ROLE_STATIC
    // S10-SVC: sid is a strap, so role is a constant of the instance (no flop, no 1024-endpoint fan-out cone)
`ifdef OT_SVC_RS_ROLE_MUT
    assign role = rs_role(sid ^ 4'd1);              // bench negative control
`else
    assign role = rs_role(sid);
`endif
    always @(posedge ck or negedge rn) if (!rn) begin pvs <= 10'd1023; pf <= 8'h00; end
        else begin pvs <= a_allq ? rs_pvslot_all(sid) : {2'b00, rs_pvslot(a_st, sid)}; pf <= rs_pface(sid); end
`else
    always @(posedge ck or negedge rn) if (!rn) begin role <= '0; pvs <= 10'd1023; pf <= 8'h00; end
        else begin role <= rs_role(sid); pvs <= a_allq ? rs_pvslot_all(sid) : {2'b00, rs_pvslot(a_st, sid)}; pf <= rs_pface(sid); end
`endif
`else
    reg [21:0] role; reg [7:0] pvs, pf;
    wire [1:0] a_st;                                  // stack position (dsdv_svc_att: CFG [31:30] or the parameter ST)
`ifdef OT_SVC_RS_ROLE_STATIC
    // S10-SVC: sid is a strap, so role is a constant of the instance (no flop, no 1024-endpoint fan-out cone)
`ifdef OT_SVC_RS_ROLE_MUT
    assign role = rs_role(sid ^ 4'd1);              // bench negative control
`else
    assign role = rs_role(sid);
`endif
    always @(posedge ck or negedge rn) if (!rn) begin pvs <= 8'd255; pf <= 8'h00; end
        else begin pvs <= rs_pvslot(a_st, sid); pf <= rs_pface(sid); end
`else
    always @(posedge ck or negedge rn) if (!rn) begin role <= '0; pvs <= 8'd255; pf <= 8'h00; end
        else begin role <= rs_role(sid); pvs <= rs_pvslot(a_st, sid); pf <= rs_pface(sid); end
`endif
`endif
    wire [3:0] tile = role[3:0], chm = role[7:4];
    wire [2:0] par = role[10:8];
`ifdef RS_MUT_GD
    wire [7:0] gd = role[21:14] + 8'(sid == 4'd0);    // bench negative control: one slice starts a cycle late
`else
    wire [7:0] gd = role[21:14];
`endif
    genvar f;

    // P path state used by the dn tree's entry mux (defined with the P path below)
    wire [15:0] pio, pvo_j, jcs;
    wire pon = pio != 16'd0;                          // the job's P path is compiled (GO [47:32])
    wire pwin = pon && jcs >= pio && jcs < pvo_j;     // P window: tap beats are P beats, return-tree words are P words
    localparam integer RW = 514;
    reg rm_v; reg [RW-2:0] rm_d; reg r_f;
    wire pinj = ENTRY && rm_v && pwin;                // entry: the return-tree word goes on the dn stream (q part)
    // ------------------------------------------------------------------ dn tree: faces in (pin flop + relay)
    wire [DW-1:0] dfi [0:3];
    generate for (f = 0; f < 4; f = f + 1) begin : g_di
      if (FM_DI[f]) begin : g_on
        reg [DW-1:0] p0, p1;
        always @(posedge ck or negedge rn) if (!rn) begin p0[0] <= 1'b0; p0[513] <= 1'b0; p1[0] <= 1'b0; p1[513] <= 1'b0; end
            else begin p0[0] <= dn_i[DW*f]; p0[513] <= dn_i[DW*f + 513]; p1[0] <= p0[0]; p1[513] <= p0[513]; end
        always @(posedge ck) begin p0[512:1] <= dn_i[DW*f + 1 +: 512]; p0[DW-1:514] <= dn_i[DW*f + 514 +: DW - 514];
                                   p1[512:1] <= p0[512:1]; p1[DW-1:514] <= p0[DW-1:514]; end
        assign dfi[f] = p1;
      end else begin : g_off
        assign dfi[f] = '0;                           // not a parent face of this variant: no pin flops
      end
    end endgenerate
    // entry: host pins (pin flop) -> job gate (same cycle) -> relay
    wire [DW-1:0] hst;
    wire [1:0] jdc; wire jf;
    reg [513:0] rad;                                  // synthetic END result word {data 512, v} (a0 tap of the job tile)
    generate if (ENTRY) begin : g_host
        reg [514:0] qp; reg [291:0] hp; reg [32:0] jp;
        always @(posedge ck or negedge rn) if (!rn) begin qp[0] <= 1'b0; hp[0] <= 1'b0; end
            else begin qp[0] <= q[0]; hp[0] <= hw[0]; end
        always @(posedge ck) begin qp[514:1] <= q[514:1]; hp[291:1] <= hw[291:1]; end
        wire [514:0] cq;
        ot_s81_svc_job_a0 #(.MUT(0)) u_job (.ck(ck), .rs_n(rn), .j_cmd(j), .j_dn(jdc), .q(qp), .core_q(cq),
            .ad(rad[512:0]));
        // S81/H23 (10-24, COORD H3): the on-die SEL_IDS producer's entry leg.  Class-3 host-write words (the seqhost SEL
        // relay, dsdv_sh_selr) never go down the hw stream; dsdv_svc_selq turns each pair into one SEL_IDS q frame
        // (header + 1 payload word) injected on the q part in the compiled window (a q word from the job gate in the
        // same cycle = sticky fault, never arbitrated).
        wire sq_v, sq_f, hp_sel; wire [511:0] sq_d;
        dsdv_svc_selq u_selq (.ck(ck), .rn(rn), .hw(hp), .q_v(sq_v), .q_d(sq_d), .hw_sel(hp_sel), .cq_v(cq[0]), .fault(sq_f));
        reg [DW-1:0] r1;
        always @(posedge ck or negedge rn) if (!rn) begin r1[0] <= 1'b0; r1[513] <= 1'b0; end
            else begin r1[0] <= cq[0] | sq_v; r1[513] <= hp[0] && !hp_sel; end
        always @(posedge ck) begin r1[512:1] <= sq_v ? sq_d : cq[512:1]; r1[DW-1:514] <= hp[291:1]; end
        assign hst = r1;
        assign jf = sq_f;
    end else begin : g_nohost
        assign hst = '0; assign jdc = 2'b00; assign jf = 1'b0;
    end endgenerate
    // centre register
    reg [DW-1:0] cs;
    wire [DW-1:0] cin = (par == 3'd0) ? (pinj ? {hst[DW-1:513], rm_d[511:0], 1'b1} : hst) : dfi[par - 3'd1];
    always @(posedge ck or negedge rn) if (!rn) begin cs[0] <= 1'b0; cs[513] <= 1'b0; end
        else begin cs[0] <= cin[0]; cs[513] <= cin[513]; end
    always @(posedge ck) begin cs[512:1] <= cin[512:1]; cs[DW-1:514] <= cin[DW-1:514]; end
    // faces out (relay + pin flop) to the children
    generate for (f = 0; f < 4; f = f + 1) begin : g_do
      if (FM_DO[f]) begin : g_on
`ifdef OT_SVC_LSX
        // stage set: every child face carries the same words, so synthesis folds the faces' registers into one that has to reach all of
        // them; kept-hierarchy registers per face.  Same depth, 0 cycles.
        wire [DW-1:0] o0, o1;
        for (genvar gb = 0; gb < 2; gb = gb + 1) begin : g_k          // q part (valid 0, data 512:1), host-write part (valid 513, data DW-1:514)
            localparam integer VB = 513 * gb, WB = (gb == 0) ? 512 : DW - 514;
            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v0 (.clk(ck), .rst_n(rn), .d(cs[VB] && chm[f]), .q(o0[VB]));
            ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v1 (.clk(ck), .rst_n(rn), .d(o0[VB]), .q(o1[VB]));
            ot_hdc_v41x_kreg #(.W(WB)) u_d0 (.clk(ck), .rst_n(1'b1), .d(cs[VB + 1 +: WB]), .q(o0[VB + 1 +: WB]));
            ot_hdc_v41x_kreg #(.W(WB)) u_d1 (.clk(ck), .rst_n(1'b1), .d(o0[VB + 1 +: WB]), .q(o1[VB + 1 +: WB]));
        end
`else
        reg [DW-1:0] o0, o1;
        always @(posedge ck or negedge rn) if (!rn) begin o0[0] <= 1'b0; o0[513] <= 1'b0; o1[0] <= 1'b0; o1[513] <= 1'b0; end
            else begin o0[0] <= cs[0] && chm[f]; o0[513] <= cs[513] && chm[f]; o1[0] <= o0[0]; o1[513] <= o0[513]; end
        always @(posedge ck) begin o0[512:1] <= cs[512:1]; o0[DW-1:514] <= cs[DW-1:514];
                                   o1[512:1] <= o0[512:1]; o1[DW-1:514] <= o0[DW-1:514]; end
`endif
        assign dn_o[DW*f +: DW] = o1;
      end else begin : g_off
        assign dn_o[DW*f +: DW] = '0;                 // not a child face of this variant (port absent)
      end
    end endgenerate
    // stray stream valid on a face that is not this slice's parent (static-schedule check)
    reg dstray;
    always @(posedge ck or negedge rn) if (!rn) dstray <= 1'b0;
        else for (int i = 0; i < 4; i++) if ((dfi[i][0] || dfi[i][513]) && par != 3'(i + 1)) dstray <= 1'b1;

    // ------------------------------------------------------------------ attention share + 2 PC faces
    wire [2*341-1:0] qrq; wire [1:0] qrk, qwd, qrv; wire [2*256-1:0] qr_data; wire [2*17-1:0] qr_tag; wire [2*4-1:0] qr_beat;
    generate for (f = 0; f < 2; f = f + 1) begin : g_pc
        dsfd_svc_pc u_pc (.ck(ck), .rst(rst), .qrq(qrq[341*f +: 341]), .rq(rq[341*f +: 341]), .rk(rk[f]), .qrk(qrk[f]),
            .wd(wd[f]), .qwd(qwd[f]), .rv(rv[f]), .r_data(r_data[256*f +: 256]), .r_tag(r_tag[17*f +: 17]),
            .r_beat(r_beat[4*f +: 4]), .qrv(qrv[f]), .qr_data(qr_data[256*f +: 256]), .qr_tag(qr_tag[17*f +: 17]),
            .qr_beat(qr_beat[4*f +: 4]));
    end endgenerate
    wire l_v; wire [LW-1:0] l_d; wire a_pv_v; wire [512:0] a_pv_d; wire a_hb;
    wire sm_st, sm_rv, sm_rp; wire [3:0] sm_kind; wire [7:0] sm_jid; wire [2:0] sm_rj; wire [511:0] sm_rd;
    wire go, done; wire [9:0] tjob; wire [7:0] tagj; wire [1:0] hcr, hack; wire a_f; wire [31:0] a_fc;
    // SVC-ATT-K (S10-SVC 12-01): uniform extra depth around u_att on a slice without the dsdv_svc_att_cut wrapper.  `OT_SVC_ATT_K plain
    // relay stages (default 0 = none, logic as before) on every registered in-lane (the cs capture -> u_att) and the same count on
    // every registered out-lane of u_att; the HBM page-cache lanes stay unregistered.  K = 1 + KA + KR makes the slice equal to a hi4
    // cut slice at (KA, KR) (wrapper capture reg + KA + KR each way; apply_cutdepth.py).  Valid / control bits reset, data fields do
    // not; plain flop vectors in generate-for loops, no register arrays.
`ifdef OT_SVC_ATT_K
    localparam integer AK_K = `OT_SVC_ATT_K;
`else
    localparam integer AK_K = 0;
`endif
    wire ak_l_v;
    wire [LW-1:0] ak_l_d;
    wire ak_a_pv_v;
    wire [513-1:0] ak_a_pv_d;
    wire ak_sm_st;
    wire [4-1:0] ak_sm_kind;
    wire [8-1:0] ak_sm_jid;
    wire ak_sm_rv;
    wire ak_sm_rp;
    wire [3-1:0] ak_sm_rj;
    wire [512-1:0] ak_sm_rd;
    wire ak_go;
    wire [10-1:0] ak_tjob;
    wire ak_done;
    wire [8-1:0] ak_tagj;
    wire [2-1:0] ak_hcr;
    wire [2-1:0] ak_hack;
    wire ak_a_f;
    wire [32-1:0] ak_a_fc;
    wire [16-1:0] ak_pio;
    wire [16-1:0] ak_pvo_j;
    wire [16-1:0] ak_jcs;
    wire [2-1:0] ak_a_st;
    wire ak_a_hb;
    localparam integer AK_DW = LW + 1025;               // data fields {l_d, a_pv_d, sm_rd}: no reset
`ifdef OT_SVC_ALLQ
    wire ak_a_allq;
    localparam integer AK_CW = 129;                       // control fields (valid, tags, fault, pio / pvo / jc, stack, hb, allq): reset
`ifdef RS_OBS
    wire [AK_CW-1:0] ak_cx = {ak_a_allq, ak_l_v, ak_a_pv_v, ak_sm_st, ak_sm_kind, ak_sm_jid, ak_sm_rv, ak_sm_rp, ak_sm_rj, ak_go, ak_tjob, ak_done, ak_tagj, ak_hcr, ak_hack, ak_a_f, ak_a_fc, ak_pio, ak_pvo_j, ak_jcs, ak_a_st, ak_a_hb};
`elsif OT_SVC_GDX
    // the fault code has no reader outside the bench: do not carry 32 bits over the seam of a split slice (its lanes are full)
    wire [AK_CW-1:0] ak_cx = {ak_a_allq, ak_l_v, ak_a_pv_v, ak_sm_st, ak_sm_kind, ak_sm_jid, ak_sm_rv, ak_sm_rp, ak_sm_rj, ak_go, ak_tjob, ak_done, ak_tagj, ak_hcr, ak_hack, ak_a_f, 32'd0, ak_pio, ak_pvo_j, ak_jcs, ak_a_st, ak_a_hb};
`else
    wire [AK_CW-1:0] ak_cx = {ak_a_allq, ak_l_v, ak_a_pv_v, ak_sm_st, ak_sm_kind, ak_sm_jid, ak_sm_rv, ak_sm_rp, ak_sm_rj, ak_go, ak_tjob, ak_done, ak_tagj, ak_hcr, ak_hack, ak_a_f, ak_a_fc, ak_pio, ak_pvo_j, ak_jcs, ak_a_st, ak_a_hb};
`endif
    wire [AK_CW-1:0] ak_cs_o;
    assign {a_allq, l_v, a_pv_v, sm_st, sm_kind, sm_jid, sm_rv, sm_rp, sm_rj, go, tjob, done, tagj, hcr, hack, a_f, a_fc, pio, pvo_j, jcs, a_st, a_hb} = ak_cs_o;
`else
    localparam integer AK_CW = 128;
    wire [AK_CW-1:0] ak_cx = {ak_l_v, ak_a_pv_v, ak_sm_st, ak_sm_kind, ak_sm_jid, ak_sm_rv, ak_sm_rp, ak_sm_rj, ak_go, ak_tjob, ak_done, ak_tagj, ak_hcr, ak_hack, ak_a_f, ak_a_fc, ak_pio, ak_pvo_j, ak_jcs, ak_a_st, ak_a_hb};
    wire [AK_CW-1:0] ak_cs_o;
    assign {l_v, a_pv_v, sm_st, sm_kind, sm_jid, sm_rv, sm_rp, sm_rj, go, tjob, done, tagj, hcr, hack, a_f, a_fc, pio, pvo_j, jcs, a_st, a_hb} = ak_cs_o;
`endif
    wire [AK_DW-1:0] ak_dx = {ak_l_d, ak_a_pv_d, ak_sm_rd};
    wire [AK_DW-1:0] ak_ds_o;
    assign {l_d, a_pv_d, sm_rd} = ak_ds_o;
    wire [804:0] ak_cs;
    wire [(AK_K+1)*805-1:0] ak_ic;
    wire [(AK_K+1)*AK_CW-1:0] ak_oc;
    wire [(AK_K+1)*AK_DW-1:0] ak_od;
    assign ak_ic[804:0] = cs; assign ak_oc[AK_CW-1:0] = ak_cx; assign ak_od[AK_DW-1:0] = ak_dx;
    genvar ak_g;
    generate
        for (ak_g = 1; ak_g <= AK_K; ak_g = ak_g + 1) begin : g_attk
            reg [804:0] u_attk_i;
            reg [AK_CW-1:0] u_attk_oc;
            reg [AK_DW-1:0] u_attk_od;
            always @(posedge ck or negedge rn) if (!rn) begin u_attk_i[0] <= 1'b0; u_attk_i[513] <= 1'b0; u_attk_oc <= '0; end
                else begin u_attk_i[0] <= ak_ic[(ak_g-1)*805]; u_attk_i[513] <= ak_ic[(ak_g-1)*805 + 513]; u_attk_oc <= ak_oc[(ak_g-1)*AK_CW +: AK_CW]; end
            always @(posedge ck) begin
                u_attk_i[512:1] <= ak_ic[(ak_g-1)*805 + 1 +: 512]; u_attk_i[804:514] <= ak_ic[(ak_g-1)*805 + 514 +: 291];
                u_attk_od <= ak_od[(ak_g-1)*AK_DW +: AK_DW];
            end
            assign ak_ic[ak_g*805 +: 805] = u_attk_i; assign ak_oc[ak_g*AK_CW +: AK_CW] = u_attk_oc; assign ak_od[ak_g*AK_DW +: AK_DW] = u_attk_od;
        end
    endgenerate
    assign ak_cs = ak_ic[AK_K*805 +: 805]; assign ak_cs_o = ak_oc[AK_K*AK_CW +: AK_CW]; assign ak_ds_o = ak_od[AK_K*AK_DW +: AK_DW];
    // The split service form (odd slices) registers both directions of the internal attention seam: one more register in and one out.
    // Its page-cache lanes stay with the attention part.
`ifdef OT_SVC_ATTCUT
    dsdv_svc_att_cut
`else
    dsdv_svc_att
`endif
                 #(.MUT(MUT), .DIE_ID(DIE_ID), .ST(ST), .SRAM_MACRO(SRAM_MACRO), .PV_IDENTITY(PV_IDENTITY), .H(H)) u_att (
        .clk(ck), .rst_n(rn_att), .sid(sid), .tile(tile), .gd(gd), .pvs(pvs), .root(ENTRY),
        .q_v(ak_cs[0]), .q_d(ak_cs[512:1]), .hw_v(ak_cs[513]), .hw_d(ak_cs[804:514]),
        .qrq(qrq), .qrk(qrk), .qwd(qwd), .qrv(qrv), .qr_data(qr_data), .qr_tag(qr_tag), .qr_beat(qr_beat),
        .l_v(ak_l_v), .l_d(ak_l_d), .pv_ov(ak_a_pv_v), .pv_od(ak_a_pv_d),
        .sm_st(ak_sm_st), .sm_kind(ak_sm_kind), .sm_jid(ak_sm_jid), .sm_rv(ak_sm_rv), .sm_rp(ak_sm_rp), .sm_rj(ak_sm_rj), .sm_rd(ak_sm_rd),
        .go_o(ak_go), .tjob_o(ak_tjob), .done(ak_done), .tagj(ak_tagj), .hcr(ak_hcr), .hack(ak_hack), .fault(ak_a_f), .fault_code(ak_a_fc),
`ifdef OT_SVC_ALLQ
        .pio_o(ak_pio), .pvo_o(ak_pvo_j), .jc_o(ak_jcs), .st_o(ak_a_st), .allq_o(ak_a_allq), .hb_o(ak_a_hb));
`else
        .pio_o(ak_pio), .pvo_o(ak_pvo_j), .jc_o(ak_jcs), .st_o(ak_a_st), .hb_o(ak_a_hb));
`endif

    // ------------------------------------------------------------------ score exchange
    wire rt_v, t_v, x_f; wire [LW-1:0] rt_d; wire [19:0] t_tag; wire [127:0] t_y; wire [3:0] t_f;
    reg pl_v; reg [LW-1:0] pl_d;                     // P beat (registered), muxed onto the engine's score-beat port
    // SVC-LSX (SVC-RTL 12-24, -DOT_SVC_LSX=N, undefined = as built): N kept stages on the merged score / P beat in front of the
    // score exchange (valid reset, data not).  The collision check pl_v && l_v stays in front.  The beats leave the exchange N
    // edges later in every slice; pwin / hsel need no RTL shift because their bounds are compiled dates (PIO + N, P_ARR + N).
`ifdef OT_SVC_LSX
    localparam integer LSX = `OT_SVC_LSX;
`else
    localparam integer LSX = 0;
`endif
    wire lx_v; wire [LW-1:0] lx_d;
    wire [7:0] lx_vh; wire [39:0] lx_th;             // valid and row's tag part, one copy per half row (2 r + b)
    generate if (LSX > 0) begin : g_lsx
        wire [LSX:0] cv; wire [(LSX+1)*LW-1:0] cd;
        assign cv[0] = l_v || pl_v; assign cd[LW-1:0] = pl_v ? pl_d : l_d;
        for (genvar gl = 1; gl <= LSX; gl = gl + 1) begin : g_s
            (* keep = "true" *) reg v; (* keep = "true" *) reg [LW-1:0] d;
            always @(posedge ck or negedge rn) if (!rn) v <= 1'b0; else v <= cv[gl-1];
            always @(posedge ck) d <= cd[(gl-1)*LW +: LW];
            assign cv[gl] = v; assign cd[gl*LW +: LW] = d;
        end
        // the shared valid would have to reach all 8 half rows from one register, a tag part two: own kept chains
        wire [8*(LSX+1)-1:0] hv; wire [40*(LSX+1)-1:0] ht;
        assign hv[7:0] = {8{cv[0]}};
        for (genvar gr = 0; gr < 8; gr = gr + 1) begin : g_h
            assign ht[5*gr +: 5] = cd[132*H + 5*(gr/2) +: 5];
            for (genvar gl = 1; gl <= LSX; gl = gl + 1) begin : g_s
                ot_hdc_v41x_kreg #(.W(1), .R(1)) u_v (.clk(ck), .rst_n(rn), .d(hv[8*(gl-1) + gr]), .q(hv[8*gl + gr]));
                ot_hdc_v41x_kreg #(.W(5)) u_t (.clk(ck), .rst_n(1'b1), .d(ht[40*(gl-1) + 5*gr +: 5]), .q(ht[40*gl + 5*gr +: 5]));
            end
        end
        assign lx_vh = hv[8*LSX +: 8]; assign lx_th = ht[40*LSX +: 40];
`ifdef OT_SVC_LSX_MUT
        assign lx_v = cv[LSX]; assign lx_d = cd[(LSX-1)*LW +: LW];    // bench negative control: the beat one stage short
`else
        assign lx_v = cv[LSX]; assign lx_d = cd[LSX*LW +: LW];
`endif
    end else begin : g_lsx0
        assign lx_v = l_v || pl_v; assign lx_d = pl_v ? pl_d : l_d;
        assign lx_vh = 8'd0; assign lx_th = 40'd0;
    end endgenerate
    dsdv_svc_sx #(.MUT(0), .H(H), .FM_GI(FM_GI), .FM_GO(FM_GO), .FM_SI(FM_SI), .FM_SO(FM_SO)) u_sx (.ck(ck), .rst(rst), .sid(sid), .l_v(lx_v), .l_d(lx_d),
`ifdef OT_SVC_LSX
        .l_vh(lx_vh), .l_th(lx_th),
`endif
        .gi_v(gi_v), .gi_d(gi_d), .go_v(go_v), .go_d(go_d), .si_v(si_v), .si_d(si_d), .so_v(so_v), .so_d(so_d),
        .rt_v(rt_v), .rt_d(rt_d), .t_v(t_v), .t_tag(t_tag), .t_y(t_y), .t_f(t_f), .fault(x_f));

    // ------------------------------------------------------------------ SE row assembler (tap -> 16-score SE rows)
    reg [511:0] se_acc, se_d; reg se_v, se_flag;
    wire [15:0] t_row = t_tag[19:4]; wire [3:0] t_m = t_tag[3:0];
    wire [2:0] t_n = 3'(t_m[0]) + 3'(t_m[1]) + 3'(t_m[2]) + 3'(t_m[3]);
    wire t_last = (t_row[3:2] == 2'd3) || (32'(t_row) + 32'(t_n) >= 32'(tjob));
`ifdef OT_SVC_TAPS
    wire hsel = !P2 || tile[3] == a_hb;               // R5: this slice's SM head g = tile is in the running pass
    wire t_vs0 = t_v && !pwin && hsel;                // P-window tap beats are P, not scores
    // SVC-SE-TAP (S10-SVC 12-01): the beat is qualified here, at the tap, then SETAP plain stages carry it to the assembler
    localparam integer SETAP = `OT_SVC_SETAP_D;
    wire [140*(SETAP+1)-1:0] tq_c;
    assign tq_c[139:0] = {t_vs0, t_last, t_row[3:2], t_m, t_f & t_m, t_y};
    generate for (genvar gs = 0; gs < SETAP; gs++) begin : g_setap
        reg v; reg [138:0] d;
        always @(posedge ck or negedge rn) if (!rn) v <= 1'b0; else v <= tq_c[140*gs + 139];
        always @(posedge ck) d <= tq_c[140*gs +: 139];
        assign tq_c[140*(gs+1) +: 140] = {v, d};
    end endgenerate
    wire t_vs = tq_c[140*SETAP + 139];
    wire tq_last = tq_c[140*SETAP + 138];
    wire [1:0] tq_q = tq_c[140*SETAP + 136 +: 2];
    wire [3:0] tq_m = tq_c[140*SETAP + 132 +: 4];
    wire [3:0] tq_fm = tq_c[140*SETAP + 128 +: 4];
    wire [127:0] tq_y = tq_c[140*SETAP +: 128];
`endif
    reg [511:0] se_nxt;
    always @(*) begin
        se_nxt = se_acc;
`ifndef OT_SVC_TAPS
        for (int i = 0; i < 4; i++) if (t_m[i]) se_nxt[32 * (4 * t_row[3:2] + i) +: 32] = t_y[32*i +: 32];
            else se_nxt[32 * (4 * t_row[3:2] + i) +: 32] = 32'd0;
`else
        for (int i = 0; i < 4; i++) if (tq_m[i]) se_nxt[32 * (4 * tq_q + i) +: 32] = tq_y[32*i +: 32];
            else se_nxt[32 * (4 * tq_q + i) +: 32] = 32'd0;
`endif
    end
`ifndef OT_SVC_TAPS
    wire hsel = !P2 || tile[3] == a_hb;               // R5: this slice's SM head g = tile is in the running pass
    wire t_vs = t_v && !pwin && hsel;                 // P-window tap beats are P, not scores
`endif
    always @(posedge ck) begin
`ifndef OT_SVC_TAPS
        if (t_vs) se_acc <= t_last ? 512'd0 : se_nxt;
        if (t_vs && t_last) se_d <= se_nxt;
`else
        if (t_vs) se_acc <= tq_last ? 512'd0 : se_nxt;
        if (t_vs && tq_last) se_d <= se_nxt;
`endif
    end
    always @(posedge ck or negedge rn)
        if (!rn) begin se_v <= 1'b0; se_flag <= 1'b0; end
        else begin
`ifndef OT_SVC_TAPS
            se_v <= t_vs && t_last;
            if (go) se_flag <= 1'b0; else if (t_vs && |(t_f & t_m)) se_flag <= 1'b1;
`else
            se_v <= t_vs && tq_last;
            if (go) se_flag <= 1'b0; else if (t_vs && |tq_fm) se_flag <= 1'b1;
`endif
        end

    // ------------------------------------------------------------------ SM head (S81U-2: smq tap + hardened smh)
    wire r_v = se_v || sm_rv;
    wire r_p = se_v ? 1'b0 : sm_rp;
    wire [2:0] r_j = se_v ? 3'd0 : sm_rj;
    wire [511:0] r_d = se_v ? se_d : sm_rd;
    reg rcol;
    always @(posedge ck or negedge rn) if (!rn) rcol <= 1'b0; else if (se_v && sm_rv) rcol <= 1'b1;
    wire o_fu, o_fo, o_alive, o_den; wire [7:0] o_rjid;
    // the slice's SM share (S81U-2 ot_s81_su_sms: smq tap + head subtree; -DSU_SMU_T = hardened regional clusters)
`ifdef OT_SVC_H8
    // R5 closure form: 8 physical lanes, 16 original logical lanes and reduction order.
`ifdef OT_SVC_SRL
    // SVC-LO-SRL (SVC-RTL 12-24, opt-in): depth of every relay link inside the SM share, all slices equal (compiler SE / SO dates)
`ifdef OT_SVC_LDX
    generate if (1) begin : g_srl_ldx $error("dsdv_svc_rs: OT_SVC_SRL replaces OT_SVC_LDX, give only one of them"); end endgenerate
`endif
    ot_s81_su_sms_fold2 #(.SRL(`OT_SVC_SRL)) u_sms (.clk(ck),
`elsif OT_SVC_LDX
    // SVC-LO-LDX (SVC-LO-RTL 12-24, opt-in): extra stations on the SM lanes' output link (compiler SE dates)
    ot_s81_su_sms_fold2 #(.LDX(`OT_SVC_LDX)) u_sms (.clk(ck),
`else
    ot_s81_su_sms_fold2 u_sms (.clk(ck),
`endif
`else
    ot_s81_su_sms u_sms (.clk(ck),
`endif
        .rst_in(rst), .cfg_g(tile), .j_st(sm_st), .j_kind(sm_kind), .j_jid(sm_jid),
        .r_v(r_v), .r_p(r_p), .r_j(r_j), .r_d(r_d),
        .w_v(w_v), .w_a(w_a), .w_m(w_m), .w_d(w_d), .o_fu(o_fu), .o_fo(o_fo), .o_alive(o_alive), .o_den(o_den),
        .o_rjid(o_rjid));
    assign w_st = {o_rjid, o_den, o_alive, o_fo, o_fu};

    // ------------------------------------------------------------------ P path (TOK-S81-GAPS/SVCP; header above)
    // (1) SE e rows -> BF16 -> pbuf (row oc = positions 16 oc .. 16 oc + 15 of head g)
    function automatic [15:0] bf16(input [31:0] x);
        reg [31:0] y;
`ifdef RS_MUT_P
        y = x;                                        // bench negative control: truncation instead of RNE
`else
        y = x + 32'h7fff + 32'(x[16]);
`endif
        bf16 = y[31:16];
    endfunction
`ifdef OT_SVC_ATT_MEM_MACRO
    reg sek; reg [5:0] pb_n; reg p_f;                 // pbuf: u_pbuf_mem (DIE-S81-85 form A (3))
`else
    reg sek; reg [5:0] pb_n; reg [255:0] pbuf [0:39]; reg p_f;
`endif
    // SVC-LO-PBX (SVC-LO-RTL 12-24, -DOT_SVC_PBX=N, undefined = as built): the SE e rows wait N stages between the BF16
    // conversion and pbuf: write enable, row counter and data together, so the macro and its bypass register keep their order.
    // Every row is readable N edges later (compiler PIO + N; an early P beat raises p_f).
`ifdef OT_SVC_PBX
    localparam integer PBX = `OT_SVC_PBX;
`else
    localparam integer PBX = 0;
`endif
    wire e_v; wire [255:0] e_bf, e_bf0;                // an SE e row at the pbuf write, as BF16
`ifdef OT_SVC_PBWA
    wire e_ve;                                         // e_v, OT_SVC_PBWA cycles earlier
`endif
    genvar gpb;
    generate for (gpb = 0; gpb < 16; gpb = gpb + 1) begin : g_ebf
        assign e_bf0[16*gpb +: 16] = bf16(w_d[32*gpb +: 32]);
    end endgenerate
    generate if (PBX > 0) begin : g_pbx
        reg [PBX-1:0] v;
        always @(posedge ck or negedge rn)
            if (!rn) v <= {PBX{1'b0}};
            else v <= PBX'({v, w_v && sek});
        assign e_v = v[PBX-1];
`ifdef OT_SVC_PBWA
        if (`OT_SVC_PBWA < 1 || `OT_SVC_PBWA >= PBX) begin : g_bad $error("OT_SVC_PBWA: 1 .. OT_SVC_PBX - 1"); end
        assign e_ve = v[PBX-1-`OT_SVC_PBWA];
`endif
`ifdef OT_SVC_PBX_MUT
        localparam integer PBXD = PBX - 1;             // bench negative control: the data one stage short
`else
        localparam integer PBXD = PBX;
`endif
        ot_hdc_v41x_dly #(.W(256), .D(PBXD)) u_d (.clk(ck), .d(e_bf0), .q(e_bf));
    end else begin : g_pbx0
`ifdef OT_SVC_PBWA
        $error("OT_SVC_PBWA takes its stages from OT_SVC_PBX");
`endif
        assign e_v = w_v && sek; assign e_bf = e_bf0;
    end endgenerate
    wire pb_w = e_v && pb_n != 6'd40;
`ifndef OT_SVC_ATT_MEM_MACRO
    always @(posedge ck) if (pb_w) pbuf[pb_n] <= e_bf;
`endif
    // (2) P beats into the score exchange from PIO, one every 2 cycles (aligned like the engine's score beats: gd)
    reg [7:0] pk;
    wire [9:0] nbt = (tjob + 10'd3) >> 2;
    wire [9:0] prow = {pk, 2'b00};
`ifdef OT_SVC_ATT_MEM_MACRO
    wire [255:0] prw;
`else
    wire [255:0] prw = pbuf[pk[7:2]];
`endif
`ifdef OT_SVC_H8
    wire pfire, p_missing; wire [LW-1:0] pl_next;
`ifdef OT_SVC_PBRA
    localparam integer PBUF_RDREG = 1;                 // the capture register behind the memory is part of OT_SVC_PBRA
`elsif OT_S81_SVC_PBUF_RDREG
    localparam integer PBUF_RDREG = 1;
`else
    localparam integer PBUF_RDREG = 0;
`endif
    dsdv_svc_p_source #(.H(H), .RDREG(PBUF_RDREG)) u_p_source (
        .ck(ck), .pon(pon), .hsel(hsel), .pk(pk), .tile(tile),
        .tjob(tjob), .jcs(jcs), .pio(pio), .prw(prw), .rows_ready(pb_n),
        .fire(pfire), .missing(p_missing), .beat(pl_next));
`ifdef OT_SVC_PBRA
    always_comb pl_d = pl_next;
`elsif OT_S81_SVC_PBUF_RDREG
    always_comb pl_d = pl_next;
`else
    always @(posedge ck) pl_d <= pl_next;
`endif
`else
    wire pfire = pon && hsel && 10'(pk) < nbt && jcs == pio + {7'd0, pk, 1'b0};
    always @(posedge ck) begin
        pl_d <= '0;
        pl_d[LW-1 -: 16] <= 16'(prow);
        for (int i = 0; i < 4; i++) if (32'(prow) + i < 32'(tjob)) begin
            pl_d[LW-20 + i] <= 1'b1;
            pl_d[4*H + (H*i + 32'(tile) % H)*32 +: 32] <= {prw[16*(4*pk[1:0] + i) +: 16], 16'h0000};
        end
    end
`endif
`ifdef OT_SVC_ATT_MEM_MACRO
    // DIE-S81-85 form A (3): pbuf (40 x 256) as one ot_sram_1r1w_160x256_m1_r0c0, read at pk's D input (0 cycle delta)
`ifdef OT_SVC_ATT_MEM_MACRO_MUT
    localparam integer MEM_MUT = 2;                  // bench negative control: macro read one cycle late
`else
    localparam integer MEM_MUT = 0;
`endif
    wire [255:0] pb_wd = e_bf;
`ifdef OT_SVC_PBRA
    // SVC-PBRA (SVC-RTL 12-25, -DOT_SVC_PBRA=N, N = 0 .. 10 per slice type, 0 cycles, undefined = as before): the read address comes from a
    // counter of its own that runs N cycles ahead, so N registers can stand on the way to the macro.  Replaces OT_SVC_PBUF_RAQ and
    // OT_S81_SVC_PBUF_RDREG.  In every cycle in which a P beat reads, the address is the same as before.
    wire [5:0] pb_ra; wire pbra_bad;
    dsdv_svc_pbra #(.N(`OT_SVC_PBRA)) u_pbra (.ck(ck), .rn(rn), .go(go), .pon(pon), .jcs(jcs), .pio(pio), .ra(pb_ra), .bad(pbra_bad));
    wire [7:0] pk_ra = {pb_ra, 2'b00};
`ifndef SYNTHESIS
    reg [5:0] tb_ra_q;
    always @(posedge ck) begin
        tb_ra_q <= pb_ra;
        if (rn && pfire && tb_ra_q != pk[7:2]) $display("SVC_PBRA_ADDRESS %m t=%0t pk=%0d ra=%0d", $time, pk, tb_ra_q);
    end
`endif
`elsif OT_SVC_PBUF_RAQ
    // REDESIGN-SVC (12-03): the pbuf read address is the pk flop, not its next value.  pk moves only on go / pfire and no
    // pfire follows either on the next edge (P beats are 2 cycles apart, the first at jcs == pio), so in every pfire cycle
    // pk of the previous edge == pk: same word, same edge (0 cycles), and the pfire -> pk + 1 -> r_addr path is gone.
`ifdef OT_SVC_PBUF_RAQ_MUT
    reg [7:0] pk_z; always @(posedge ck) pk_z <= pk;  // bench negative control: address one edge staler
    wire [7:0] pk_ra = pk_z;
`else
    wire [7:0] pk_ra = pk;
`endif
`ifndef SYNTHESIS
    reg raq_moved;
    always @(posedge ck) begin
        raq_moved <= rn && (go || pfire);
        if (rn && pfire && raq_moved) $display("SVC_RAQ_CADENCE %m t=%0t pk=%0d", $time, pk);
    end
`endif
`else
    wire [7:0] pk_ra = go ? 8'd0 : pfire ? pk + 1'b1 : pk;
`endif
`ifdef OT_SVC_PBWA
    // SVC-PBWA (SVC-RTL 12-25, -DOT_SVC_PBWA=M, 1 .. PBX - 1, 0 cycles, undefined = as before): write enable and write address leave a row counter
    // of their own M cycles ahead of the row and take M registers to the macro; the data already waits in the PBX stages.
    wire pb_we; wire [5:0] pb_wa;
    dsdv_svc_pbwa #(.M(`OT_SVC_PBWA)) u_pbwa (.ck(ck), .rn(rn), .clr(sm_st && sm_kind == 4'd4), .e_ve(e_ve), .we(pb_we), .wa(pb_wa));
`ifndef SYNTHESIS
    always @(negedge ck) if (rn && (pb_we != pb_w || (pb_w && pb_wa != pb_n))) $display("SVC_PBWA_WRITE %m t=%0t we=%b/%b wa=%0d/%0d", $time, pb_we, pb_w, pb_wa, pb_n);
`endif
`endif
    dsdv_svc_mem_ar #(.W(256), .DEPTH(40), .AW(6), .MACRO(1), .MUT(MEM_MUT)) u_pbuf_mem (
`ifdef OT_SVC_PBWA
        .clk(ck), .ra_n(pk_ra[7:2]), .we(pb_we), .wa(pb_wa), .wd(pb_wd), .rd(prw));
`else
        .clk(ck), .ra_n(pk_ra[7:2]), .we(pb_w), .wa(pb_n), .wd(pb_wd), .rd(prw));
`endif
`ifndef SYNTHESIS
    reg [7:0] tb_pk; reg [5:0] tb_pb_n;
    always @(posedge ck) if (rn) begin tb_pk <= pk; tb_pb_n <= pb_n; end
    always @(negedge rn) if ($time > 10) $display("SVC_RS_WRST %m t=%0t pk=%0d pb_n=%0d", $time, tb_pk, tb_pb_n);
`endif
`endif
    // (3) fold root: rt P beats -> PV frame words (header, then A = rows 0 / 1, B = rows 2 / 3 of each beat)
    // pbeat: the beat's 4 rows x H heads BF16, row r head h at 16 (H r + h) (H 16: words A = rows 0 / 1, B = rows 2 / 3;
    // H 8: ONE word = the engine's p word of R = 4 rows)
    function automatic [64*H-1:0] pbeat(input [LW-1:0] b);
        for (int jj = 0; jj < 4; jj++) for (int h = 0; h < H; h++) pbeat[16*(H*jj + h) +: 16] = b[4*H + 32*(H*jj + h) + 16 +: 16];
    endfunction
    function automatic bad_beat(input [LW-1:0] b);
        bad_beat = |b[4*H-1:0];
        for (int l = 0; l < 4*H; l++) if (b[4*H + 32*l +: 16] != 16'h0000) bad_beat = 1'b1;
    endfunction
    wire [9:0] pn = P2 ? (tjob + 10'd3) >> 2 : (tjob + 10'd1) >> 1;   // words of the job's PV frame
`ifndef OT_SVC_TAPS
    wire rtp = rt_v && pwin;
`else
    wire rtp0 = rt_v && pwin;
    // SVC-SE-TAP (S10-SVC 12-01): the P beat is reduced here, at the tap (valid, BF16 check, pbeat), then PTAP plain stages
    localparam integer PTAP = `OT_SVC_PTAP_D;
    localparam integer PQW = 64*H + 2;
    wire [PQW*(PTAP+1)-1:0] pq_c;
    assign pq_c[PQW-1:0] = {rtp0, bad_beat(rt_d), pbeat(rt_d)};
    generate for (genvar gp = 0; gp < PTAP; gp++) begin : g_ptap
        reg v; reg [PQW-2:0] d;
        always @(posedge ck or negedge rn) if (!rn) v <= 1'b0; else v <= pq_c[PQW*gp + PQW-1];
        always @(posedge ck) d <= pq_c[PQW*gp +: PQW-1];
        assign pq_c[PQW*(gp+1) +: PQW] = {v, d};
    end endgenerate
    wire rtp = pq_c[PQW*PTAP + PQW-1];
    wire pq_bad = pq_c[PQW*PTAP + PQW-2];
    wire [64*H-1:0] pq_b = pq_c[PQW*PTAP +: 64*H];
`endif
    reg [1:0] pph; reg phd; reg [9:0] pwc; reg pp_v; reg [512:0] pp_d; reg [64*H-1:0] phold;
    always @(posedge ck or negedge rn)
        if (!rn) begin sek <= 1'b0; pb_n <= 6'd0; pk <= 8'd0; pl_v <= 1'b0; pph <= 2'd0; phd <= 1'b0; pwc <= 10'd0; pp_v <= 1'b0; p_f <= 1'b0; end
        else begin
            if (sm_st) begin sek <= sm_kind == 4'd4; if (sm_kind == 4'd4) pb_n <= 6'd0; end
            else if (pb_w) pb_n <= pb_n + 1'b1;
            if (e_v && pb_n == 6'd40) p_f <= 1'b1;                          // more e rows than pbuf holds
`ifdef OT_SVC_PBRA
            if (pbra_bad) p_f <= 1'b1;                                      // PIO too early for the look-ahead
`endif
            pl_v <= pfire;
            if (go) pk <= 8'd0; else if (pfire) pk <= pk + 1'b1;
`ifdef OT_SVC_H8
            if (p_missing) p_f <= 1'b1;
`else
            if (pfire && hsel && {2'b00, pb_n} <= {2'b00, pk[7:2]}) p_f <= 1'b1;             // the beat's e row is not in pbuf yet
`endif
            if (pl_v && l_v) p_f <= 1'b1;                                           // a P beat on an engine score beat
            pp_v <= 1'b0;
            if (go) begin pph <= 2'd0; phd <= 1'b0; pwc <= 10'd0; end
            else if (P2) begin
                // R5 H 8: one PV word a beat, emitted the cycle after the beat (header on the first beat)
                if (rtp) begin
`ifndef OT_SVC_TAPS
                    if (bad_beat(rt_d)) p_f <= 1'b1;
`else
                    if (pq_bad) p_f <= 1'b1;
`endif
                    if (!phd) begin pp_v <= 1'b1; phd <= 1'b1; pph <= 2'd1; end
                    else if (pph == 2'd0) pph <= 2'd1;
                    else p_f <= 1'b1;                                               // off the 2-cycle cadence
                end else if (pph == 2'd1) begin pp_v <= pwc < pn; pwc <= pwc + 1'b1; pph <= 2'd0; end
            end
            else if (rtp) begin
`ifndef OT_SVC_TAPS
                if (bad_beat(rt_d)) p_f <= 1'b1;                                    // a lane that is not an exact BF16
`else
                if (pq_bad) p_f <= 1'b1;                                    // a lane that is not an exact BF16
`endif
                if (!phd) begin pp_v <= 1'b1; phd <= 1'b1; pph <= 2'd1; end         // header
                else if (pph == 2'd2) begin pp_v <= pwc < pn; pwc <= pwc + 1'b1; pph <= 2'd1; end
                else p_f <= 1'b1;                                                   // off the 2-cycle cadence
            end else if (pph == 2'd1) begin pp_v <= pwc < pn; pwc <= pwc + 1'b1; pph <= 2'd2; end
            else if (pph == 2'd2) begin pp_v <= pwc < pn; pwc <= pwc + 1'b1; pph <= 2'd0; end
            if (pinj && hst[0]) p_f <= 1'b1;                                        // an injected word on a host q word
        end
    always @(posedge ck) begin
`ifndef OT_SVC_TAPS
        if (rtp) phold <= pbeat(rt_d);
`else
        if (rtp) phold <= pq_b;
`endif
        if (rtp && !phd) pp_d <= {1'b0, 4'd5, 1'b0, 4'b0001, tagj, 3'd0, 12'(pn), 480'd0};
        else if (pph == 2'd1 || P2) pp_d <= {1'b0, phold[511:0]};
        else pp_d <= {1'b0, phold[64*H-1 -: 512]};
    end

    // ------------------------------------------------------------------ S81-SMWIRE: SO target, config source, gather words
    wire zt_cfg_v; wire [19:0] zt_owner; wire [7:0] zt_se, zt_so; wire [13:0] zt_obase; wire [15:0] zt_first, zt_last, zt_read, zt_ret;
    wire [1:0] zt_route; wire [15:0] zt_gw0, zt_gw1; wire [2:0] sot_fc;
    wire zt_gv, zt_ggrp, zt_ret_v, zt_ret_e, zt_f; wire [6:0] zt_gidx; wire [1023:0] zt_gd; wire [19:0] zt_gown, zt_rown;
    wire [11:0] zt_fc; wire gw_v, gw_f; wire [512:0] gw_d;
    reg so_pend;
    // SVC-WTX (SVC-RTL 12-24, -DOT_SVC_WTX=N, undefined = as built): N kept stages on EVERY input of the SO target (configuration,
    // operation, softmax rows, status), so the target runs N edges later with unchanged internal timing: gather words and
    // the retire leave N edges later (compiler GW_ARR + N, SO_RETIRE + N).  The three valids reset, the fields do not.
`ifdef OT_SVC_WTX
    localparam integer WTX = `OT_SVC_WTX;
`else
    localparam integer WTX = 0;
`endif
    localparam integer WTW = 680;
    wire tx_cfg_v;
    wire [19:0] tx_cfg_owner;
    wire [7:0] tx_cfg_se_jid;
    wire [7:0] tx_cfg_so_jid;
    wire [13:0] tx_cfg_obase;
    wire [15:0] tx_cfg_first;
    wire [15:0] tx_cfg_last;
    wire [15:0] tx_cfg_read;
    wire [15:0] tx_cfg_retire;
    wire tx_op_st;
    wire [3:0] tx_op_kind;
    wire [7:0] tx_op_jid;
    wire tx_w_v;
    wire [13:0] tx_w_a;
    wire [15:0] tx_w_m;
    wire [511:0] tx_w_d;
    wire [11:0] tx_w_st;
    generate if (WTX > 0) begin : g_wtx
        wire [3*(WTX+1)-1:0] cv; wire [(WTX+1)*WTW-1:0] cd;
        assign cv[2:0] = {zt_cfg_v, sm_st, w_v};
        assign cd[WTW-1:0] = {zt_owner, zt_se, zt_so, zt_obase, zt_first, zt_last, zt_read, zt_ret, sm_kind, sm_jid, w_a, w_m, w_d, w_st};
        for (genvar gl = 1; gl <= WTX; gl = gl + 1) begin : g_s
            if (gl == 1) begin : g_k                 // stage 1 has the same input as registers of the softmax tap: kept, else folded
                ot_hdc_v41x_kreg #(.W(3), .R(1)) u_v (.clk(ck), .rst_n(rn), .d(cv[2:0]), .q(cv[5:3]));
                ot_hdc_v41x_kreg #(.W(WTW)) u_d (.clk(ck), .rst_n(1'b1), .d(cd[WTW-1:0]), .q(cd[WTW +: WTW]));
            end else begin : g_r
                reg [2:0] v; reg [WTW-1:0] d;
                always @(posedge ck or negedge rn) if (!rn) v <= 3'd0; else v <= cv[3*(gl-1) +: 3];
                always @(posedge ck) d <= cd[(gl-1)*WTW +: WTW];
                assign cv[3*gl +: 3] = v; assign cd[gl*WTW +: WTW] = d;
            end
        end
`ifdef OT_SVC_WTX_MUT
        assign {tx_cfg_v, tx_op_st, tx_w_v} = {cv[3*WTX+2 -: 2], cv[3*(WTX-1)]};   // bench negative control: the row valid one stage short
`else
        assign {tx_cfg_v, tx_op_st, tx_w_v} = cv[3*WTX +: 3];
`endif
        assign {tx_cfg_owner, tx_cfg_se_jid, tx_cfg_so_jid, tx_cfg_obase, tx_cfg_first, tx_cfg_last, tx_cfg_read, tx_cfg_retire, tx_op_kind, tx_op_jid, tx_w_a, tx_w_m, tx_w_d, tx_w_st} = cd[WTX*WTW +: WTW];
    end else begin : g_wtx0
        assign {tx_cfg_v, tx_op_st, tx_w_v} = {zt_cfg_v, sm_st, w_v};
        assign {tx_cfg_owner, tx_cfg_se_jid, tx_cfg_so_jid, tx_cfg_obase, tx_cfg_first, tx_cfg_last, tx_cfg_read, tx_cfg_retire, tx_op_kind, tx_op_jid, tx_w_a, tx_w_m, tx_w_d, tx_w_st} = {zt_owner, zt_se, zt_so, zt_obase, zt_first, zt_last, zt_read, zt_ret, sm_kind, sm_jid, w_a, w_m, w_d, w_st};
    end endgenerate
    generate if (SMT) begin : g_smt
        dsdv_svc_sot u_sot (.clk(ck), .rst_n(rn_z), .tile(tile), .q_v(cs[0]), .q_d(cs[512:1]), .cfg_v(zt_cfg_v),
            .cfg_owner(zt_owner), .cfg_se_jid(zt_se), .cfg_so_jid(zt_so), .cfg_obase(zt_obase), .cfg_first(zt_first),
            .cfg_last(zt_last), .cfg_read(zt_read), .cfg_retire(zt_ret), .route(zt_route), .gw_first(zt_gw0), .gw_last(zt_gw1),
            .fault_code(sot_fc));
`ifdef OT_SVC_TGX
        // SVC-LO-TGX (SVC-LO-RTL 12-24, opt-in): stages behind the target's banks (compiler GW_ARR, SO_RETIRE)
        dsdv_sm_so_target #(.HEAD(-1), .RDX(`OT_SVC_TGX)) u_tgt (
`else
        dsdv_sm_so_target #(.HEAD(-1)) u_tgt (
`endif
            .clk(ck), .rst_n(rst), .head(tile), .cfg_v(tx_cfg_v), .cfg_owner(tx_cfg_owner),
            .cfg_se_jid(tx_cfg_se_jid), .cfg_so_jid(tx_cfg_so_jid), .cfg_obase(tx_cfg_obase), .cfg_first(tx_cfg_first), .cfg_last(tx_cfg_last),
            .cfg_read(tx_cfg_read), .cfg_retire(tx_cfg_retire), .op_st(tx_op_st), .op_kind(tx_op_kind), .op_jid(tx_op_jid),
            .w_v(tx_w_v), .w_a(tx_w_a), .w_m(tx_w_m), .w_d(tx_w_d), .w_st(tx_w_st), .g_v(zt_gv), .g_idx(zt_gidx), .g_d(zt_gd),
            .g_owner(zt_gown), .g_group(zt_ggrp), .retired(zt_ret_v), .retire_error(zt_ret_e), .retire_owner(zt_rown),
            .fault(zt_f), .fault_code(zt_fc));
        dsdv_sm_gw u_gw (.clk(ck), .rst_n(rn_z), .head(tile), .g_v(zt_gv), .g_idx(zt_gidx), .g_d(zt_gd), .g_owner(zt_gown),
            .g_group(zt_ggrp), .gw_v(gw_v), .gw_d(gw_d), .fault(gw_f));
        // joined completion: a configured SO keeps the slice's done low until its booked retire is clean
        always @(posedge ck or negedge rn)
            if (!rn) so_pend <= 1'b0;
            else if (zt_cfg_v) so_pend <= 1'b1;
            else if (zt_ret_v && !zt_ret_e) so_pend <= 1'b0;
    end else begin : g_nosmt
        assign zt_cfg_v = 1'b0; assign zt_route = 2'd0; assign zt_gw0 = 16'd0; assign zt_gw1 = 16'd0; assign sot_fc = 3'd0;
        assign zt_f = 1'b0; assign zt_ret_v = 1'b0; assign zt_ret_e = 1'b0; assign gw_v = 1'b0; assign gw_f = 1'b0;
        assign gw_d = '0;
        always @(posedge ck) so_pend <= 1'b0;
    end endgenerate
`ifdef RS_OBS
    assign obs = {rt_v, rt_d, se_v, se_d, a_fc, lf};
`endif

    // ------------------------------------------------------------------ P.V return tree (child -> parent, compiled windows)
    wire [RW-1:0] rfi [0:3];
    wire [3:0] chr = chm | pf[7:4];                   // return-tree children + the P path's extra in face (rsv_07: E)
    generate for (f = 0; f < 4; f = f + 1) begin : g_ri
      if (FM_RI[f]) begin : g_on
        reg p0v, p1v; reg [RW-2:0] p0d, p1d;
        always @(posedge ck or negedge rn) if (!rn) begin p0v <= 1'b0; p1v <= 1'b0; end
            else begin p0v <= ri[RW*f]; p1v <= p0v; end
        always @(posedge ck) begin p0d <= ri[RW*f + 1 +: RW - 1]; p1d <= p0d; end
        assign rfi[f] = {p1d, p1v};
      end else begin : g_off
        assign rfi[f] = '0;                           // not a return-tree child / P-in face of this variant
      end
    end endgenerate
    always @(posedge ck or negedge rn)
        if (!rn) begin rm_v <= 1'b0; r_f <= 1'b0; end
        else begin
            reg [2:0] n;
            n = 3'(a_pv_v) + 3'(pp_v) + 3'(gw_v);             // ROOT4 merge: P path words and SO gather words share the tree
            for (int i = 0; i < 4; i++) begin
                if (rfi[i][0] && chr[i]) n = n + 1'b1;
                if (rfi[i][0] && !chr[i]) r_f <= 1'b1;                     // a P.V word on a face that is not a child
            end
            if (n > 3'd1) r_f <= 1'b1;                                      // two words in one cycle: a schedule fault
            rm_v <= n != 0;
        end
    // PVSO source fence: each tile carries proof of its OWN real SE denominator
    // in otherwise-unused P.V header bits. This is not compiler-asserted proof.
    wire[512:0]a_pv_stamped;
    dsdv_pv_den_stamp #(.ENABLE(PV_IDENTITY)) u_den_stamp(.clk(ck),.rst_n(rn_z),
      .cfg_v(zt_cfg_v),.cfg_owner(zt_owner),.cfg_se_jid(zt_se),
      .op_st(sm_st),.op_kind(sm_kind),.op_jid(sm_jid),.den(o_den),.result_jid(o_rjid),.error(o_fu||o_fo),
      .pv_d(a_pv_d),.stamped(a_pv_stamped));
    always @(posedge ck) begin
        rm_d <= gw_v ? gw_d : pp_v ? pp_d : a_pv_stamped;
        for (int i = 0; i < 4; i++) if (rfi[i][0] && chr[i]) rm_d <= rfi[i][RW-1:1];
    end
    generate for (f = 0; f < 4; f = f + 1) begin : g_ro
      if (FM_RO[f]) begin : g_on
        reg o0v, o1v; reg [RW-2:0] o0d, o1d;
        always @(posedge ck or negedge rn) if (!rn) begin o0v <= 1'b0; o1v <= 1'b0; end
            else begin o0v <= rm_v && (par == 3'(f + 1) || (pwin && pf[f])); o1v <= o0v; end   // + P out face (rsv_09: W)
`ifdef RS_MUT_RO
        // bench negative control: the chain root's result-out lane toward its entry (tr_07_05 / tr_09_11) flips a bit
        always @(posedge ck) begin o0d <= rm_d ^ {511'd0, (sid == 4'd7 || sid == 4'd9), 1'b0}; o1d <= o0d; end
`else
        always @(posedge ck) begin o0d <= rm_d; o1d <= o0d; end
`endif
        assign ro[RW*f +: RW] = {o1d, o1v};
      end else begin : g_off
        assign ro[RW*f +: RW] = '0;                   // not a return-tree parent / P-out face of this variant
      end
    end endgenerate
    always @(posedge ck or negedge rn) if (!rn) pv_v <= 1'b0; else pv_v <= ENTRY && rm_v && par == 3'd0 && !pwin;
    always @(posedge ck) pv_d <= rm_d;
    generate if (ENTRY && SMT) begin : g_gx
        dsdv_sm_gx u_gx (.clk(ck), .rst_n(rn_z), .cfg_v(zt_cfg_v), .route(zt_route), .gw_first(zt_gw0), .gw_last(zt_gw1),
            .w_v(rm_v && par == 3'd0), .pv_x(pv_x));
    end else begin : g_nogx
        assign pv_x = 48'd0;
    end endgenerate

    // ------------------------------------------------------------------ controller status, local fault
    // hs = {fault, live} per PC controller (dsfd_svc_hs's synchroniser and rule: a fault, or live dropping after it
    // rose, is a sticky slice fault; the job-done half of dsfd_svc_hs lives at the entry's job gate, not here)
    // S81-P9-FACE: a strap sid whose role needs a face this variant does not carry is a sticky fault (FM all ones: none)
    wire fm_f;
    generate if (FM != {40{1'b1}}) begin : g_fmchk
        reg fmf; reg [39:0] need;
        always @(posedge ck or negedge rn) if (!rn) begin need <= '0; fmf <= 1'b0; end
            else begin need <= rs_fmask(sid); if (|(need & ~FM)) fmf <= 1'b1; end
        assign fm_f = fmf;
    end else begin : g_nofmchk
        assign fm_f = 1'b0;
    end endgenerate
    wire lf = a_f | x_f | rcol | o_fo | dstray | r_f | p_f | zt_f | (|sot_fc) | gw_f | (zt_ret_v && zt_ret_e) | fm_f | jf;   // jf: S81/H23 SEL injection fault (entry)
    (* async_reg = "true" *) reg [1:0] hs0, hs1;
    reg hs_up, hs_hf, hs_f;
    always @(posedge ck or negedge rn)
        if (!rn) begin hs0 <= 2'b00; hs1 <= 2'b00; hs_up <= 1'b0; hs_hf <= 1'b0; hs_f <= 1'b0; end
        else begin
            hs0 <= hs; hs1 <= hs0;
            if (hs1[0]) hs_up <= 1'b1;
            if (hs1[1] || (hs_up && !hs1[0])) hs_hf <= 1'b1;
            hs_f <= lf | hs_hf;
        end

    // ------------------------------------------------------------------ up tree: {rg fault, rg live, done, fault, cr 6, ack 6}
    // (dsdv_svc_rs_up below; RTL-BUILD-S81 10-18: + the region status {fault, live} of the half's ctrl_rg2 controllers)
    wire [UW-1:0] uc;
    dsdv_svc_rs_up #(.UW(UW), .FM_UI(FM_UI), .FM_UO(FM_UO)) u_up (.ck(ck), .rn(rn_up), .chm(chm), .par(par), .done(done && !so_pend), .fl(hs_f), .hcr(hcr), .hack(hack),
        .hs_s(hs1), .up_i(up_i), .up_o(up_o), .uc(uc));

    // ------------------------------------------------------------------ entry: job done (END), host credits / acks, fault
    generate if (ENTRY) begin : g_rt
        reg dprev, flt; reg [7:0] crc;
        always @(posedge ck or negedge rn)
            if (!rn) begin dprev <= 1'b0; rad <= '0; crc <= 0; hc <= 0; flt <= 1'b0; end
            else begin
                dprev <= uc[13];
                rad[0] <= uc[13] && !dprev;
                rad[512:1] <= {4'd8, 1'b1, 4'd0, tagj, 3'd0, 12'd0, 480'd0};
                crc <= crc + 8'(uc[11:6]) - 8'(crc != 0);
                hc <= {2'b00, uc[5:0], crc != 0};
                if (uc[12]) flt <= 1'b1;
            end
        assign jd = {jdc[1] | flt, jdc[0]};
        assign fault = flt;
        // region status (residual row 6, the producer of dsdv_seq_host st_rg): the up-tree fold of every controller's
        // hs = {fault, live} in this half: fault = OR, live = AND (all controllers up); registered at the entry
`ifdef RS_MUT_ST
        always @(posedge ck or negedge rn) if (!rn) st_rg <= 2'b00; else st_rg <= {uc[15], hs1[0]};   // NEG CTRL: the entry's own live, children ignored
`else
        always @(posedge ck or negedge rn) if (!rn) st_rg <= 2'b00; else st_rg <= uc[15:14];
`endif
    end else begin : g_nrt
        always @(posedge ck) begin rad <= '0; hc <= '0; st_rg <= 2'b00; end
        assign jd = 2'b00; assign fault = 1'b0;
    end endgenerate
endmodule

// entry slices (rsv_05 W, rsv_11 E): the host endpoint of the half
// S81-SMWIRE (10-19): the SM face is internal (the SO target); w_* are bench observation ports (RS_OBS) only.  The
// entry adds pv_x[47:0] (the 48 spare bits of the 562-b pv lane: the SO gather-word stamp).
module dsdv_svc_rs_entry #(parameter integer MUT = 0, parameter integer DIE_ID = 0, parameter integer ST = 0,
                           parameter bit SRAM_MACRO = 0, parameter integer PV_IDENTITY = 0, parameter bit SMT = 1,
    parameter integer H = `OT_SVC_HV) (
    input  wire ck, rst, input wire [3:0] sid,
    input  wire [32:0] j, output wire [1:0] jd, input wire [514:0] q, input wire [291:0] hw, output wire [8:0] hc,
    output wire fault, output wire [1:0] st_rg,
    input  wire [4*805-1:0] dn_i, output wire [4*805-1:0] dn_o, input wire [4*16-1:0] up_i, output wire [4*16-1:0] up_o,
    input  wire [4*514-1:0] ri, output wire [4*514-1:0] ro,
    input  wire [3:0] gi_v, input wire [4*(H*132+20)-1:0] gi_d, output wire [3:0] go_v, output wire [4*(H*132+20)-1:0] go_d,
    input  wire [3:0] si_v, input wire [4*1076-1:0] si_d, output wire [3:0] so_v, output wire [4*1076-1:0] so_d,
    output wire [2*341-1:0] rq, input wire [1:0] rk, wd, rv, input wire [2*256-1:0] r_data, input wire [2*17-1:0] r_tag,
    input  wire [2*4-1:0] r_beat, input wire [1:0] hs,
    output wire pv_v, output wire [512:0] pv_d, output wire [47:0] pv_x
`ifdef RS_OBS
    , output wire w_v, output wire [13:0] w_a, output wire [15:0] w_m, output wire [511:0] w_d, output wire [11:0] w_st
    , output wire [H*132+566:0] obs
`endif
);
    /*verilator hier_block*/
`ifndef RS_OBS
    wire w_v; wire [13:0] w_a; wire [15:0] w_m; wire [511:0] w_d; wire [11:0] w_st;
`endif
    dsdv_svc_rs_c #(.ENTRY(1), .MUT(MUT), .DIE_ID(DIE_ID), .ST(ST), .SRAM_MACRO(SRAM_MACRO), .SMT(SMT), .PV_IDENTITY(PV_IDENTITY), .H(H)) u (.ck(ck),
        .rst(rst), .sid(sid), .j(j), .jd(jd), .q(q), .hw(hw), .hc(hc), .fault(fault), .st_rg(st_rg), .dn_i(dn_i),
        .dn_o(dn_o), .up_i(up_i), .up_o(up_o), .ri(ri), .ro(ro), .gi_v(gi_v), .gi_d(gi_d), .go_v(go_v), .go_d(go_d),
        .si_v(si_v), .si_d(si_d), .so_v(so_v), .so_d(so_d), .rq(rq), .rk(rk), .wd(wd), .rv(rv), .r_data(r_data),
        .r_tag(r_tag), .r_beat(r_beat), .hs(hs), .pv_v(pv_v), .pv_d(pv_d), .pv_x(pv_x), .w_v(w_v), .w_a(w_a), .w_m(w_m),
        .w_d(w_d), .w_st(w_st)
`ifdef RS_OBS
        , .obs(obs)
`endif
        );
endmodule

// the other 14 slices (incl. the chain roots rsv_07 / rsv_09: their P.V return lane toward the entry is `ro`)
module dsdv_svc_rs #(parameter integer MUT = 0, parameter integer DIE_ID = 0, parameter integer ST = 0,
                     parameter bit SRAM_MACRO = 0, parameter integer PV_IDENTITY = 0, parameter bit SMT = 1,
    parameter integer H = `OT_SVC_HV) (
    input  wire ck, rst, input wire [3:0] sid,
    input  wire [4*805-1:0] dn_i, output wire [4*805-1:0] dn_o, input wire [4*16-1:0] up_i, output wire [4*16-1:0] up_o,
    input  wire [4*514-1:0] ri, output wire [4*514-1:0] ro,
    input  wire [3:0] gi_v, input wire [4*(H*132+20)-1:0] gi_d, output wire [3:0] go_v, output wire [4*(H*132+20)-1:0] go_d,
    input  wire [3:0] si_v, input wire [4*1076-1:0] si_d, output wire [3:0] so_v, output wire [4*1076-1:0] so_d,
    output wire [2*341-1:0] rq, input wire [1:0] rk, wd, rv, input wire [2*256-1:0] r_data, input wire [2*17-1:0] r_tag,
    input  wire [2*4-1:0] r_beat, input wire [1:0] hs
`ifdef RS_OBS
    , output wire w_v, output wire [13:0] w_a, output wire [15:0] w_m, output wire [511:0] w_d, output wire [11:0] w_st
    , output wire [H*132+566:0] obs
`endif
);
    /*verilator hier_block*/
`ifndef RS_OBS
    wire w_v; wire [13:0] w_a; wire [15:0] w_m; wire [511:0] w_d; wire [11:0] w_st;
`endif
    wire [1:0] jd; wire [8:0] hc; wire fault; wire pv_v; wire [512:0] pv_d; wire [47:0] pv_x; wire [1:0] st_rg;
    dsdv_svc_rs_c #(.ENTRY(0), .MUT(MUT), .DIE_ID(DIE_ID), .ST(ST), .SRAM_MACRO(SRAM_MACRO), .SMT(SMT), .PV_IDENTITY(PV_IDENTITY), .H(H)) u (.ck(ck),
        .rst(rst), .sid(sid), .j(33'd0), .jd(jd), .q(515'd0), .hw(292'd0), .hc(hc), .fault(fault), .st_rg(st_rg),
        .dn_i(dn_i), .dn_o(dn_o), .up_i(up_i), .up_o(up_o), .ri(ri), .ro(ro), .gi_v(gi_v), .gi_d(gi_d), .go_v(go_v),
        .go_d(go_d), .si_v(si_v), .si_d(si_d), .so_v(so_v), .so_d(so_d), .rq(rq), .rk(rk), .wd(wd), .rv(rv),
        .r_data(r_data), .r_tag(r_tag), .r_beat(r_beat), .hs(hs), .pv_v(pv_v), .pv_d(pv_d), .pv_x(pv_x), .w_v(w_v),
        .w_a(w_a), .w_m(w_m), .w_d(w_d), .w_st(w_st)
`ifdef RS_OBS
        , .obs(obs)
`endif
        );
endmodule

// ---------------------------------------------------------------------------------------------------------------------
// dsdv_svc_rs_up (RTL-BUILD-S81 10-18, factored out of dsdv_svc_rs_c unchanged for bits [13:0]): the up tree node of one
// service slice.  Faces {W, S, E, N} in: pin flop + relay; the fold over the child faces (role ROM chm): done = AND,
// fault = OR, host credits / acks = sum; out on the parent face: register + pin flop (5 cycles a hop with the parent's
// in flops).  Bits [15:14] = the region status of the controllers below and at this slice: fault = OR of hs fault,
// live = AND of hs live (hs_s = this slice's synchronised ctrl_rg2 hs = {fault, live}).  No flow control.
// ---------------------------------------------------------------------------------------------------------------------
module dsdv_svc_rs_up #(parameter integer UW = 16, parameter integer UPMUT = 0,   // UPMUT: bench negative control only
                       parameter logic [3:0] FM_UI = 4'hf, FM_UO = 4'hf) (   // S81-P9-FACE face masks (child in / parent out)
    input  wire            ck,
    input  wire            rn,
    input  wire [3:0]      chm,
    input  wire [2:0]      par,
    input  wire            done,
    input  wire            fl,
    input  wire [1:0]      hcr,
    input  wire [1:0]      hack,
    input  wire [1:0]      hs_s,
    input  wire [4*UW-1:0] up_i,
    output wire [4*UW-1:0] up_o,
    output reg  [UW-1:0]   uc
);
    wire [UW-1:0] ufi [0:3];
    genvar f;
    generate for (f = 0; f < 4; f = f + 1) begin : g_ui
      if (FM_UI[f]) begin : g_on
        reg [UW-1:0] p0, p1;
        always @(posedge ck or negedge rn) if (!rn) begin p0 <= '0; p1 <= '0; end
            else begin p0 <= up_i[UW*f +: UW]; p1 <= p0; end
        assign ufi[f] = p1;
      end else begin : g_off
        assign ufi[f] = '0;                           // not a child face of this variant
      end
    end endgenerate
    always @(posedge ck or negedge rn)
        if (!rn) uc <= '0;
        else begin
            reg dn_all, fl_, rgf, rgl; reg [5:0] c6, a6;
            dn_all = done; fl_ = fl; c6 = 6'(hcr); a6 = 6'(hack); rgf = hs_s[1]; rgl = hs_s[0];
            for (int i = 0; i < 4; i++) if (chm[i]) begin
                dn_all = dn_all & ufi[i][13]; fl_ = fl_ | ufi[i][12]; c6 = c6 + ufi[i][11:6]; a6 = a6 + ufi[i][5:0];
                rgf = rgf | ufi[i][15]; rgl = (UPMUT == 1) ? (rgl | ufi[i][14]) : (rgl & ufi[i][14]);
            end
            uc <= {rgf, rgl, dn_all, fl_, c6, a6};
        end
    generate for (f = 0; f < 4; f = f + 1) begin : g_uo
      if (FM_UO[f]) begin : g_on
        reg [UW-1:0] o0, o1;
        always @(posedge ck or negedge rn) if (!rn) begin o0 <= '0; o1 <= '0; end
            else begin o0 <= (par == 3'(f + 1)) ? uc : '0; o1 <= o0; end
        assign up_o[UW*f +: UW] = o1;
      end else begin : g_off
        assign up_o[UW*f +: UW] = '0;                 // not the parent face of this variant
      end
    end endgenerate
endmodule

// The same source-owned SE fence instantiated on every real service tile.
// Observe the current SE's denominator-low phase before accepting its completion;
// a stale high denominator with a reused jid cannot authorize the next token.
module dsdv_pv_den_stamp #(parameter integer ENABLE=0)(
 input wire clk,rst_n,cfg_v,input wire[19:0]cfg_owner,input wire[7:0]cfg_se_jid,
 input wire op_st,input wire[3:0]op_kind,input wire[7:0]op_jid,
 input wire den,input wire[7:0]result_jid,input wire error,
 input wire[512:0]pv_d,output wire[512:0]stamped
);
 generate if(ENABLE==0)begin:g_disabled assign stamped=pv_d;end else begin:g_enabled
 reg seen,live,saw_low;reg[19:0]owner;reg[7:0]jid;
 always @(posedge clk or negedge rst_n)begin
  if(!rst_n)begin seen<=0;live<=0;saw_low<=0;owner<=0;jid<=0;end
  else if(cfg_v)begin seen<=0;live<=0;saw_low<=0;owner<=cfg_owner;jid<=cfg_se_jid;end
  else if(op_st)begin
   if(op_kind==4'd4)begin seen<=0;live<=op_jid==jid;saw_low<=0;end
   else live<=0;
  end else if(live)begin
   if(!den)saw_low<=1;
   if(den && saw_low && result_jid==jid && !error)seen<=1;
  end
 end
 assign stamped=pv_d[512]?((pv_d & ~(513'h1ff<<120)) | (513'({jid,seen && owner==pv_d[91:72]})<<120)):pv_d;
 end endgenerate
endmodule

// ---------------------------------------------------------------------------------------------------------------------
// S81/H23 (2026-10-24, COORD H3, attn.gather): dsdv_svc_selq, the svc ENTRY leg of the on-die SEL_IDS producer.
// bk_sel's encoder (dsdv_bk_selids) sends every index word of the final top-k (16 ranks) as 2 relay beats; the seqhost
// (dsdv_sh_selr) puts each on this half's host-write port as a class-3 word {cls 3, we 0, addr, d 256, v}:
//   addr[0] part (0: ranks s_first + 0..7, 1: + 8..15), addr[10:1] s_first, addr[15:11] s_cnt (1..16), addr[19:16] mask,
//   d[32 e +: 32] = the id of rank s_first + 8 part + e (21-b compressed position, zero-extended; 0 past s_cnt).
// Part 0 -> a SEL_IDS header q word {type 7, mask, len 1, [19:10] s_cnt, [9:0] s_first} in the SAME cycle (combinational
// from the hw pin flop, registered by the entry's r1 stage as every q word); part 1 (the next word) -> the payload q word
// {d1, d0}.  So one index word = 2 consecutive q words on the entry's dn stream, in the window the compiler reserved
// (no q word from the job gate there).  Sticky faults (never arbitrated): a q word from the job gate in a relay cycle,
// part 1 without part 0 or with other meta, part 0 while part 1 is owed, s_cnt 0 or > 16.  Reset: the pending bit and
// the fault only.  MUT (bench only): 1 = payload halves swapped.
// ---------------------------------------------------------------------------------------------------------------------
module dsdv_svc_selq #(parameter integer MUT = 0) (
    input  wire         ck, rn,
    input  wire [291:0] hw,            // the entry's hw pin flop
    input  wire         cq_v,          // a q word from the job gate this cycle
    output wire         hw_sel,        // this hw word is a SEL relay word (kept off the hw stream)
    output wire         q_v,
    output wire [511:0] q_d,
    output reg          fault
);
    wire [31:0] a = hw[288:257];
    assign hw_sel = hw[0] && hw[291:290] == 2'b11;
    reg pend; reg [255:0] d0; reg [18:0] m0;
    wire p0 = hw_sel && !a[0], p1 = hw_sel && a[0];
    wire [511:0] hdr = {4'd7, 1'b0, a[19:16], 8'd0, 3'd0, 12'd1, 480'd0} | {492'd0, 5'd0, a[15:11], a[10:1]};
    assign q_v = hw_sel;
    assign q_d = p0 ? hdr : ((MUT == 1) ? {d0, hw[256:1]} : {hw[256:1], d0});
    always @(posedge ck) if (p0) begin d0 <= hw[256:1]; m0 <= a[19:1]; end
    always @(posedge ck or negedge rn)
        if (!rn) begin pend <= 1'b0; fault <= 1'b0; end
        else begin
            pend <= p0;
            if (hw_sel && cq_v) fault <= 1'b1;                                  // relay word in a job-gate q cycle
            if (p1 && (!pend || a[19:1] != m0)) fault <= 1'b1;                  // part 1 without its part 0
            if (p0 && pend) fault <= 1'b1;                                      // part 0 while part 1 is owed
            if (pend && !p1) fault <= 1'b1;                                     // part 1 not on the next edge
            if (p0 && (a[15:11] == 5'd0 || a[15:11] > 5'd16)) fault <= 1'b1;
        end
endmodule

// The P beat keeps its scheduled output edge. RDREG moves the existing
// beat register ahead of formatting, at the SRAM word and its metadata.
module dsdv_svc_p_source #(
    parameter integer H = 8,
    parameter integer RDREG = 0
)(
    input wire ck,
    input wire pon, hsel,
    input wire [7:0] pk,
    input wire [3:0] tile,
    input wire [9:0] tjob,
    input wire [15:0] jcs, pio,
    input wire [255:0] prw,
    input wire [5:0] rows_ready,
    output wire fire, missing,
    output reg [H*132+19:0] beat
);
    localparam integer LW = H*132 + 20;
    wire [9:0] nbt = (tjob + 10'd3) >> 2;
    assign fire = pon && 10'(pk) < nbt && jcs == pio + {7'd0, pk, 1'b0};
    assign missing = fire && hsel && {2'b00, rows_ready} <= {2'b00, pk[7:2]};

    wire [255:0] word;
    wire [7:0] beat_index;
    wire [3:0] beat_tile;
    wire [9:0] job_length;
    wire head_selected;
    if (RDREG) begin : g_read_capture
        reg [255:0] word_q;
        reg [7:0] index_q;
        reg [3:0] tile_q;
        reg [9:0] length_q;
        reg head_selected_q;
        always @(posedge ck) begin
            word_q <= prw;
            index_q <= pk;
            tile_q <= tile;
            length_q <= tjob;
            head_selected_q <= hsel;
        end
        assign word = word_q;
        assign beat_index = index_q;
        assign beat_tile = tile_q;
        assign job_length = length_q;
        assign head_selected = head_selected_q;
    end else begin : g_format_first
        assign word = prw;
        assign beat_index = pk;
        assign beat_tile = tile;
        assign job_length = tjob;
        assign head_selected = hsel;
    end

    wire [9:0] row = {beat_index, 2'b00};
    always @* begin
        beat = '0;
        beat[LW-1 -: 16] = 16'(row);
        for (int i = 0; i < 4; i++) if (32'(row) + i < 32'(job_length)) begin
            beat[LW-20+i] = 1'b1;
            beat[4*H+(H*i+32'(beat_tile)%H)*32 +: 32] =
                head_selected ? {word[16*(4*beat_index[1:0]+i) +: 16], 16'h0000} : 32'd0;
        end
    end
endmodule

// SVC-PBRA: the row of pbuf that the P beats read, N cycles ahead at the counter and on time at ra (N registers).
// Beat k reads in share cycle pio + 2 k, so row w is needed at ra from pio + 8 w - 1 to pio + 8 w + 5.
module dsdv_svc_pbra #(parameter integer N = 0) (
    input  wire        ck, rn, go, pon,
    input  wire [15:0] jcs, pio,
    output wire [5:0]  ra,
    output wire        bad                             // the job's PIO leaves no room for the look-ahead
);
    generate if (N < 0 || N > 10) begin : g_bad $error("OT_SVC_PBRA: 0 .. 10"); end endgenerate
`ifdef OT_SVC_PBRA_MUT
    localparam integer LEAD = N + (`OT_SVC_PBRA_MUT);  // bench negative control: that many cycles too early
`else
    localparam integer LEAD = N;
`endif
    reg [15:0] first; reg bad_q; reg run; reg [2:0] ph; reg [5:0] row;
    always @(posedge ck) first <= pio - 16'(LEAD + 2);  // pio stands from the GO frame on, long before go
    always @(posedge ck or negedge rn)
        if (!rn) begin run <= 1'b0; ph <= 3'd0; row <= 6'd0; bad_q <= 1'b0; end
        else begin
            bad_q <= go && pon && pio[15:4] == 12'd0;
            if (go) begin run <= 1'b0; ph <= 3'd0; row <= 6'd0; end
            else begin
                if (jcs == first) run <= pon;
                if (run) begin
                    ph <= ph + 1'b1;
                    if (ph == 3'd7) begin if (row == 6'd39) run <= 1'b0; else row <= row + 1'b1; end
                end
            end
        end
    assign bad = bad_q;
    generate if (N > 0) begin : g_ra
        (* keep *) reg [6*N-1:0] q;
        always @(posedge ck) q <= (6*N)'({q, row});
        assign ra = q[6*N-1 -: 6];
    end else begin : g_ra0
        assign ra = row;
    end endgenerate
endmodule

// SVC-PBWA: write enable and row of pbuf, M registers behind a counter that sees every row M cycles early
module dsdv_svc_pbwa #(parameter integer M = 1) (
    input  wire       ck, rn, clr, e_ve,
    output wire       we,
    output wire [5:0] wa
);
    reg [5:0] n;
    wire w = e_ve && n != 6'd40;
    always @(posedge ck or negedge rn) if (!rn) n <= 6'd0; else if (clr) n <= 6'd0; else if (w) n <= n + 1'b1;
    (* keep *) reg [M-1:0] v; (* keep *) reg [6*M-1:0] q;
    always @(posedge ck or negedge rn) if (!rn) v <= '0; else v <= M'({v, w});
`ifdef OT_SVC_PBWA_MUT
    always @(posedge ck) q <= (6*M)'({q, 6'(n + 6'(w))});      // bench negative control: next row
`else
    always @(posedge ck) q <= (6*M)'({q, n});
`endif
    assign we = v[M-1]; assign wa = q[6*M-1 -: 6];
endmodule
