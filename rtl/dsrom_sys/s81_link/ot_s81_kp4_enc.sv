`timescale 1ns/1ps
// ---------------------------------------------------------------------------------------------------------------
// ot_s81_kp4_enc (s81-die-rtl-bind 2026-10-14, die item F10; STREAMING rewrite S81-KP4 2026-10-17): the transmit FEC of
// one S81 die link -- RS(544,514) "KP4" (GF(2^10), p = x^10 + x^3 + 1, g(x) = prod_{j=0..29} (x - alpha^j)), owner
// decision 2026-10-06: full KP4 FEC on every off-package link.  Reference model and frame: tools/s81_link/rs544.py.
//   in : one 512-b lane beat a cycle (the collective gearbox beat; the stream never stalls), tx_v = beat present
//   out: one 544-b PMA word a cycle: an FEC frame = 10 words = one codeword {header 20 = {AM 12'hA5C, seq 8},
//        10 beats, parity 30 symbols}; word w = codeword bits [5439 - 544 w -: 544]
// STRUCTURE (S81-KP4 10-17; replaces the A -> E -> O frame copies of 8cd04168b, whose 5,200-bit barrel window
// {60'b0, e_m} << 520 ph and 10:1 output select gave ph a fanout of 6,446, an 18-level setup path and 17,084 sinks):
//   * the parity LFSR runs ON THE ARRIVING STREAM: chunk k (52 symbols = 520 bits, 6 leading zero symbols in chunk 0)
//     lies inside {beat k-1, beat k} at a FIXED offset per k (8 k bits apart), so the window is a 10:1 one-hot select
//     over two registered beats (local wires, replicated select registers), never a barrel shifter;
//   * next rem = A rem ^ P0 ch[259:0] ^ P1 ch[519:260] (ot_s81_kp4_enc_mat.svh, tools/s81_link/gen_kp4_linear.py):
//     the two window parts are computed a cycle ahead and registered (wb), only A rem (<= 173 inputs) is in the loop;
//   * the beats wait in a 6-deep register delay line d0..d5; PMA word w is a 10:1 one-hot select over {d5, d4} at a
//     fixed offset per w (32 w bits apart; word 0 starts with the header, word 9 ends with the parity).
//   Schedule (fixed cycles, t_k = the cycle beat k sits in d0): chunk window ch at t_k + 1, wb at t_k + 3, rem after
//   chunk k at t_k + 4, parity par from t_9 + 5, PMA word w in p_d at t_k + 6.  RTL latency port -> p_d 7 cycles
//   (8cd04168b: 21).  Registers: ~6.4k (8cd04168b: 17.1k).  The tile adds one pin register per port (recipe 3/4).
// The PMA side runs continuously from the first full frame on (p_v); before it the PMA carries zero words (no AM:
// the receiver stays in hunt).  Every output leaves a flop.  Reset: regional synchronous tree, control only.
// MUT 1: parity symbol 7 inverted (the receive side must see a nonzero syndrome) -- bench mutant.
// PPCYC (opt-in, default 0 = the form above, S81-TYPES-9-RCK 11-08, COORD +1 pin cycle ch_q -> pp): the two window
//   matrices are computed as FOUR registered partial products pq0..3 (one per 130-bit chunk-select copy of ch_q,
//   ot_s81_kp4_enc_mat_q4.svh = the exact mask split of ot_s81_kp4_enc_mat.svh) and pp0 = pq0 ^ pq1, pp1 = pq2 ^ pq3
//   one stage later.  Every stage after ch moves one cycle (pp t_k + 3, wb t_k + 4, rem t_k + 5, par t_9 + 6) and the
//   beat delay line grows by one (d6), so PMA word w is in p_d at t_k + 7: port -> p_d latency 7 -> 8 cycles, the
//   stream is otherwise identical (bench: p_v / p_d equal one cycle later, fault equal on the same cycle).
// OT_S81_KP4_ENC_LA (opt-in define, DIE-S81-85 11-09; undefined = the forms above, netlist unchanged): EVALUATION-
//   DOMAIN state.  g(x) = prod (x - alpha^j), so the evaluation map Q: R -> (R(alpha^j))_j=0..29 diagonalises the
//   chunk advance A (Q A = D Q, D = 30 constant GF(2^10) multipliers by alpha^(52 j): block diagonal, rows <= 8
//   inputs).  rem_q then holds S = Q R: rem_q <= (f0w ? 0 : D rem_q) ^ wb with wb = (Q P) ch (same pipeline, same
//   masks shape; ot_s81_kp4_enc_la_mat[_q4].svh, tools/s81_link/gen_kp4_enc_la.py).  The 300 x 300 dense work moves
//   out of the loop: parity = Q^-1 S_9 read from rem_s (a kept same-D copy of rem_q, so the loop flops only feed
//   their own D block) as four registered 75-column partials pi0..3 (<= 51 inputs each, free-
//   running) XORed into the word-9 select in place of par.  pi holds Q^-1 S_9 in exactly the cycle par did, so
//   p_v / p_d / fault are cycle-identical to the define-off module: NO extra latency (pin cycles +0).
//   Bench tb_kp4_enc_la.sv (lock-step vs the define-off copy); mutants: OT_S81_KP4_ENC_LA_MUTPOW (D = alpha^(51 j)),
//   RCKRF_MUT_LA_LANE (S_0 lane fed from S_1's D row).
// OT_S81_KP4_ENC_PW16 (opt-in define, FABLE-FIX-HEAD-SD9F 11-18; undefined = the forms above, netlist unchanged; PPCYC 0
//   only): the window rank ch_q -> pp0/pp1 (two 260-input rows per output = an 8-level XOR tree, the one failing routed
//   setup family of hd_serdes: sd9f -105.9 ps, sd9g3 -184.1 ps, 7.7 levels / 507-590 ps of logic in the stage) is cut into
//   16 registered partials pw[k] (ch_q[33 k +: 33], <= 26 inputs = 5 levels; ot_s81_kp4_enc[_la]_mat_w16.svh,
//   tools/s81_link/split_kp4_window_n.py) and wb <= XOR of the 16 (the stage that had one XOR level).  pw sits in the
//   pp stage and wb in the wb stage: p_v / p_d / fault are cycle-identical to the define-off module, NO extra latency.
//   Bench run_kp4_enc_la_bench.sh (lock-step vs the define-off copy); mutant RCKRF_MUT_PW16 (partial 5 dropped).
// ---------------------------------------------------------------------------------------------------------------
`ifdef OT_S81_KP4_ENC_PIS
`define OT_S81_KP4_ENC_PIS_DEF 1
`else
`define OT_S81_KP4_ENC_PIS_DEF 0
`endif
module ot_s81_kp4_enc #(parameter integer MUT = 0, parameter integer PIN_FAULT = 0, parameter integer H0_SEQ_ONLY = 0,
    parameter integer PPCYC = 0,
    parameter integer PIS = `OT_S81_KP4_ENC_PIS_DEF) (
    input  wire          clk,
    input  wire          rst_n,
    input  wire          tx_v,
    input  wire [511:0]  tx_d,
    output reg           p_v,
    output reg  [543:0]  p_d,
    output wire          fault          // a cycle without a beat once the stream has started (sticky)
);
`include "ot_s81_gf1024.svh"
    localparam integer NP = 30;
    localparam integer NRC = 4;          // chunk-select copies (130 window bits each)
    localparam integer NRO = 17;         // word-select copies (32 PMA bits each)
    wire [3:0] rs_n;
    ot_s81_kp4_rst #(.NL(4)) u_rst (.clk(clk), .rst_n(rst_n), .rs_n(rs_n));
    // ---------------- input side: beat phase, header, beat delay line
    reg        run;
    (* keep = 1, dont_touch = 1 *) reg flt; // preserve the internal sticky state apart from its optional face copy
    reg  [3:0] ph;                       // index of the beat arriving at the port
    reg  [7:0] seq;
    // H0_SEQ_ONLY=1 (S81-TYPES-7-RCK 11-08): only the seq byte of the header is a register; the constant 12'hA5C part
    // is a wire.  The original form keeps 12 never-reset flops whose D is a constant; synthesis folds them while LEC
    // treats their pre-load value as free (TX vC/vD: 24 differs on ch_q[448..471]).  h0 is only read when sk[*][0]
    // marks a beat-0 chunk, i.e. after a load, so outputs are identical.  Default 0 = original RTL for all other users.
    wire [19:0] h0;
    reg  [19:0] h0_r;                    // header of the frame whose beats are in flight (loaded with beat 0)
    reg  [7:0]  h0_s;
    assign h0 = (H0_SEQ_ONLY != 0) ? {12'hA5C, h0_s} : h0_r;
    reg  [511:0] d0, d1, d2, d3, d4, d5, d6, d7;   // d7 only read with PO = 2
    wire       st = tx_v || run;         // a beat enters d0 this cycle
    (* keep *) reg [9:0] sk [0:NRC-1];   // one-hot beat index of d0 (zero = no beat), NRC copies
    always @(posedge clk) begin
        d0 <= tx_d; d1 <= d0; d2 <= d1; d3 <= d2; d4 <= d3; d5 <= d4; d6 <= d5; d7 <= d6;
        if (st && ph == 4'd0) begin
            if (H0_SEQ_ONLY != 0) h0_s <= seq;
            else h0_r <= {12'hA5C, seq};
        end
    end
    integer i;
    always @(posedge clk)
        if (!rs_n[0]) begin
            run <= 1'b0; flt <= 1'b0; ph <= 4'd0; seq <= 8'd0;
            for (i = 0; i < NRC; i = i + 1) sk[i] <= 10'd0;
        end else begin
            if (tx_v) run <= 1'b1;
            if (run && !tx_v) flt <= 1'b1;
            if (st) begin
                ph <= (ph == 4'd9) ? 4'd0 : ph + 1'b1;
                if (ph == 4'd0) seq <= seq + 1'b1;
            end
            for (i = 0; i < NRC; i = i + 1) sk[i] <= st ? (10'd1 << ph) : 10'd0;
        end
    // ---------------- chunk window: chunk k = {d1, d0}[591 - 8k -: 520]; chunk 0 = {60'b0, h0, d0[511:72]}
    wire [1023:0] wd = {d1, d0};
    wire [519:0]  src [0:9];
    genvar gk, gb;
    generate for (gk = 0; gk < 10; gk = gk + 1) begin : g_src
        if (gk == 0) begin : g0
            assign src[gk] = {60'b0, h0, d0[511:72]};
        end else begin : gn
            assign src[gk] = wd[591 - 8 * gk -: 520];
        end
    end endgenerate
    // OT_S81_KP4_ENC_CHS (opt-in define, SERDES-ECO-STG 12-06; undefined = unchanged netlist; needs OT_S81_KP4_ENC_PW16, PPCYC 0):
    // one register rank on ch_q in front of the 16 window partials (ch_q -> ch_s -> pw): the 520 chunk-window flops fan out
    // to the 16 x 300 partial trees across the encoder (serdes__t1__clfe1f0815 GRT estimate ch_q[409] -> pw[3690] -143 ps,
    // 65 endpoints); the rank sits with the partial trees.  +1 ck on the parity path only, so every later stage index
    // moves one stage exactly as under PPCYC (PX below): TX latency +1 ck, same stream.  ENCCHS_MUT_NOSHIFT (bench only):
    // the rank without the stage shift -> parity one cycle late against the data, the link bench must FAIL.
`ifdef OT_S81_KP4_ENC_CHS
`ifdef ENCCHS_MUT_NOSHIFT
    localparam integer PX = PPCYC;
`else
    localparam integer PX = PPCYC + 1;
`endif
`else
    localparam integer PX = PPCYC;
`endif
    // PIS (parameter; opt-in define OT_S81_KP4_ENC_PIS sets 1, default 0 = unchanged netlist; needs OT_S81_KP4_ENC_LA): a register
    // rank inside the look-ahead parity trees (rem_s -> 16 partials of <= 19 inputs -> pi0..3).  As one rank, the trees are
    // shared by synthesis into ~35 stages (serdes__t14 placed: 896 ps of data in 833 ps).  The rank is AFTER rem, so the
    // loop timing is unchanged and only the output side (word select, data taps, p_v) moves one stage: TX latency +1 ck,
    // same stream.  ENCPIS_MUT_NOSHIFT / ENCPIS_MUT_DROP (bench only): output side not moved / partial 5 dropped.
`ifdef ENCPIS_MUT_NOSHIFT
    localparam integer PO = PX;
`else
    localparam integer PO = PX + ((PIS != 0) ? 1 : 0);
`endif
    reg  [519:0] ch_q;
    wire [519:0] ch_n;
    generate for (gb = 0; gb < 520; gb = gb + 1) begin : g_chm
        wire [9:0] s;
        for (gk = 0; gk < 10; gk = gk + 1) begin : g_s
            assign s[gk] = src[gk][gb];
        end
        assign ch_n[gb] = |(s & sk[gb / 130]);
    end endgenerate
    // ---------------- parity: window parts registered (wb), state loop rem
    wire [299:0] e_ar, e_p0, e_p1;
`ifdef OT_S81_KP4_ENC_LA
    // rem_q and its copy rem_s share one D: both kept (ot_keep_regs.tcl) so opt_merge cannot fold them back
    (* keep = 1, dont_touch = 1 *) reg [299:0] rem_q;
    reg  [299:0] pp0, pp1, wb, par;
    wire [299:0] e_pi0, e_pi1, e_pi2, e_pi3;
    (* keep = 1, dont_touch = 1 *) reg [299:0] rem_s; // copy of rem_q (same D): the only Q^-1 load, so the loop
                                                      // flops drive just their <= 10 D rows (no shared XOR nodes)
`ifdef OT_S81_KP4_ENC_LA_MUTPOW
`include "ot_s81_kp4_enc_la_mat_mut.svh"
`else
`include "ot_s81_kp4_enc_la_mat.svh"
`endif
`else
    reg  [299:0] rem_q, pp0, pp1, wb, par;
`include "ot_s81_kp4_enc_mat.svh"
`endif
    // control pipeline: chunk-0 / chunk-9 flags at the ch, (pq,) pp, wb and rem stages
    reg  [4:0] f0, f9;                   // [0] = ch stage, [1+P] = pp stage, [2+P] = wb stage, [3+P] = rem (par load)
    (* keep *) reg [3:0] f0w;            // chunk-0 flag at the wb stage, 4 copies (75 rem bits each)
    always @(posedge clk) begin
        ch_q <= ch_n;
        wb <= wb_n;
    end
    wire [299:0] wb_n;
    wire [519:0] ch_q_face = ch_q;
    generate if (PPCYC != 0) begin : g_ppc
        // +1 pin cycle: four registered partial products, one per 130-bit ch_q select copy
        assign wb_n = pp0 ^ pp1;
        wire [299:0] e_q0, e_q1, e_q2, e_q3;
`ifdef OT_S81_KP4_ENC_LA
`ifdef OT_S81_KP4_ENC_LA_MUTPOW
`include "ot_s81_kp4_enc_la_mat_mut_q4.svh"
`else
`include "ot_s81_kp4_enc_la_mat_q4.svh"
`endif
`else
`include "ot_s81_kp4_enc_mat_q4.svh"
`endif
        reg  [299:0] pq0, pq1, pq2, pq3;
        always @(posedge clk) begin
            pq0 <= e_q0; pq1 <= e_q1; pq2 <= e_q2; pq3 <= e_q3;
`ifdef RCKRF_MUT_PPCYC
            pp0 <= pq0; pp1 <= pq2 ^ pq3;        // bench mutant: partial 1 dropped
`else
            pp0 <= pq0 ^ pq1; pp1 <= pq2 ^ pq3;
`endif
        end
`ifdef OT_S81_KP4_ENC_PW16
    end else if (1) begin : g_pw
        // 0 cycles: 16 registered partials in the pp stage, their XOR in the wb stage (pp0 / pp1 unused)
        wire [16*300-1:0] e_w;
`ifdef OT_S81_KP4_ENC_CHS
        (* keep = 1 *) reg [519:0] ch_q;          // the rank: shadows the chunk-window register for the partial matrices below
        always @(posedge clk) ch_q <= ch_q_face;
`endif
`ifdef OT_S81_KP4_ENC_LA
`include "ot_s81_kp4_enc_la_mat_w16.svh"
`else
`include "ot_s81_kp4_enc_mat_w16.svh"
`endif
        reg  [16*300-1:0] pw;
        always @(posedge clk) pw <= e_w;
        genvar gw;
        for (gw = 0; gw < 300; gw = gw + 1) begin : g_wb
            wire [15:0] t;
            genvar gp;
            for (gp = 0; gp < 16; gp = gp + 1) begin : g_t
`ifdef RCKRF_MUT_PW16
                assign t[gp] = (gp == 5) ? 1'b0 : pw[gp * 300 + gw];        // bench mutant: partial 5 dropped
`else
                assign t[gp] = pw[gp * 300 + gw];
`endif
            end
            assign wb_n[gw] = ^t;
        end
`endif
    end else begin : g_pp
        assign wb_n = pp0 ^ pp1;
        always @(posedge clk) begin pp0 <= e_p0; pp1 <= e_p1; end
    end endgenerate
    always @(posedge clk)
        if (!rs_n[1]) begin f0 <= 5'd0; f9 <= 5'd0; f0w <= 4'd0; end
        else begin
            f0 <= {f0[3:0], sk[0][0]};
            f9 <= {f9[3:0], sk[0][9]};
            f0w <= {4{f0[1 + PX]}};
        end
    genvar gr;
    generate for (gr = 0; gr < 300; gr = gr + 1) begin : g_rem
`ifdef RCKRF_MUT_LA_LANE
        always @(posedge clk) rem_q[gr] <= (f0w[gr / 75] ? 1'b0 : e_ar[gr < 10 ? gr + 10 : gr]) ^ wb[gr];
`else
        always @(posedge clk) rem_q[gr] <= (f0w[gr / 75] ? 1'b0 : e_ar[gr]) ^ wb[gr];
`endif
`ifdef OT_S81_KP4_ENC_LA
        always @(posedge clk) rem_s[gr] <= (f0w[gr / 75] ? 1'b0 : e_ar[gr]) ^ wb[gr];
`endif
    end endgenerate
    // parity of the frame: rem after chunk 9, rem[0] (rem_q[9:0], the x^29 side) transmitted first (MUT 1: symbol 7
    // inverted)
    wire [299:0] rem_tx;
    generate for (gr = 0; gr < NP; gr = gr + 1) begin : g_ptx
        assign rem_tx[299 - 10 * gr -: 10] = rem_q[10 * gr +: 10] ^ ((MUT == 1 && gr == 7) ? 10'h3FF : 10'h000);
    end endgenerate
`ifdef OT_S81_KP4_ENC_LA
    // parity = Q^-1 S_9 (rem_tx order): four free-running registered partials, valid in the cycle after rem_q holds
    // S_9 -- the cycle the define-off par is read by the word-9 select -- and XORed there (par is unused)
    reg  [299:0] pi0, pi1, pi2, pi3;
    generate if (PIS != 0) begin : g_pis
    wire [16*300-1:0] e_pis;
`include "ot_s81_kp4_enc_la_mat_pi16.svh"
    reg  [16*300-1:0] pis;
    always @(posedge clk) pis <= e_pis;
`ifdef ENCPIS_MUT_DROP
    wire [299:0] pis5 = 300'd0;                                          // bench mutant: partial 5 dropped
`else
    wire [299:0] pis5 = pis[5*300 +: 300];
`endif
    always @(posedge clk) begin
        pi0 <= pis[0*300 +: 300] ^ pis[1*300 +: 300] ^ pis[2*300 +: 300] ^ pis[3*300 +: 300];
        pi1 <= pis[4*300 +: 300] ^ pis5 ^ pis[6*300 +: 300] ^ pis[7*300 +: 300];
        pi2 <= pis[8*300 +: 300] ^ pis[9*300 +: 300] ^ pis[10*300 +: 300] ^ pis[11*300 +: 300];
        pi3 <= pis[12*300 +: 300] ^ pis[13*300 +: 300] ^ pis[14*300 +: 300] ^ pis[15*300 +: 300];
    end
    end else begin : g_pid
    always @(posedge clk) begin pi0 <= e_pi0; pi1 <= e_pi1; pi2 <= e_pi2; pi3 <= e_pi3; end
    end endgenerate
    wire [299:0] par_o;
    generate for (gr = 0; gr < NP; gr = gr + 1) begin : g_pla
        assign par_o[299 - 10 * gr -: 10] = pi0[299 - 10 * gr -: 10] ^ pi1[299 - 10 * gr -: 10] ^
            pi2[299 - 10 * gr -: 10] ^ pi3[299 - 10 * gr -: 10] ^ ((MUT == 1 && gr == 7) ? 10'h3FF : 10'h000);
    end endgenerate
`else
    always @(posedge clk)
        if (f9[3 + PX]) par <= rem_tx;
    wire [299:0] par_o = par;
`endif
    // ---------------- PMA words: word w = {d5, d4} at a fixed offset (cycle t_w + 5; d5 = beat w, d4 = beat w + 1)
`ifdef OT_S81_KP4_ENC_OQ
    // OT_S81_KP4_ENC_OQ (opt-in define, SERDES-REP 12-05; undefined = unchanged netlist): output relay.  The word select
    // (pi -> XOR -> select -> p_d: routed 9 wire repeaters, -111 ps TT on serdes__t1__clb45db5be) registers into pd_n/pv_n
    // and a second flop stage drives the pins: p_v and p_d leave ONE cycle later (stream identical, fault unchanged).
    reg [543:0] pd_n; reg pv_n;
    always @(posedge clk) begin
`ifdef RCKRF_MUT_OQ_PD
        p_d <= pd_n ^ 544'd1;
`else
        p_d <= pd_n;
`endif
        p_v <= pv_n;
    end
`define PV_N pv_n
`define PD_N pd_n
`else
`define PV_N p_v
`define PD_N p_d
`endif
    reg  [9:0] so [0:6];                 // one-hot beat index delayed 1..6 (so[4] = index of d5, so[5] = of d6)
    (* keep *) reg [9:0] sw [0:NRO-1];   // so[3] delayed once more: the word select at the d5 stage, NRO copies
    reg        o_v;
    always @(posedge clk)
        if (!rs_n[2]) begin
            for (i = 0; i < 7; i = i + 1) so[i] <= 10'd0;
            for (i = 0; i < NRO; i = i + 1) sw[i] <= 10'd0;
            o_v <= 1'b0; `PV_N <= 1'b0;
        end else begin
            so[0] <= sk[1]; so[1] <= so[0]; so[2] <= so[1]; so[3] <= so[2]; so[4] <= so[3]; so[5] <= so[4]; so[6] <= so[5];
            for (i = 0; i < NRO; i = i + 1) sw[i] <= so[3 + PO];
            if (so[4 + PO][0]) o_v <= 1'b1;
            `PV_N <= o_v || so[4 + PO][0];
        end
    // output pair: {d5, d4} (PPCYC 0) or {d6, d5} (PPCYC 1: one stage later)
    wire [511:0] dA = (PO == 2) ? d7 : (PO != 0) ? d6 : d5;
    wire [511:0] dB = (PO == 2) ? d6 : (PO != 0) ? d5 : d4;
    wire [1023:0] wo = {dA, dB};
    wire [543:0]  wsrc [0:9];
    generate for (gk = 0; gk < 10; gk = gk + 1) begin : g_wsrc
        if (gk == 0) begin : g0
            assign wsrc[gk] = {h0, dA, dB[511:500]};
        end else if (gk == 9) begin : g9
            assign wsrc[gk] = {dA[243:0], par_o};
        end else begin : gn
            assign wsrc[gk] = wo[1043 - 32 * gk -: 544];
        end
    end endgenerate
    generate for (gb = 0; gb < 544; gb = gb + 1) begin : g_om
        wire [9:0] s;
        for (gk = 0; gk < 10; gk = gk + 1) begin : g_s
            assign s[gk] = wsrc[gk][gb];
        end
        always @(posedge clk) `PD_N[gb] <= |(s & sw[gb / 32]);
    end endgenerate
    // RCK conservative core: the output face is a copy of the sticky NEXT state,
    // updated on the SAME edge. The original flt remains the feedback state;
    // the face copy drives only the port and has no feedback/shared load.
    // ot_keep_regs.tcl preserves both driving cells before opt_merge.
    generate if (PIN_FAULT != 0) begin : g_fault_face
        reg fault_q;
        // Keep the CELL, not the aliased wire (wire KEEP retains a dead output BUF).
        (* keep = 1, dont_touch = 1, face_keep = 1 *) always @(posedge clk) begin
`ifdef RCKRF_MUT_FAULT_NORST
            if (rs_n[0]) fault_q <= flt | (run && !tx_v);
`else
            if (!rs_n[0]) fault_q <= 1'b0;
`ifdef RCKRF_MUT_FAULT_DELAY
            else fault_q <= flt;
`else
            else fault_q <= flt | (run && !tx_v);
`endif
`endif
        end
        assign fault = fault_q;
    end else begin : g_fault_plain
        assign fault = flt;
    end endgenerate
endmodule
