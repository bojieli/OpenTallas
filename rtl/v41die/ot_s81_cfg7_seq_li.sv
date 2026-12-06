// ---------------------------------------------------------------------------------------------------------------------
// ot_s81_cfg7_seq_li (LI-ROMREAD 2026-12-06, OWNER 12-06: "no one designs accelerators with a fixed latency budget in
// hardware"): the S81 pair configuration sequencer with a LATENCY-INSENSITIVE cfg ROM read.
//
// Everything in this file is behind +define+OT_S81_CFG7_LI (default OFF: the file is empty, no current plan, frame or
// view reads it; rtl/v41die/ot_s81_cfg7_seq.sv and ot_s81_cfg7_seq_bfp.sv are NOT touched, their hashes stay).
//
// Problem: ot_s81_cfg7_seq captures ROM word k exactly DL = 2 (+ RD_EXTRA) edges after it issued the read (bank select
// registered with the read), so a register stage on one ROM's a / ce / q is a functional error (relay_depth.py READ_LOOP:
// never a row).  After the 100-200 um channel stretch 70 of 77 loop paths of col_h9_r2 are over the 405-um reach.
//
// Replacement = response-valid handshake, any latency per ROM and per direction:
//   * ROM side: one flop ot_s81_cfg7_rv per ROM (rv <= the ce the ROM samples): rv is high in exactly the cycle the ROM's
//     rd_out shows the word of that read.  rv<k> returns to the sequencer WITH q<k>.
//   * sequencer: the issue side is the pinned LAYOUT 1 / PINREG 1 one (a, ce one read per edge, word k in macro k % 7, row
//     4 * phase + k / 7).  Every ROM has its own 4-entry store written on its own valid (a ROM gets at most 4 reads per
//     load: 25 <= 28), so no overflow and no credit exists by construction.  Words leave on cfg in order k = 0..24 as soon
//     as the next one is present (c_v is no longer contiguous; c_a rides with every word as before).
//   * a valid with no outstanding read on that ROM is ignored (reset garbage in a stage chain is harmless).
//   * RVD (define OT_S81_CFG7_LI_RVD, default 3): the valid is delayed RVD edges inside the tile and the ROM output HOLDS
//     its word until the ROM's next read (7 edges later), so q<k> may be up to 3 stages earlier or later than rv<k>
//     (tolerance window -RVD .. +(6 - RVD)); the stage tool should still give q<k> and rv<k> one depth.
//   * a broadcast (cfg_go) that arrives while a load is still in flight is held (pend) and loaded when the running load
//     has delivered its 25 words: the latest broadcast wins (PQ 0).  PQ 1: as before it is also a FAULT.
//   * go: lc.go -> go_e stays +4 edges (go is the calendar's; it is never delayed here).  A go before the load finished
//     (still in flight, pending or cfg valid) is a sticky FAULT at every PQ (the pinned tile: PQ 1 only): the contract
//     with the calendar is now "the load is done NOT LATER than go" (st[0] = busy shows it), not an exact edge.
//     A dropped valid therefore shows as busy that never clears and a fault at the next go.
//   * BOOT QUIET: no read for OT_S81_CFG7_LI_BOOTQ (default 63) edges after the reset release (a broadcast in that time is
//     held), so valids left in a stage chain by a short reset have gone; the total loop depth must stay under it.
//   * GO GUARD (PQ 1): GG = OT_S81_CFG7_LI_GG (default 13, max 63) edges after the sequencer's own go a load is held; this
//     is the element's ef read-back window (10 measured on today's die + 3) and has to cover go -> element -> ef with
//     whatever stages that path receives: raise the define when that loop is staged deeper.
// Stage rule for the tool once this tile is bound (per sequencer, per ROM k; D free, >= 0, different per ROM / direction):
//   forward  group: ROM k addr_in, ROM k ce_in and u_rv<k>.ce carry ONE depth Df(k);
//   return   group: sequencer q<k> and rv<k> carry ONE depth Dr(k) (+-3 tolerated, see RVD).
// Bench: rtl/v41die/test/tb_ot_s81_cfg7_seq_li.sv, tools/s81/cfg7_li_bench.sh (random Df / Dr 0..N per ROM, all 7 ROMs,
// PQ 0 / PQ 1 / BFP, mutants).
// ---------------------------------------------------------------------------------------------------------------------
`ifdef OT_S81_CFG7_LI
`timescale 1ns/1ps
`default_nettype none
`ifndef OT_S81_CFG7_LI_GG
`define OT_S81_CFG7_LI_GG 13
`endif
`ifndef OT_S81_CFG7_LI_RVD
`define OT_S81_CFG7_LI_RVD 3
`endif
`ifndef OT_S81_CFG7_LI_BOOTQ
`define OT_S81_CFG7_LI_BOOTQ 63
`endif

// the ROM-side valid: place it at the ROM, its ce pin on the net of the ROM's ce_in (same staged depth)
module ot_s81_cfg7_rv (
    input  wire [0:0] clk,
    input  wire [0:0] ce,
    output wire [0:0] rv
);
    reg r;
    always @(posedge clk[0]) r <= ce[0];
    assign rv[0] = r;
endmodule

module ot_s81_cfg7_seq_li_local #(
    parameter integer NSEG = 8,
    parameter integer PHW = 10,
    parameter integer PQ = 0,
    parameter integer LOCAL_COPY = 0,
    parameter integer XW = 0,                       // extra columns carried with every word (BFP: the 24 spare columns)
    parameter integer GGW = `OT_S81_CFG7_LI_GG,
    parameter integer RVD = `OT_S81_CFG7_LI_RVD,
    parameter integer BOOTQ = `OT_S81_CFG7_LI_BOOTQ,
    parameter integer CW = 3 * NSEG + 1,
    parameter integer XWE = (XW > 0) ? XW : 1,
    parameter integer QW = 48 + XW
) (
    input  wire [0:0]          clk,
    input  wire [0:0]          rst_n,
    input  wire [PHW+4:0]      lc,
    output wire [11:0]         a,
    output wire [0:0]          ce0, ce1, ce2, ce3, ce4, ce5, ce6,
    input  wire [QW-1:0]       q0, q1, q2, q3, q4, q5, q6,
    input  wire [0:0]          rv0, rv1, rv2, rv3, rv4, rv5, rv6,
    output wire [53:0]         cfg,
    output wire [0:0]          go_e,
    output wire [1:0]          st,
    input  wire [1:0]          ef,
    output wire [1:0]          go_tag,
    output wire [5:0]          cfg_local,           // {cfg[53], cfg[4:0]} private copy (same edge as cfg)
    output wire [XWE-1:0]      cx_local,            // the extra columns of the word shown on cfg / cfg_local
    output wire                go_local
);
    initial begin
        if (CW > 28 || PHW + 2 > 12) $fatal(1, "ot_s81_cfg7_seq_li_local: LAYOUT 1 needs CW <= 28 and PHW <= 10");
        if (GGW > 63 || RVD > 6 || RVD < 0 || BOOTQ > 63) $fatal(1, "ot_s81_cfg7_seq_li_local: GG, BOOTQ <= 63 and 0 <= RVD <= 6 required");
    end
    // ---- reset: the port drives only an ot_rst_relay (pin flops region 0, sequencer region 1), as the pinned tile ----
    wire [1:0] rr_;
    ot_rst_relay #(.REGIONS(2), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rst (.clk(clk[0]), .rst_n_in(rst_n[0]), .rst_n(rr_));
    wire rst_p = rr_[0], rst_c = rr_[1];
    // ---- pin registers ----
    reg [PHW+4:0] lc_r; reg [1:0] ef_r;
    reg [QW-1:0]  q_r [0:6];
    reg [6:0]     rv_r;
    reg [11:0]    a_r; reg [6:0] ce_r; reg [53:0] cfg_r; reg go_e_r; reg [1:0] st_r, go_tag_r;
    wire [11:0]   a_c;
    wire [6:0]    ce_c;
    wire [53:0]   cfg_c;
    wire          go_e_c;
    wire [1:0]    st_c, go_tag_c;
    always @(posedge clk[0] or negedge rst_p)
        if (!rst_p) begin lc_r <= '0; ef_r <= 2'b00; rv_r <= 7'd0; end
        else begin lc_r <= lc; ef_r <= ef; rv_r <= {rv6[0], rv5[0], rv4[0], rv3[0], rv2[0], rv1[0], rv0[0]}; end
    always @(posedge clk[0]) begin
        q_r[0] <= q0; q_r[1] <= q1; q_r[2] <= q2; q_r[3] <= q3; q_r[4] <= q4; q_r[5] <= q5; q_r[6] <= q6;
    end
    always @(posedge clk[0] or negedge rst_p)
        if (!rst_p) begin a_r <= 12'd0; ce_r <= 7'd0; cfg_r <= 54'd0; go_e_r <= 1'b0; st_r <= 2'b00; go_tag_r <= 2'b00; end
        else begin a_r <= a_c; ce_r <= ce_c; cfg_r <= cfg_c; go_e_r <= go_e_c; st_r <= st_c; go_tag_r <= go_tag_c; end
    assign a = a_r; assign {ce6, ce5, ce4, ce3, ce2, ce1, ce0} = ce_r;
    assign cfg = cfg_r; assign go_e = go_e_r; assign st = st_r; assign go_tag = go_tag_r;
    wire           go      = lc_r[0];
    wire           cfg_go  = lc_r[1];
    wire [PHW-1:0] cfg_ph  = lc_r[PHW+1:2];
    wire [2:0]     cfg_np  = lc_r[PHW+4:PHW+2];
    // ---- the valid, RVD edges later (the ROM output holds: the word is sampled in the middle of its 7-edge window) ----
    wire [6:0] rv_i;
    generate if (RVD > 0) begin : g_rvd
        reg [6:0] rvd [0:RVD-1];
        integer vi;
        always @(posedge clk[0] or negedge rst_c)
            if (!rst_c) for (vi = 0; vi < RVD; vi = vi + 1) rvd[vi] <= 7'd0;
            else begin
                rvd[0] <= rv_r;
                for (vi = 1; vi < RVD; vi = vi + 1) rvd[vi] <= rvd[vi-1];
            end
        assign rv_i = rvd[RVD-1];
    end else begin : g_norvd
        assign rv_i = rv_r;
    end endgenerate
    // ---- loader state ----
    reg         ld_run;                 // reads are being issued
    reg         ldact;                  // a load is in flight: from its start until its last word left the stores
    reg [4:0]   ld_k;
    reg [2:0]   ld_np;
    reg         pend;
    reg [PHW-1:0] ph_q;
    reg [2:0]   np_q;
    reg [1:0]   tag;
    reg         fault;
    reg         c_v;
    reg [4:0]   c_a;
    reg [47:0]  c_d;
    reg [XWE-1:0] c_x;
`ifdef OT_S81_CFG7_LI_MUT_NOGUARD
    localparam integer GG = 0;
`else
    localparam integer GG = (PQ != 0) ? GGW : 0;
`endif
    reg [5:0]   gg;
    always @(posedge clk[0] or negedge rst_c)
        if (!rst_c) gg <= 6'd0;
        else if (go) gg <= 6'(GG);
        else if (gg != 6'd0) gg <= gg - 6'd1;
    wire        gg_ok = (GG == 0) || (gg == 6'd0 && !go);
    // boot quiet: no read for BOOTQ edges after the reset release, so a valid that was in a stage chain when a short reset
    // hit (or power-up garbage in a chain) has left before the first load; a broadcast in that time is held (pend)
    reg [5:0]   bq;
    always @(posedge clk[0] or negedge rst_c)
        if (!rst_c) bq <= 6'(BOOTQ);
        else if (bq != 6'd0) bq <= bq - 6'd1;
`ifdef OT_S81_CFG7_LI_MUT_NOBOOTQ
    wire        bq_ok = 1'b1;
`else
    wire        bq_ok = (bq == 6'd0);
`endif
    wire        ld_ok = !ldact && bq_ok && ((PQ == 0) || (ef_r[0] && ef_r[1] && gg_ok));
    wire        ld_start = (cfg_go && ld_ok) || (pend && !cfg_go && ld_ok);
    always @(posedge clk[0]) if (rst_c && cfg_go && !ld_ok) begin ph_q <= cfg_ph; np_q <= cfg_np; end
    // ---- issue side (LAYOUT 1): one read per edge, word k in macro k % 7, row {phase, k / 7} ----
    reg [2:0]      nb;
    reg [1:0]      nr;
    reg [PHW-1:0]  lph;
    wire [PHW-1:0] sph = cfg_go ? cfg_ph : ph_q;
    wire           rce = rst_c && (ld_start || (ld_run && ld_k < 5'(CW - 1)));
    wire [2:0]     rbank = ld_start ? 3'd0 : nb;
    always @(posedge clk[0]) begin
        if (ld_start) begin nb <= 3'd1; nr <= 2'd0; lph <= sph; end
        else if (ld_run) begin nb <= (nb == 3'd6) ? 3'd0 : nb + 3'd1; nr <= (nb == 3'd6) ? nr + 2'd1 : nr; end
    end
    assign a_c = ld_start ? {sph, 2'b00} : {lph, nr};
    genvar gb;
    generate for (gb = 0; gb < 7; gb = gb + 1) begin : g_ce
        assign ce_c[gb] = rce && rbank == gb;
    end endgenerate
    // ---- per-ROM stores: ij = reads issued to the ROM in this load, wj = words received from it ----
    reg [2:0]    ij [0:6];
    reg [2:0]    wj [0:6];
    reg [QW-1:0] mem [0:31];             // {entry, ROM}: entry j of ROM b is word 7 j + b of the load (28 used)
    wire [6:0]   acc;
    generate for (gb = 0; gb < 7; gb = gb + 1) begin : g_st
`ifdef OT_S81_CFG7_LI_MUT_NOOUT
        assign acc[gb] = rv_i[gb];                                   // negative control: no outstanding-read check
`else
        assign acc[gb] = ldact && rv_i[gb] && (wj[gb] != ij[gb]);
`endif
        always @(posedge clk[0] or negedge rst_c)
            if (!rst_c) begin ij[gb] <= 3'd0; wj[gb] <= 3'd0; end
            else if (ld_start) begin ij[gb] <= (gb == 0) ? 3'd1 : 3'd0; wj[gb] <= 3'd0; end
            else begin
                if (ce_c[gb]) ij[gb] <= ij[gb] + 3'd1;
                if (acc[gb]) wj[gb] <= wj[gb] + 3'd1;
            end
        always @(posedge clk[0]) if (acc[gb]) mem[{wj[gb][1:0], 3'(gb)}] <= q_r[gb];
    end endgenerate
    // ---- delivery: in order k = 0..CW-1, as soon as word k is present ----
    reg [4:0]  rk;
    reg [2:0]  rb;
    reg [1:0]  rj;
`ifdef OT_S81_CFG7_LI_MUT_NOWAIT
    wire       avail = ldact;                                        // negative control: does not wait for the valid
`else
    wire       avail = ldact && (wj[rb] > {1'b0, rj});
`endif
`ifdef OT_S81_CFG7_LI_MUT_ORDER
    wire [QW-1:0] rw = mem[{rj, 3'(rb == 3'd6 ? 3'd0 : rb + 3'd1)}]; // negative control: the neighbour ROM's entry
`else
    wire [QW-1:0] rw = mem[{rj, rb}];
`endif
    // go side: 2 edges behind the pin flop (the pinned PINREG DL), so lc.go -> go_e stays +4
    reg [1:0] d_cgo, d_st, d_go, d_pend, d_ev1, d_act;
    wire      ev1 = (PQ != 0) && cfg_go && (pend || ldact);          // a second broadcast before the load finished
    always @(posedge clk[0] or negedge rst_c)
        if (!rst_c) begin d_cgo <= '0; d_st <= '0; d_go <= '0; d_pend <= '0; d_ev1 <= '0; d_act <= '0; end
        else begin
            d_cgo <= {d_cgo[0], cfg_go}; d_st <= {d_st[0], ld_start}; d_go <= {d_go[0], go};
            d_pend <= {d_pend[0], pend}; d_ev1 <= {d_ev1[0], ev1}; d_act <= {d_act[0], ldact};
        end
    wire cfg_go_x = d_cgo[1], ld_start_x = d_st[1], go_x = d_go[1], pend_x = d_pend[1], ev1_x = d_ev1[1], ldact_x = d_act[1];
    always @(posedge clk[0] or negedge rst_c) begin
        if (!rst_c) begin
            ld_run <= 1'b0; ldact <= 1'b0; ld_k <= 5'd0; c_v <= 1'b0; fault <= 1'b0; pend <= 1'b0; tag <= 2'd0;
            rk <= 5'd0; rb <= 3'd0; rj <= 2'd0;
        end else begin
            c_v <= avail;
            if (cfg_go && !ld_ok) pend <= 1'b1;
            else if (ld_start) pend <= 1'b0;
            if (ev1_x) fault <= 1'b1;
`ifndef OT_S81_CFG7_LI_MUT_NOFAULT
            if (go_x && (pend_x || ldact_x || cfg_go_x)) fault <= 1'b1;   // go before the load finished (go, pend, ldact, cfg_go seen on one edge)
`endif
            if (PQ != 0 && go_x) tag <= tag + 2'd1;
            if (ld_start) begin
                ld_run <= 1'b1; ldact <= 1'b1; ld_k <= 5'd0; ld_np <= cfg_go ? cfg_np : np_q;
                rk <= 5'd0; rb <= 3'd0; rj <= 2'd0;
            end else begin
                if (ld_run) begin
                    ld_k <= ld_k + 5'd1;
                    if (ld_k == 5'(CW - 1)) ld_run <= 1'b0;
                end
                if (avail) begin
                    rk <= rk + 5'd1;
                    rb <= (rb == 3'd6) ? 3'd0 : rb + 3'd1;
                    rj <= (rb == 3'd6) ? rj + 2'd1 : rj;
                    if (rk == 5'(CW - 1)) ldact <= 1'b0;
                end
            end
        end
    end
    always @(posedge clk[0]) begin
        if (avail) begin
            c_a <= rk;
            c_d <= (rk == 5'(2 * NSEG)) ? (rw[47:0] | {42'd0, ld_np, 3'd0}) : rw[47:0];
            c_x <= (XW > 0) ? rw[QW-1:QW-XWE] : 1'b0;
        end
    end
    reg act;
    always @(posedge clk[0] or negedge rst_c) begin
        if (!rst_c) act <= 1'b0;
        else if (cfg_go_x || ld_start_x) act <= 1'b0;
        else if (c_v && c_a >= 5'(NSEG) && c_a < 5'(2 * NSEG) && c_d[0]) act <= 1'b1;
    end
    assign go_e_c = go_x && act;
    assign cfg_c = {c_v, c_d, c_a};
    assign st_c = {fault, ldact || c_v || pend_x || pend};
    assign go_tag_c = (PQ != 0) ? tag : 2'd0;
    // ---- private same-edge copies (BFP programme side), as the pinned tile's LOCAL_COPY ----
    generate if (LOCAL_COPY != 0) begin : g_local
        (* keep = "true" *) reg [5:0] cfg_l;
        (* keep = "true" *) reg go_l;
        reg [XWE-1:0] cx_l;
        always @(posedge clk[0] or negedge rst_c)
            if (!rst_c) begin cfg_l <= '0; go_l <= 1'b0; end
            else begin cfg_l <= {cfg_c[53], cfg_c[4:0]}; go_l <= go_e_c; end
        always @(posedge clk[0]) cx_l <= c_x;
        assign cfg_local = cfg_l; assign go_local = go_l; assign cx_local = cx_l;
    end else begin : g_no_local
        assign cfg_local = {cfg_r[53], cfg_r[4:0]}; assign go_local = go_e_r; assign cx_local = '0;
    end endgenerate
endmodule

// die master, PQ element pairs (pins of ot_s81_cfg7_seq + rv0..rv6)
module ot_s81_cfg7_seq_li #(
    parameter integer NSEG = 8,
    parameter integer PHW = 10,
    parameter integer PQ = 0
) (
    input  wire [0:0]          clk,
    input  wire [0:0]          rst_n,
    input  wire [PHW+4:0]      lc,
    output wire [11:0]         a,
    output wire [0:0]          ce0, ce1, ce2, ce3, ce4, ce5, ce6,
    input  wire [47:0]         q0, q1, q2, q3, q4, q5, q6,
    input  wire [0:0]          rv0, rv1, rv2, rv3, rv4, rv5, rv6,
    output wire [53:0]         cfg,
    output wire [0:0]          go_e,
    output wire [1:0]          st,
    input  wire [1:0]          ef,
    output wire [1:0]          go_tag
);
    wire [5:0] cl_; wire [0:0] cx_; wire gl_;
    ot_s81_cfg7_seq_li_local #(.NSEG(NSEG), .PHW(PHW), .PQ(PQ)) u_impl (.clk(clk), .rst_n(rst_n), .lc(lc), .a(a),
        .ce0(ce0), .ce1(ce1), .ce2(ce2), .ce3(ce3), .ce4(ce4), .ce5(ce5), .ce6(ce6),
        .q0(q0), .q1(q1), .q2(q2), .q3(q3), .q4(q4), .q5(q5), .q6(q6),
        .rv0(rv0), .rv1(rv1), .rv2(rv2), .rv3(rv3), .rv4(rv4), .rv5(rv5), .rv6(rv6),
        .cfg(cfg), .go_e(go_e), .st(st), .ef(ef), .go_tag(go_tag), .cfg_local(cl_), .cx_local(cx_), .go_local(gl_));
endmodule

// die master, BF pairs (pins of ot_s81_cfg7_seq_bf + rv0..rv6): the PQ 0 loader
module ot_s81_cfg7_seq_li_bf #(
    parameter integer NSEG = 8,
    parameter integer PHW = 10
) (
    input  wire [0:0]          clk,
    input  wire [0:0]          rst_n,
    input  wire [PHW+4:0]      lc,
    output wire [11:0]         a,
    output wire [0:0]          ce0, ce1, ce2, ce3, ce4, ce5, ce6,
    input  wire [47:0]         q0, q1, q2, q3, q4, q5, q6,
    input  wire [0:0]          rv0, rv1, rv2, rv3, rv4, rv5, rv6,
    output wire [53:0]         cfg,
    output wire [0:0]          go_e,
    output wire [1:0]          st
);
    wire [5:0] cl_; wire [0:0] cx_; wire gl_; wire [1:0] gt_;
    ot_s81_cfg7_seq_li_local #(.NSEG(NSEG), .PHW(PHW), .PQ(0)) u_impl (.clk(clk), .rst_n(rst_n), .lc(lc), .a(a),
        .ce0(ce0), .ce1(ce1), .ce2(ce2), .ce3(ce3), .ce4(ce4), .ce5(ce5), .ce6(ce6),
        .q0(q0), .q1(q1), .q2(q2), .q3(q3), .q4(q4), .q5(q5), .q6(q6),
        .rv0(rv0), .rv1(rv1), .rv2(rv2), .rv3(rv3), .rv4(rv4), .rv5(rv5), .rv6(rv6),
        .cfg(cfg), .go_e(go_e), .st(st), .ef(2'b00), .go_tag(gt_), .cfg_local(cl_), .cx_local(cx_), .go_local(gl_));
endmodule

// die master, BF pairs with the static programme (pins of ot_s81_cfg7_seq_bfp + rv0..rv6): the 24 spare columns ride
// through the per-ROM stores with their word, so row k's descriptor bits meet cfg {c_v, c_a = k} at any read latency.
module ot_s81_cfg7_seq_li_bfp #(
    parameter integer NSEG = 8,
    parameter integer PHW = 10,
    parameter integer DELTA = 0
) (
    input  wire [0:0]          clk,
    input  wire [0:0]          rst_n,
    input  wire [PHW+4:0]      lc,
    output wire [11:0]         a,
    output wire [0:0]          ce0, ce1, ce2, ce3, ce4, ce5, ce6,
    input  wire [71:0]         q0, q1, q2, q3, q4, q5, q6,
    input  wire [0:0]          rv0, rv1, rv2, rv3, rv4, rv5, rv6,
    output wire [53:0]         cfg,
    output wire [0:0]          go_e,
    output wire [1:0]          st,
    output wire [37:0]         f_prog
);
    wire [1:0]  st_ld, gt_;
    wire        pfault, go_local;
    wire [5:0]  cfg_local;
    wire [23:0] cx_local;
    ot_s81_cfg7_seq_li_local #(.NSEG(NSEG), .PHW(PHW), .PQ(0), .LOCAL_COPY(1), .XW(24)) u_ld (.clk(clk), .rst_n(rst_n), .lc(lc), .a(a),
        .ce0(ce0), .ce1(ce1), .ce2(ce2), .ce3(ce3), .ce4(ce4), .ce5(ce5), .ce6(ce6),
        .q0(q0), .q1(q1), .q2(q2), .q3(q3), .q4(q4), .q5(q5), .q6(q6),
        .rv0(rv0), .rv1(rv1), .rv2(rv2), .rv3(rv3), .rv4(rv4), .rv5(rv5), .rv6(rv6),
        .cfg(cfg), .go_e(go_e), .st(st_ld), .ef(2'b00), .go_tag(gt_), .cfg_local(cfg_local), .cx_local(cx_local), .go_local(go_local));
    wire [0:0] rr_;
    ot_rst_relay #(.REGIONS(1), .SYNC_STAGES(2), .TREE_STAGES(1)) u_rst (.clk(clk[0]), .rst_n_in(rst_n[0]), .rst_n(rr_));
    wire rn = rr_[0];
    reg [1:0] st_r;
    always @(posedge clk[0] or negedge rn) if (!rn) st_r <= 2'd0; else st_r <= {st_ld[1] | pfault, st_ld[0]};
    assign st = st_r;
    reg [95:0] desc;
    wire       c_v = cfg_local[5];
    wire [4:0] c_a = cfg_local[4:0];
    always @(posedge clk[0] or negedge rn)
        if (!rn) desc <= 96'd0;
`ifdef OT_S81_CFG7_LI_MUT_ROW
        else if (c_v && c_a >= 5'd1 && c_a <= 5'd4) desc[24 * (c_a - 5'd1) +: 24] <= cx_local;   // negative: one row late
`else
        else if (c_v && c_a < 5'd4) desc[24 * c_a +: 24] <= cx_local;
`endif
    ot_s81_bf_prog_seq #(.DELTA(DELTA)) u_prog (.ck(clk[0]), .rst_n(rn), .go(go_local), .desc(desc[81:0]),
        .f_prog(f_prog), .fault(pfault));
endmodule
`default_nettype wire
`endif
