`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------------
// S81-XG4XS (LEAD4-S81, 10-20): ot_s81sl_xs4 -- native-bounded successor of the slice x streamer hard leaf (the x
// streamer half of element s81sl_xg; the ring stop half is ot_s81sl_rs, S81-XG4).
//
// Function: CURRENT MAIN ot_s81sl_xs cycle for cycle, with every input landing ONE edge earlier in a capture stage
// (K = 1): every output (xw_v, xw_d, fault) equals main ot_s81sl_xs's output one edge later when both see the same
// inputs.  All internal relative timing (gather write -> buffer read, issuer -> calendar -> stream head -> frame word)
// is exactly main's.  Checked by tools/s81_slice/xs4_equiv.sh against main ot_s81sl_xs + a one-edge testbench relay
// on all outputs (production L0 / L2 programs, random traffic, in-flight reset).
// Schedule: +1 edge on the whole x streamer (gather beats and issuer words alike) -> handed to MU.S81.CAL (one
// edge on the slice x path; equal for xw_v / xw_d / fault).  Together with the rs leaf's RELAY = 1 gather edge the
// gathered beat reaches the x buffer 2 edges later than in main ot_s81sl_xg, the issuer word 1 edge later.
//
// Why: XG3's ot_s81sl_xs3 (= main ot_s81sl_xs RD2=2) failed the mandatory mapped native census (codex 3f8b2506d:
// 1,156 drivers > 32 loads, max 2,529: family bits gf_q, macro write masks mw_m 1,024 pins, merged AND/NAND selects,
// rotation / read-bank / gather selects, gi_q, dq_r, cal reader rp, wpar, ctl reset 548, bc_hr), its gate placed at
// -4.0 ns (w_mask_in / tq_s) and stalled in GRT congestion.
//
// Native-load structure (every driver <= 32 load pins by construction; the gate's mapped census checks it):
//   capture  every gather control port bit (g_v / g_fam / g_idx per source) feeds 21 kept copy flops; g_d / is_d
//            bits feed one data flop each; is_v 2 kept copies.  Level-B registers = main's pin flops, decoded.
//   write    per macro (24) a write leaf of kept registered selects: 8 x 9 one-hot data selects (8 BF rotations +
//            q mode, each copy 32 data pins), 4 + 4 mask-half copies (32 mask pins each), w_ce, w_addr, own wpar
//            replica.  Arrival-table set one-hots per source (16-entry blocks), 22 table groups of 8 entries with
//            their own parity replica / window clear; per-source exponent SRAMs (2 x ot_sram_1r1w2c_128x64_m1 per
//            source, beat bit 2 groups: block exponents 3.84 kb leave flops for SRAM).
//   issuer   8-entry delay line with registered one-hot write enables (2 copies / entry) and 5 one-hot read pointer
//            copies each with its own pop compare; 8 window-open copies.
//   read     stream head copies in the controller (4 lookup copies + 1 + BF); arrival-table lookups by registered
//            full one-hot index lines (192 q / 80 BF per copy); registered one-hot read-mux lines (12 / 24 per 32-b slice)
//            -> stage-3 AND-OR; bank one-hot copies for the 4 stream ROMs.
//   calendar native copy of ot_s81_pq_calendar_reader (PINREG): one-hot row pointers, 6 due copies (own pointer,
//            age, active), registered row write enables.
//   ctl      native copy of ot_s81sl_xs_ctl: config tag one-hot at the pin, every-edge payload (S81-TYPES-7-LEC; was regional
//            enables, bv copies for the lane word select.  Lane = dsfd_pq_lx (STATIC_X2) function with bv copies.
//   reset    port -> 2 sync flops -> 4 early (capture valids, main's release edge) / 8 -> 54 regions / 8 -> 4-stage
//            chain -> 39 controller regions; release = main's edge + 1 everywhere; payload reset-free.
// RDQ (lane DSDV 12-05, class S81-DSDV-D1-XSRAM; opt-in OT_S81SL_XS4_RDQ, default off = byte-identical logic):
//   every x-buffer / exponent macro read bit lands in ONE flop that is the only load of the macro pin (the flow seats
//   it FIRM at the pin: core_out_land.tcl, OT_CORE_OUT_LAND=1) and moves on in a second flop (the MERGE_HOP pair shape),
//   so the macro clk->out (354-430 ps TT) no longer shares a cycle with the wire to the stage-3 AND-OR (measured 830 um
//   on the scattered c1x arrays).  The registered read-mux lines, the frame-word controller bits (bc_hr, bv copies) and
//   the fault output are delayed by the same 2 edges: xw_v / xw_d / fault = the default form 2 edges later (RDQ_N).
//   Mutant OT_S81SL_XS4_MUT_RDQ (negative control): the read-mux lines are delayed 1 edge instead of 2.
// HOPS (lane S81-STAGES 12-08; PD-LINT long legs: macro read -> stage 3 up to 977 um, gd_b -> write port up to 713 um,
//   reach 405 um).  Opt-in, only meaningful with OT_S81SL_XS4_RDQ; both default 0 = the RDQ / default forms unchanged.
//   OT_S81SL_XS4_RHOP = H  H further plain flops on every macro read bit after the RDQ pair (read chain 2 + H).
//   OT_S81SL_XS4_PHOP = K  K plain flops on EVERY port bit of every x-buffer / exponent macro (write and read ports
//                          alike, one chain per macro so the flops spread along the wire).  Write and read move together,
//                          so every read still sees exactly the same contents (no hazard changes).
//   Frame bits, read-mux lines and the fault output wait the same 2 + H + K edges: xw_v / xw_d / fault = the default form
//   2 + H + K edges later (+ the WREG edge if set).  Gather / issuer acceptance is unchanged (no back-pressure exists).
//   Mutant OT_S81SL_XS4_MUT_PHOP (negative control): the macro read ports get K - 1 flops.
// NARROW (lane S81-XG-NARROW 12-08; M9 global-route overflow of the dsdv *_C slices: the 24 x-buffer macros' read data
// all converged on one central stage-3 mux and the write data fanned out from central flops).  Opt-in
// OT_S81SL_XS4_NARROW, default off = the forms above unchanged.  Not combinable with RDQ / WREG / HOPS.
//   8 column nodes m = 0..7, node m = the three macros g_bank[0..2].g_mac[m] and everything that touches their pins:
//   write  one 3 x 1,024-b gather bus + 33 control bits move node to node, one flop per node; each macro's write leaf
//          (rotation selects, mask, address, enable) decodes at its node.  Node m writes main's write m edges later.
//   read   node m reads main's address m edges later (so every read / write pair on a macro keeps its order), lands the
//          macro output in the RDQ flop pair at the pins, picks the source there and ORs it into ONE 1,024-b chain
//          (BF group k on bits 256 k; q0 / q1 reuse groups 0 / 1: a stream head is q or BF, never both).
//   xw_v / xw_d / fault = the default form 10 + H + K edges later (landing 2 + 8 nodes; H = OT_S81SL_XS4_RHOP extra flops
//   on every macro read bit after the landing pair, K = OT_S81SL_XS4_PHOP flops on every macro port bit, as for RDQ;
//   default H = K = 0; read selects, frame bits and fault wait the same H + K edges; node links stay one flop per node).  One stream word per edge and three
//   gather beats per edge are still accepted: no rate change, no back-pressure, no calendar-ROM change.
//   Data wires between macro nodes and the rest: write 6,144 -> 3,072 (bus entering node 0), read 6,144 -> 1,024.
//   Mutants (negative controls): OT_S81SL_XS4_MUT_NSEL (node 5 read selects one edge early),
//   OT_S81SL_XS4_MUT_NWR (node 3 write controls one node early against its data).
// BANKS (lane RD-C1X-STREAMER 12-27; c1x global route: one stage-3 AND-OR collected 24 x 256 read bits in one spot).
//   Opt-in OT_S81SL_XS4_BANKS, default off = the forms above unchanged.  Three keep_hierarchy children
//   ot_s81sl_xs4_bank, one per gather source / buffer bank: its gather capture, 9 of the 21 control copies, 8 write
//   leaves, 8 data + 2 exponent SRAMs, pin pipelines, its slice of the read-mux line chains and its own stage-3 AND-OR
//   into registered partials; the top ORs the three partials into the frame word.  CYCLE IDENTICAL to the same form
//   without BANKS (no flop stage added; works with default, RDQ, XBPIPE<A>, RDHOP<H>; excludes NARROW and WREG).
//   Controller, arrival tables (they are per beat, written by all sources), issuer, ROMs and calendar stay in the top.
//   Mutants: OT_S81SL_XS4_MUT_BLATE=<s> (bank s gets its read-mux lines one edge late), OT_S81SL_XS4_MUT_BDROP (bank 2
//   BF partial left out of the merge).
// Mutants (negative controls; DUT only): OT_S81SL_XS_MUT_BANK / _OFF / _QSWAP (as main), OT_S81SL_XS4_MUT_WCOPY (one
// rotation-select copy of write leaf (1, 3) one column off), OT_S81SL_XS4_MUT_BFPART / _QPART (one table group left out of the
// BF / q lookup valid OR, XS4-POR), OT_S81SL_XS4_MUT_TPAR (q table group 5 parity replica
// misses the window open), OT_S81SL_XS4_MUT_EXP (q1 exponent half select swapped).
// ---------------------------------------------------------------------------------------------------------------------
`ifdef SYNTHESIS
`define OT_S81SL_XS4_ROM(n) ot_rom_4096x72_m8
`else
`define OT_S81SL_XS4_ROM(n) ot_rom_4096x72_m8 #(.INSTANCE(INSTANCE == "" ? n : {INSTANCE, ".", n}))
`endif

// XBPIPE / RDHOP (lane XS4-RTL 12-25): bare plan-row defines, the same names, counts and added edges as in ot_s81sl_xs (a plan row
// may only carry bare names, so RHOP = H / PHOP = K could not be selected there).  Default off = the forms above unchanged.
//   OT_S81SL_XS_XBPIPE<A>, A = 1 .. 6   RDQ + PHOP = A (with NARROW: PHOP = A)
//   OT_S81SL_XS_RDHOP<H>,  H = 1 .. 6   RHOP = H, needs XBPIPE, RDQ or NARROW
//   xw_v / xw_d / fault = the default form 2 + A + H edges later (NARROW: 10 + A + H).
//   Kept flops per x-buffer macro (24): 280 A (g_bank[s].g_mac[m].u_hr / u_hw .g_st[i].u_r; the mask travels as 8 bits) + 512
//   (g_rdq[s].g_m[m].l at the macro pins, .h next) + 256 H (g_rdq[s].g_m[m].u_rh.g_st[i].u_r, after .h).
//   Per exponent macro (6): 36 A + 40 + 20 H.  Beside the stage-3 mux: 1,119 (2 + A + H) select / frame flops.
//   OT_S81SL_XS_GREL1        one register on every input of ot_s81sl_xs4 (gather, issuer, reset): 1 further output edge in every form;
//                            3,261 flops, meant to stand half way between the ring stop and the capture copies (C1X 12-30)
//   A different PHOP / RHOP set beside them, a count out of range or an RDHOP without read stages stops the elaboration.
`ifndef OT_S81SL_XS_XBPIPE
`ifdef OT_S81SL_XS_XBPIPE6
`define OT_S81SL_XS_XBPIPE 6
`elsif OT_S81SL_XS_XBPIPE5
`define OT_S81SL_XS_XBPIPE 5
`elsif OT_S81SL_XS_XBPIPE4
`define OT_S81SL_XS_XBPIPE 4
`elsif OT_S81SL_XS_XBPIPE3
`define OT_S81SL_XS_XBPIPE 3
`elsif OT_S81SL_XS_XBPIPE2
`define OT_S81SL_XS_XBPIPE 2
`elsif OT_S81SL_XS_XBPIPE1
`define OT_S81SL_XS_XBPIPE 1
`endif
`endif
`ifndef OT_S81SL_XS_RDHOP
`ifdef OT_S81SL_XS_RDHOP6
`define OT_S81SL_XS_RDHOP 6
`elsif OT_S81SL_XS_RDHOP5
`define OT_S81SL_XS_RDHOP 5
`elsif OT_S81SL_XS_RDHOP4
`define OT_S81SL_XS_RDHOP 4
`elsif OT_S81SL_XS_RDHOP3
`define OT_S81SL_XS_RDHOP 3
`elsif OT_S81SL_XS_RDHOP2
`define OT_S81SL_XS_RDHOP 2
`elsif OT_S81SL_XS_RDHOP1
`define OT_S81SL_XS_RDHOP 1
`endif
`endif
`ifdef OT_S81SL_XS_XBPIPE
`ifndef OT_S81SL_XS4_NARROW
`ifndef OT_S81SL_XS4_RDQ
`define OT_S81SL_XS4_RDQ
`endif
`endif
`ifndef OT_S81SL_XS4_PHOP
`define OT_S81SL_XS4_PHOP `OT_S81SL_XS_XBPIPE
`endif
`endif
`ifdef OT_S81SL_XS_RDHOP
`ifndef OT_S81SL_XS4_RHOP
`define OT_S81SL_XS4_RHOP `OT_S81SL_XS_RDHOP
`endif
`endif
`ifndef OT_S81SL_XS4_RHOP
`define OT_S81SL_XS4_RHOP 0
`endif
`ifndef OT_S81SL_XS4_PHOP
`define OT_S81SL_XS4_PHOP 0
`endif
`ifdef OT_S81SL_XS4_NARROW
`ifdef OT_S81SL_XS4_RDQ
`define OT_S81SL_XS4_NARROW_BAD
`endif
`ifdef OT_S81SL_XS4_WREG
`define OT_S81SL_XS4_NARROW_BAD
`endif
`endif
`ifdef OT_S81SL_XS_XBPIPE
// One stage as its own kept module: opt_merge folds flops with equal inputs even under (* keep *), and the read address
// and enable of a macro column are the same in all three source banks (one stage would then drive three far macros).
(* keep_hierarchy *)
module ot_s81sl_xs4_stage #(parameter integer W = 1) (input wire clk, input wire [W-1:0] d, output reg [W-1:0] q);
    always @(posedge clk) q <= d;
endmodule
`endif
// N plain pipeline flops (N = 0: a wire).  Reset-free: carries payload and macro-port bits only.
module ot_s81sl_xs4_hop #(parameter integer W = 1, parameter integer N = 0) (
    input  wire         clk,
    input  wire [W-1:0] d,
    output wire [W-1:0] q
);
    // one named register per stage (a reg array would be inferred as a memory and lose the keep)
    wire [W-1:0] c [0:N];
    assign c[0] = d;
    genvar i;
    generate for (i = 0; i < N; i = i + 1) begin : g_st
`ifdef OT_S81SL_XS_XBPIPE
        ot_s81sl_xs4_stage #(.W(W)) u_r (.clk(clk), .d(c[i]), .q(c[i+1]));
`else
        (* keep = "true" *) reg [W-1:0] r;
        always @(posedge clk) r <= c[i];
        assign c[i+1] = r;
`endif
    end endgenerate
    assign q = c[N];
endmodule

// ===================================================================================================================== reset
// rst_n port drives 2 flops.  e: 4 early regions (release R+3 = main's ot_rst_relay edge: the capture valids, which
// stand one edge before main's pin flops); l2: 54 regions (R+4 = main + 1); k4: 39 controller regions (R+7 = main's
// ctl R+6 + 1).  Assert is clocked (2 edges, chain +4).
(* keep_hierarchy *)
module ot_s81sl_xs4_rst (
    input  wire        clk,
    input  wire        rst_n_in,
    output wire [3:0]  rst_e,
    output wire [53:0] rst_l,
    output wire [38:0] rst_k,
    output wire [23:0] rst_x    // XG5: extra controller hold-enable leaves (same release edge as rst_k)
);
    (* keep = "true", dont_touch = "true" *) reg s0, s1;
    always @(posedge clk or negedge rst_n_in)
        if (!rst_n_in) begin s0 <= 1'b0; s1 <= 1'b0; end
        else begin s0 <= 1'b1; s1 <= s0; end
    (* keep = "true", dont_touch = "true" *) reg [3:0]  e1;
    (* keep = "true", dont_touch = "true" *) reg [7:0]  l1;
    (* keep = "true", dont_touch = "true" *) reg [53:0] l2;
    (* keep = "true", dont_touch = "true" *) reg [7:0]  c1;
    (* keep = "true", dont_touch = "true" *) reg [38:0] k1, k2, k3, k4;
    (* keep = "true", dont_touch = "true" *) reg [23:0] x1, x2, x3, x4;
    integer k;
    always @(posedge clk) begin
        e1 <= {4{s1}};
        l1 <= {8{s1}};
        for (k = 0; k < 54; k = k + 1) l2[k] <= l1[k / 7];
        c1 <= {8{s1}};
        for (k = 0; k < 39; k = k + 1) k1[k] <= c1[k / 5];
        k2 <= k1;
        k3 <= k2;
        k4 <= k3;
        for (k = 0; k < 24; k = k + 1) x1[k] <= c1[k / 3];
        x2 <= x1; x3 <= x2; x4 <= x3;
    end
    assign rst_e = e1;
    assign rst_l = l2;
    assign rst_k = k4;
    assign rst_x = x4;
endmodule

// ===================================================================================================================== XG5 kept helpers
// (listed in the kit's synth_keep_modules; non-parameterised so the keep matches the mapped name)
// arrival-table line predecode: line x = 96 p + beat (beat = k[7:1] < 96) == hi[x / 16] && lo[x % 16]
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_pdec (input wire p, input wire [6:0] k, output wire [11:0] hi, output wire [15:0] lo);
    genvar j;
    generate for (j = 0; j < 12; j = j + 1) begin : g_hi
        assign hi[j] = (p == (j >= 6)) && k[6:4] == 3'(j % 6);
    end
    for (j = 0; j < 16; j = j + 1) begin : g_lo
        assign lo[j] = k[3:0] == 4'(j);
    end endgenerate
endmodule
// S81-FIX2/XG: BF arrival-line one-hot (80 = parity x 40 units) through a kept 2-level predecode, one instance per lookup
// copy (the shared AND3 decode of par / bu mapped to 72 loads in the xgt_xo census)
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_bdec (input wire [8:0] h, output wire [79:0] ln);
    // Keep each lookup copy's parity/subtract cone local: a shared par root
    // reached 33 mapped loads through the two copy predecoders. No new edge.
    wire par = h >= 9'd48;
    wire [5:0] bu = 6'(h - (par ? 9'd48 : 9'd0));
    wire [9:0] hi; wire [7:0] lo;
    genvar j;
    generate for (j = 0; j < 10; j = j + 1) begin : g_hi
        assign hi[j] = (par == (j >= 5)) && bu[5:3] == 3'(j % 5);
    end
    for (j = 0; j < 8; j = j + 1) begin : g_lo
        assign lo[j] = bu[2:0] == 3'(j);
    end
    for (j = 0; j < 80; j = j + 1) begin : g_ln
        assign ln[j] = hi[(j / 40) * 5 + (j % 40) / 8] && lo[(j % 40) % 8];
    end endgenerate
endmodule
// XS4-POR: BF arrival-table lookup partial of ONE table group, for the 8 lookup copies (kept: the logic stays with its table flops).
// ln[8 copy + 4 p + i] = the copy's line of unit bu = 4 group + i, parity p; v<p> / s<p> = the group's valid / source bits of parity p.
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_bfpart (input wire [63:0] ln, input wire [7:0] v0, input wire [7:0] v1,
    input wire [15:0] s0, input wire [15:0] s1, output reg [7:0] vl, output reg [7:0] vh, output reg [15:0] sl, output reg [15:0] sh);
    integer c, i;
    always @* begin
        vl = 8'd0; vh = 8'd0; sl = 16'd0; sh = 16'd0;
        for (c = 0; c < 8; c = c + 1)
            for (i = 0; i < 4; i = i + 1) begin
                if (ln[8*c + i]) begin
                    vl[c] = vl[c] | v0[2*i];                  vh[c] = vh[c] | v0[2*i + 1];
                    sl[2*c +: 2] = sl[2*c +: 2] | s0[4*i +: 2]; sh[2*c +: 2] = sh[2*c +: 2] | s0[4*i + 2 +: 2];
                end
                if (ln[8*c + 4 + i]) begin
                    vl[c] = vl[c] | v1[2*i];                  vh[c] = vh[c] | v1[2*i + 1];
                    sl[2*c +: 2] = sl[2*c +: 2] | s1[4*i +: 2]; sh[2*c +: 2] = sh[2*c +: 2] | s1[4*i + 2 +: 2];
                end
            end
    end
endmodule
// XS4-POR: q arrival-table lookup partial of ONE table group, for the 4 lookup copies.
// ln[16 copy + 8 p + i] = the copy's line of beat 8 group + i, parity p.
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_qpart (input wire [63:0] ln, input wire [7:0] v0, input wire [7:0] v1,
    input wire [15:0] s0, input wire [15:0] s1, output reg [3:0] v, output reg [7:0] s);
    integer c, i;
    always @* begin
        v = 4'd0; s = 8'd0;
        for (c = 0; c < 4; c = c + 1)
            for (i = 0; i < 8; i = i + 1) begin
                if (ln[16*c + i])     begin v[c] = v[c] | v0[i]; s[2*c +: 2] = s[2*c +: 2] | s0[2*i +: 2]; end
                if (ln[16*c + 8 + i]) begin v[c] = v[c] | v1[i]; s[2*c +: 2] = s[2*c +: 2] | s1[2*i +: 2]; end
            end
    end
endmodule
// calendar reader due term (one instance per consumer group: same function, own gates)
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_due (input wire act, input wire cnz, input wire [23:0] t, input wire [23:0] age, output wire due);
    assign due = act && cnz && t == age;
endmodule
// calendar reader prime-refusal terms (XG5d; the shared bad mapped to 36 loads): the range check on the captured
// base / length is computed ONCE (ot_s81sl_xs4_rng, its 13-b add + compares stay single so the base_p / len_p pin flops
// keep their load count) and the cheap state OR is replicated per pok consumer group (ot_s81sl_xs4_bad)
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_rng (input wire [11:0] base, input wire [12:0] len, output wire rbad);
    assign rbad = len == 13'd0 || len > 13'd4096 || {1'b0, base} + len > 13'd4096;
endmodule
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_bad (input wire active, input wire priming, input wire [2:0] fv,
                                                  input wire rbad, output wire bad);
    assign bad = active || priming || fv != 3'd0 || rbad;
endmodule
// calendar reader fetch term (one instance per consumer group)
(* keep_hierarchy = 1 *) module ot_s81sl_xs4_fetch (input wire priming, input wire due5, input wire [12:0] fi, input wire [12:0] nrows,
                                                    output wire fetch);
    assign fetch = (priming && fi < nrows && fi < 13'd4) || (due5 && fi < nrows);
endmodule

// ===================================================================================================================== calendar
// native copy of ot_s81_pq_calendar_reader #(.ACTION_BITS(75), .PINREG(1)): same rows, same edges, same faults.
// rg[16:0] regional resets (release = main reader's rst_i + 1 edge).
module ot_s81sl_xs4_cal (
    input  wire        ck,
    input  wire [16:0] rg,
    input  wire        prime,
    input  wire        stage_start,
    input  wire [11:0] base,
    input  wire [12:0] length,
    output reg  [11:0] rom_addr,
    input  wire [71:0] rom_action,
    input  wire [71:0] rom_time,
    output wire [74:0] action,
    output wire        active,
    output reg         primed,
    output reg         fault,
    output reg         last_v      // 1 in the cycle after the last row is issued (END, or the count ran out): action is out, active is low
);
    localparam integer AB = 75, EB = 72;
    // ---- pin capture (PINREG): prime / stage_start kept copies, payload one flop
    (* keep = "true" *) reg [5:0] pq;   // XG5c: 6 copies (pok[2] base_q / pok[4] nrows / pok[5] consume_index; was 36 mapped loads)
    (* keep = "true" *) reg [6:0] sq;
    always @(posedge ck or negedge rg[0])
        if (!rg[0]) begin pq <= 6'd0; sq <= 7'd0; end
        else begin pq <= {6{prime}}; sq <= {7{stage_start}}; end
    reg [11:0] base_p; reg [12:0] len_p; reg [71:0] ra_p, rt_p;
    always @(posedge ck) begin base_p <= base; len_p <= length; ra_p <= rom_action; rt_p <= rom_time; end
    wire [143:0] rin = {rt_p, ra_p};
    // ---- shared state
    reg [12:0] nrows, fetch_index, consume_index; reg [11:0] base_q;
    reg [2:0]  fetch_valid; reg priming; reg [2:0] count; reg [1:0] wp; reg [23:0] last_ts;
    // ---- rows (4 x 99 b used: action 75, timestamp 24) with registered one-hot write enables (4 x 25-b copies)
    wire [98:0] row [0:3];
    (* keep = "true" *) reg [35:0] weq;   // [9 e + chunk]  XG5: 9 x 11-b chunks per row (was 4 x 25 b -> 48-50 mapped loads)
    genvar ge, gk;
    generate for (ge = 0; ge < 4; ge = ge + 1) begin : g_row
        reg [98:0] r;
        integer c;
        always @(posedge ck)
            for (c = 0; c < 9; c = c + 1) if (weq[9*ge + c]) r[11*c +: 11] <= rin[11*c +: 11];
        assign row[ge] = r;
    end endgenerate
    // ---- replicated due copies k = 0..5: own ts/END pointer (rpt), action pointer (rpa, k < 4), age, active
    wire [5:0] due, endm, actw;
    wire [23:0] tsm [0:5], agew [0:5];
    wire cons_last = consume_index + 13'd1 == nrows;
    wire cnz = count != 3'd0;
    // XG5d: bad from six kept term instances (the single shared term mapped to 36 loads > 32):
    //   bad_r0 / bad_r1 -> pok[0] / pok[1] (rpt / rpa reloads of copies 0-2 / 3-5), bad_b -> pok[2] (base_q 12 b), bad_n -> pok[4] (nrows 13 b),
    //   bad_c -> pok[5] (consume_index 13 b), bad -> pok[3] / pq[3] control (fetch_index, wp, fault, count, priming, primed)
    wire bad, bad_r0, bad_r1, bad_b, bad_n, bad_c, rbad;
    ot_s81sl_xs4_rng u_rng (.base(base_p), .len(len_p), .rbad(rbad));
    ot_s81sl_xs4_bad u_bad   (.active(active), .priming(priming), .fv(fetch_valid), .rbad(rbad), .bad(bad));
    ot_s81sl_xs4_bad u_bad_r0 (.active(active), .priming(priming), .fv(fetch_valid), .rbad(rbad), .bad(bad_r0));
    ot_s81sl_xs4_bad u_bad_r1 (.active(active), .priming(priming), .fv(fetch_valid), .rbad(rbad), .bad(bad_r1));
    ot_s81sl_xs4_bad u_bad_b (.active(active), .priming(priming), .fv(fetch_valid), .rbad(rbad), .bad(bad_b));
    ot_s81sl_xs4_bad u_bad_n (.active(active), .priming(priming), .fv(fetch_valid), .rbad(rbad), .bad(bad_n));
    ot_s81sl_xs4_bad u_bad_c (.active(active), .priming(priming), .fv(fetch_valid), .rbad(rbad), .bad(bad_c));
    wire [5:0] pok = pq & {!bad_c, !bad_n, !bad, !bad_b, !bad_r1, !bad_r0};
    wire [74:0] act_nx;
    generate for (gk = 0; gk < 6; gk = gk + 1) begin : g_due
        (* keep = "true" *) reg [3:0] rpt;
        (* keep = "true" *) reg [3:0] rpa;   // action pointer (used by k < 4)
        (* keep = "true" *) reg [23:0] age;
        (* keep = "true" *) reg act;
        (* keep = "true" *) reg act_g;   // S81-FIX2/XG: kept copy of act for the 24-b age update (act mapped 39 loads)
        wire pk = gk < 3 ? pok[0] : pok[1];
        reg [23:0] t; reg en;
        integer e;
        always @* begin
            t = 24'd0; en = 1'b0;
            for (e = 0; e < 4; e = e + 1) if (rpt[e]) begin t = t | row[e][98:75]; en = en | row[e][EB]; end
        end
        assign tsm[gk] = t; assign endm[gk] = en; assign agew[gk] = age; assign actw[gk] = act;
        // XG5: due from a kept term instance; the action-chunk copy (k < 4) takes its own instance below
        ot_s81sl_xs4_due u_due (.act(act), .cnz(cnz), .t(t), .age(age), .due(due[gk]));
        always @(posedge ck or negedge rg[5 + gk]) begin
            if (!rg[5 + gk]) begin age <= 24'd0; act <= 1'b0; act_g <= 1'b0; end
            else begin
                age <= act_g ? age + 24'd1 : (sq[gk] ? 24'd0 : age);
                act <= (due[gk] && (en || cons_last)) ? 1'b0 : (sq[gk] ? 1'b1 : act);
                act_g <= (due[gk] && (en || cons_last)) ? 1'b0 : (sq[gk] ? 1'b1 : act);
            end
        end
        always @(posedge ck or negedge rg[11 + gk / 3]) begin
            if (!rg[11 + gk / 3]) begin rpt <= 4'b0001; rpa <= 4'b0001; end
            else begin
                rpt <= due[gk] ? {rpt[2:0], rpt[3]} : (pk ? 4'b0001 : rpt);
                if (gk < 4) rpa <= due[gk] ? {rpa[2:0], rpa[3]} : (pk ? 4'b0001 : rpa);
            end
        end
        // action chunks (k < 4): action <= due ? rows[rp] : 0
        if (gk < 4) begin : g_ach
            localparam integer LO = 19 * gk, HI = (gk == 3) ? 74 : 19 * gk + 18;
            reg [HI-LO:0] a, am;
            integer ea;
            always @* begin
                am = '0;
                for (ea = 0; ea < 4; ea = ea + 1) if (rpa[ea]) am = am | row[ea][HI:LO];
            end
            wire due_a;
            ot_s81sl_xs4_due u_due_a (.act(act), .cnz(cnz), .t(t), .age(age), .due(due_a));
            always @(posedge ck or negedge rg[13 + gk])
                if (!rg[13 + gk]) a <= '0; else a <= due_a ? am : '0;
            assign act_nx[HI:LO] = a;
        end
    end endgenerate
    assign action = act_nx;
    assign active = actw[5];
    // ---- shared next state (copy 5 = control, copy 4 = last timestamp)
    // XG5: the shared next-state copy of due[5] (consume / count / fetch / fault) from its own kept term instance
    wire due5;
    ot_s81sl_xs4_due u_due5 (.act(actw[5]), .cnz(cnz), .t(tsm[5]), .age(agew[5]), .due(due5));
    // XG5: fetch from two kept term instances (ROM address side / index + valid side; one term mapped to 46 loads)
    // XG5c: consume_index and last_ts (2 x 12 b) take their own kept due instances (due5 mapped 37, due[4] 57 loads)
    wire due5c, due4l0, due4l1;
    // timing 12-28: cal_v used (|action), 75 bits from four placed-apart chunks in front of cv_q.  The OR only matters in the
    // cycle after the last row (before that active is high), so a flop beside the action flops says the same.
    wire due_l;
    ot_s81sl_xs4_due u_due_l (.act(actw[5]), .cnz(cnz), .t(tsm[5]), .age(agew[5]), .due(due_l));
    always @(posedge ck or negedge rg[16])
        if (!rg[16]) last_v <= 1'b0; else last_v <= due_l && (endm[5] || cons_last);
    ot_s81sl_xs4_due u_due5c (.act(actw[5]), .cnz(cnz), .t(tsm[5]), .age(agew[5]), .due(due5c));
    ot_s81sl_xs4_due u_due4l0 (.act(actw[4]), .cnz(cnz), .t(tsm[4]), .age(agew[4]), .due(due4l0));
    ot_s81sl_xs4_due u_due4l1 (.act(actw[4]), .cnz(cnz), .t(tsm[4]), .age(agew[4]), .due(due4l1));
    wire fetch, fetch_r;
    ot_s81sl_xs4_fetch u_fetch   (.priming(priming), .due5(due5), .fi(fetch_index), .nrows(nrows), .fetch(fetch));
    ot_s81sl_xs4_fetch u_fetch_r (.priming(priming), .due5(due5), .fi(fetch_index), .nrows(nrows), .fetch(fetch_r));
    wire push = fetch_valid[2];
    wire [1:0] wp_nx = push ? wp + 2'd1 : (pok[3] ? 2'd0 : wp);
    integer e2;
    always @(posedge ck) for (e2 = 0; e2 < 4; e2 = e2 + 1) weq[9*e2 +: 9] <= {9{fetch_valid[1] && wp_nx == 2'(e2)}};
    reg [12:0] read_a;
    always @(posedge ck or negedge rg[1]) begin
        if (!rg[1]) begin rom_addr <= 12'd0; base_q <= 12'd0; end
        else begin
            if (pok[2]) base_q <= base_p;
            if (fetch_r) begin read_a = {1'b0, base_q} + fetch_index; rom_addr <= read_a[11:0]; end
        end
    end
    always @(posedge ck or negedge rg[2]) begin
        if (!rg[2]) begin nrows <= 13'd0; fetch_index <= 13'd0; end
        else begin
            if (pok[4]) nrows <= len_p;
            if (pok[3]) fetch_index <= 13'd0;
            if (fetch) fetch_index <= fetch_index + 13'd1;
        end
    end
    always @(posedge ck or negedge rg[3]) begin
        if (!rg[3]) consume_index <= 13'd0;
        else begin
            if (pok[5]) consume_index <= 13'd0;
            if (due5c) consume_index <= consume_index + 13'd1;
        end
    end
    always @(posedge ck or negedge rg[4]) begin
        if (!rg[4]) last_ts <= 24'd0;
        else begin
            last_ts[11:0]  <= due4l0 ? tsm[4][11:0]  : (sq[6] ? 12'd0 : last_ts[11:0]);
            last_ts[23:12] <= due4l1 ? tsm[4][23:12] : (sq[6] ? 12'd0 : last_ts[23:12]);
        end
    end
    always @(posedge ck or negedge rg[0]) begin
        if (!rg[0]) begin
            primed <= 1'b0; fault <= 1'b0; priming <= 1'b0; wp <= 2'd0; count <= 3'd0; fetch_valid <= 3'd0;
        end else begin
            fetch_valid <= {fetch_valid[1:0], fetch};
            if (pq[3]) begin
                if (bad) fault <= 1'b1;
                else begin count <= 3'd0; priming <= 1'b1; primed <= 1'b0; end
            end
            wp <= wp_nx;
            if (push) begin
                if (count == 3'd4 && !due5) fault <= 1'b1;
                if (rin[143:99] != 45'd0 || rin[74:73] != 2'd0) fault <= 1'b1;
                if (priming && {10'd0, count} + 13'd1 == (nrows < 13'd4 ? nrows : 13'd4)) begin priming <= 1'b0; primed <= 1'b1; end
            end
            if (push || due5) count <= count + 3'(push) - 3'(due5);
            if (sq[5] && (!primed || active || pq[3])) fault <= 1'b1;
            if (active) begin
                if (agew[5] == 24'hffffff || count == 3'd0 || tsm[5] < agew[5]) fault <= 1'b1;
                if (due5) begin
                    if (consume_index != 13'd0 && tsm[5] <= last_ts) fault <= 1'b1;
                    if (endm[5]) begin primed <= 1'b0; if (!cons_last) fault <= 1'b1; end
                    else if (cons_last) begin primed <= 1'b0; fault <= 1'b1; end
                end
            end
        end
    end
endmodule

// ===================================================================================================================== ctl
// native copy of ot_s81sl_xs_ctl (same registers, same edges).  Differences, all value-preserving:
//   - reset: rc (reset-value flops), rh (payload that holds while main's rst_c is low = enable by region), rb (bc);
//   - action = ca_q (main gates it by cv_q; in the x streamer calendar_v == 0 implies calendar_action == 0);
//   - config tag one-hot captured beside ca_q; stream head copies for the x streamer read side; bv copies.
module ot_s81sl_xs4_ctl (
    input  wire          clk,
    input  wire [3:0]    rc,
    input  wire [31:0]   rh,       // S81-TYPES-7-LEC J3: payload no longer uses the hold leaves (kept for the port map)
    input  wire [2:0]    rb,
    input  wire [23:0]   rx,       // XG5: second hold-enable leaves (wide payload split to <= 16 bits per enable copy)
    input  wire          calendar_v,
    input  wire [74:0]   calendar_action,
    input  wire          go,
    input  wire [9:0]    i_ph,
    input  wire [2:0]    i_np,
    input  wire          rom_gobf,
    input  wire [47:0]   rom_sq,
    // stream head copies: q k = 0..4 {h_b0 16, h_b1 16, hw[13:12]} + q_consume; BF {h_hi 36, hw[7:1]} + b_consume
    output wire [169:0]  hq_o,
    output wire [4:0]    qc_o,
    output wire [42:0]   hb_o,
    output wire [42:7]   hbk_o,    // ELEM-XFV: kept same-edge copy of hb_q[42:7] for BF lookup copy 1 (native fanout <= 32)
    output wire          bc_o,
    output wire [609:0]  bc_hr_o,
    output wire [68:0]   bv_o,     // XG5: 69 copies (16 lane bits each; was 36 x 32 -> 64 mapped loads)
    output reg           fault
);
    localparam integer PHW = 10, SAW = 14, KMAX = 6144, NBLK = 192, BW = 1634;
    wire rst_c = rc[0];
    reg cv_q, go_q; reg [74:0] ca_q; reg [9:0] iph_q; reg [2:0] inp_q; reg [3:0] cfg_oh;
    always @(posedge clk) begin
        cv_q <= calendar_v; ca_q <= calendar_action; iph_q <= i_ph; inp_q <= i_np; go_q <= go;
        cfg_oh <= 4'b0001 << calendar_action[64:63];
    end
    reg [1:0] act_hi_q;
    always @(posedge clk) act_hi_q <= ca_q[74:73];
    wire [74:0] action = ca_q;
    wire [1:0]  accept_tag = action[1:0];
    wire [1:0]  launch_tag = action[67:66];
    reg sv [0:3], sr [0:3], si [0:3];
    reg [PHW-1:0] s_ph [0:3];
    reg [2:0]     s_np [0:3];
    reg           s_pw0 [0:3];
    reg           a_v, a_v2;
    reg [1:0]     a_tag, a_tag2;
    reg [PHW-1:0] a_ph;
    reg [2:0]     a_np;
    wire [3:0]    a_oh_d = go_q ? (4'b0001 << accept_tag) : 4'b0000;
    reg  [3:0]    a_oh;
    always @(posedge clk or negedge rb[0]) if (!rb[0]) a_oh <= 4'd0; else a_oh <= a_oh_d;
    always @(posedge clk) a_np <= inp_q;
    integer ka;
    always @(posedge clk)
        for (ka = 0; ka < 4; ka = ka + 1)
            if (a_oh[ka]) begin s_ph[ka] <= a_ph; s_np[ka] <= a_np; end
    reg phase0_pin, phase_pin_valid; reg [1:0] phase_pin_tag;
    always @(posedge clk) begin phase0_pin <= rom_gobf; phase_pin_tag <= a_tag2; end
    always @(posedge clk or negedge rc[1]) if (!rc[1]) phase_pin_valid <= 1'b0; else phase_pin_valid <= a_v2;
    reg           r0_v, r0_lp, r0_lo, r0_fam; reg [1:0] r0_tag; reg [2:0] r0_pos; reg [SAW-1:0] r0_a;
    reg           ra_v, ra_lp, ra_lo, ra_fam; reg [1:0] ra_tag; reg [2:0] ra_pos;
    reg           r1_v, r1_lp, r1_lo, r1_fam; reg [1:0] r1_tag; reg [2:0] r1_pos;
    reg [47:0]    r1_w;
    always @(posedge clk) r1_w <= rom_sq;
    wire          r1_spar = r1_tag[0] ^ r1_pos[0];
    wire [7:0]    r1_u  = r1_w[8:1];
    wire [2:0]    r1_b  = r1_w[11:9];
    wire [1:0]    r1_sv = r1_w[13:12];
    wire [7:0]    r1_g0 = r1_w[4] ? r1_w[15:8]  : 8'd0;
    wire [7:0]    r1_g1 = r1_w[5] ? r1_w[23:16] : 8'd0;
    wire [7:0]    r1_g2 = r1_w[6] ? r1_w[31:24] : 8'd0;
    wire [7:0]    r1_g3 = r1_w[7] ? r1_w[39:32] : 8'd0;
    wire [7:0]    r1_m01 = (r1_g1 > r1_g0) ? r1_g1 : r1_g0;
    wire [7:0]    r1_m23 = (r1_g3 > r1_g2) ? r1_g3 : r1_g2;
    wire [9:0]    r1_nq;
    ot_v41_inc #(.W(10)) u_nq (.a({r1_u[5:0], r1_sv[1], r1_b}), .inc(1'b1), .y(r1_nq), .co());
    wire [15:0] r1_blk0 = (r1_spar ? 16'(NBLK) : 16'd0) + {5'd0, r1_u, 1'b0, r1_b};
    wire [15:0] r1_blk1 = (r1_spar ? 16'(NBLK) : 16'd0) + {5'd0, r1_u, 1'b1, r1_b};
    reg           r2_v, r2_lp, r2_lo, r2_fam, r2_spar; reg [1:0] r2_tag; reg [2:0] r2_pos; reg [47:0] r2_w;
    reg [9:0]     r2_nq; reg [7:0] r2_m01, r2_m23; reg [15:0] r2_b0, r2_b1; reg [35:0] r2_hi;
    reg           r3_v, r3_lp, r3_lo, r3_fam, r3_spar; reg [1:0] r3_tag; reg [2:0] r3_pos; reg [47:0] r3_w;
    reg [9:0]     r3_nq; reg [7:0] r3_umax; reg [15:0] r3_b0, r3_b1; reg [35:0] r3_hi;
    wire [7:0]    r3_nb;
    ot_v41_inc #(.W(8)) u_nb (.a(r3_umax), .inc(1'b1), .y(r3_nb), .co());
    localparam integer EW = 48 + 15 + 4 + 2 + 3 + 16 + 16 + 36;
    wire [EW-1:0] r3_e = {r3_w, r3_fam ? {r3_nb, 7'd0} : {r3_nq, 5'd0}, r3_spar, r3_lp, r3_lo, r3_fam, r3_tag, r3_pos,
                          r3_b0, r3_b1, r3_hi};
    reg [EW-1:0] he; reg hv;
    wire [47:0] hw = he[EW-1 -: 48];
    wire        h_fam = he[EW-67];
    wire [2:0]  h_pos = he[EW-70 -: 3];
    // ---- stream head copies (x streamer read side), load every edge like he
    wire [33:0] hq_d = {r3_b0, r3_b1, r3_w[13:12]};
    wire [42:0] hb_d = {r3_hi, r3_w[7:1]};
    wire        qc_d = r3_v && r3_e[EW-48] && !r3_e[EW-67];
    wire        bc_d = r3_v && r3_e[EW-48] && r3_e[EW-67];
    genvar gq;
    generate for (gq = 0; gq < 5; gq = gq + 1) begin : g_hq
        (* keep = "true" *) reg [33:0] h;
        (* keep = "true" *) reg c;
        always @(posedge clk) begin
            h[16:0] <= hq_d[16:0];
            h[33:17] <= hq_d[33:17];
        end
        always @(posedge clk or negedge rc[3]) if (!rc[3]) c <= 1'b0; else c <= qc_d;
        assign hq_o[34*gq +: 34] = h;
        assign qc_o[gq] = c;
    end endgenerate
    (* keep = "true" *) reg [42:0] hb_q;
    (* keep = "true" *) reg [42:7] hb_q1;   // ELEM-XFV: same D/enable/edge as hb_q[42:7]; drives lookup copy 1 only
    always @(posedge clk) begin
        hb_q[10:0]  <= hb_d[10:0];
        hb_q[21:11] <= hb_d[21:11];
        hb_q[31:22] <= hb_d[31:22];
        hb_q[42:32] <= hb_d[42:32];
        hb_q1[10:7]  <= hb_d[10:7];
        hb_q1[21:11] <= hb_d[21:11];
        hb_q1[31:22] <= hb_d[31:22];
        hb_q1[42:32] <= hb_d[42:32];
    end
    (* keep = "true" *) reg bc_c;
    always @(posedge clk or negedge rc[3]) if (!rc[3]) bc_c <= 1'b0; else bc_c <= bc_d;
    assign hb_o = hb_q; assign hbk_o = hb_q1; assign bc_o = bc_c;
    reg qc_q, bc_q;
    always @(posedge clk or negedge rc[3])
        if (!rc[3]) begin qc_q <= 1'b0; bc_q <= 1'b0; end
        else begin qc_q <= qc_d; bc_q <= bc_d; end
    reg         p1_xs_v, p1_xb_v, p1_go, p1_gobf, p1_cfg;
    reg [7:0]   p1_p; reg [2:0] p1_b, p1_pos, p1_np; reg [1:0] p1_sv, p1_tag; reg [3:0] p1_bsv; reg [31:0] p1_u;
    reg [PHW-1:0] p1_ph;
    reg         bt_xs_v, bt_xb_v;
    reg [7:0]   bt_p; reg [2:0] bt_b; reg [1:0] bt_sv;
    wire [255:0] bt_q0 = '0, bt_q1 = '0;
    wire [9:0]   bt_e0 = '0, bt_e1 = '0;
    reg [3:0]   bt_bsv; reg [31:0] bt_u;
    reg         bt_go, bt_gobf, bt_cfg; reg [1:0] bt_tag; reg [2:0] bt_np, bt_pos; reg [PHW-1:0] bt_ph;
    always @(posedge clk) begin
        p1_p <= hw[8:1]; p1_b <= h_fam ? hw[3:1] : hw[11:9];
        p1_sv <= hw[13:12]; p1_pos <= h_pos;
        p1_bsv <= hw[7:4]; p1_u <= hw[39:8];
        bt_p <= p1_p; bt_b <= p1_b; bt_sv <= p1_sv; bt_pos <= p1_pos; bt_bsv <= p1_bsv; bt_u <= p1_u;
    end
    wire [BW-1025:0] bc_h = {bt_cfg, bt_ph, bt_np, bt_go, bt_gobf, bt_tag, bt_xs_v, bt_p, bt_b, bt_sv, bt_q0, bt_e0, bt_q1,
                             bt_e1, bt_pos, bt_pos, bt_xb_v, bt_b, bt_bsv, bt_u};
    localparam integer BRT = PHW + 9;
    reg  [BW-1025:0] bc_hd;
    reg  [BRT:0]     bc_hc;
    always @(posedge clk) bc_hd <= bc_h;
    always @(posedge clk or negedge rb[0])
        if (!rb[0]) bc_hc <= '0; else bc_hc <= {bc_h[BW-1025 -: BRT], bc_h[39]};
    reg  [BW-1025:0] bc_hr;
    always @* begin bc_hr = bc_hd; bc_hr[BW-1025 -: BRT] = bc_hc[BRT:1]; bc_hr[39] = bc_hc[0]; end
    assign bc_hr_o = bc_hr;
    // bv = bc_hr[39] | bc_hr[594] (lane f_bus[1063] | f_bus[1618]): 36 registered copies beside bc_hc, from 2 + 2
    // kept copies of bt_xb_v / bt_gobf
    (* keep = "true" *) reg [3:0] btx_c, btg_c;
    always @(posedge clk or negedge rc[2])
        if (!rc[2]) begin btx_c <= 4'd0; btg_c <= 4'd0; end
        else begin btx_c <= {4{p1_xb_v}}; btg_c <= {4{p1_gobf}}; end
    (* keep = "true" *) reg [68:0] bv_c;
    integer kb;
    always @(posedge clk or negedge rb[1])
        if (!rb[1]) bv_c[17:0] <= 18'd0; else for (kb = 0; kb < 18; kb = kb + 1) bv_c[kb] <= btx_c[0] | btg_c[0];
    always @(posedge clk or negedge rx[20])
        if (!rx[20]) bv_c[34:18] <= 17'd0; else for (kb = 18; kb < 35; kb = kb + 1) bv_c[kb] <= btx_c[1] | btg_c[1];
    always @(posedge clk or negedge rb[2])
        if (!rb[2]) bv_c[52:35] <= 18'd0; else for (kb = 35; kb < 53; kb = kb + 1) bv_c[kb] <= btx_c[2] | btg_c[2];
    always @(posedge clk or negedge rx[21])
        if (!rx[21]) bv_c[68:53] <= 16'd0; else for (kb = 53; kb < 69; kb = kb + 1) bv_c[kb] <= btx_c[3] | btg_c[3];
    assign bv_o = bv_c;
    // INCAP calendar-contract diagnosis
    reg [74:0] dg_act; reg dg_go, dg_calv; reg [3:0] dg_sv, dg_sr, dg_si;
    wire [1:0] dg_cfg = dg_act[64:63];
    integer kd, ks;
    always @(posedge clk) begin
        dg_act <= ca_q; dg_go <= go_q; dg_calv <= cv_q;
        for (kd = 0; kd < 4; kd = kd + 1) begin dg_sv[kd] <= sv[kd]; dg_sr[kd] <= sr[kd]; dg_si[kd] <= si[kd]; end
    end
    // reset-value state (main: async reset by rst_c)
    always @(posedge clk or negedge rc[0]) begin
        if (!rc[0]) begin
            fault <= 0; a_v <= 0; a_v2 <= 0; a_tag <= 0; a_tag2 <= 0; a_ph <= 0;
            r0_v <= 0; ra_v <= 0; r1_v <= 0; r2_v <= 0; r3_v <= 0; hv <= 0;
        end else begin
            if (|act_hi_q) fault <= 1;
            if ((dg_act[71:68] & (dg_act[71:68] - 4'd1)) != 0) fault <= 1;
            if (dg_go && dg_sv[dg_act[1:0]]) fault <= 1;
            if (dg_go && !dg_calv) fault <= 1;
            if (dg_act[62] && (!dg_sv[dg_cfg] || !dg_sr[dg_cfg])) fault <= 1;
            if (dg_act[65] && (!dg_sv[dg_act[67:66]] || !dg_sr[dg_act[67:66]] || !dg_si[dg_act[67:66]])) fault <= 1;
            a_v <= go_q; a_tag <= accept_tag; a_v2 <= a_v; a_tag2 <= a_tag;
            if (go_q) a_ph <= iph_q;
            r0_v <= action[39]; ra_v <= r0_v; r1_v <= ra_v; r2_v <= r1_v; r3_v <= r2_v; hv <= r3_v;
        end
    end
    reg [PHW-1:0] cfg_ph; reg [2:0] cfg_np;
    always @* begin
        cfg_ph = '0; cfg_np = '0;
        for (ks = 0; ks < 4; ks = ks + 1) if (cfg_oh[ks]) begin cfg_ph = cfg_ph | s_ph[ks]; cfg_np = cfg_np | s_np[ks]; end
    end
    always @(posedge clk or negedge rc[1]) begin
        if (!rc[1]) begin
            p1_xs_v <= 0; p1_xb_v <= 0; p1_go <= 0; p1_gobf <= 0; p1_cfg <= 0; p1_tag <= 0; p1_ph <= 0; p1_np <= 0;
        end else begin
            p1_cfg <= action[62]; p1_go <= action[65];
            if (action[62]) begin p1_ph <= cfg_ph; p1_np <= cfg_np; end
            if (action[65]) begin p1_gobf <= s_pw0[launch_tag]; p1_tag <= launch_tag; end
            p1_xs_v <= hv && hw[0] && !h_fam; p1_xb_v <= hv && hw[0] && h_fam;
        end
    end
    always @(posedge clk or negedge rc[2]) begin
        if (!rc[2]) begin
            bt_xs_v <= 0; bt_xb_v <= 0; bt_go <= 0; bt_gobf <= 0; bt_cfg <= 0; bt_tag <= 0; bt_ph <= 0; bt_np <= 0;
        end else begin
            bt_xs_v <= p1_xs_v; bt_xb_v <= p1_xb_v;
            bt_go <= p1_go; bt_gobf <= p1_gobf; bt_cfg <= p1_cfg; bt_tag <= p1_tag; bt_ph <= p1_ph; bt_np <= p1_np;
        end
    end
    always @(posedge clk or negedge rc[3]) begin
        if (!rc[3]) begin
            for (ks = 0; ks < 4; ks = ks + 1) begin sv[ks] <= 0; sr[ks] <= 0; si[ks] <= 0; end
        end else begin
            if (go_q) begin sv[accept_tag] <= 1; sr[accept_tag] <= 0; si[accept_tag] <= 0; end
            if (phase_pin_valid) sr[phase_pin_tag] <= 1;
            for (ks = 0; ks < 4; ks = ks + 1)
                if (action[68 + ks]) begin sv[ks] <= 0; sr[ks] <= 0; si[ks] <= 0; end
            if (action[62]) for (ks = 0; ks < 4; ks = ks + 1) if (cfg_oh[ks]) si[ks] <= 1;
        end
    end
    // payload: loads every edge, also while main's rst_c is low (S81-TYPES-7-LEC J3, same as ot_s81sl_xs_ctl b28dc6669c0).
    // Holding it under the rh/rx reset enables left no-reset bits that are constant only after the first load
    // (blk0[3]=0, blk[15:13]=0): synthesis folds them but no reset window proves them (KEEP FAIL / NOT EQUIVALENT).
    // Every consumer is qualified by the reset valid chain, so values seen outside reset are unchanged.
    always @(posedge clk) begin
        begin
            r0_a <= action[53:40]; r0_tag <= action[55:54]; r0_pos <= action[58:56];
            r0_fam <= action[59]; r0_lp <= action[60]; r0_lo <= action[61];
        end
        begin
            ra_tag <= r0_tag; ra_pos <= r0_pos; ra_fam <= r0_fam; ra_lp <= r0_lp; ra_lo <= r0_lo;
            r1_tag <= ra_tag; r1_pos <= ra_pos; r1_fam <= ra_fam; r1_lp <= ra_lp; r1_lo <= ra_lo;
            if (phase_pin_valid) s_pw0[phase_pin_tag] <= phase0_pin;
        end
        r2_w[11:0] <= r1_w[11:0];
        r2_w[23:12] <= r1_w[23:12];
        r2_w[35:24] <= r1_w[35:24];
        r2_w[47:36] <= r1_w[47:36];
        begin
            r2_tag <= r1_tag; r2_pos <= r1_pos; r2_fam <= r1_fam; r2_lp <= r1_lp; r2_lo <= r1_lo;
            r2_spar <= r1_spar; r2_nq <= r1_nq;
        end
        r2_m01 <= r1_m01;
        r2_m23 <= r1_m23;
        r2_b0 <= r1_blk0;
        r2_b1 <= r1_blk1;
        r2_hi[8:0]   <= (r1_spar ? 9'(KMAX/128) : 9'd0) + {1'b0, r1_w[15:8]};
        r2_hi[17:9]  <= (r1_spar ? 9'(KMAX/128) : 9'd0) + {1'b0, r1_w[23:16]};
        r2_hi[26:18] <= (r1_spar ? 9'(KMAX/128) : 9'd0) + {1'b0, r1_w[31:24]};
        r2_hi[35:27] <= (r1_spar ? 9'(KMAX/128) : 9'd0) + {1'b0, r1_w[39:32]};
        r3_w[11:0] <= r2_w[11:0];
        r3_w[23:12] <= r2_w[23:12];
        r3_w[35:24] <= r2_w[35:24];
        r3_w[47:36] <= r2_w[47:36];
        begin
            r3_tag <= r2_tag; r3_pos <= r2_pos; r3_fam <= r2_fam; r3_lp <= r2_lp; r3_lo <= r2_lo;
            r3_spar <= r2_spar; r3_nq <= r2_nq;
        end
        r3_umax <= r2_m23 > r2_m01 ? r2_m23 : r2_m01;
        r3_b0 <= r2_b0;
        r3_b1 <= r2_b1;
        r3_hi[8:0]   <= r2_hi[8:0];
        r3_hi[17:9]  <= r2_hi[17:9];
        r3_hi[26:18] <= r2_hi[26:18];
        r3_hi[35:27] <= r2_hi[35:27];
        he[EW-1 -: 12]  <= r3_e[EW-1 -: 12];
        he[EW-13 -: 12] <= r3_e[EW-13 -: 12];
        he[12:0] <= r3_e[12:0];
        for (kd = 0; kd < 7; kd = kd + 1)
            he[13 + 13*kd +: 13] <= r3_e[13 + 13*kd +: 13];   // [103:13]
        he[EW-25:104] <= r3_e[EW-25:104];                           // [115:104]
    end
endmodule

`ifdef OT_S81SL_XS4_BANKS
`ifdef OT_S81SL_XS4_NARROW
`define OT_S81SL_XS4_BANKS_BAD
`endif
`ifdef OT_S81SL_XS4_WREG
`define OT_S81SL_XS4_BANKS_BAD
`endif
// ===================================================================================================================== bank
// One gather source / x-buffer bank (BANKS).  Every flop is a flop of the undivided form, moved here.
(* keep_hierarchy *)
module ot_s81sl_xs4_bank #(parameter integer BANK = 0) (
    input  wire          clk,
    input  wire          rst_e,      // early reset of this source's capture valids
    input  wire [1:0]    rst_w,      // rst_l[29:28]: write-leaf parity replicas
    input  wire          rst_x,      // rst_l[30]: exponent write parity
    input  wire          g_v,
    input  wire          g_fam,
    input  wire [6:0]    g_idx,
    input  wire [1023:0] g_d,
    input  wire [7:0]    o_gw, o_gwf, o_gwp,      // window-open copies from the issuer
    input  wire [7:0]    mr_e,                    // read command, common to the three banks
    input  wire [55:0]   mr_a,
    input  wire          er0ce, er1ce,
    input  wire [6:0]    er0a, er1a,
    input  wire [31:0]   ql0, ql1,                // this bank's read-mux lines: [4 j + b]
    input  wire [1:0]    es0, es1,                // [h]
    input  wire [255:0]  bln,                     // [64 k + 8 j + m]
    output reg  [255:0]  hq0, hq1,                // stage-3 partials (0 where this bank is not the source)
    output reg  [9:0]    he0, he1,
    output reg  [1023:0] bt_d
);
`ifdef OT_S81SL_XS4_BANKS_BAD
    OT_S81SL_XS4_BANKS_excludes_NARROW_and_WREG u_bad_define ();
`endif
    localparam integer NG = 8;
`ifdef OT_S81SL_XS4_RDQ
    localparam integer PHOP = `OT_S81SL_XS4_PHOP, RHOP = `OT_S81SL_XS4_RHOP;
`else
    localparam integer PHOP = 0, RHOP = 0;
`endif
`ifdef OT_S81SL_XS4_MUT_PHOP
    localparam integer PHOP_R = PHOP - 1;
`else
    localparam integer PHOP_R = PHOP;
`endif
    genvar gm, gj, gb, gc;
    // ---- capture: copies 0-7 = write leaf of macro c, copy 8 = exponent write leaf
    wire ga_v [0:8]; wire ga_f [0:8]; wire [6:0] ga_g [0:8];
    generate for (gc = 0; gc < 9; gc = gc + 1) begin : g_cc
        (* keep = "true" *) reg v;
        (* keep = "true" *) reg f;
        (* keep = "true" *) reg [6:0] g;
        always @(posedge clk or negedge rst_e) if (!rst_e) v <= 1'b0; else v <= g_v;
        always @(posedge clk) begin f <= g_fam; g <= g_idx; end
        assign ga_v[gc] = v; assign ga_f[gc] = f; assign ga_g[gc] = g;
    end endgenerate
    reg [1023:0] gd_a, gd_b;
    always @(posedge clk) begin gd_a <= g_d; gd_b <= gd_a; end
    wire [1023:0] d = gd_b;
    // ---- write leaves and data macros
    wire [255:0] mrd [0:7];
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_mac
        localparam [2:0] M = gm;
        wire v = ga_v[gm], f = ga_f[gm]; wire [6:0] g = ga_g[gm];
        wire gwx = o_gw[(3*BANK + gm) % NG], gwf = o_gwf[(3*BANK + gm) % NG], gwp = o_gwp[(3*BANK + gm) % NG];
        (* keep = "true" *) reg wq, wb;
        wire wq_nx = (gwx && !gwf) ? gwp : wq, wb_nx = (gwx && gwf) ? gwp : wb;
        always @(posedge clk or negedge rst_w[(8 * BANK + gm) / 12])
            if (!rst_w[(8 * BANK + gm) / 12]) begin wq <= 1'b0; wb <= 1'b0; end else begin wq <= wq_nx; wb <= wb_nx; end
        reg we; reg [6:0] wa;
        always @(posedge clk) begin
            we <= v && (f || (g[2] == M[2] && g[0] == M[0]));
            wa <= f ? {wb_nx, g[6:1]} : {wq_nx, 6'd40 + {1'b0, g[6:3], g[1]}};
        end
        (* keep = "true" *) reg [3:0] mlo, mhi;
        (* keep = "true" *) reg [7:0] qm;
        always @(posedge clk) begin mlo <= {4{!f || !g[0]}}; mhi <= {4{!f || g[0]}}; qm <= {8{!f}}; end
        wire [7:0] rsel [0:7];
        for (gb = 0; gb < 8; gb = gb + 1) begin : g_r
            (* keep = "true" *) reg [7:0] r;
`ifdef OT_S81SL_XS4_MUT_WCOPY
            wire [2:0] bx = (BANK == 1 && gm == 3) ? 3'(M - g[3:1] + 3'd1) : 3'(M - g[3:1]);
            always @(posedge clk) begin r <= {8{f && 3'(M - g[3:1]) == 3'(gb)}}; r[5] <= f && bx == 3'(gb); end
`else
            always @(posedge clk) r <= {8{f && 3'(M - g[3:1]) == 3'(gb)}};
`endif
            assign rsel[gb] = r;
        end
        reg [255:0] wd;
        integer k, b;
        always @* begin
            for (k = 0; k < 256; k = k + 16) begin
                wd[k +: 16] = {16{qm[k / 32]}} & (M[1] ? d[266 + k +: 16] : d[k +: 16]);
                for (b = 0; b < 8; b = b + 1)
                    wd[k +: 16] = wd[k +: 16] | ({16{rsel[b][k / 32]}} & d[16 * (8 * ((k % 128) / 16) + b) +: 16]);
            end
        end
        wire [255:0] wm;
        for (gj = 0; gj < 8; gj = gj + 1) begin : g_mk
            assign wm[32*gj +: 32] = {32{gj < 4 ? mlo[gj] : mhi[gj - 4]}};
        end
        wire p_re, p_we; wire [6:0] p_ra, p_wa; wire [255:0] p_wd, p_wm;
        ot_s81sl_xs4_hop #(.W(8), .N(PHOP_R)) u_hr (.clk(clk), .d({mr_e[gm], mr_a[7*gm +: 7]}), .q({p_re, p_ra}));
`ifdef OT_S81SL_XS_XBPIPE
        wire [7:0] h_m, p_m;
        for (gj = 0; gj < 8; gj = gj + 1) begin : g_hm
            assign h_m[gj] = wm[32*gj]; assign p_wm[32*gj +: 32] = {32{p_m[gj]}};
        end
        ot_s81sl_xs4_hop #(.W(272), .N(PHOP)) u_hw (.clk(clk), .d({we, wa, wd, h_m}), .q({p_we, p_wa, p_wd, p_m}));
`else
        ot_s81sl_xs4_hop #(.W(520), .N(PHOP)) u_hw (.clk(clk), .d({we, wa, wd, wm}), .q({p_we, p_wa, p_wd, p_wm}));
`endif
        wire [255:0] rd;
        ot_sram_1r1w_128x256_m1_r2c2 u_mem (
            .clk(clk), .r_ce_in(p_re), .r_addr_in(p_ra), .rd_out(rd),
            .w_ce_in(p_we), .w_addr_in(p_wa), .wd_in(p_wd), .w_mask_in(p_wm),
            .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(16'b0));
`ifdef OT_S81SL_XS4_RDQ
        (* keep = "true" *) reg [255:0] l;
        (* keep = "true" *) reg [255:0] h;
        always @(posedge clk) begin l <= rd; h <= l; end
        ot_s81sl_xs4_hop #(.W(256), .N(RHOP)) u_rh (.clk(clk), .d(h), .q(mrd[gm]));
`else
        assign mrd[gm] = rd;
`endif
    end endgenerate
    // ---- exponent write leaf (copy 8) and exponent macros
    wire ev = ga_v[8], ef = ga_f[8]; wire [6:0] eg = ga_g[8];
    wire egwx = o_gw[(5 + BANK) % NG], egwf = o_gwf[(5 + BANK) % NG], egwp = o_gwp[(5 + BANK) % NG];
    (* keep = "true" *) reg ewq;
    wire ewq_nx = (egwx && !egwf) ? egwp : ewq;
    always @(posedge clk or negedge rst_x) if (!rst_x) ewq <= 1'b0; else ewq <= ewq_nx;
    reg [1:0] ew; reg [6:0] ea;
    always @(posedge clk) begin
        ew <= {ev && !ef && eg < 7'd96 && eg[2], ev && !ef && eg < 7'd96 && !eg[2]};
        ea <= {ewq_nx, eg[6:3], eg[1:0]};
    end
    wire [19:0] erd [0:1];
    generate for (gc = 0; gc < 2; gc = gc + 1) begin : g_ex
        wire [19:0] ed_w = {gd_b[522 +: 10], gd_b[256 +: 10]};
        wire p_re, p_we; wire [6:0] p_ra, p_wa; wire [19:0] p_wd;
        ot_s81sl_xs4_hop #(.W(8), .N(PHOP_R)) u_hr (.clk(clk),
            .d({gc == 0 ? er0ce : er1ce, gc == 0 ? er0a : er1a}), .q({p_re, p_ra}));
        ot_s81sl_xs4_hop #(.W(28), .N(PHOP)) u_hw (.clk(clk), .d({ew[gc], ea, ed_w}), .q({p_we, p_wa, p_wd}));
        wire [63:0] rd;
        ot_sram_1r1w2c_128x64_m1 u_em (
            .wclk(clk), .rclk(clk), .r_ce_in(p_re), .r_addr_in(p_ra),
            .rd_out(rd), .w_ce_in(p_we), .w_addr_in(p_wa),
            .wd_in({44'd0, p_wd}),
            .w_mask_in({44'd0, 20'hfffff}));
`ifdef OT_S81SL_XS4_RDQ
        (* keep = "true" *) reg [19:0] l;
        (* keep = "true" *) reg [19:0] h;
        always @(posedge clk) begin l <= rd[19:0]; h <= l; end
        ot_s81sl_xs4_hop #(.W(20), .N(RHOP)) u_rh (.clk(clk), .d(h), .q(erd[gc]));
`else
        assign erd[gc] = rd[19:0];
`endif
    end endgenerate
    // ---- this bank's read-mux lines, delayed with the macro data
`ifdef OT_S81SL_XS4_MUT_BLATE
    localparam integer LATE = (`OT_S81SL_XS4_MUT_BLATE == BANK) ? 1 : 0;
`else
    localparam integer LATE = 0;
`endif
    wire [31:0] ql0_i, ql1_i; wire [255:0] bln_i;
    ot_s81sl_xs4_hop #(.W(320), .N(LATE)) u_late (.clk(clk), .d({ql0, ql1, bln}), .q({ql0_i, ql1_i, bln_i}));
    wire [31:0] ql0_t, ql1_t; wire [1:0] es0_t, es1_t; wire [255:0] bln_t;
`ifdef OT_S81SL_XS4_RDQ
    (* keep = "true" *) reg [31:0]  ql0_p, ql1_p, ql0_s, ql1_s;
    (* keep = "true" *) reg [1:0]   es0_p, es1_p, es0_s, es1_s;
    (* keep = "true" *) reg [255:0] bln_p, bln_s;
    always @(posedge clk) begin
        ql0_p <= ql0_i; ql1_p <= ql1_i; es0_p <= es0; es1_p <= es1; bln_p <= bln_i;
`ifdef OT_S81SL_XS4_MUT_RDQ
        ql0_s <= ql0_i; ql1_s <= ql1_i; es0_s <= es0; es1_s <= es1; bln_s <= bln_i;
`else
        ql0_s <= ql0_p; ql1_s <= ql1_p; es0_s <= es0_p; es1_s <= es1_p; bln_s <= bln_p;
`endif
    end
    localparam integer XCT = RHOP + PHOP;
    ot_s81sl_xs4_hop #(.W(64), .N(XCT)) u_cq (.clk(clk), .d({ql0_s, ql1_s}), .q({ql0_t, ql1_t}));
    ot_s81sl_xs4_hop #(.W(4), .N(XCT)) u_ce (.clk(clk), .d({es0_s, es1_s}), .q({es0_t, es1_t}));
    ot_s81sl_xs4_hop #(.W(256), .N(XCT)) u_cb (.clk(clk), .d(bln_s), .q(bln_t));
`else
    assign ql0_t = ql0_i; assign ql1_t = ql1_i; assign es0_t = es0; assign es1_t = es1; assign bln_t = bln_i;
`endif
    // ---- stage 3: this bank's partial registers
    integer j3, i3, b3, k3; reg acc0, acc1;
    always @(posedge clk) begin
        for (j3 = 0; j3 < 8; j3 = j3 + 1) for (i3 = 0; i3 < 32; i3 = i3 + 1) begin
            acc0 = 1'b0; acc1 = 1'b0;
            for (b3 = 0; b3 < 4; b3 = b3 + 1) begin
                acc0 = acc0 | (ql0_t[4 * j3 + b3] & mrd[b3][32 * j3 + i3]);
                acc1 = acc1 | (ql1_t[4 * j3 + b3] & mrd[4 + b3][32 * j3 + i3]);
            end
            hq0[32 * j3 + i3] <= acc0; hq1[32 * j3 + i3] <= acc1;
        end
        for (i3 = 0; i3 < 10; i3 = i3 + 1) begin
            acc0 = 1'b0; acc1 = 1'b0;
            for (b3 = 0; b3 < 2; b3 = b3 + 1) begin
                acc0 = acc0 | (es0_t[b3] & erd[0][10 * b3 + i3]);
                acc1 = acc1 | (es1_t[b3] & erd[1][10 * b3 + i3]);
            end
            he0[i3] <= acc0; he1[i3] <= acc1;
        end
        for (k3 = 0; k3 < 4; k3 = k3 + 1) for (j3 = 0; j3 < 8; j3 = j3 + 1) for (i3 = 0; i3 < 32; i3 = i3 + 1) begin
            acc0 = 1'b0;
            for (b3 = 0; b3 < 8; b3 = b3 + 1) acc0 = acc0 | (bln_t[64 * k3 + 8 * j3 + b3] & mrd[b3][32 * j3 + i3]);
            bt_d[256 * k3 + 32 * j3 + i3] <= acc0;
        end
    end
endmodule
`endif
// ===================================================================================================================== top
// INSTANCE selects simulation images only; empty preserves the historical ROM names.
// XOUT (lane S81-DSDV-OUTLINE 12-17; structural fix "register relays" for the x out leg): XOUT plain flops on xw_v / xw_d
// (1,101 b) after the output register xw_q, so the 1.1-1.6 mm leg from the streamer to the N-face pin registers (x_o0 / x_o1) is cut
// into <= 405 um hops (reach 405).  Opt-in, default 0 = the existing logic (no cell added).  Bare plan defines OT_S81SL_XS4_XOUT1 ..
// OT_S81SL_XS4_XOUT4 select the depth (or +define+OT_S81SL_XS4_XOUT=n).  xw_v / xw_d / fault = the default form XOUT edges later.
// The fault chain stages have the async reset of the sticky flag (rst_l[30]), so a reset clears fault at once, not XOUT edges later.
// Mutants (negative controls): OT_S81SL_XS4_MUT_XOUT = the data chain has XOUT - 1 stages; OT_S81SL_XS4_MUT_FRST = the fault chain
// stages have no reset.
`ifndef OT_S81SL_XS4_XOUT
`ifdef OT_S81SL_XS4_XOUT4
`define OT_S81SL_XS4_XOUT 4
`elsif OT_S81SL_XS4_XOUT3
`define OT_S81SL_XS4_XOUT 3
`elsif OT_S81SL_XS4_XOUT2
`define OT_S81SL_XS4_XOUT 2
`elsif OT_S81SL_XS4_XOUT1
`define OT_S81SL_XS4_XOUT 1
`else
`define OT_S81SL_XS4_XOUT 0
`endif
`endif

module ot_s81sl_xs4 #(parameter INSTANCE = "") (
    input  wire          clk,
    input  wire          rst_n,
    input  wire [2:0]    g_v,
    input  wire [2:0]    g_fam,
    input  wire [20:0]   g_idx,
    input  wire [3071:0] g_d,
    input  wire          is_v,
    input  wire [159:0]  is_d,
    output wire          xw_v,
    output wire [1100:0] xw_d,
    output reg           fault
);
    // ------------------------------------------------------------------ gather relay stage (GREL, C1X 12-30)
    // Every input goes through one plain register before the capture: xw_v / xw_d / fault = the same form without GREL one
    // edge later.  The ring stop (u_r) and the capture copies stand about 1 mm apart in the c1x slices.  rst_n and the issuer
    // word take the same register, so nothing inside moves relative to anything else.
    wire rst_n_g; wire [2:0] g_v_g, g_fam_g; wire [20:0] g_idx_g; wire [3071:0] g_d_g; wire is_v_g; wire [159:0] is_d_g;
`ifdef OT_S81SL_XS_GREL1
    (* keep = "true" *) reg gr_rst;
    (* keep = "true" *) reg [2:0] gr_v, gr_fam;
    (* keep = "true" *) reg [20:0] gr_idx;
    (* keep = "true" *) reg [3071:0] gr_d;
    (* keep = "true" *) reg gr_isv;
    (* keep = "true" *) reg [159:0] gr_isd;
    always @(posedge clk) begin
        gr_rst <= rst_n; gr_v <= g_v; gr_fam <= g_fam; gr_idx <= g_idx; gr_isv <= is_v; gr_isd <= is_d;
`ifdef OT_S81SL_XS4_MUT_GREL
        gr_d <= {g_d[3071:1], gr_d[0] & 1'b0};               // negative control: one gather data bit lost
`else
        gr_d <= g_d;
`endif
    end
    assign rst_n_g = gr_rst; assign g_v_g = gr_v; assign g_fam_g = gr_fam; assign g_idx_g = gr_idx;
`ifdef OT_S81SL_XS4_MUT_GRELD
    assign g_d_g = g_d;                                      // negative control: the data skips the stage
`else
    assign g_d_g = gr_d;
`endif
    assign is_v_g = gr_isv; assign is_d_g = gr_isd;
`else
    assign rst_n_g = rst_n; assign g_v_g = g_v; assign g_fam_g = g_fam; assign g_idx_g = g_idx; assign g_d_g = g_d;
    assign is_v_g = is_v; assign is_d_g = is_d;
`endif
    // ------------------------------------------------------------------ reset
    wire [3:0] rst_e; wire [53:0] rst_l; wire [38:0] rst_k; wire [23:0] rst_x;
`ifdef OT_S81SL_XS4_WREG
    // WREG (FAM-S81-SLICE-R2 11-21): the leaf is xs4 with every input one edge later (+1 latency on xw_v / xw_d / fault),
    // retimed so that the gather path's extra edge sits at the x-buffer / exponent macro pins (W stage) instead of in
    // front of the capture.  Hence: rst_n and the issuer word get a plain input register; the gather capture valids
    // keep the undelayed early reset (they now stand one edge before the rest); every pure gather level-B result gets a
    // W register; issuer-state terms (buffer parity) are sampled at the W edge.
    reg rst_n_p;
    always @(posedge clk) rst_n_p <= rst_n_g;
    wire [3:0] rst_ed;
    ot_s81sl_xs4_rst u_rst (.clk(clk), .rst_n_in(rst_n_p), .rst_e(rst_ed), .rst_l(rst_l), .rst_k(rst_k), .rst_x(rst_x));
    (* keep = "true", dont_touch = "true" *) reg gs0, gs1;
    (* keep = "true", dont_touch = "true" *) reg [2:0] ge1;
    always @(posedge clk or negedge rst_n_g)
        if (!rst_n_g) begin gs0 <= 1'b0; gs1 <= 1'b0; end
        else begin gs0 <= 1'b1; gs1 <= gs0; end
    always @(posedge clk) ge1 <= {3{gs1}};
    assign rst_e = {rst_ed[3], ge1};
    reg is_v_p; reg [159:0] is_d_p;
    always @(posedge clk) begin is_v_p <= is_v_g; is_d_p <= is_d_g; end
`else
    ot_s81sl_xs4_rst u_rst (.clk(clk), .rst_n_in(rst_n_g), .rst_e(rst_e), .rst_l(rst_l), .rst_k(rst_k), .rst_x(rst_x));
    wire is_v_p = is_v_g; wire [159:0] is_d_p = is_d_g;
`endif
    // l2 region map: 0-5 issuer, 6-27 table groups, 28-29 write-leaf parity replicas, 30 faults / lane / exp,
    // 31-47 calendar, 48 window-open copies, 49-53 spare
    wire [16:0] rg_cal = rst_l[47:31];
    localparam integer NA = 21;     // capture copies per gather source

    // ================================================================== level A: capture (port bit -> <= 21 loads)
    wire       ga_v [0:2][0:NA-1];
    wire       ga_f [0:2][0:NA-1];
    wire [6:0] ga_g [0:2][0:NA-1];
    genvar gs, gc, gm, gj, ga, gb;
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_cs
`ifdef OT_S81SL_XS4_BANKS
        // copies 0-7 (write leaves) and 19 (exponent leaf) live in the bank
        for (gc = 8; gc < NA; gc = gc + (gc == 18 ? 2 : 1)) begin : g_cc
`else
        for (gc = 0; gc < NA; gc = gc + 1) begin : g_cc
`endif
            (* keep = "true" *) reg v;
            (* keep = "true" *) reg f;
            (* keep = "true" *) reg [6:0] g;
            always @(posedge clk or negedge rst_e[gs]) if (!rst_e[gs]) v <= 1'b0; else v <= g_v_g[gs];
            always @(posedge clk) begin f <= g_fam_g[gs]; g <= g_idx_g[7*gs +: 7]; end
            assign ga_v[gs][gc] = v; assign ga_f[gs][gc] = f; assign ga_g[gs][gc] = g;
        end
    end endgenerate
`ifndef OT_S81SL_XS4_BANKS
    reg [3071:0] gd_a, gd_b;
    always @(posedge clk) begin gd_a <= g_d_g; gd_b <= gd_a; end
`endif
    (* keep = "true" *) reg [1:0] isv_a;
    always @(posedge clk or negedge rst_e[3]) if (!rst_e[3]) isv_a <= 2'd0; else isv_a <= {2{is_v_p}};
    reg [44:0] ip_a; reg ow_a; reg [7:0] of_a; reg [27:0] rv_a;
    always @(posedge clk) begin
        ip_a <= {is_d_p[122:93], is_d_p[92], is_d_p[13:0]}; ow_a <= is_d_p[123]; of_a <= is_d_p[131:124]; rv_a <= is_d_p[159:132];
    end

    // ================================================================== issuer (main's fixed per-slice delay line)
    localparam integer PW = 45, ND = 8, NG = 8;
    reg [44:0] ip_b; reg ow_b; reg [7:0] of_b; reg rv_b; reg isv_b;
    always @(posedge clk) begin ip_b <= ip_a; ow_b <= ow_a; of_b <= of_a; rv_b <= |rv_a; end
    wire rs_i0 = rst_l[0], rs_i1 = rst_l[1], rs_i2 = rst_l[2], rs_i3 = rst_l[3], rs_i5 = rst_l[5];
    always @(posedge clk or negedge rs_i0) if (!rs_i0) isv_b <= 1'b0; else isv_b <= isv_a[1];
    reg [7:0]  off; reg [15:0] cyc; reg [2:0] dq_w; reg [3:0] dq_n; reg is_fault;
`ifdef OT_S81SL_XS_MUT_OFF
    wire [15:0] due = cyc + 16'(off) + 16'(off == 8'd0);
`else
    wire [15:0] due = cyc + 16'(off) + 16'd1;
`endif
    wire [2:0] dq_w_nx = dq_w + {2'd0, isv_b};
    // registered one-hot entry write enables, 2 copies per entry ({t, p} bits [30:0] / [60:31])
    wire [60:0] dqe [0:ND-1];
    wire [60:0] dq_in = {due, ip_b};
    genvar ge;
    generate for (ge = 0; ge < ND; ge = ge + 1) begin : g_dq
        (* keep = "true" *) reg [3:0] we;   // XG5: 4 copies x <= 16 b (2 x 31 b mapped to 60-62 loads)
        always @(posedge clk) we <= {4{isv_a[0] && dq_w_nx == 3'(ge)}};
        reg [60:0] w;
        always @(posedge clk) begin
            if (we[0]) w[15:0]  <= dq_in[15:0];
            if (we[1]) w[30:16] <= dq_in[30:16];
            if (we[2]) w[45:31] <= dq_in[45:31];
            if (we[3]) w[60:46] <= dq_in[60:46];
        end
        assign dqe[ge] = w;
    end endgenerate
    wire dq_nz = dq_n != 4'd0;
    // 5 read-pointer copies: one-hot rp, own time mux + pop, own payload field mux
    wire [4:0] pop; wire [44:0] pm [0:4];
    genvar gk;
    generate for (gk = 0; gk < 5; gk = gk + 1) begin : g_rp
        (* keep = "true" *) reg [7:0] rp;
        reg [15:0] t; reg [44:0] p;
        integer e;
        always @* begin
            t = 16'd0; p = 45'd0;
            for (e = 0; e < ND; e = e + 1) if (rp[e]) begin t = t | dqe[e][60:45]; p = p | dqe[e][44:0]; end
        end
        assign pop[gk] = dq_nz && t == cyc;
        assign pm[gk] = p;
        always @(posedge clk or negedge rst_l[1 + gk]) if (!rst_l[1 + gk]) rp <= 8'd1; else if (pop[gk]) rp <= {rp[6:0], rp[7]};
    end endgenerate
    reg o_go, o_prime, o_start, o_ff; reg [9:0] o_ph; reg [2:0] o_np; reg [11:0] o_base; reg [12:0] o_len;
    always @(posedge clk or negedge rs_i0) begin
        if (!rs_i0) begin
            off <= 8'd0; dq_w <= 3'd0; dq_n <= 4'd0; is_fault <= 1'b0;
            o_go <= 1'b0; o_prime <= 1'b0; o_start <= 1'b0; o_ff <= 1'b0;
        end else begin
            if (isv_b && ow_b) begin
                off <= of_b;
                if (dq_n != 0) is_fault <= 1'b1;
            end
            if (isv_b && rv_b) is_fault <= 1'b1;
            if (isv_b && dq_n == 4'(ND) && !pop[0]) is_fault <= 1'b1;
            if (isv_b) dq_w <= dq_w + 3'd1;
            dq_n <= dq_n + 4'(isv_b) - 4'(pop[0]);
            o_go <= pop[0] && pm[0][0];
            o_prime <= pop[0] && pm[0][15];
            o_start <= pop[0] && pm[0][16];
            if (pop[0]) o_ff <= pm[0][14];
        end
    end
    always @(posedge clk or negedge rs_i5) if (!rs_i5) cyc <= 16'd0; else cyc <= cyc + 16'd1;
    always @(posedge clk or negedge rs_i1)
        if (!rs_i1) begin o_ph <= 10'd0; o_np <= 3'd0; end
        else if (pop[1] && pm[1][0]) begin o_ph <= pm[1][10:1]; o_np <= pm[1][13:11]; end
    always @(posedge clk or negedge rs_i2)
        if (!rs_i2) o_base <= 12'd0; else if (pop[2] && (pm[2][15] || pm[2][16])) o_base <= pm[2][28:17];
    always @(posedge clk or negedge rs_i3)
        if (!rs_i3) o_len <= 13'd0; else if (pop[3] && (pm[3][15] || pm[3][16])) o_len <= pm[3][41:29];
    // window-open copies (gw, family, parity)
    (* keep = "true" *) reg [NG-1:0] o_gw, o_gwf, o_gwp;
    wire gw_en = pop[4] && pm[4][42];
    always @(posedge clk or negedge rst_l[48])
        if (!rst_l[48]) begin o_gw <= '0; o_gwf <= '0; o_gwp <= '0; end
        else begin
            o_gw <= {NG{gw_en}};
            if (gw_en) begin o_gwf <= {NG{pm[4][43]}}; o_gwp <= {NG{pm[4][44]}}; end
        end

    // ================================================================== ROMs
    wire [74:0] cal_action; wire cal_active, cal_primed, cal_fault, cal_last;
    wire [11:0] cal_a; wire [71:0] cal_ra, cal_rt;
    `OT_S81SL_XS4_ROM("pq_calendar_action") u_cal_action (.clk(clk), .ce_in(1'b1), .addr_in(cal_a), .rd_out(cal_ra));
    `OT_S81SL_XS4_ROM("pq_calendar_time") u_cal_time (.clk(clk), .ce_in(1'b1), .addr_in(cal_a), .rd_out(cal_rt));
    ot_s81sl_xs4_cal u_cal_reader (.ck(clk), .rg(rg_cal), .prime(o_prime), .stage_start(o_start), .base(o_base),
        .length(o_len), .rom_addr(cal_a), .rom_action(cal_ra), .rom_time(cal_rt), .action(cal_action),
        .active(cal_active), .primed(cal_primed), .fault(cal_fault), .last_v(cal_last));
    wire cal_v = cal_primed || cal_active || cal_last;
    wire [71:0] ph_rd;
    `OT_S81SL_XS4_ROM("pq_phase0") u_phase0 (.clk(clk), .ce_in(1'b1), .addr_in({1'b0, o_ph, 1'b0}), .rd_out(ph_rd));
    // stream ROM bank select (ot_s81_pq_stream_rom4_sel function): address / ce from the action flops; bank one-hot
    // registered on the macro sample edge, 2 copies (24 response bits each)
    wire [13:0] sa = cal_action[53:40];
    wire [3:0]  sa_ce = 4'b0001 << sa[13:12];
    wire [71:0] st_rd [0:3];
    `OT_S81SL_XS4_ROM("pq_stream0") u_stream0 (.clk(clk), .ce_in(sa_ce[0]), .addr_in(sa[11:0]), .rd_out(st_rd[0]));
    `OT_S81SL_XS4_ROM("pq_stream1") u_stream1 (.clk(clk), .ce_in(sa_ce[1]), .addr_in(sa[11:0]), .rd_out(st_rd[1]));
    `OT_S81SL_XS4_ROM("pq_stream2") u_stream2 (.clk(clk), .ce_in(sa_ce[2]), .addr_in(sa[11:0]), .rd_out(st_rd[2]));
    `OT_S81SL_XS4_ROM("pq_stream3") u_stream3 (.clk(clk), .ce_in(sa_ce[3]), .addr_in(sa[11:0]), .rd_out(st_rd[3]));
    (* keep = "true" *) reg [3:0] bk0, bk1;
    always @(posedge clk) begin bk0 <= sa_ce; bk1 <= sa_ce; end
    reg [47:0] st_sq;
    integer kq;
    always @* begin
        st_sq = 48'd0;
        for (kq = 0; kq < 4; kq = kq + 1) begin
            if (bk0[kq]) st_sq[23:0] = st_sq[23:0] | st_rd[kq][23:0];
            if (bk1[kq]) st_sq[47:24] = st_sq[47:24] | st_rd[kq][47:24];
        end
    end

    // ================================================================== production stream path (native ctl copy)
    wire ctl_fault; wire [169:0] hq; wire [4:0] qc; wire [42:0] hb; wire [42:7] hbk; wire bcs; wire [609:0] bc_hr; wire [68:0] bvc;
    ot_s81sl_xs4_ctl u_ctl (.clk(clk), .rc(rst_k[3:0]), .rh(rst_k[35:4]), .rb(rst_k[38:36]), .rx(rst_x), .calendar_v(cal_v),
        .calendar_action(cal_action), .go(o_go), .i_ph(o_ph), .i_np(o_np), .rom_gobf(ph_rd[0]), .rom_sq(st_sq),
        .hq_o(hq), .qc_o(qc), .hb_o(hb), .hbk_o(hbk), .bc_o(bcs), .bc_hr_o(bc_hr), .bv_o(bvc), .fault(ctl_fault));

    // ================================================================== x buffer write side (level B -> macro pins)
    // gather source s, beat g, family f: level-B decodes from capture copy c of source s:
    //   c 0-7 write leaf of macro c, c 8-13 q set one-hots (16 beats each), c 14-18 BF set one-hots, c 19 exponent
    //   write leaf, c 20 range / duplicate faults.
`ifndef OT_S81SL_XS4_BANKS
    wire [255:0] mw_d [0:2][0:7], mw_m [0:2][0:7];
    wire [6:0]   mw_a [0:2][0:7];
    wire         mw_e [0:2][0:7];
`ifdef OT_S81SL_XS4_NARROW
`ifdef OT_S81SL_XS4_NARROW_BAD
    OT_S81SL_XS4_NARROW_excludes_RDQ_and_WREG u_bad_define ();
`endif
    // head of the node chain: per source {v} and {parity BF, parity q, beat, family}, formed from capture copy 0 on the
    // level-B edge (the parity replicas are main's write-leaf (s, 0) replicas)
    wire [2:0]  nh_v; wire [29:0] nh_p;
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_nh
        wire gwx = o_gw[(3*gs) % NG], gwf = o_gwf[(3*gs) % NG], gwp = o_gwp[(3*gs) % NG];
        (* keep = "true" *) reg wq, wb;
        wire wq_nx = (gwx && !gwf) ? gwp : wq, wb_nx = (gwx && gwf) ? gwp : wb;
        always @(posedge clk or negedge rst_l[28 + (8 * gs) / 12])
            if (!rst_l[28 + (8 * gs) / 12]) begin wq <= 1'b0; wb <= 1'b0; end else begin wq <= wq_nx; wb <= wb_nx; end
        assign nh_v[gs] = ga_v[gs][0];
        assign nh_p[10*gs +: 10] = {wb_nx, wq_nx, ga_g[gs][0], ga_f[gs][0]};
    end endgenerate
    // chain: nci_* = controls entering node m (main's level-A values m edges later); ngd[m] = main's gd_b m edges later
    wire [2:0]    nci_v [0:8]; wire [29:0] nci_p [0:8];
    wire [3071:0] ngd [0:7];
    assign nci_v[0] = nh_v; assign nci_p[0] = nh_p;
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_nc
        (* keep = "true" *) reg [2:0]    cv;
        (* keep = "true" *) reg [29:0]   cp;
        (* keep = "true" *) reg [3071:0] d;
        wire [3071:0] d_in;
        if (gm == 0) begin : g_head
            assign d_in = gd_a;
        end else begin : g_link
            assign d_in = ngd[gm - 1];
        end
        always @(posedge clk or negedge rst_l[49]) if (!rst_l[49]) cv <= 3'd0; else cv <= nci_v[gm];
        always @(posedge clk) begin cp <= nci_p[gm]; d <= d_in; end
        assign ngd[gm] = d;
        assign nci_v[gm + 1] = cv; assign nci_p[gm + 1] = cp;
    end endgenerate
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_w
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_m
            localparam [2:0] M = gm;
`ifdef OT_S81SL_XS4_MUT_NWR
            localparam integer NC = (gm == 3) ? 2 : gm;
`else
            localparam integer NC = gm;
`endif
            wire [1023:0] d = ngd[gm][1024*gs +: 1024];
            wire v = nci_v[NC][gs];
            wire wb_nx, wq_nx, f; wire [6:0] g;
            assign {wb_nx, wq_nx, g, f} = nci_p[NC][10*gs +: 10];
`else
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_w
        wire [1023:0] d = gd_b[1024*gs +: 1024];
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_m
            localparam [2:0] M = gm;
            wire v = ga_v[gs][gm], f = ga_f[gs][gm]; wire [6:0] g = ga_g[gs][gm];
            wire gwx = o_gw[(3*gs + gm) % NG], gwf = o_gwf[(3*gs + gm) % NG], gwp = o_gwp[(3*gs + gm) % NG];
            // own buffer-parity replicas (main wpar_q / wpar_b) and their next values (the level-B address is
            // registered one edge before the macro samples it)
            (* keep = "true" *) reg wq, wb;
            wire wq_nx = (gwx && !gwf) ? gwp : wq, wb_nx = (gwx && gwf) ? gwp : wb;
            always @(posedge clk or negedge rst_l[28 + (8 * gs + gm) / 12])
                if (!rst_l[28 + (8 * gs + gm) / 12]) begin wq <= 1'b0; wb <= 1'b0; end else begin wq <= wq_nx; wb <= wb_nx; end
`endif
            reg we; reg [6:0] wa;
            always @(posedge clk) begin
                we <= v && (f || (g[2] == M[2] && g[0] == M[0]));
                wa <= f ? {wb_nx, g[6:1]} : {wq_nx, 6'd40 + {1'b0, g[6:3], g[1]}};
            end
            (* keep = "true" *) reg [3:0] mlo, mhi;
            (* keep = "true" *) reg [7:0] qm;
            always @(posedge clk) begin mlo <= {4{!f || !g[0]}}; mhi <= {4{!f || g[0]}}; qm <= {8{!f}}; end
            wire [7:0] rsel [0:7];
            for (gb = 0; gb < 8; gb = gb + 1) begin : g_r
                (* keep = "true" *) reg [7:0] r;
`ifdef OT_S81SL_XS4_MUT_WCOPY
                wire [2:0] bx = (gs == 1 && gm == 3) ? 3'(M - g[3:1] + 3'd1) : 3'(M - g[3:1]);
                always @(posedge clk) begin r <= {8{f && 3'(M - g[3:1]) == 3'(gb)}}; r[5] <= f && bx == 3'(gb); end
`else
                always @(posedge clk) r <= {8{f && 3'(M - g[3:1]) == 3'(gb)}};
`endif
                assign rsel[gb] = r;
            end
            // data: BF column b lane j = element 8 j + b of the beat (half rows; both halves carry it), q: block half
            reg [255:0] wd;
            integer k, b;
            // Each 16-bit lane shares its selects. Keep the mux vectorized during elaboration.
            always @* begin
                for (k = 0; k < 256; k = k + 16) begin
                    wd[k +: 16] = {16{qm[k / 32]}} & (M[1] ? d[266 + k +: 16] : d[k +: 16]);
                    for (b = 0; b < 8; b = b + 1)
                        wd[k +: 16] = wd[k +: 16] | ({16{rsel[b][k / 32]}} & d[16 * (8 * ((k % 128) / 16) + b) +: 16]);
                end
            end
`ifdef OT_S81SL_XS4_WREG
            // FAM-S81-SLICE 11-21 (slice C class B': gd_b -> SRAM wd_i soft-flop-to-core hops, 2,113 paths, 800-1,400 um):
            // one registered stage on the write port of every x buffer macro (we, wa, wd, mask together), so the macro pins
            // are driven by flops that sit at the macro and the long wire is a flop-to-flop hop.  Default off (the form
            // below is bit for bit the previous one).  +1 edge between the level-B write and the macro sample.
            // R2: the parity bit of the address is buffer-parity (issuer) state, sampled at the W edge.
            reg we_w; reg [6:0] wa_w; reg [255:0] wd_w, wm_w; reg f_b;
            wire [255:0] wm_c;
            for (gj = 0; gj < 8; gj = gj + 1) begin : g_mkc
                assign wm_c[32*gj +: 32] = {32{gj < 4 ? mlo[gj] : mhi[gj - 4]}};
            end
            always @(posedge clk) f_b <= f;
            always @(posedge clk) begin we_w <= we; wa_w <= {f_b ? wb_nx : wq_nx, wa[5:0]}; wd_w <= wd; wm_w <= wm_c; end
            assign mw_d[gs][gm] = wd_w; assign mw_m[gs][gm] = wm_w;
            assign mw_a[gs][gm] = wa_w; assign mw_e[gs][gm] = we_w;
`else
            assign mw_d[gs][gm] = wd;
            for (gj = 0; gj < 8; gj = gj + 1) begin : g_mk
                assign mw_m[gs][gm][32*gj +: 32] = {32{gj < 4 ? mlo[gj] : mhi[gj - 4]}};
            end
            assign mw_a[gs][gm] = wa; assign mw_e[gs][gm] = we;
`endif
        end
    end endgenerate
`endif
    // arrival-table set one-hots (no parity; the table groups apply theirs): q beats 0-95, BF beats 0-79
    wire [95:0] ohq [0:2]; wire [79:0] ohb [0:2];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_oh
        for (gc = 0; gc < 6; gc = gc + 1) begin : g_q
            wire v = ga_v[gs][8 + gc], f = ga_f[gs][8 + gc]; wire [6:0] g = ga_g[gs][8 + gc];
            reg [15:0] o;
            integer i;
            always @(posedge clk) for (i = 0; i < 16; i = i + 1) o[i] <= v && !f && g == 7'(16 * gc + i);
`ifdef OT_S81SL_XS4_WREG
            reg [15:0] o_w;
            always @(posedge clk) o_w <= o;
            assign ohq[gs][16*gc +: 16] = o_w;
`else
            assign ohq[gs][16*gc +: 16] = o;
`endif
        end
        for (gc = 0; gc < 5; gc = gc + 1) begin : g_b
            wire v = ga_v[gs][14 + gc], f = ga_f[gs][14 + gc]; wire [6:0] g = ga_g[gs][14 + gc];
            reg [15:0] o;
            integer i;
            always @(posedge clk) for (i = 0; i < 16; i = i + 1) o[i] <= v && f && g == 7'(16 * gc + i);
`ifdef OT_S81SL_XS4_WREG
            reg [15:0] o_w;
            always @(posedge clk) o_w <= o;
            assign ohb[gs][16*gc +: 16] = o_w;
`else
            assign ohb[gs][16*gc +: 16] = o;
`endif
        end
    end endgenerate
    // arrival tables in 22 groups of 8 beats: valid (2 parities) + first-writer source, own parity replica and window
    // clear.  Main: clear first, then set (only if not yet valid), source written by the last setting source.
    wire [95:0] tqv [0:1]; wire [191:0] tqs [0:1]; wire [79:0] tbv [0:1]; wire [159:0] tbs [0:1];
    wire [2:0] hitq [0:11], hitb [0:9];
    generate for (gc = 0; gc < 22; gc = gc + 1) begin : g_tg
        localparam integer FB = gc >= 12 ? 1 : 0, G = gc >= 12 ? gc - 12 : gc;
        wire gwx = o_gw[gc % NG], gwf = o_gwf[gc % NG], gwp = o_gwp[gc % NG];
        (* keep = "true" *) reg wp, wpv;   // main wpar_q (FB 0) / wpar_b (FB 1): wpv for the valid sets, wp the rest
        (* keep = "true" *) reg wps, wps0; // XG5: kept copies of wp for the s1 (wps) / s0 (wps0) source writes (wp mapped to
                                           // 39-50 loads; one shared wps reached 33 in the native census)
`ifdef OT_S81SL_XS4_MUT_TPAR
        wire open_f = (gc == 5) ? 1'b0 : (gwx && gwf == FB[0]);
`else
        wire open_f = gwx && gwf == FB[0];
`endif
        reg [7:0] v0, v1; reg [15:0] s0, s1;
        wire [7:0] o0 = FB ? ohb[0][8*G +: 8] : ohq[0][8*G +: 8];
        wire [7:0] o1 = FB ? ohb[1][8*G +: 8] : ohq[1][8*G +: 8];
        wire [7:0] o2 = FB ? ohb[2][8*G +: 8] : ohq[2][8*G +: 8];
        wire [7:0] any = o0 | o1 | o2;
        wire [7:0] vc = wp ? v1 : v0;
        wire cl0 = open_f && !gwp, cl1 = open_f && gwp;
        always @(posedge clk or negedge rst_l[6 + gc]) begin
            if (!rst_l[6 + gc]) begin wp <= 1'b0; wpv <= 1'b0; wps <= 1'b0; wps0 <= 1'b0; v0 <= 8'd0; v1 <= 8'd0; end
            else begin
                if (open_f) begin wp <= gwp; wpv <= gwp; wps <= gwp; wps0 <= gwp; end
                v0 <= cl0 ? (any & {8{!wpv}} & ~v0) : (v0 | (any & {8{!wpv}}));
                v1 <= cl1 ? (any & {8{wpv}} & ~v1) : (v1 | (any & {8{wpv}}));
            end
        end
        integer i;
        always @(posedge clk)
            for (i = 0; i < 8; i = i + 1)
                if (!vc[i] && any[i]) begin
                    if (wps)   s1[2*i +: 2] <= o2[i] ? 2'd2 : o1[i] ? 2'd1 : 2'd0;
                    if (!wps0) s0[2*i +: 2] <= o2[i] ? 2'd2 : o1[i] ? 2'd1 : 2'd0;
                end
        wire [2:0] hit = {|(o2 & vc), |(o1 & vc), |(o0 & vc)};
        if (FB) begin : g_fb
            assign tbv[0][8*G +: 8] = v0; assign tbv[1][8*G +: 8] = v1;
            assign tbs[0][16*G +: 16] = s0; assign tbs[1][16*G +: 16] = s1;
            assign hitb[G] = hit;
        end else begin : g_fq
            assign tqv[0][8*G +: 8] = v0; assign tqv[1][8*G +: 8] = v1;
            assign tqs[0][16*G +: 16] = s0; assign tqs[1][16*G +: 16] = s1;
            assign hitq[G] = hit;
        end
    end endgenerate
`ifndef OT_S81SL_XS4_BANKS
    // exponent write leaf (copy 19): per source two SRAMs (beat bit 2), row {wpar_q, beat[6:3], beat[1:0]},
    // word {block 2 beat + 1, block 2 beat} exponents
    wire [1:0] ew [0:2]; wire [6:0] ea [0:2];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_ew
        wire v = ga_v[gs][19], f = ga_f[gs][19]; wire [6:0] g = ga_g[gs][19];
        wire gwx = o_gw[(5 + gs) % NG], gwf = o_gwf[(5 + gs) % NG], gwp = o_gwp[(5 + gs) % NG];
        (* keep = "true" *) reg wq;
        wire wq_nx = (gwx && !gwf) ? gwp : wq;
        always @(posedge clk or negedge rst_l[30]) if (!rst_l[30]) wq <= 1'b0; else wq <= wq_nx;
        reg [1:0] e; reg [6:0] a;
        always @(posedge clk) begin
            e <= {v && !f && g < 7'd96 && g[2], v && !f && g < 7'd96 && !g[2]};
            a <= {wq_nx, g[6:3], g[1:0]};
        end
`ifdef OT_S81SL_XS4_WREG
        reg [1:0] e_w; reg [6:0] a_w;
        always @(posedge clk) begin e_w <= e; a_w <= {wq_nx, a[5:0]}; end
        assign ew[gs] = e_w; assign ea[gs] = a_w;
`else
        assign ew[gs] = e; assign ea[gs] = a;
`endif
    end endgenerate
`endif
    // range / duplicate write faults (copy 20 of every source)
    reg [2:0] wrng; reg wdup;
    always @(posedge clk) begin
        wrng[0] <= ga_v[0][20] && (ga_f[0][20] ? ga_g[0][20] >= 7'd80 : ga_g[0][20] >= 7'd96);
        wrng[1] <= ga_v[1][20] && (ga_f[1][20] ? ga_g[1][20] >= 7'd80 : ga_g[1][20] >= 7'd96);
        wrng[2] <= ga_v[2][20] && (ga_f[2][20] ? ga_g[2][20] >= 7'd80 : ga_g[2][20] >= 7'd96);
        wdup <= (ga_v[0][20] && ga_v[1][20] && ga_f[0][20] == ga_f[1][20] && ga_g[0][20] == ga_g[1][20]) ||
                (ga_v[0][20] && ga_v[2][20] && ga_f[0][20] == ga_f[2][20] && ga_g[0][20] == ga_g[2][20]) ||
                (ga_v[1][20] && ga_v[2][20] && ga_f[1][20] == ga_f[2][20] && ga_g[1][20] == ga_g[2][20]);
    end
    reg [2:0] whit;
    integer kh;
    always @* begin
        whit = 3'd0;
        for (kh = 0; kh < 12; kh = kh + 1) whit = whit | hitq[kh];
        for (kh = 0; kh < 10; kh = kh + 1) whit = whit | hitb[kh];
    end
`ifdef OT_S81SL_XS4_WREG
    reg [2:0] wrng_w; reg wdup_w;
    always @(posedge clk) begin wrng_w <= wrng; wdup_w <= wdup; end
`else
    wire [2:0] wrng_w = wrng; wire wdup_w = wdup;
`endif
    reg wr_fault;
    always @(posedge clk or negedge rst_l[30])
        if (!rst_l[30]) wr_fault <= 1'b0; else if ((|wrng_w) || wdup_w || (|whit)) wr_fault <= 1'b1;

    // ================================================================== read side
    // ---- stage 1 (stream head + 1): q from head copies 0-3 (lookups q0 c0 / q0 c1 / q1 c0 / q1 c1), 4 (rest);
    //      BF from the BF head copy.  Lookup index = registered full one-hot line per (parity, beat).
    wire [15:0] hb0 [0:4], hb1 [0:4]; wire [1:0] hg [0:4];
    generate for (gc = 0; gc < 5; gc = gc + 1) begin : g_hqs
        assign {hb0[gc], hb1[gc], hg[gc]} = hq[34*gc +: 34];
    end endgenerate
    // q lookup copies: L = 0 q0 c0, 1 q0 c1, 2 q1 c0, 3 q1 c1 (q1 is looked up with q0's parity, as main)
    wire [191:0] qln [0:3]; wire [3:0] qms [0:3];
    generate for (gc = 0; gc < 4; gc = gc + 1) begin : g_ql
        wire p0 = hb0[gc] >= 16'd192;
        wire [7:0] k0 = 8'(hb0[gc] - (p0 ? 16'd192 : 16'd0));
        wire p1 = hb1[gc] >= 16'd192;
        wire [7:0] k1 = 8'(hb1[gc] - (p1 ? 16'd192 : 16'd0));
        wire [7:0] k = gc < 2 ? k0 : k1;
        wire gate = (gc < 2 ? hg[gc][0] : hg[gc][1]) && qc[gc];
        (* keep = "true" *) reg [191:0] ln; (* keep = "true" *) reg [3:0] m;   // ln[96 parity + beat]
        // XG5: two-level predecode in a kept module (hi 12 x lo 16 one-hots): each term drives 16 / 12 line ANDs
        // (the flat 192-line decode mapped to 48-load shared products)
        wire [11:0] ohi; wire [15:0] olo;
        ot_s81sl_xs4_pdec u_pd (.p(p0), .k(k[7:1]), .hi(ohi), .lo(olo));
        integer x;
        always @(posedge clk) begin
            for (x = 0; x < 192; x = x + 1) ln[x] <= ohi[x / 16] && olo[x % 16];
            for (x = 0; x < 4; x = x + 1) m[x] <= gate && {k[0], k[1]} == 2'(x);
        end
        assign qln[gc] = ln; assign qms[gc] = m;
    end endgenerate
    // rest copy (4): read-port rows / enables, exponent rows / halves, fault gates
    wire p0r = hb0[4] >= 16'd192, p1r = hb1[4] >= 16'd192;
    wire [7:0] k0r = 8'(hb0[4] - (p0r ? 16'd192 : 16'd0)), k1r = 8'(hb1[4] - (p1r ? 16'd192 : 16'd0));
    wire g0r = hg[4][0] && qc[4], g1r = hg[4][1] && qc[4];
    reg [6:0] qrow; reg [3:0] mq0r, mq1r; reg [6:0] er0a, er1a; reg er0ce, er1ce; reg [1:0] eg0, eg1;
    reg qg0f, qg1f, qbad;
    integer x4;
    always @(posedge clk) begin
        qrow <= {p0r, 6'd40 + {1'b0, k0r[7:4], k0r[2]}};
        for (x4 = 0; x4 < 4; x4 = x4 + 1) begin
            mq0r[x4] <= g0r && {k0r[0], k0r[1]} == 2'(x4);
            mq1r[x4] <= g1r && {k1r[0], k1r[1]} == 2'(x4);
        end
        er0a <= {p0r, k0r[7:4], k0r[2:1]};
        er1a <= {p1r, k1r[7:4], k1r[2:1]};
        er0ce <= g0r; er1ce <= g1r;
        eg0 <= {g0r && k0r[0], g0r && !k0r[0]};
`ifdef OT_S81SL_XS4_MUT_EXP
        eg1 <= {g1r && !k1r[0], g1r && k1r[0]};
`else
        eg1 <= {g1r && k1r[0], g1r && !k1r[0]};
`endif
        qg0f <= g0r; qg1f <= g1r;
        qbad <= (qc[4] && hg[4][0] && hb0[4] >= 16'd384) || (qc[4] && hg[4][1] && hb1[4] >= 16'd384) ||
                (qc[4] && hg[4][0] && hg[4][1] && p0r != p1r);
    end
    // BF groups k: lookup copies c (hi: parity x bu[5:3], lo: bu[2:0]), mac one-hots (sel c0 / c1, read port)
    wire [35:0] hhi = hb[42:7]; wire [35:0] hhi1 = hbk[42:7]; wire [3:0] hwb = hb[6:3]; wire [2:0] hwm = hb[2:0];
    wire [79:0] bln1 [0:3][0:1]; wire [7:0] bms [0:3][0:1]; wire [7:0] bmr [0:3];
    wire [6:0] brw [0:3]; wire [3:0] bbad_k, bgf;
    generate for (gc = 0; gc < 4; gc = gc + 1) begin : g_bl
        wire [8:0] h = hhi[9*gc +: 9];
        wire [8:0] h1 = hhi1[9*gc +: 9];   // ELEM-XFV: copy-1 decoder reads the kept hb_q1 copy
        wire par = h >= 9'd48;
        wire [5:0] bu = 6'(h - (par ? 9'd48 : 9'd0));
        wire [2:0] mac = 3'(hwm + 3'(bu));
        wire gate = hwb[gc] && bcs;
        (* keep = "true" *) reg [79:0] ln0, ln1;   // [40 parity + bu]
        wire [79:0] ld0, ld1;                       // S81-FIX2/XG: one kept predecode per copy
        ot_s81sl_xs4_bdec u_bd0 (.h(h), .ln(ld0));
        ot_s81sl_xs4_bdec u_bd1 (.h(h1), .ln(ld1));
        (* keep = "true" *) reg [7:0] ms0, ms1, mr;
        reg [6:0] rw; reg bb, gf;
        integer x;
        always @(posedge clk) begin
            ln0 <= ld0; ln1 <= ld1;
            for (x = 0; x < 8; x = x + 1) begin
                ms0[x] <= gate && mac == 3'(x); ms1[x] <= gate && mac == 3'(x); mr[x] <= gate && mac == 3'(x);
            end
            rw <= {par, bu};
            bb <= gate && (h >= 9'd96 || (par ? h - 9'd48 : h) >= 9'd40);
            gf <= gate;
        end
        assign bln1[gc][0] = ln0; assign bln1[gc][1] = ln1;
        assign bms[gc][0] = ms0; assign bms[gc][1] = ms1; assign bmr[gc] = mr;
        assign brw[gc] = rw; assign bbad_k[gc] = bb; assign bgf[gc] = gf;
    end endgenerate
    // ---- macro read ports (sampled at stage 2), shared by the three source banks
    wire [6:0] mr_a [0:7]; wire mr_e [0:7];
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_r
        wire [3:0] hit = {bmr[3][gm], bmr[2][gm], bmr[1][gm], bmr[0][gm]};
        wire [6:0] brow = hit[0] ? brw[0] : hit[1] ? brw[1] : hit[2] ? brw[2] : brw[3];
        wire qhit = gm < 4 ? mq0r[gm % 4] : mq1r[gm % 4];
        assign mr_e[gm] = qhit || (|hit);
        assign mr_a[gm] = (|hit) ? brow : qrow;
    end endgenerate
    // the macros
`ifdef OT_S81SL_XS4_NARROW
    localparam integer PHOP = `OT_S81SL_XS4_PHOP, RHOP = `OT_S81SL_XS4_RHOP;
`elsif OT_S81SL_XS4_RDQ
    localparam integer PHOP = `OT_S81SL_XS4_PHOP, RHOP = `OT_S81SL_XS4_RHOP;
`else
    localparam integer PHOP = 0, RHOP = 0;
`endif
`ifdef OT_S81SL_XS4_NARROW
`define OT_XS4_RPN(m) ((m) + PHOP_R)
`else
`define OT_XS4_RPN(m) PHOP_R
`endif
`ifdef OT_S81SL_XS4_MUT_PHOP
    localparam integer PHOP_R = PHOP - 1;
`else
    localparam integer PHOP_R = PHOP;
`endif
`ifdef OT_S81SL_XS_XBPIPE
    generate if (`OT_S81SL_XS_XBPIPE < 1 || `OT_S81SL_XS_XBPIPE > 6 || PHOP != `OT_S81SL_XS_XBPIPE) begin : g_xb_bad
        OT_S81SL_XS_XBPIPE_must_be_1_to_6_and_equal_PHOP u_bad_define ();
    end endgenerate
`endif
`ifdef OT_S81SL_XS_RDHOP
    generate if (`OT_S81SL_XS_RDHOP < 1 || `OT_S81SL_XS_RDHOP > 6 || RHOP != `OT_S81SL_XS_RDHOP) begin : g_xh_bad
        OT_S81SL_XS_RDHOP_must_be_1_to_6_and_equal_RHOP_and_needs_XBPIPE_RDQ_or_NARROW u_bad_define ();
    end endgenerate
`endif
`ifndef OT_S81SL_XS4_BANKS
    wire [255:0] mrd [0:2][0:7];
    wire [63:0]  erd [0:2][0:1];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_bank
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_mac
            wire p_re, p_we; wire [6:0] p_ra, p_wa; wire [255:0] p_wd, p_wm;
            ot_s81sl_xs4_hop #(.W(8), .N(`OT_XS4_RPN(gm))) u_hr (.clk(clk), .d({mr_e[gm], mr_a[gm]}), .q({p_re, p_ra}));
`ifdef OT_S81SL_XS_XBPIPE
            // the write mask is one bit per 32 data bits (g_mk): 8 mask flops and wires a stage instead of 256
            wire [7:0] h_m, p_m;
            for (gj = 0; gj < 8; gj = gj + 1) begin : g_hm
                assign h_m[gj] = mw_m[gs][gm][32*gj]; assign p_wm[32*gj +: 32] = {32{p_m[gj]}};
            end
            ot_s81sl_xs4_hop #(.W(272), .N(PHOP)) u_hw (.clk(clk),
                .d({mw_e[gs][gm], mw_a[gs][gm], mw_d[gs][gm], h_m}), .q({p_we, p_wa, p_wd, p_m}));
`else
            ot_s81sl_xs4_hop #(.W(520), .N(PHOP)) u_hw (.clk(clk),
                .d({mw_e[gs][gm], mw_a[gs][gm], mw_d[gs][gm], mw_m[gs][gm]}), .q({p_we, p_wa, p_wd, p_wm}));
`endif
            ot_sram_1r1w_128x256_m1_r2c2 u_mem (
                .clk(clk), .r_ce_in(p_re), .r_addr_in(p_ra), .rd_out(mrd[gs][gm]),
                .w_ce_in(p_we), .w_addr_in(p_wa), .wd_in(p_wd), .w_mask_in(p_wm),
                .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(16'b0));
        end
        for (gc = 0; gc < 2; gc = gc + 1) begin : g_ex
            wire [19:0] ed_c = {gd_b[1024*gs + 522 +: 10], gd_b[1024*gs + 256 +: 10]};
`ifdef OT_S81SL_XS4_WREG
            reg [19:0] ed_w;                                     // ew / ea already W-staged in g_ew
            always @(posedge clk) ed_w <= ed_c;
`else
            wire [19:0] ed_w = ed_c;
`endif
            wire p_re, p_we; wire [6:0] p_ra, p_wa; wire [19:0] p_wd;
            ot_s81sl_xs4_hop #(.W(8), .N(PHOP_R)) u_hr (.clk(clk),
                .d({gc == 0 ? er0ce : er1ce, gc == 0 ? er0a : er1a}), .q({p_re, p_ra}));
            ot_s81sl_xs4_hop #(.W(28), .N(PHOP)) u_hw (.clk(clk), .d({ew[gs][gc], ea[gs], ed_w}), .q({p_we, p_wa, p_wd}));
            ot_sram_1r1w2c_128x64_m1 u_em (
                .wclk(clk), .rclk(clk), .r_ce_in(p_re), .r_addr_in(p_ra),
                .rd_out(erd[gs][gc]), .w_ce_in(p_we), .w_addr_in(p_wa),
                .wd_in({44'd0, p_wd}),
                .w_mask_in({44'd0, 20'hfffff}));
        end
    end endgenerate
`endif
    // ---- stage 2: table lookups (one-hot index lines) -> registered one-hot read-mux lines
    // q lookups L: v, s.  XS4-POR: the same split by table group as BF below (g_tg[g], g = 0..11: beats 8 g .. 8 g + 7 = lines
    // 96 p + 8 g + i); u_p takes the group's own table bits and each copy's 16 line bits of that group, and returns 3 bits a copy.
    wire qv [0:3]; wire [1:0] qs [0:3];
    wire [3:0] qpv [0:11]; wire [7:0] qps [0:11];                                // [copy L]
    generate for (gc = 0; gc < 12; gc = gc + 1) begin : g_qp
        wire [63:0] ln;                                                          // [16 L + 8 p + i]
        genvar gy;
        for (gy = 0; gy < 4; gy = gy + 1) begin : g_ln
            assign ln[16*gy +: 8]     = qln[gy][8*gc +: 8];
            assign ln[16*gy + 8 +: 8] = qln[gy][96 + 8*gc +: 8];
        end
        ot_s81sl_xs4_qpart u_p (.ln(ln), .v0(tqv[0][8*gc +: 8]), .v1(tqv[1][8*gc +: 8]),
            .s0(tqs[0][16*gc +: 16]), .s1(tqs[1][16*gc +: 16]), .v(qpv[gc]), .s(qps[gc]));
    end endgenerate
    generate for (gc = 0; gc < 4; gc = gc + 1) begin : g_qk
        reg v; reg [1:0] s; integer x;
        always @* begin
            v = 1'b0; s = 2'd0;
            for (x = 0; x < 12; x = x + 1) begin
`ifdef OT_S81SL_XS4_MUT_QPART
                if (x != 5)                                          // negative control: group 5 left out of the valid OR
`endif
                v = v | qpv[x][gc];
                s = s | qps[x][2*gc +: 2];
            end
        end
        assign qv[gc] = v; assign qs[gc] = s;
    end endgenerate
    // BF lookups (group k, copy c): lo entry 2 bu, hi entry 2 bu + 1.
    // XS4-POR (12-27, c3x routing knot): the AND-OR over the 80 lines is split by arrival-table group.  u_p of g_bp[g] takes table
    // group g's own bits (g_tg[12 + g]: beats 8 g .. 8 g + 7 = lines 40 p + 4 g + i, i = 0..3, both parities p) and each copy's 8
    // line bits of that group, and returns 6 bits a copy.  Each line bit goes to one group; no table bit is shipped to the copies.
    wire [7:0]  bpvl [0:9], bpvh [0:9]; wire [15:0] bpsl [0:9], bpsh [0:9];    // [copy = 2 k + c]
    generate for (gc = 0; gc < 10; gc = gc + 1) begin : g_bp
        wire [63:0] ln;                                                          // [8 copy + 4 p + i]
        genvar gy;
        for (gy = 0; gy < 8; gy = gy + 1) begin : g_ln
            assign ln[8*gy +: 4]     = bln1[gy / 2][gy % 2][4*gc +: 4];
            assign ln[8*gy + 4 +: 4] = bln1[gy / 2][gy % 2][40 + 4*gc +: 4];
        end
        ot_s81sl_xs4_bfpart u_p (.ln(ln), .v0(tbv[0][8*gc +: 8]), .v1(tbv[1][8*gc +: 8]),
            .s0(tbs[0][16*gc +: 16]), .s1(tbs[1][16*gc +: 16]), .vl(bpvl[gc]), .vh(bpvh[gc]), .sl(bpsl[gc]), .sh(bpsh[gc]));
    end endgenerate
    wire bvl [0:3][0:1], bvh [0:3][0:1]; wire [1:0] bsl [0:3][0:1], bsh [0:3][0:1];
    generate for (gc = 0; gc < 4; gc = gc + 1) begin : g_bk
        for (gj = 0; gj < 2; gj = gj + 1) begin : g_c
            reg vl, vh; reg [1:0] sl, sh; integer x;
            always @* begin
                vl = 1'b0; vh = 1'b0; sl = 2'd0; sh = 2'd0;
                for (x = 0; x < 10; x = x + 1) begin
`ifdef OT_S81SL_XS4_MUT_BFPART
                    if (x != 3)                                      // negative control: group 3 left out of the valid OR
`endif
                    begin vl = vl | bpvl[x][2*gc + gj];    vh = vh | bpvh[x][2*gc + gj]; end
                    sl = sl | bpsl[x][2*(2*gc + gj) +: 2]; sh = sh | bpsh[x][2*(2*gc + gj) +: 2];
                end
            end
            assign bvl[gc][gj] = vl; assign bvh[gc][gj] = vh; assign bsl[gc][gj] = sl; assign bsh[gc][gj] = sh;
        end
    end endgenerate
    // one-hot source decodes
`ifdef OT_S81SL_XS_MUT_BANK
    function automatic [2:0] soh_q0(input [1:0] s); soh_q0 = 3'b001 << (s == 2'd2 ? 2'd0 : s + 2'd1); endfunction
`else
    function automatic [2:0] soh_q0(input [1:0] s); soh_q0 = 3'b001 << s; endfunction
`endif
    function automatic [2:0] soh(input [1:0] s); soh = 3'b001 << s; endfunction
    wire [2:0] sq0 [0:1], sq1 [0:1], sbl [0:3][0:1], sbh [0:3][0:1];
    generate for (gc = 0; gc < 2; gc = gc + 1) begin : g_soh
        assign sq0[gc] = soh_q0(qs[gc]); assign sq1[gc] = soh(qs[2 + gc]);
        for (gj = 0; gj < 4; gj = gj + 1) begin : g_b
            assign sbl[gj][gc] = soh(bsl[gj][gc]); assign sbh[gj][gc] = soh(bsh[gj][gc]);
        end
    end endgenerate
    // registered lines: q0 / q1 slice j (32 b), source a, macro b (q0: macro b, q1: macro 4 + b)
    (* keep = "true" *) reg [95:0] ql0, ql1;   // [12 j + 4 a + b]
    (* keep = "true" *) reg [5:0]  es0, es1;   // [2 a + h]
    (* keep = "true" *) reg [767:0] bln;       // [192 k + 24 j + 8 a + m]
    integer j2, a2, b2, k2;
    always @(posedge clk) begin
        for (j2 = 0; j2 < 8; j2 = j2 + 1) for (a2 = 0; a2 < 3; a2 = a2 + 1) for (b2 = 0; b2 < 4; b2 = b2 + 1) begin
            ql0[12 * j2 + 4 * a2 + b2] <= sq0[j2 / 4][a2] && qms[j2 / 4][b2];
            ql1[12 * j2 + 4 * a2 + b2] <= sq1[j2 / 4][a2] && qms[2 + j2 / 4][b2];
        end
        for (a2 = 0; a2 < 3; a2 = a2 + 1) for (b2 = 0; b2 < 2; b2 = b2 + 1) begin
            es0[2 * a2 + b2] <= sq0[0][a2] && eg0[b2];
            es1[2 * a2 + b2] <= sq1[0][a2] && eg1[b2];
        end
        for (k2 = 0; k2 < 4; k2 = k2 + 1) for (j2 = 0; j2 < 8; j2 = j2 + 1)
            for (a2 = 0; a2 < 3; a2 = a2 + 1) for (b2 = 0; b2 < 8; b2 = b2 + 1)
                bln[192 * k2 + 24 * j2 + 8 * a2 + b2] <=
                    (j2 < 4 ? sbl[k2][(j2 / 2) % 2][a2] : sbh[k2][(j2 / 2) % 2][a2]) && bms[k2][(j2 / 2) % 2][b2];
    end
    // read faults (stage 2)
    reg rd_fault; reg conf; integer kc, kc2, mc;
    always @* begin
        conf = 1'b0;
        for (mc = 0; mc < 8; mc = mc + 1) for (kc = 0; kc < 4; kc = kc + 1) for (kc2 = 0; kc2 < kc; kc2 = kc2 + 1)
            if (bmr[kc][mc] && bmr[kc2][mc]) conf = 1'b1;
    end
    always @(posedge clk or negedge rst_l[30]) begin
        if (!rst_l[30]) rd_fault <= 1'b0;
        else begin
            if ((qg0f && !qv[0]) || (qg1f && !qv[2]) || qbad || (|bbad_k) || conf) rd_fault <= 1'b1;
            for (kc = 0; kc < 4; kc = kc + 1) if (bgf[kc] && (!bvl[kc][0] || !bvh[kc][0])) rd_fault <= 1'b1;
        end
    end
`ifdef OT_S81SL_XS4_RDQ
`ifndef OT_S81SL_XS4_BANKS
    // ---- RDQ: macro read landing pair (l = at the pin, only load of the pin; h = hop, feeds stage 3)
    wire [255:0] mrd_s [0:2][0:7];
    wire [19:0]  erd_s [0:2][0:1];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_rdq
        for (gm = 0; gm < 8; gm = gm + 1) begin : g_m
            (* keep = "true" *) reg [255:0] l;
            (* keep = "true" *) reg [255:0] h;
            always @(posedge clk) begin l <= mrd[gs][gm]; h <= l; end
            ot_s81sl_xs4_hop #(.W(256), .N(RHOP)) u_rh (.clk(clk), .d(h), .q(mrd_s[gs][gm]));
        end
        for (gc = 0; gc < 2; gc = gc + 1) begin : g_e
            (* keep = "true" *) reg [19:0] l;
            (* keep = "true" *) reg [19:0] h;
            always @(posedge clk) begin l <= erd[gs][gc][19:0]; h <= l; end
            ot_s81sl_xs4_hop #(.W(20), .N(RHOP)) u_rh (.clk(clk), .d(h), .q(erd_s[gs][gc]));
        end
    end endgenerate
`endif
    // the registered read-mux lines and the controller frame bits wait the same 2 edges
`ifdef OT_S81SL_XS4_BANKS
    (* keep = "true" *) reg [77:0]  bcx_p, bcx_s;     // {bc_hr[609:578], bc_hr[45:0]}
    (* keep = "true" *) reg [68:0]  bvc_p, bvc_s;
    always @(posedge clk) begin
        bcx_p <= {bc_hr[609:578], bc_hr[45:0]}; bvc_p <= bvc;
        bcx_s <= bcx_p; bvc_s <= bvc_p;
    end
    localparam integer XCT = RHOP + PHOP;
    wire [77:0] bcx_t; wire [68:0] bvc_t;
    ot_s81sl_xs4_hop #(.W(147), .N(XCT)) u_cf (.clk(clk), .d({bcx_s, bvc_s}), .q({bcx_t, bvc_t}));
`else
    (* keep = "true" *) reg [95:0]  ql0_p, ql1_p, ql0_s, ql1_s;
    (* keep = "true" *) reg [5:0]   es0_p, es1_p, es0_s, es1_s;
    (* keep = "true" *) reg [767:0] bln_p, bln_s;
    (* keep = "true" *) reg [77:0]  bcx_p, bcx_s;     // {bc_hr[609:578], bc_hr[45:0]}
    (* keep = "true" *) reg [68:0]  bvc_p, bvc_s;
    always @(posedge clk) begin
        ql0_p <= ql0; ql1_p <= ql1; es0_p <= es0; es1_p <= es1; bln_p <= bln;
        bcx_p <= {bc_hr[609:578], bc_hr[45:0]}; bvc_p <= bvc;
`ifdef OT_S81SL_XS4_MUT_RDQ
        ql0_s <= ql0; ql1_s <= ql1; es0_s <= es0; es1_s <= es1; bln_s <= bln;
`else
        ql0_s <= ql0_p; ql1_s <= ql1_p; es0_s <= es0_p; es1_s <= es1_p; bln_s <= bln_p;
`endif
        bcx_s <= bcx_p; bvc_s <= bvc_p;
    end
    localparam integer XCT = RHOP + PHOP;
    wire [95:0] ql0_t, ql1_t; wire [5:0] es0_t, es1_t; wire [767:0] bln_t; wire [77:0] bcx_t; wire [68:0] bvc_t;
    ot_s81sl_xs4_hop #(.W(192), .N(XCT)) u_cq (.clk(clk), .d({ql0_s, ql1_s}), .q({ql0_t, ql1_t}));
    ot_s81sl_xs4_hop #(.W(12), .N(XCT)) u_ce (.clk(clk), .d({es0_s, es1_s}), .q({es0_t, es1_t}));
    ot_s81sl_xs4_hop #(.W(768), .N(XCT)) u_cb (.clk(clk), .d(bln_s), .q(bln_t));
    ot_s81sl_xs4_hop #(.W(147), .N(XCT)) u_cf (.clk(clk), .d({bcx_s, bvc_s}), .q({bcx_t, bvc_t}));
`endif
`define OT_XS4_MRD(a, b) mrd_s[a][b]
`define OT_XS4_ERD(a, c, i) erd_s[a][c][i]
`define OT_XS4_QL0 ql0_t
`define OT_XS4_QL1 ql1_t
`define OT_XS4_ES0 es0_t
`define OT_XS4_ES1 es1_t
`define OT_XS4_BLN bln_t
    wire [31:0] fb_hi = bcx_t[77:46]; wire [45:0] fb_lo = bcx_t[45:0];
    wire [68:0] bvc_f = bvc_t;
`elsif OT_S81SL_XS4_NARROW
    // ---- NARROW read side.  C = the cycle in which main's ql0 / bln / es0 stand.  Node m: macro output stands in C + m,
    // landing flops l, h in C + m + 1 / + 2, node accumulator in C + m + 3; the last one (node 7) in C + 10.
    wire [1023:0] nacc [0:8];
    assign nacc[0] = 1024'd0;
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_nr
        wire [255:0] lh [0:2];
        for (gs = 0; gs < 3; gs = gs + 1) begin : g_s
            (* keep = "true" *) reg [255:0] l;
            (* keep = "true" *) reg [255:0] h;
            always @(posedge clk) begin l <= mrd[gs][gm]; h <= l; end
            wire [255:0] hq_s;
            ot_s81sl_xs4_hop #(.W(256), .N(RHOP)) u_rh (.clk(clk), .d(h), .q(hq_s));
            assign lh[gs] = hq_s;
        end
        // source picks for this column, [6 k + 3 half + a]: BF group k, plus q0 on group 0 (columns 0-3) and q1 on
        // group 1 (columns 4-7); half 0 / 1 = 32-b slices 0-3 / 4-7 (lo / hi beat of a BF unit)
        wire [23:0] sc, scd;
        for (gj = 0; gj < 4; gj = gj + 1) begin : g_k
            for (gc = 0; gc < 2; gc = gc + 1) begin : g_h
                for (ga = 0; ga < 3; ga = ga + 1) begin : g_a
                    wire qx = (gj == 0 && gm < 4) ? ql0[12 * (4 * gc) + 4 * ga + (gm % 4)] :
                              (gj == 1 && gm >= 4) ? ql1[12 * (4 * gc) + 4 * ga + (gm % 4)] : 1'b0;
                    assign sc[6 * gj + 3 * gc + ga] = bln[192 * gj + 24 * (4 * gc) + 8 * ga + gm] | qx;
                end
            end
        end
`ifdef OT_S81SL_XS4_MUT_NSEL
        localparam integer SN = (gm == 5) ? gm : gm + 1;
`else
        localparam integer SN = gm + 1;
`endif
        ot_s81sl_xs4_hop #(.W(24), .N(SN + RHOP + PHOP)) u_sd (.clk(clk), .d(sc), .q(scd));
        (* keep = "true" *) reg [95:0] sr;     // [24 k + 3 j + a]: one copy per 32 data bits
        (* keep = "true" *) reg [1023:0] ac;
        integer k, j, a, i; reg t;
        always @(posedge clk) begin
            for (k = 0; k < 4; k = k + 1) for (j = 0; j < 8; j = j + 1) for (a = 0; a < 3; a = a + 1)
                sr[24 * k + 3 * j + a] <= scd[6 * k + 3 * (j / 4) + a];
            // 32-b slices, not single bits: same logic, 32 assignments per node (yosys elaboration time)
            for (k = 0; k < 4; k = k + 1) for (j = 0; j < 8; j = j + 1)
                ac[256 * k + 32 * j +: 32] <= nacc[gm][256 * k + 32 * j +: 32] |
                    ({32{sr[24 * k + 3 * j + 0]}} & lh[0][32 * j +: 32]) | ({32{sr[24 * k + 3 * j + 1]}} & lh[1][32 * j +: 32]) |
                    ({32{sr[24 * k + 3 * j + 2]}} & lh[2][32 * j +: 32]);
        end
        assign nacc[gm + 1] = ac;
    end endgenerate
    // ---- end of chain: split q / BF with per-32-b copies of the head's family, taken along the same 10 edges
    reg nbf; always @(posedge clk) nbf <= |bgf;                           // stands in C
    wire nbf_d; ot_s81sl_xs4_hop #(.W(1), .N(8 + RHOP + PHOP)) u_nbf (.clk(clk), .d(nbf), .q(nbf_d));
    (* keep = "true" *) reg [1:0] nbf_m;
    (* keep = "true" *) reg [31:0] nfb;   // BF word: bt_d slices
    (* keep = "true" *) reg [15:0] nfq;   // q word: hq0 / hq1 slices
    integer nk;
    always @(posedge clk) begin
        nbf_m <= {2{nbf_d}};
        for (nk = 0; nk < 32; nk = nk + 1) nfb[nk] <= nbf_m[0];
        for (nk = 0; nk < 16; nk = nk + 1) nfq[nk] <= !nbf_m[1];
    end
    // ---- exponents: the six small exponent macros stay at main's edges; landing pair, select, then 8 plain edges
    (* keep = "true" *) reg [5:0] es0_p, es1_p, es0_s, es1_s;
    always @(posedge clk) begin es0_p <= es0; es1_p <= es1; es0_s <= es0_p; es1_s <= es1_p; end
    wire [19:0] erd_s [0:2][0:1];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_ner
        for (gc = 0; gc < 2; gc = gc + 1) begin : g_e
            (* keep = "true" *) reg [19:0] l;
            (* keep = "true" *) reg [19:0] h;
            always @(posedge clk) begin l <= erd[gs][gc][19:0]; h <= l; end
            ot_s81sl_xs4_hop #(.W(20), .N(RHOP)) u_rh (.clk(clk), .d(h), .q(erd_s[gs][gc]));
        end
    end endgenerate
    // controller frame bits wait the same 10 edges as the data
    wire [77:0] bcx_t; wire [68:0] bvc_t;
    ot_s81sl_xs4_hop #(.W(147), .N(10 + RHOP + PHOP)) u_nf (.clk(clk), .d({bc_hr[609:578], bc_hr[45:0], bvc}), .q({bcx_t, bvc_t}));
`define OT_XS4_ERD(a, c, i) erd_s[a][c][i]
    wire [5:0] es0_t, es1_t;
    ot_s81sl_xs4_hop #(.W(12), .N(RHOP + PHOP)) u_nes (.clk(clk), .d({es0_s, es1_s}), .q({es0_t, es1_t}));
`define OT_XS4_ES0 es0_t
`define OT_XS4_ES1 es1_t
    wire [31:0] fb_hi = bcx_t[77:46]; wire [45:0] fb_lo = bcx_t[45:0];
    wire [68:0] bvc_f = bvc_t;
`else
`define OT_XS4_MRD(a, b) mrd[a][b]
`define OT_XS4_ERD(a, c, i) erd[a][c][i]
`define OT_XS4_QL0 ql0
`define OT_XS4_QL1 ql1
`define OT_XS4_ES0 es0
`define OT_XS4_ES1 es1
`define OT_XS4_BLN bln
    wire [31:0] fb_hi = bc_hr[609:578]; wire [45:0] fb_lo = bc_hr[45:0];
    wire [68:0] bvc_f = bvc;
`endif
`ifdef OT_S81SL_XS4_NARROW
    // ---- NARROW output registers (stand in C + 11 = main's + 10)
    reg [255:0] hq0, hq1; reg [9:0] he0_e, he1_e; reg [1023:0] bt_d; wire [9:0] he0, he1;
    integer j3, i3, a3, b3; reg acc0, acc1;
    always @(posedge clk) begin
        for (i3 = 0; i3 < 8; i3 = i3 + 1) begin
            hq0[32 * i3 +: 32] <= nacc[8][32 * i3 +: 32] & {32{nfq[i3]}};
            hq1[32 * i3 +: 32] <= nacc[8][256 + 32 * i3 +: 32] & {32{nfq[8 + i3]}};
        end
        for (i3 = 0; i3 < 32; i3 = i3 + 1) bt_d[32 * i3 +: 32] <= nacc[8][32 * i3 +: 32] & {32{nfb[i3]}};
        for (i3 = 0; i3 < 10; i3 = i3 + 1) begin
            acc0 = 1'b0; acc1 = 1'b0;
            for (a3 = 0; a3 < 3; a3 = a3 + 1) for (b3 = 0; b3 < 2; b3 = b3 + 1) begin
                acc0 = acc0 | (`OT_XS4_ES0[2 * a3 + b3] & `OT_XS4_ERD(a3, 0, 10 * b3 + i3));
                acc1 = acc1 | (`OT_XS4_ES1[2 * a3 + b3] & `OT_XS4_ERD(a3, 1, 10 * b3 + i3));
            end
            he0_e[i3] <= acc0; he1_e[i3] <= acc1;
        end
    end
    ot_s81sl_xs4_hop #(.W(20), .N(8)) u_nhe (.clk(clk), .d({he0_e, he1_e}), .q({he0, he1}));
`else
`ifdef OT_S81SL_XS4_BANKS
    // ---- BANKS: the three bank blocks; stage 3 lives in them, the partials are ORed here
    wire [55:0] mr_a_v; wire [7:0] mr_e_v;
    generate for (gm = 0; gm < 8; gm = gm + 1) begin : g_mrv
        assign mr_a_v[7*gm +: 7] = mr_a[gm]; assign mr_e_v[gm] = mr_e[gm];
    end endgenerate
    wire [255:0] bhq0 [0:2], bhq1 [0:2]; wire [9:0] bhe0 [0:2], bhe1 [0:2]; wire [1023:0] bbt [0:2];
    generate for (gs = 0; gs < 3; gs = gs + 1) begin : g_bank
        wire [31:0] q0b, q1b; wire [255:0] blnb;
        for (gm = 0; gm < 32; gm = gm + 1) begin : g_lq
            assign q0b[gm] = ql0[12 * (gm / 4) + 4 * gs + (gm % 4)];
            assign q1b[gm] = ql1[12 * (gm / 4) + 4 * gs + (gm % 4)];
        end
        for (gm = 0; gm < 256; gm = gm + 1) begin : g_lb
            assign blnb[gm] = bln[192 * (gm / 64) + 24 * ((gm / 8) % 8) + 8 * gs + (gm % 8)];
        end
        ot_s81sl_xs4_bank #(.BANK(gs)) u_b (.clk(clk), .rst_e(rst_e[gs]), .rst_w(rst_l[29:28]), .rst_x(rst_l[30]),
            .g_v(g_v_g[gs]), .g_fam(g_fam_g[gs]), .g_idx(g_idx_g[7*gs +: 7]), .g_d(g_d_g[1024*gs +: 1024]),
            .o_gw(o_gw), .o_gwf(o_gwf), .o_gwp(o_gwp), .mr_e(mr_e_v), .mr_a(mr_a_v),
            .er0ce(er0ce), .er1ce(er1ce), .er0a(er0a), .er1a(er1a),
            .ql0(q0b), .ql1(q1b), .es0(es0[2*gs +: 2]), .es1(es1[2*gs +: 2]), .bln(blnb),
            .hq0(bhq0[gs]), .hq1(bhq1[gs]), .he0(bhe0[gs]), .he1(bhe1[gs]), .bt_d(bbt[gs]));
    end endgenerate
    wire [255:0] hq0 = bhq0[0] | bhq0[1] | bhq0[2];
`ifdef OT_S81SL_XS4_MUT_BDROP
    // negative control: bank 2 left out of the BF word only (its macros stay in use, so the pin-level miter keeps its ports)
    wire [1023:0] bt_d = bbt[0] | bbt[1];
`else
    wire [1023:0] bt_d = bbt[0] | bbt[1] | bbt[2];
`endif
    wire [255:0] hq1 = bhq1[0] | bhq1[1] | bhq1[2];
    wire [9:0] he0 = bhe0[0] | bhe0[1] | bhe0[2], he1 = bhe1[0] | bhe1[1] | bhe1[2];
`else
    // ---- stage 3: output registers (AND-OR of the registered lines)
    reg [255:0] hq0, hq1; reg [9:0] he0, he1; reg [1023:0] bt_d;
    integer j3, i3, a3, b3, k3; reg acc0, acc1;
    always @(posedge clk) begin
        for (j3 = 0; j3 < 8; j3 = j3 + 1) for (i3 = 0; i3 < 32; i3 = i3 + 1) begin
            acc0 = 1'b0; acc1 = 1'b0;
            for (a3 = 0; a3 < 3; a3 = a3 + 1) for (b3 = 0; b3 < 4; b3 = b3 + 1) begin
                acc0 = acc0 | (`OT_XS4_QL0[12 * j3 + 4 * a3 + b3] & `OT_XS4_MRD(a3, b3)[32 * j3 + i3]);
                acc1 = acc1 | (`OT_XS4_QL1[12 * j3 + 4 * a3 + b3] & `OT_XS4_MRD(a3, 4 + b3)[32 * j3 + i3]);
            end
            hq0[32 * j3 + i3] <= acc0; hq1[32 * j3 + i3] <= acc1;
        end
        for (i3 = 0; i3 < 10; i3 = i3 + 1) begin
            acc0 = 1'b0; acc1 = 1'b0;
            for (a3 = 0; a3 < 3; a3 = a3 + 1) for (b3 = 0; b3 < 2; b3 = b3 + 1) begin
                acc0 = acc0 | (`OT_XS4_ES0[2 * a3 + b3] & `OT_XS4_ERD(a3, 0, 10 * b3 + i3));
                acc1 = acc1 | (`OT_XS4_ES1[2 * a3 + b3] & `OT_XS4_ERD(a3, 1, 10 * b3 + i3));
            end
            he0[i3] <= acc0; he1[i3] <= acc1;
        end
        for (k3 = 0; k3 < 4; k3 = k3 + 1) for (j3 = 0; j3 < 8; j3 = j3 + 1) for (i3 = 0; i3 < 32; i3 = i3 + 1) begin
            acc0 = 1'b0;
            for (a3 = 0; a3 < 3; a3 = a3 + 1) for (b3 = 0; b3 < 8; b3 = b3 + 1)
                acc0 = acc0 | (`OT_XS4_BLN[192 * k3 + 24 * j3 + 8 * a3 + b3] & `OT_XS4_MRD(a3, b3)[32 * j3 + i3]);
            bt_d[256 * k3 + 32 * j3 + i3] <= acc0;
        end
    end
`endif
`endif

    // ================================================================== frame word: f_bus -> lane (dsfd_pq_lx STATIC_X2)
    wire [1633:0] f_bus;
`ifdef OT_S81SL_XS_MUT_QSWAP
    assign f_bus = {fb_hi, hq1, he0, hq0, he1, fb_lo, bt_d};
`else
    assign f_bus = {fb_hi, hq0, he0, hq1, he1, fb_lo, bt_d};
`endif
    wire        l_cfg = f_bus[1633]; wire [9:0] l_ph = f_bus[1632:1623]; wire [2:0] l_np = f_bus[1622:1620];
    wire        l_go = f_bus[1619]; wire l_qv = f_bus[1615]; wire [7:0] l_p = f_bus[1614:1607];
    wire [2:0]  l_qb = f_bus[1606:1604]; wire [1:0] l_sv = f_bus[1603:1602];
    wire [255:0] l_q0 = f_bus[1601:1346]; wire [9:0] l_e0 = f_bus[1345:1336];
    wire [255:0] l_q1 = f_bus[1335:1080]; wire [9:0] l_e1 = f_bus[1079:1070]; wire [2:0] l_qp = f_bus[1069:1067];
    wire [282:0] l_x0 = {l_qv, l_sv, l_qp, l_p, l_qb, l_e0, l_q0};
    wire [265:0] l_x1 = {l_e1, l_q1};
    wire [14:0]  l_cc = {l_np, l_ph, l_cfg, l_go};
    wire [1067:0] l_xb = {f_bus[1023:0], f_bus[1055:1024], f_bus[1059:1056], f_bus[1062:1060], f_bus[1063],
                          f_bus[1066:1064], f_bus[1618]};
`ifdef OT_S81SL_XS4_NARROW
    // controller bits only, undelayed (as RDQ); the fault OUTPUT is delayed by the 10 NARROW edges below
    wire collision = (bc_hr[39] && (bc_hr[591] || bc_hr[595] || bc_hr[609])) || (bc_hr[594] && bc_hr[591]);
`elsif OT_S81SL_XS4_RDQ
    // the collision term reads controller bits only (f_bus[1063] = bc_hr[39], [1618] = bc_hr[594], l_qv = bc_hr[591],
    // l_go = bc_hr[595], l_cfg = bc_hr[609]): it keeps the undelayed bits, so the whole sticky fault state keeps the
    // default form's edges and the fault OUTPUT is delayed by the 2 RDQ edges below
    wire collision = (bc_hr[39] && (bc_hr[591] || bc_hr[595] || bc_hr[609])) || (bc_hr[594] && bc_hr[591]);
`else
    wire collision = (f_bus[1063] && (l_qv || l_go || l_cfg)) || (f_bus[1618] && l_qv);
`endif
    wire [1100:0] word_b = {l_xb[535:0], l_cc, l_xb[1067:802], 17'd0, l_xb[801:536], 1'b1};   // bv = 1
    wire [1100:0] word_q = {536'd0, l_cc, l_x1, l_x0, l_qv | l_go | l_cfg};                    // bv = 0
    reg [1100:0] xw_l;
    integer kw;
    always @(posedge clk) for (kw = 0; kw < 1101; kw = kw + 1) xw_l[kw] <= bvc_f[kw / 16] ? word_b[kw] : word_q[kw];
    reg collision_fault, lx_fault;
    always @(posedge clk or negedge rst_l[30])
        if (!rst_l[30]) begin collision_fault <= 1'b0; lx_fault <= 1'b0; end
        else begin
            if (collision) collision_fault <= 1'b1;
            lx_fault <= o_ff | collision | collision_fault;
        end
    reg [1100:0] xw_q;
    always @(posedge clk) xw_q <= xw_l;
`ifdef OT_S81SL_XS4_MUT_XOUT
    localparam integer XOUT_N = (`OT_S81SL_XS4_XOUT > 0) ? `OT_S81SL_XS4_XOUT - 1 : 0;
`else
    localparam integer XOUT_N = `OT_S81SL_XS4_XOUT;
`endif
    // XOUT data chain: one named register per stage (a reg array would be inferred as a memory and lose the keep)
    wire [1100:0] xo_c [0:XOUT_N];
    assign xo_c[0] = xw_q;
    genvar xo_i;
    generate for (xo_i = 0; xo_i < XOUT_N; xo_i = xo_i + 1) begin : g_xo
        (* keep = "true" *) reg [1100:0] r;
        always @(posedge clk) r <= xo_c[xo_i];
        assign xo_c[xo_i+1] = r;
    end endgenerate
    assign xw_d = xo_c[XOUT_N];
    assign xw_v = xo_c[XOUT_N][0];

    // ================================================================== sticky fault (registered output)
    reg fault_p;   // the sticky fault flop of the selected form; the XOUT chain (default 0 = wire) follows it
`ifdef OT_S81SL_XS4_NARROW
    reg fault_i;
    always @(posedge clk or negedge rst_l[30])
        if (!rst_l[30]) fault_i <= 1'b0;
        else if (is_fault || cal_fault || ctl_fault || wr_fault || rd_fault || lx_fault) fault_i <= 1'b1;
    wire fault_t;
    ot_s81sl_xs4_hop #(.W(1), .N(9 + RHOP + PHOP)) u_nx (.clk(clk), .d(fault_i), .q(fault_t));
    always @(posedge clk) fault_p <= fault_t;
`elsif OT_S81SL_XS4_RDQ
    reg fault_i, fault_h;
    always @(posedge clk or negedge rst_l[30])
        if (!rst_l[30]) fault_i <= 1'b0;
        else if (is_fault || cal_fault || ctl_fault || wr_fault || rd_fault || lx_fault) fault_i <= 1'b1;
    wire fault_t;
    ot_s81sl_xs4_hop #(.W(1), .N(RHOP + PHOP)) u_cx (.clk(clk), .d(fault_h), .q(fault_t));
    always @(posedge clk) fault_h <= fault_i;
    always @(posedge clk) fault_p <= fault_t;
`else
    always @(posedge clk or negedge rst_l[30])
        if (!rst_l[30]) fault_p <= 1'b0;
        else if (is_fault || cal_fault || ctl_fault || wr_fault || rd_fault || lx_fault) fault_p <= 1'b1;
`endif
    // XOUT fault chain: the same XOUT edges as xw_v / xw_d; each stage has the async reset of the sticky flag
    wire fo_c [0:XOUT_N];
    assign fo_c[0] = fault_p;
    genvar fo_i;
    generate for (fo_i = 0; fo_i < XOUT_N; fo_i = fo_i + 1) begin : g_fo
        (* keep = "true" *) reg r;
`ifdef OT_S81SL_XS4_MUT_FRST
        always @(posedge clk) r <= fo_c[fo_i];
`else
        always @(posedge clk or negedge rst_l[30])
            if (!rst_l[30]) r <= 1'b0;
            else r <= fo_c[fo_i];
`endif
        assign fo_c[fo_i+1] = r;
    end endgenerate
    always @* fault = fo_c[XOUT_N];
`undef OT_XS4_MRD
`undef OT_XS4_ERD
`undef OT_XS4_QL0
`undef OT_XS4_QL1
`undef OT_XS4_ES0
`undef OT_XS4_ES1
`undef OT_XS4_BLN
endmodule
`undef OT_S81SL_XS4_ROM
