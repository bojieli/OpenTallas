`timescale 1ns/1ps
// ---------------------------------------------------------------------------
// qwen-coll-io 2026-10-14 (OWNER 0ah, binding): STATIC-CYCLE-SCHEDULED TP8 collective of one Qwen ROM compute die.
// Successor of ot_coll_tp8_die (credit-managed queues: local ICR 32, P 64, R 32, engine 32/destination, LQ/TQ
// reservations).  Here there is NO credit, ready, occupancy-driven issue, arbitration or queue: the compiler issues
// one command per collective message {mode, words, tag} at cycle c; every later event of every word happens at a
// fixed cycle derived from c and the implemented latencies, on all 8 dies (common compiled epoch):
//   word slot w at the in_* pins       : c + 1 + w            (reduce)      c + 1 + GC*w      (gather, GC = 8)
//   UCIe P (all words)                 : sent at A + 1 = c + 3 + w*cad; peer pin + LU
//   pairing B, package fold (owner)     : B = c + LU + 4 + w*cad; slices fed at B1 = B + 1
//   SerDes send / S-ring write W       : reduce W = B1 + SL + 1 (owned words only); gather W = B1 + k, k = 0..7,
//                                        the die sends package-message word d = k / 4 at k mod 4 == its package rank
//   SerDes receive / cross fold D      : D = W + LS + 2
//   UCIe R (reduce, owned words)       : E = D + SL + 1 sent at E + 1; F = E + LU + 2
//   out_valid                          : reduce F + 1 = c + 2LU + 2SL + LS + 12 + w;  gather D + 1 = c + LU + LS + 8 + 8i + k
// Arithmetic is the existing hardened ot_coll_fold_slice master (N 4, ADD_LAT 7, SEAM 1), unchanged:
//   package sum  p = ((lo + hi) + 0) + 0 = lo + hi  (lo = the package's die 0), owner die = word parity;
//   cross package ((p0 + p1) + p2) + p3 in package-rank order: bit-identical to ot_coll_tp8_die / tools/hdc_golden.
// All-gather (argmax words): output word 8i + 4d + r = TP8 rank 4d + r (package r, die d) word i, out_rank {d, r}.
// Buffers are statically sized delay rings written UNCONDITIONALLY every cycle at the free-running slot index and read
// at a fixed offset (never by a pointer that a missing word could desynchronise):
//   P ring  ot_coll_static_ring: 32 * B x 546 (B = 1, 2 or 4 banks of ot_sram_1r1w_32x546_m1, B from LU), local
//           record, delay LU + 2 (LU <= 126: the die value includes both CDC channels of the static UCIe path)
//   S ring  5 x ot_sram_1r1w_512x128_m4_r2c2  {token, tag, local package word}, offset LS + 1 (LS <= 509); the ring
//           also carries the word's schedule token across the board latency, so no long control delay line exists
//   R ring  ot_coll_static_ring (as P)          local cross-fold result, offset LU + 1
// Availability is CHECKED, never waited for: a missing / extra / late producer word or link record, a metadata
// mismatch or a double-booked stage sets a sticky fault and the timeline is unchanged (fault-only checks).
//   fault_code[0] arithmetic (pre-fold or cross-fold adder error, or an error-flagged peer result)
//   fault_code[1] record metadata mismatch (peer P tag/mode/last, SerDes tag/mode/last, R last)
//   fault_code[2] producer slot fault (in_valid != compiled slot, or in_tag/in_mode/in_last != command)
//   fault_code[3] link schedule fault (dp / sr / dr valid != the compiled expectation)
//   fault_code[4] calendar conflict (command while the slot sequencer is busy, words 0, S-ring/SerDes slot or output
//                 slot claimed by a reduce and a gather in the same cycle, gather hold overwritten)
// The rank is strapped (pkg_s / die_ps, one pin flop each): ONE master for all 8 compute dies.
// QC-TIMING-COLL 12-01 timing copies (all opt-in, off by default, every one 0 added cycles; coll_core GRT -383.88 ps):
//   OT_TP8S_ODSEL  (needs ODPRE) one output-mux select register per 32 bits instead of tfv_q[slice] -> 128 bits
//   OT_TP8S_WDSEL  one S-ring/SerDes write-data select register pair (tcv, gd) per 32 bits instead of per 128
//   OT_TP8S_WDMUX  (needs WDSEL) the three SerDes face registers get their own write-data mux copies and select pairs;
//                  w_d then feeds only the S-ring write-data register (0 added cycles)
//   OT_TP8S_WDNEAR (needs WDSEL and WDMUX) write-data select pairs per 16 bits instead of 32, to sit beside their muxes.
//                  gd comes from a gather counter that runs one clock ahead (token taken one stage early), tcv from the
//                  reduce token two stages early through one copy per 128 bits: register to register, 0 added cycles
//   OT_TP8S_RST3   two registers after each of the four reset synchronisers: all four domains leave reset two clocks later, together;
//                  nothing runs before the first compiled command, so no data cycle changes
//   OT_TP8S_RDQREG P/R ring: macro read issued one cycle earlier, registered per bank on the macro clock before the
//                  bank select (needs OFF >= 4): macro clk->Q drives one flop, same word in the same cycle
//   OT_TP8S_SWDP_RING3 (needs SRDREG and SWDREG) = SWDP mask 8, i.e. OT_TP8S_SWDP_MASK=8: the S-ring write-data pre-stage on macro 3 only
//                  (0 added cycles); bare name so a plan's verilog_defines can carry it; without it and without OT_TP8S_SWDP_MASK the mask stays 0
//   OT_TP8S_SWDP_ALL (needs SRDREG and SWDREG) = SWDP mask 31: the same pre-stage on all five S-ring macros (0 added cycles)
//   OT_TP8S_PRWD   P ring write data / address / enable registered beside the macros (WREG of ot_coll_static_ring, as RRWD for the R ring; 0 added cycles)
//   OT_TP8S_FSREP  one extra lo/hi register copy per package-fold slice feeds only the slice src pins (same D, same enable, 0 added cycles)
//   OT_TP8S_REDREP the package-fold red_in valid is a 2-flop copy per fold slice, fed from the token one stage early
//   OT_TP8S_PEREP  package-fold error: one (e & v) flop per slice, ORed at the sticky fault (replaces flop pe_q)
//   OT_TP8S_PFNAN  package-fold error select registered per 32 bits; the NaN override is applied after pf_q
//   OT_TP8S_RED2PRE (needs SRDREG) the cross-fold red_in valid is one flop per fold slice, decoded from the S-ring
//                  macro output one edge early (same edge that loads s_rd_q), so it carries red2 in the same cycle
// Negative controls (bench only): OT_TP8S_MUT_OWNER (owner ignores the die strap; a uniform parity swap is an
// equivalent mutant, results stay exact), OT_TP8S_MUT_GATHER (die sends
// hi before lo), OT_TP8S_MUT_RANK (cross fold ranks 1 and 2 swapped), OT_TP8S_MUT_RLAT (R ring read one cycle early).
// ---------------------------------------------------------------------------
module ot_coll_tp8_static #(
    parameter integer LANES   = 16,
    parameter integer TAGW    = 32,
    parameter integer ADD_LAT = 7,
    parameter integer LU      = 19,     // UCIe: up/ur output-register cycle -> peer dp/dr pin cycle (implemented)
    parameter integer LS      = 344,    // SerDes: sx output-register cycle -> peer sr pin cycle (implemented)
    parameter integer GC      = 8,      // gather input cadence: 8 output words per input word on a 1-word output
    parameter integer CCLK    = 0,      // 1: each hardened fold slice on its own clock entry (clk_pfold / clk_xfold)
    parameter integer FSRST   = 0,      // 1: each hardened fold slice on its own reset entry (rst_pfold / rst_xfold), same release depth
`ifdef OT_TP8S_SWDP_MASK
    parameter integer SWDP    = `OT_TP8S_SWDP_MASK,   // build define form (e.g. OT_TP8S_SWDP_MASK=8 = macro 3 only); parameter default 0 otherwise
`elsif OT_TP8S_SWDP_ALL
    parameter integer SWDP    = 31,     // bare-name form of OT_TP8S_SWDP_MASK=31 (all five S-ring macros, 0 added cycles); OT_TP8S_SWDP_MASK wins
`elsif OT_TP8S_SWDP_RING3
    parameter integer SWDP    = 8,      // bare-name form of OT_TP8S_SWDP_MASK=8 (macro 3 only) for the plan's verilog_defines, which accept bare names only; OT_TP8S_SWDP_MASK wins when both are set
`else
    parameter integer SWDP    = 0,      // S ring write-data pre-stage mask (bit m: macro g_sring[m] gets one more write register); needs OT_TP8S_SWDREG, 0 = unchanged
`endif
    parameter integer FW      = 32 * LANES,
    parameter integer PW      = FW + 2 + TAGW,
    parameter integer RW      = FW + 2
) (
    input  wire              clk,
    input  wire [3:0]        clk_pfold,     // CCLK 1: package-fold slice clock entries (same edge as clk)
    input  wire [3:0]        clk_xfold,     // CCLK 1: cross-fold slice clock entries
    input wire [8:0] clk_mem, // CCLK1: P0/P1,S0..S4,R0/R1 direct macro entries
    input  wire              rst_n,
    input  wire [3:0]        rst_pfold,     // FSRST 1: package-fold slice reset entries
    input  wire [3:0]        rst_xfold,     // FSRST 1: cross-fold slice reset entries
    input  wire [1:0]        pkg_s,
    input  wire              die_ps,
    // compiler command (one per message, at its compiled cycle)
    input  wire              cmd_v,
    input  wire              cmd_mode,      // 0 all-reduce, 1 all-gather
    input  wire [15:0]       cmd_words,
    input  wire [TAGW-1:0]   cmd_tag,
    // local producer: word w at its compiled slot (checked, never waited for)
    input  wire              in_valid,
    input  wire [FW-1:0]     in_data,
    input  wire              in_last,
    input  wire              in_mode,
    input  wire [TAGW-1:0]   in_tag,
    // UCIe partial channel {tag, mode, last, data}
    output wire              up_valid,
    output wire [PW-1:0]     up_rec,
    input  wire              dp_valid,
    input  wire [PW-1:0]     dp_rec,
    // UCIe result channel {err, last, data}
    output wire              ur_valid,
    output wire [RW-1:0]     ur_rec,
    input  wire              dr_valid,
    input  wire [RW-1:0]     dr_rec,
    // SerDes port j <-> package (rank + 1 + j) mod 4, die-in-package equal
    output wire [2:0]        sx_valid,
    output wire [3*PW-1:0]   sx_rec,
    input  wire [2:0]        sr_valid,
    input  wire [3*PW-1:0]   sr_rec,
    // result
    output wire              out_valid,
    output wire [FW-1:0]     out_data,
    output wire              out_last,
    output wire [2:0]        out_rank,
    output wire              out_err,
    output wire              fault,
    output wire [4:0]        fault_code,
    // compiled link calendar (schedule tokens only, never observed valids), each aligned with the cycle its record
    // register is presented: the IO calendar (ot_coll_static_linkcal) derives every CDC / codec slot from these
    output wire              up_slot,       // P record slot (up_valid = up_slot && the producer word was observed)
    output wire              ur_peer_slot,  // the package peer's R send slot (= my dr arrival LU later)
    output wire [2:0]        sx_peer_slot,  // SerDes port j: package (rank + 1 + j)'s send slot (= my sr arrival LS later)
    output wire              cmd_free,      // current internal command cycle (fault check only)
    output wire              cmd_free_next  // next edge, for registered external command face
);
    localparam integer NS = FW / 128;
    localparam integer SL = 3 * ADD_LAT + 2;     // ot_coll_fold_slice red_in -> v_out (N 4, SEAM 1)
    localparam integer SEW = 640;                // S ring width (5 x 128)
    initial if (FW != 512 || TAGW != 32 || LU < 1 || LU > 126 || LS < 1 || LS > 509 || GC != 8)
        $error("ot_coll_tp8_static: FW 512, TAGW 32, 1 <= LU <= 126, 1 <= LS <= 509, GC 8");

    // ---------------- straps and reset leaves ----------------
    reg [1:0] pkg_q; reg die_q;
    always @(posedge clk) begin pkg_q <= pkg_s; die_q <= die_ps; end
    wire [1:0] PK = pkg_q;
    wire       DI = die_q;
    wire rs_q, rs_p, rs_s, rs_r;
`ifdef OT_TP8S_RST3
    localparam integer RSTG = 3;
`else
    localparam integer RSTG = 2;
`endif
    (* keep_hierarchy *) ot_coll_rst_leaf #(.STAGES(RSTG)) u_rsq (.clk(clk), .arst_n(rst_n), .q(rs_q));
    (* keep_hierarchy *) ot_coll_rst_leaf #(.STAGES(RSTG)) u_rsp (.clk(clk), .arst_n(rst_n), .q(rs_p));
    (* keep_hierarchy *) ot_coll_rst_leaf #(.STAGES(RSTG)) u_rss (.clk(clk), .arst_n(rst_n), .q(rs_s));
    (* keep_hierarchy *) ot_coll_rst_leaf #(.STAGES(RSTG)) u_rsr (.clk(clk), .arst_n(rst_n), .q(rs_r));
    reg f_ar, f_md, f_pr, f_ln, f_cf;

    // free-running slot index (ring addresses); only offsets matter, so the dies need not agree on its value
    reg [8:0] cc;
    always @(posedge clk or negedge rs_s) if (!rs_s) cc <= 9'd0; else cc <= cc + 9'd1;

    // ---------------- Q: compiled slot sequencer ----------------
    reg [15:0] rem, sidx; reg [2:0] cnt; reg s_mode; reg [TAGW-1:0] s_tag;
    wire slot    = (rem != 0) && (cnt == 0);
    wire can_cmd = (rem == 0) || (rem == 16'd1 && cnt == 0);
    wire cmd_bad = cmd_v && (!can_cmd || cmd_words == 0);
    always @(posedge clk or negedge rs_q)
        if (!rs_q) begin rem <= 0; sidx <= 0; cnt <= 0; s_mode <= 1'b0; s_tag <= 0; end
        else if (cmd_v && !cmd_bad) begin rem <= cmd_words; sidx <= 0; cnt <= 0; s_mode <= cmd_mode; s_tag <= cmd_tag; end
        else if (slot) begin rem <= rem - 16'd1; sidx <= sidx + 16'd1; cnt <= s_mode ? 3'(GC - 1) : 3'd0; end
        else if (cnt != 0) cnt <= cnt - 3'd1;

    // ---------------- A: producer pins, check, P send, P ring write ----------------
    reg iv_q; reg [PW-1:0] ir_q;
`ifdef OT_TP8S_INLOCK
    reg iv_n;
    always @(negedge clk or negedge rs_p) if (!rs_p) iv_n <= 1'b0; else iv_n <= in_valid;
    wire iv_x = iv_n;
`else
    wire iv_x = in_valid;
`endif
    reg ta_v, ta_m, ta_l, ta_p; reg [TAGW-1:0] ta_t;
`ifdef OT_TP8S_INLOCK
    // FAM-QC-COLL (d): launch-side lockup. The pin data are first captured on the falling edge (half a cycle after the
    // neighbour's launch), then re-timed to the rising edge: the same word in the same cycle (0 cycles), but the pin
    // hold check is against the opposite edge (T/2 margin), so no input hold buffers are bought on the 3,604 input
    // ports (pkw4: 55,013 HB4 pads, setup -82 -> -425).
    reg [PW-1:0] ir_n;
    always @(negedge clk) ir_n <= {in_tag, in_mode, in_last, in_data};
    always @(posedge clk) ir_q <= ir_n;
`else
    always @(posedge clk) ir_q <= {in_tag, in_mode, in_last, in_data};
`endif
    always @(posedge clk or negedge rs_p)
        if (!rs_p) begin iv_q <= 1'b0; ta_v <= 1'b0; ta_m <= 1'b0; ta_l <= 1'b0; ta_p <= 1'b0; ta_t <= 0; end
        else begin
            iv_q <= iv_x;
            ta_v <= slot; ta_m <= s_mode; ta_l <= (rem == 16'd1); ta_p <= sidx[0]; ta_t <= s_tag;
        end
    wire a_bad = (iv_q != ta_v) || (ta_v && iv_q && (ir_q[FW +: TAGW + 2] != {ta_t, ta_m, ta_l}));
    reg upv_q; reg [PW-1:0] uprec_q;
    always @(posedge clk) uprec_q <= ir_q;
    always @(posedge clk or negedge rs_p) if (!rs_p) upv_q <= 1'b0; else upv_q <= ta_v && iv_q;
    reg upc_q;
    always @(posedge clk or negedge rs_p) if (!rs_p) upc_q <= 1'b0; else upc_q <= ta_v;
    assign up_slot  = upc_q;
    assign cmd_free = can_cmd;
    // External command pins are captured one edge ahead of the core. Predict
    // the same deterministic state transition; this signal never gates issue.
    assign cmd_free_next = (cmd_v && !cmd_bad) ? (cmd_words <= 1) :
        can_cmd || (rem == 2 && cnt == 0 && !s_mode) || (rem == 1 && cnt == 1);
    assign up_valid = upv_q;
    assign up_rec   = uprec_q;
    wire [PW-1:0] pr_rd;
`ifdef OT_TP8S_RDQREG
    localparam integer RDQ_REG = 1;
`else
    localparam integer RDQ_REG = 0;
`endif
`ifdef OT_TP8S_PRWD
    localparam integer PRW_REG = 1;
`else
    localparam integer PRW_REG = 0;
`endif
    ot_coll_static_ring #(.OFF(LU + 2), .WREG(PRW_REG), .RREG(RDQ_REG)) u_pring (.clk(clk), .mem_ck(CCLK ? {clk_mem[1:0],clk_mem[1:0]} : {4{clk}}), .rs_n(rs_p), .wd(ir_q), .rd(pr_rd));
    // schedule token A -> B (LU + 2 edges): {v, mode, last, parity}
    localparam integer DAB = LU + 2;
    reg [4*DAB-1:0] tab;
    always @(posedge clk or negedge rs_p) if (!rs_p) tab <= 0;
        else tab <= {tab[4*(DAB-1)-1:0], ta_v, ta_m, ta_l, ta_p};
    wire tb_v = tab[4*DAB-1], tb_m = tab[4*DAB-2], tb_l = tab[4*DAB-3], tb_p = tab[4*DAB-4];

    // ---------------- B: peer partial pins, pairing check, owner, package fold ----------------
    reg dpv_q; reg [PW-1:0] dpr_q;
    always @(posedge clk) dpr_q <= dp_rec;
    always @(posedge clk or negedge rs_p) if (!rs_p) dpv_q <= 1'b0; else dpv_q <= dp_valid;
    wire b_lnk = (dpv_q != tb_v);
`ifdef OT_TP8S_RDPIPE
    // OPUS-FIX-QC-COLL-R3 11-22 (V4 CTS worst -255: u_pring macro rd_out 334 ps -> 34-bit tag compare -> f_md):
    // the pairing-tag compare operands are registered first, the compare runs one cycle later (+1 cycle on the
    // sticky fault flag f_md only; no data, schedule or output word moves).
    reg bm_v; reg [TAGW+1:0] bm_a, bm_b;
    always @(posedge clk) begin bm_a <= dpr_q[FW +: TAGW + 2]; bm_b <= pr_rd[FW +: TAGW + 2]; end
    always @(posedge clk or negedge rs_q) if (!rs_q) bm_v <= 1'b0; else bm_v <= tb_v && dpv_q;
    wire b_md  = bm_v && (bm_a != bm_b);
`else
    wire b_md  = tb_v && dpv_q && (dpr_q[FW +: TAGW + 2] != pr_rd[FW +: TAGW + 2]);
`endif
    // s4 fanout structure (s1/s3 gates: strap PK/DI and token-valid broadcasts drove 2,000-4,600 loads each over the
    // 860-um cluster and crashed the resizer): every wide-word select comes from its own registered copy per 128-bit
    // slice (keep_hierarchy, distinct IDs: no merge), loaded from the same D as the original -> identical cycle.
    wire [NS-1:0] di_r, tbv_r;
    genvar gr;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_rb
        ot_coll_rep_reg #(.W(1), .ID(16 + gr), .RST(0)) u_di (.clk(clk), .rst_n(1'b1), .d(die_ps), .q(di_r[gr]));
        ot_coll_rep_reg #(.W(1), .ID(20 + gr), .RST(1)) u_tbv (.clk(clk), .rst_n(rs_p), .d(tab[4*(DAB-1)-1]), .q(tbv_r[gr]));
    end endgenerate
    wire [FW-1:0] lo, hi;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_lohi
        assign lo[gr*128 +: 128] = !di_r[gr] ? pr_rd[gr*128 +: 128] : dpr_q[gr*128 +: 128];
        assign hi[gr*128 +: 128] = !di_r[gr] ? dpr_q[gr*128 +: 128] : pr_rd[gr*128 +: 128];
    end endgenerate
`ifdef OT_TP8S_MUT_OWNER
    wire own_b = tb_v && !tb_m && (tb_p == 1'b0);    // owner ignores the die strap: both dies claim even words
`else
    wire own_b = tb_v && !tb_m && (tb_p == DI);
`endif
    // B1 registers: the fold-slice feed and the gather hold (loaded only on a scheduled word)
    reg [FW-1:0] lo_q, hi_q; reg red_q;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_lohiq
        always @(posedge clk) if (tbv_r[gr]) begin lo_q[gr*128 +: 128] <= lo[gr*128 +: 128]; hi_q[gr*128 +: 128] <= hi[gr*128 +: 128]; end
    end endgenerate
`ifdef OT_TP8S_FSPIPE
`ifndef OT_TP8S_FSREP
`define OT_TP8S_FSREP
`endif
`endif
`ifdef OT_TP8S_FSREP
    // QC-IDLE-5 12-24 (coll_core 09:12Z placement: lo_q/hi_q sat 480 um from the west-edge src pins of g_pf[*].u_fs because the same flops also feed
    // the S/P/R-ring write muxes): one extra copy per fold slice feeds ONLY u_fs.src, loaded from the same D under the same enable as lo_q/hi_q
    // (same cycle, 0 added cycles); lo_q/hi_q keep the ring/gather fan-out.  keep_hierarchy + distinct IDs: synthesis cannot merge the copies.
    wire [FW-1:0] lo_f, hi_f;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_fsrep
`ifdef OT_TP8S_FSPIPE
        // QC-IDLE-5 12-24 (COORD, coll_core 14:36Z placement: ring end -> copy D hop 480 um in one cycle, wns -499 ps): ONE relay register per slice
        // beside the source (lo/hi unconditionally, tbv_r the enable) and the copy loads from the relay one cycle later: the copy value is the old one delayed by one cycle.
        // The fold-slice output is therefore one cycle later; red_in and the reduce token (DBC) get the same +1 (FSX), gather (lo_q/hi_q) is untouched.
        wire [127:0] lo_rl, hi_rl; wire tbv_x;
        ot_coll_rep_reg #(.W(128), .ID(400 + gr), .RST(0)) u_rlo (.clk(clk), .rst_n(1'b1), .d(lo[gr*128 +: 128]), .q(lo_rl));
        ot_coll_rep_reg #(.W(128), .ID(404 + gr), .RST(0)) u_rhi (.clk(clk), .rst_n(1'b1), .d(hi[gr*128 +: 128]), .q(hi_rl));
        ot_coll_rep_reg #(.W(1), .ID(408 + gr), .RST(1)) u_ren (.clk(clk), .rst_n(rs_p), .d(tbv_r[gr]), .q(tbv_x));
`ifdef OT_TP8S_MUT_FSEN
        wire fs_en = tbv_r[gr];           // mutant: the copy enable is not delayed with the data -> the bench must go red
`else
        wire fs_en = tbv_x;
`endif
        ot_coll_rep_en_reg #(.W(128), .ID(200 + gr)) u_lo (.clk(clk), .en(fs_en), .d(lo_rl), .q(lo_f[gr*128 +: 128]));
        ot_coll_rep_en_reg #(.W(128), .ID(204 + gr)) u_hi (.clk(clk), .en(fs_en), .d(hi_rl), .q(hi_f[gr*128 +: 128]));
`else
        ot_coll_rep_en_reg #(.W(128), .ID(200 + gr)) u_lo (.clk(clk), .en(tbv_r[gr]), .d(lo[gr*128 +: 128]), .q(lo_f[gr*128 +: 128]));
        ot_coll_rep_en_reg #(.W(128), .ID(204 + gr)) u_hi (.clk(clk), .en(tbv_r[gr]), .d(hi[gr*128 +: 128]), .q(hi_f[gr*128 +: 128]));
`endif
    end endgenerate
`else
    wire [FW-1:0] lo_f = lo_q, hi_f = hi_q;
`endif
    always @(posedge clk or negedge rs_p) if (!rs_p) red_q <= 1'b0; else red_q <= own_b;
    wire [NS-1:0] red_s;
`ifdef OT_TP8S_REDREP
    // red_in of a fold slice = a copy of red_q in two flops (the fold slices are up to 1 mm from the token): the first
    // flop takes the token one stage early (tab stage DAB - 2, which becomes tb_* next edge), so red_s(t) = red_q(t).
`ifdef OT_TP8S_MUT_OWNER
    wire own_pre = tab[4*(DAB-1)-1] && !tab[4*(DAB-1)-2] && (tab[4*(DAB-1)-4] == 1'b0);
`else
    wire own_pre = tab[4*(DAB-1)-1] && !tab[4*(DAB-1)-2] && (tab[4*(DAB-1)-4] == DI);
`endif
    wire [NS-1:0] red_m;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_red
        ot_coll_rep_reg #(.W(1), .ID(144 + gr), .RST(1)) u_r1 (.clk(clk), .rst_n(rs_p), .d(own_pre), .q(red_m[gr]));
        ot_coll_rep_reg #(.W(1), .ID(148 + gr), .RST(1)) u_r2 (.clk(clk), .rst_n(rs_p), .d(red_m[gr]), .q(red_s[gr]));
    end endgenerate
`else
    assign red_s = {NS{red_q}};
`endif
`ifdef OT_TP8S_FSPIPE
    // fold-source relay (FSPIPE): red_in follows the data by the same one cycle
    wire [NS-1:0] red_f;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_redf
        ot_coll_rep_reg #(.W(1), .ID(412 + gr), .RST(1)) u_rf (.clk(clk), .rst_n(rs_p), .d(red_s[gr]), .q(red_f[gr]));
    end endgenerate
`ifdef OT_TP8S_MUT_FSX
    localparam integer FSX = 0;           // mutant: the reduce token is not delayed with the data -> the bench must go red
`else
    localparam integer FSX = 1;
`endif
`else
    wire [NS-1:0] red_f = red_s;
    localparam integer FSX = 0;
`endif
    wire [NS-1:0] ps_v, ps_e; wire [FW-1:0] ps_sum;
    wire [NS-1:0] pf_v_o, pf_e_o; wire [FW-1:0] pf_sum_o;     // fold-slice outputs (before the optional PFPIPE stage)
    genvar gs;
    generate for (gs = 0; gs < NS; gs = gs + 1) begin : g_pf
        (* keep_hierarchy *) ot_coll_fold_slice u_fs (.clk(CCLK ? clk_pfold[gs] : clk), .rst_n(FSRST ? rst_pfold[gs] : rst_n), .red_in(red_f[gs]),
            .src({256'd0, hi_f[gs*128 +: 128], lo_f[gs*128 +: 128]}),
            .sum(pf_sum_o[gs*128 +: 128]), .v_out(pf_v_o[gs]), .e_out(pf_e_o[gs]));
    end endgenerate
`ifdef OT_TP8S_PFPIPE
    // QC-REBUILD 12-22 (class PF-RETURN, +1 CYCLE on the package-fold return, reduce only, opt-in): the fold slice (hard
    // macro, clk->out ~370 ps) is up to 700 um from the package-word register pf_q / the S-ring write mux; one register
    // per slice (sum, v, e) next to the slice output cuts that wire.  Producer = g_pf[*].u_fs {sum, v_out, e_out}, consumer =
    // pf_q / pe_q / pev_q / pfe_r (every lane of the 512-bit word, v and e together).  The B->C token delay DBC is one
    // longer, so the reduce word is written to the S ring / SerDes one cycle later and every later stage of that word
    // (D, E, F, output) is one cycle later; gather (hi_q / lo_q path) is untouched.
    reg [FW-1:0] pfo_q; reg [NS-1:0] pvo_q, peo_q;
    generate for (gs = 0; gs < NS; gs = gs + 1) begin : g_pfo
        always @(posedge clk) pfo_q[gs*128 +: 128] <= pf_sum_o[gs*128 +: 128];
        always @(posedge clk or negedge rs_p) if (!rs_p) begin pvo_q[gs] <= 1'b0; peo_q[gs] <= 1'b0; end
            else begin pvo_q[gs] <= pf_v_o[gs]; peo_q[gs] <= pf_e_o[gs]; end
    end endgenerate
    assign ps_sum = pfo_q; assign ps_v = pvo_q; assign ps_e = peo_q;
`ifdef OT_TP8S_MUT_PFX
    localparam integer PFX = 0;           // mutant: the token is not delayed with the data -> the bench must go red
`else
    localparam integer PFX = 1;
`endif
`else
    assign ps_sum = pf_sum_o; assign ps_v = pf_v_o; assign ps_e = pf_e_o;
    localparam integer PFX = 0;
`endif
    // reduce token B -> C (SL + 2 edges): {v, own, last, tag}
    localparam integer DBC = SL + 2 + PFX + FSX, TBW = TAGW + 3;
    reg [TBW*DBC-1:0] tbc;
    always @(posedge clk or negedge rs_p) if (!rs_p) tbc <= 0;
        else tbc <= {tbc[TBW*(DBC-1)-1:0], tb_v && !tb_m, own_b, tb_l, pr_rd[FW+2 +: TAGW]};
    wire tc_v = tbc[TBW*DBC-1], tc_o = tbc[TBW*DBC-2], tc_l = tbc[TBW*DBC-3];
    wire [TAGW-1:0] tc_t = tbc[TBW*DBC-4 -: TAGW];
    // gather hold run: k = 0..7 at B1 .. B1 + 7
    reg g_run; reg [2:0] g_k; reg g_l; reg [TAGW-1:0] g_t;
    wire g_bad = tb_v && g_run && (g_k != 3'd7);
    wire [2:0] gk_next = (tb_v && tb_m) ? 3'd0 : g_run ? g_k + 3'd1 : g_k;
    always @(posedge clk or negedge rs_p)
        if (!rs_p) begin g_run <= 1'b0; g_k <= 0; g_l <= 1'b0; g_t <= 0; end
        else if (tb_v && tb_m) begin g_run <= 1'b1; g_k <= 0; g_l <= tb_l; g_t <= pr_rd[FW+2 +: TAGW]; end
        else if (g_run) begin g_run <= (g_k != 3'd7); g_k <= g_k + 3'd1; end
`ifdef OT_TP8S_MUT_GATHER
    wire g_d = !g_k[2];
`else
    wire g_d = g_k[2];
`endif
    wire [1:0] g_r = g_k[1:0];
`ifdef OT_TP8S_WDNEAR
    // One counter per 128-bit slice, one clock ahead of g_k: same next-state function, token one stage early.  ge_k(t) = g_k(t+1)
    // in every cycle (same reset, both start at 0).  The token itself comes through a copy loaded one stage earlier still.
    wire [NS-1:0] ge_d, tce_v;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_ge
        wire te_v, te_m;
        ot_coll_rep_reg #(.W(2), .ID(420 + gr), .RST(1)) u_te (.clk(clk), .rst_n(rs_p), .d(tab[4*(DAB-1-1)-1 -: 2]), .q({te_v, te_m}));
        ot_coll_rep_reg #(.W(1), .ID(424 + gr), .RST(1)) u_tce (.clk(clk), .rst_n(rs_p), .d(tbc[TBW*(DBC-2)-1]), .q(tce_v[gr]));
        ot_coll_gather_ahead #(.ID(gr)) u_gk (.clk(clk), .rst_n(rs_p), .start(te_v && te_m), .d(ge_d[gr]));
    end endgenerate
`endif

    // ---------------- C / W: package word, S ring write, SerDes send ----------------
    reg [FW-1:0] pf_q;
    wire [FW-1:0] pf_w;                       // package word as written to the S ring / sent (NaN on a fold error)
`ifdef OT_TP8S_PFNAN
    generate for (gs = 0; gs < NS; gs = gs + 1) begin : g_pfe
        always @(posedge clk) pf_q[gs*128 +: 128] <= ps_sum[gs*128 +: 128];
    end endgenerate
    wire [NS*4-1:0] pfe_r;
    generate for (gr = 0; gr < NS*4; gr = gr + 1) begin : g_pfn
        ot_coll_rep_reg #(.W(1), .ID(160 + gr), .RST(0)) u_pfe (.clk(clk), .rst_n(1'b1), .d(ps_e[gr/4]), .q(pfe_r[gr]));
        assign pf_w[gr*32 +: 32] = pfe_r[gr] ? 32'h7fc00000 : pf_q[gr*32 +: 32];
    end endgenerate
`else
    generate for (gs = 0; gs < NS; gs = gs + 1) begin : g_pfe
        always @(posedge clk) pf_q[gs*128 +: 128] <= ps_e[gs] ? {4{32'h7fc00000}} : ps_sum[gs*128 +: 128];
    end endgenerate
    assign pf_w = pf_q;
`endif
    wire pe_any;
`ifdef OT_TP8S_PEREP
    reg [NS-1:0] pev_q;                       // one flop next to each slice's e_out / v_out
    always @(posedge clk or negedge rs_s) if (!rs_s) pev_q <= {NS{1'b0}}; else pev_q <= ps_e & ps_v;
    assign pe_any = |pev_q;
`else
    reg pe_q;
    always @(posedge clk or negedge rs_s) if (!rs_s) pe_q <= 1'b0; else pe_q <= |(ps_e & ps_v);
    assign pe_any = pe_q;
`endif
    wire w_conf = tc_v && g_run;
    wire w_red  = tc_v;
    wire w_v    = tc_v || g_run;
    wire w_mode = !tc_v;                                   // reduce wins a conflict (and faults)
    wire w_od   = w_red ? tc_o : g_d;                      // own (reduce) / package-message word d (gather)
    wire [1:0] w_r = w_red ? 2'd0 : g_r;
    wire w_l    = w_red ? tc_l : g_l;
    wire [TAGW-1:0] w_t = w_red ? tc_t : g_t;
    wire [FW-1:0] w_d;
`ifdef OT_TP8S_WDSEL
    // one select pair per 32 bits (each bit also drives the S-ring data register and the three SerDes face registers)
    wire [NS*4-1:0] tcv_w, gd_w;
`ifdef OT_TP8S_WDNEAR
    wire [NS*8-1:0] tcv_n, gd_n; genvar gn;
    generate for (gn = 0; gn < NS*8; gn = gn + 1) begin : g_wdn
        ot_coll_rep_reg #(.W(1), .ID(500 + gn), .RST(1)) u_tcv (.clk(clk), .rst_n(rs_p), .d(tce_v[gn/8]), .q(tcv_n[gn]));
        ot_coll_rep_reg #(.W(1), .ID(540 + gn), .RST(1)) u_gd (.clk(clk), .rst_n(rs_p), .d(ge_d[gn/8]), .q(gd_n[gn]));
        assign w_d[gn*16 +: 16] = tcv_n[gn] ? pf_w[gn*16 +: 16] : (gd_n[gn] ? hi_q[gn*16 +: 16] : lo_q[gn*16 +: 16]);
    end endgenerate
    assign tcv_w = 0, gd_w = 0;
`else
    generate for (gr = 0; gr < NS*4; gr = gr + 1) begin : g_wds
        ot_coll_rep_reg #(.W(1), .ID(112 + gr), .RST(1)) u_tcv (.clk(clk), .rst_n(rs_p), .d(tbc[TBW*(DBC-1)-1]), .q(tcv_w[gr]));
        ot_coll_rep_reg #(.W(1), .ID(128 + gr), .RST(1)) u_gd (.clk(clk), .rst_n(rs_p), .d(gk_next[2]), .q(gd_w[gr]));
`ifdef OT_TP8S_MUT_GATHER
        assign w_d[gr*32 +: 32] = tcv_w[gr] ? pf_w[gr*32 +: 32] : (!gd_w[gr] ? hi_q[gr*32 +: 32] : lo_q[gr*32 +: 32]);
`else
        assign w_d[gr*32 +: 32] = tcv_w[gr] ? pf_w[gr*32 +: 32] : (gd_w[gr] ? hi_q[gr*32 +: 32] : lo_q[gr*32 +: 32]);
`endif
    end endgenerate
`endif
`ifdef OT_TP8S_WDMUX
    // QC-PUB-COLL: w_d above feeds only the S-ring write-data register.  Each SerDes face register gets its own copy of the
    // 2:1 / 3:1 mux with its own select pair per 32 bits, so no mux output drives a far consumer (the single shared mux
    // sat between the S ring and the three faces: its output wire cost ~570 ps, s_wd[*] -> s_wd_q -152 ps / qdata -104 ps).
    // Identical D inputs and distinct IDs: the copies carry the same value every cycle, 0 added cycles.
    wire [3*FW-1:0] w_df;
    genvar gx;
`ifdef OT_TP8S_WDNEAR
    generate for (gx = 0; gx < 3; gx = gx + 1) begin : g_wdf
        for (gn = 0; gn < NS*8; gn = gn + 1) begin : g_n
            wire tcv_x, gd_x;
            ot_coll_rep_reg #(.W(1), .ID(600 + gx*NS*8 + gn), .RST(1)) u_tcv (.clk(clk), .rst_n(rs_p), .d(tce_v[gn/8]), .q(tcv_x));
            ot_coll_rep_reg #(.W(1), .ID(700 + gx*NS*8 + gn), .RST(1)) u_gd (.clk(clk), .rst_n(rs_p), .d(ge_d[gn/8]), .q(gd_x));
            assign w_df[gx*FW + gn*16 +: 16] = tcv_x ? pf_w[gn*16 +: 16] : (gd_x ? hi_q[gn*16 +: 16] : lo_q[gn*16 +: 16]);
        end
    end endgenerate
`else
    generate for (gx = 0; gx < 3; gx = gx + 1) begin : g_wdf
        for (gr = 0; gr < NS*4; gr = gr + 1) begin : g_b
            wire tcv_x, gd_x;
            ot_coll_rep_reg #(.W(1), .ID(200 + gx*NS*4 + gr), .RST(1)) u_tcv (.clk(clk), .rst_n(rs_p), .d(tbc[TBW*(DBC-1)-1]), .q(tcv_x));
            ot_coll_rep_reg #(.W(1), .ID(264 + gx*NS*4 + gr), .RST(1)) u_gd (.clk(clk), .rst_n(rs_p), .d(gk_next[2]), .q(gd_x));
`ifdef OT_TP8S_MUT_GATHER
            assign w_df[gx*FW + gr*32 +: 32] = tcv_x ? pf_w[gr*32 +: 32] : (!gd_x ? hi_q[gr*32 +: 32] : lo_q[gr*32 +: 32]);
`else
            assign w_df[gx*FW + gr*32 +: 32] = tcv_x ? pf_w[gr*32 +: 32] : (gd_x ? hi_q[gr*32 +: 32] : lo_q[gr*32 +: 32]);
`endif
        end
    end endgenerate
`endif
`endif
`else
    wire [NS-1:0] tcv_r, gd_r;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_wd
        ot_coll_rep_reg #(.W(1), .ID(24 + gr), .RST(1)) u_tcv (.clk(clk), .rst_n(rs_p), .d(tbc[TBW*(DBC-1)-1]), .q(tcv_r[gr]));
        // g_d = g_k[2]: the copy follows g_k's next-state (same reset/enable as g_k)
        ot_coll_rep_reg #(.W(1), .ID(28 + gr), .RST(1)) u_gd (.clk(clk), .rst_n(rs_p), .d(gk_next[2]), .q(gd_r[gr]));
`ifdef OT_TP8S_MUT_GATHER
        assign w_d[gr*128 +: 128] = tcv_r[gr] ? pf_w[gr*128 +: 128] : (!gd_r[gr] ? hi_q[gr*128 +: 128] : lo_q[gr*128 +: 128]);
`else
        assign w_d[gr*128 +: 128] = tcv_r[gr] ? pf_w[gr*128 +: 128] : (gd_r[gr] ? hi_q[gr*128 +: 128] : lo_q[gr*128 +: 128]);
`endif
    end endgenerate
`endif
    wire w_send = w_red ? (tc_v && tc_o) : (g_run && g_r == PK);
    wire [SEW-1:0] s_wd = {{(SEW-550){1'b0}}, w_v, w_r, w_od, w_mode, w_l, w_t, w_d};
    // These are physically distinct face registers. Keep each soft hierarchy
    // through synthesis so identical data/valid cones cannot be merged across
    // opposite die faces (the failed s1 gate merged all three copies).
    genvar gj;
    generate for (gj = 0; gj < 3; gj = gj + 1) begin : g_sxo
        (* keep_hierarchy = 1 *) ot_coll_static_sx_reg #(.W(PW),.FACE(gj)) u_face (
            .clk(clk),.rst_n(rs_s),.dv(w_send),.data({w_t,w_mode,w_l,
`ifdef OT_TP8S_WDMUX
                w_df[gj*FW +: FW]
`else
                w_d
`endif
                }),
            .qv(sx_valid[gj]),.qdata(sx_rec[gj*PW +: PW]));
    end endgenerate
    // peer send slots per SerDes port: reduce = the same owned words (equal die-in-package parity); gather = the
    // hold cycle k whose rank field equals the peer package (PK + 1 + j)
    reg [2:0] sxp_q;
    always @(posedge clk or negedge rs_s) if (!rs_s) sxp_q <= 3'b0;
        else sxp_q <= {w_red ? (tc_v && tc_o) : (g_run && g_r == PK + 2'd3),
                       w_red ? (tc_v && tc_o) : (g_run && g_r == PK + 2'd2),
                       w_red ? (tc_v && tc_o) : (g_run && g_r == PK + 2'd1)};
    assign sx_peer_slot = sxp_q;
    wire [SEW-1:0] s_rd;
    genvar gm;
`ifndef OT_TP8S_SWDREG
    initial if (SWDP != 0) $error("ot_coll_tp8_static: SWDP needs OT_TP8S_SWDREG (and SRDREG)");
`endif
`ifdef OT_TP8S_SRDREG
    // QC-PLAN-R7 V2 (FABLE-PD-QC-1840 row 4, OWNER: registered memory reads): the S ring read is issued one cycle earlier
    // (cc - LS: the word written LS >= 2 cycles before; read-before-write macro) and its output is registered on the
    // macro's own clock, so s_rd carries the same word in the same cycle as the unregistered form (0 added cycles) while
    // the macro clk->Q drives one flop instead of the gather / fold select cones (coll_core g_sring[*].u_m -> out_data).
`ifdef OT_TP8S_RDPIPE
`ifndef OT_TP8S_SRDREG
    initial $error("ot_coll_tp8_static: OT_TP8S_RDPIPE needs OT_TP8S_SRDREG");
`endif
`endif
`ifdef OT_TP8S_SWDREG
    initial if (LS < 3) $error("ot_coll_tp8_static: OT_TP8S_SWDREG needs LS >= 3");
    initial if (SWDP != 0 && LS < 4) $error("ot_coll_tp8_static: SWDP needs LS >= 4");
`else
    initial if (LS < 2) $error("ot_coll_tp8_static: OT_TP8S_SRDREG needs LS >= 2");
`endif
    wire [SEW-1:0] s_rd_m;
    generate for (gm = 0; gm < SEW / 128; gm = gm + 1) begin : g_sring
        wire s_ck = CCLK ? clk_mem[2+gm] : clk;
`ifdef OT_TP8S_SWDREG
        // FAM-QC-COLL row set (a): write-data register at the SRAM pin edge (g_wd mux -> sring wd_in, -218 ps / 80 ends).
        // The write lands one cycle later (data and address both delayed 1); with LS >= 3 the read still follows the
        // write, so s_rd carries the same word in the same cycle (0 added cycles).
        reg [127:0] s_wd_q; reg [8:0] s_wa_q;
        // SWDP bit gm (QC-IDLE-5 coll_core: g_wd[3].u_tcv -> mux -> long wire -> g_sring[3].s_wd_q, -235..-285 ps): a second write
        // register in front of s_wd_q (data and address both delayed one more cycle). The ring macro gm alone lands its word two
        // cycles after the unregistered form; the read of that address comes LS cycles later (LS >= 4), so s_rd carries the same
        // word in the same cycle: 0 added cycles, no port changes latency, and the other macros need no stage (each macro's
        // content is time-shifted on its own; every reader sees complete words LS cycles after the write).
        if ((SWDP >> gm) & 1) begin : g_pre
            reg [127:0] s_wd_p; reg [8:0] s_wa_p;
`ifdef OT_TP8S_MUT_SWDP
            always @(posedge s_ck) begin s_wd_p <= s_wd[gm*128 +: 128]; s_wa_p <= cc; s_wd_q <= s_wd_p; s_wa_q <= cc; end   // mutant: address not delayed with the data
`else
            always @(posedge s_ck) begin s_wd_p <= s_wd[gm*128 +: 128]; s_wa_p <= cc; s_wd_q <= s_wd_p; s_wa_q <= s_wa_p; end
`endif
        end else begin : g_nopre
            always @(posedge s_ck) begin s_wd_q <= s_wd[gm*128 +: 128]; s_wa_q <= cc; end
        end
        ot_sram_1r1w_512x128_m4_r2c2 u_m (.clk(s_ck), .r_ce_in(1'b1), .r_addr_in(cc - 9'(LS)),
            .rd_out(s_rd_m[gm*128 +: 128]), .w_ce_in(1'b1), .w_addr_in(s_wa_q), .wd_in(s_wd_q),
            .w_mask_in({128{1'b1}}), .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(14'b0));
`else
        ot_sram_1r1w_512x128_m4_r2c2 u_m (.clk(s_ck), .r_ce_in(1'b1), .r_addr_in(cc - 9'(LS)),
            .rd_out(s_rd_m[gm*128 +: 128]), .w_ce_in(1'b1), .w_addr_in(cc), .wd_in(s_wd[gm*128 +: 128]),
            .w_mask_in({128{1'b1}}), .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(14'b0));
`endif
        reg [127:0] s_rd_q;
        always @(posedge s_ck) s_rd_q <= s_rd_m[gm*128 +: 128];
        assign s_rd[gm*128 +: 128] = s_rd_q;
    end endgenerate
`else
    generate for (gm = 0; gm < SEW / 128; gm = gm + 1) begin : g_sring
        ot_sram_1r1w_512x128_m4_r2c2 u_m (.clk(CCLK ? clk_mem[2+gm] : clk), .r_ce_in(1'b1), .r_addr_in(cc - 9'(LS + 1)),
            .rd_out(s_rd[gm*128 +: 128]), .w_ce_in(1'b1), .w_addr_in(cc), .wd_in(s_wd[gm*128 +: 128]),
            .w_mask_in({128{1'b1}}), .rr_en(2'b0), .rr_addr(14'b0), .cr_en(2'b0), .cr_sel(14'b0));
    end endgenerate
`endif

    // ---------------- D: SerDes receive (pins), check, cross fold / gather output ----------------
    reg [2:0] srv_q; reg [PW-1:0] srr_q [0:2];
    generate for (gj = 0; gj < 3; gj = gj + 1) begin : g_sri
`ifdef OT_TP8S_INLOCK
        reg [PW-1:0] srr_n;
        always @(negedge clk) srr_n <= sr_rec[gj*PW +: PW];
        always @(posedge clk) srr_q[gj] <= srr_n;
`else
        always @(posedge clk) srr_q[gj] <= sr_rec[gj*PW +: PW];
`endif
    end endgenerate
`ifdef OT_TP8S_INLOCK
    reg [2:0] srv_n;
    always @(negedge clk or negedge rs_s) if (!rs_s) srv_n <= 3'b0; else srv_n <= sr_valid;
    always @(posedge clk or negedge rs_s) if (!rs_s) srv_q <= 3'b0; else srv_q <= srv_n;
`else
    always @(posedge clk or negedge rs_s) if (!rs_s) srv_q <= 3'b0; else srv_q <= sr_valid;
`endif
    // a token is meaningful only once the ring has been written LS + 1 cycles after reset (ring power-up content)
    reg [9:0] warm;
    always @(posedge clk or negedge rs_s) if (!rs_s) warm <= 0; else if (warm != 10'(LS + 3)) warm <= warm + 10'd1;
    wire       td_v  = s_rd[549] && (warm == 10'(LS + 3));
    wire [1:0] td_r  = s_rd[548:547];
    wire       td_od = s_rd[546], td_m = s_rd[545], td_l = s_rd[544];
    wire [TAGW-1:0] td_t = s_rd[512 +: TAGW];
    wire [FW-1:0]   td_d = s_rd[FW-1:0];
    // source of package rank gq: own ring word (gq == PK) or SerDes port (gq - PK + 3) mod 4
    wire [1:0] jr = td_r - PK + 2'd3;                       // gather: port of the scheduled rank
    wire [2:0] exp_sr = !td_v ? 3'b000 : !td_m ? (td_od ? 3'b111 : 3'b000)
                      : (td_r == PK) ? 3'b000 : (3'b001 << jr);
    wire d_lnk = (srv_q != exp_sr);
    reg  d_md;
    integer jj;
`ifdef OT_TP8S_RDPIPE
    // same split for the SerDes tag check (+1 cycle on f_md only)
    reg [2:0] dm_v; reg [TAGW+1:0] dm_a [0:2]; reg [TAGW+1:0] dm_b;
    always @(posedge clk) begin
        dm_b <= {td_t, td_m, td_l};
        for (jj = 0; jj < 3; jj = jj + 1) dm_a[jj] <= srr_q[jj][FW +: TAGW + 2];
    end
    always @(posedge clk or negedge rs_q) if (!rs_q) dm_v <= 3'b0; else dm_v <= exp_sr & srv_q;
    always @(*) begin
        d_md = 1'b0;
        for (jj = 0; jj < 3; jj = jj + 1)
            if (dm_v[jj] && (dm_a[jj] != dm_b)) d_md = 1'b1;
    end
`else
    always @(*) begin
        d_md = 1'b0;
        for (jj = 0; jj < 3; jj = jj + 1)
            if (exp_sr[jj] && srv_q[jj] && (srr_q[jj][FW +: TAGW + 2] != {td_t, td_m, td_l})) d_md = 1'b1;
    end
`endif
    wire red2 = td_v && !td_m && td_od;
    wire [NS-1:0] red2_s;
`ifdef OT_TP8S_RED2PRE
`ifndef OT_TP8S_SRDREG
    initial $error("ot_coll_tp8_static: OT_TP8S_RED2PRE needs OT_TP8S_SRDREG");
`endif
    // red2(t) = s_rd_q[549 & !545 & 546](t) && warm(t) == LS + 3.  s_rd_q(t) is the macro output of cycle t - 1, and
    // warm is monotonic and saturates at LS + 3: warm(t) == LS + 3 iff warm(t-1) >= LS + 2, held one edge earlier in
    // wm_q (loaded from warm >= LS + 1).  Each fold slice (up to 700 um from the S ring) gets its own flop.
    reg wm_q;
    always @(posedge clk or negedge rs_s) if (!rs_s) wm_q <= 1'b0; else wm_q <= (warm >= 10'(LS + 1));
    wire red2_pre = wm_q && s_rd_m[549] && !s_rd_m[545] && s_rd_m[546];
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_red2
        ot_coll_rep_reg #(.W(1), .ID(184 + gr), .RST(1)) u_r2d (.clk(clk), .rst_n(rs_s), .d(red2_pre), .q(red2_s[gr]));
    end endgenerate
`else
    assign red2_s = {NS{red2}};
`endif
    wire [4*FW-1:0] xsrc;
    genvar gq;
    // static rank select, decoded from the strap into a registered one-hot {own, port2, port1, port0} per (rank, slice)
    generate for (gq = 0; gq < 4; gq = gq + 1) begin : g_xs
        for (gr = 0; gr < NS; gr = gr + 1) begin : g_s
            wire [1:0] jqs = 2'(gq) - pkg_s + 2'd3;
            wire [3:0] sel;
            ot_coll_rep_reg #(.W(4), .ID(32 + gq*NS + gr), .RST(0)) u_sel (.clk(clk), .rst_n(1'b1),
                .d({2'(gq) == pkg_s, (2'(gq) != pkg_s) && jqs == 2'd2, (2'(gq) != pkg_s) && jqs == 2'd1,
                    (2'(gq) != pkg_s) && jqs == 2'd0}), .q(sel));
            assign xsrc[gq*FW + gr*128 +: 128] = (td_d[gr*128 +: 128] & {128{sel[3]}}) | (srr_q[2][gr*128 +: 128] & {128{sel[2]}})
                                             | (srr_q[1][gr*128 +: 128] & {128{sel[1]}}) | (srr_q[0][gr*128 +: 128] & {128{sel[0]}});
        end
    end endgenerate
`ifdef OT_TP8S_MUT_RANK
    wire [4*FW-1:0] xs = {xsrc[3*FW +: FW], xsrc[1*FW +: FW], xsrc[2*FW +: FW], xsrc[0 +: FW]};
`else
    wire [4*FW-1:0] xs = xsrc;
`endif
    wire [NS-1:0] xs_v, xs_e; wire [FW-1:0] xs_sum;
    generate for (gs = 0; gs < NS; gs = gs + 1) begin : g_xf
        (* keep_hierarchy *) ot_coll_fold_slice u_fs (.clk(CCLK ? clk_xfold[gs] : clk), .rst_n(FSRST ? rst_xfold[gs] : rst_n), .red_in(red2_s[gs]),
            .src({xs[3*FW + gs*128 +: 128], xs[2*FW + gs*128 +: 128], xs[FW + gs*128 +: 128], xs[gs*128 +: 128]}),
            .sum(xs_sum[gs*128 +: 128]), .v_out(xs_v[gs]), .e_out(xs_e[gs]));
    end endgenerate
    // gather output (D + 1)
`ifdef OT_TP8S_RDPIPE
    // OPUS-FIX-QC-COLL-R3 11-22 (v3 GRT worst: g_sring[4].s_rd_q[36] = td_r[1] -> 512-bit g_out select -> gq_q):
    // the gather rank select is decoded from the macro output s_rd_m (rank field 548:547) and registered per 128-bit
    // slice on the same macro clock edge that loads s_rd_q, so each one-hot {own, port2, port1, port0} copy carries
    // the same cycle as td_r (0 added cycles) and drives 128 mux bits next to its slice.
    wire [FW-1:0] g_out;
    wire [1:0] jr_m = s_rd_m[548:547] - PK + 2'd3;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_gsel
        wire [3:0] gs1;
        ot_coll_rep_reg #(.W(4), .ID(64 + gr), .RST(0)) u_gs (.clk(CCLK ? clk_mem[2 + SEW/128 - 1] : clk), .rst_n(1'b1),
            .d({jr_m == 2'd3, jr_m == 2'd2, jr_m == 2'd1, jr_m == 2'd0}), .q(gs1));
        assign g_out[gr*128 +: 128] = (td_d[gr*128 +: 128] & {128{gs1[3]}}) | (srr_q[0][gr*128 +: 128] & {128{gs1[0]}})
                                    | (srr_q[1][gr*128 +: 128] & {128{gs1[1]}}) | (srr_q[2][gr*128 +: 128] & {128{gs1[2]}});
    end endgenerate
`else
    wire [FW-1:0] g_out = (td_r == PK) ? td_d : (jr == 2'd0) ? srr_q[0][FW-1:0] : (jr == 2'd1) ? srr_q[1][FW-1:0]
                                                                                              : srr_q[2][FW-1:0];
`endif
    wire gd_v = td_v && td_m;
    // reduce token D -> E (SL + 1 edges): {v, own, last}
`ifdef OT_TP8S_XRPIPE
    localparam integer DDE = SL + 2;      // FAM-QC-COLL (c): one more stage after the cross fold (reduce only, +1 cycle)
`else
    localparam integer DDE = SL + 1;
`endif
    reg [3*DDE-1:0] tde;
    always @(posedge clk or negedge rs_r) if (!rs_r) tde <= 0;
        else tde <= {tde[3*(DDE-1)-1:0], td_v && !td_m, td_od, td_l};
    wire te_v = tde[3*DDE-1], te_o = tde[3*DDE-2], te_l = tde[3*DDE-3];

    // ---------------- E: cross-fold result, R ring write, UCIe R send ----------------
    reg [FW-1:0] xr_q; reg xe_q;
`ifdef OT_TP8S_XRPIPE
    reg [FW-1:0] xs_q;
    always @(posedge clk) begin xs_q <= xs_sum; xr_q <= xs_q; end
`ifdef OT_TP8S_XEPRE
    // OPUS-FIX-QC-COLL-R3 11-22: register each fold slice's (e & v) at its own slice BEFORE the NS-way OR (was: OR of the
    // NS slice outputs across the partition into one flop xe0_q, -196.86 ps at CTS on the v3 proof).  Same 2 stages to
    // xe_q, same reset, same cycle: xe_q(t) = |(xs_e & xs_v)(t-2) exactly as before.
    reg [NS-1:0] xev_q;
    always @(posedge clk or negedge rs_r) if (!rs_r) begin xev_q <= {NS{1'b0}}; xe_q <= 1'b0; end
        else begin xev_q <= xs_e & xs_v; xe_q <= |xev_q; end
`else
    reg xe0_q;
    always @(posedge clk or negedge rs_r) if (!rs_r) begin xe0_q <= 1'b0; xe_q <= 1'b0; end
        else begin xe0_q <= |(xs_e & xs_v); xe_q <= xe0_q; end
`endif
`else
    always @(posedge clk) xr_q <= xs_sum;
    always @(posedge clk or negedge rs_r) if (!rs_r) xe_q <= 1'b0; else xe_q <= |(xs_e & xs_v);
`endif
    wire e_own = te_v && te_o;
    reg urv_q; reg [RW-1:0] urr_q;
    always @(posedge clk) urr_q <= {xe_q, te_l, xr_q};
    always @(posedge clk or negedge rs_r) if (!rs_r) urv_q <= 1'b0; else urv_q <= e_own;
    reg urp_q;
    always @(posedge clk or negedge rs_r) if (!rs_r) urp_q <= 1'b0; else urp_q <= te_v && !te_o;
    assign ur_valid = urv_q;
    assign ur_peer_slot = urp_q;
    assign ur_rec   = urr_q;
    wire [PW-1:0] rr_rd;
`ifdef OT_TP8S_MUT_RLAT
    localparam integer ROFF = LU + 1;
`else
    localparam integer ROFF = LU + 2;
`endif
`ifdef OT_TP8S_RRWD
    localparam integer RRW_REG = 1;
`else
    localparam integer RRW_REG = 0;
`endif
    ot_coll_static_ring #(.OFF(ROFF), .WREG(RRW_REG), .RREG(RDQ_REG)) u_rring (.clk(clk), .mem_ck(CCLK ? {clk_mem[8:7],clk_mem[8:7]} : {4{clk}}), .rs_n(rs_r), .wd({{(PW-RW){1'b0}}, xe_q, te_l, xr_q}), .rd(rr_rd));
    // token E -> F (LU + 2 edges): {v, own, last}
    localparam integer DEF = LU + 2;
    reg [3*DEF-1:0] tef;
    always @(posedge clk or negedge rs_r) if (!rs_r) tef <= 0;
        else tef <= {tef[3*(DEF-1)-1:0], te_v, te_o, te_l};
    wire tf_v = tef[3*DEF-1], tf_o = tef[3*DEF-2], tf_l = tef[3*DEF-3];

    // ---------------- F: peer result pins, merge, output ----------------
    reg drv_q; reg [RW-1:0] drr_q;
`ifdef OT_TP8S_INLOCK
    reg [RW-1:0] drr_n; reg drv_n;
    always @(negedge clk) drr_n <= dr_rec;
    always @(negedge clk or negedge rs_r) if (!rs_r) drv_n <= 1'b0; else drv_n <= dr_valid;
    always @(posedge clk) drr_q <= drr_n;
    always @(posedge clk or negedge rs_r) if (!rs_r) drv_q <= 1'b0; else drv_q <= drv_n;
`else
    always @(posedge clk) drr_q <= dr_rec;
    always @(posedge clk or negedge rs_r) if (!rs_r) drv_q <= 1'b0; else drv_q <= dr_valid;
`endif
    wire f_lnk = (drv_q != (tf_v && !tf_o));
    wire f_mdx = tf_v && !tf_o && drv_q && (drr_q[FW] != tf_l);
    wire [NS-1:0] tfv_r, tfo_r;
    wire [FW-1:0] rf_d;
    generate for (gr = 0; gr < NS; gr = gr + 1) begin : g_rf
        ot_coll_rep_reg #(.W(1), .ID(48 + gr), .RST(1)) u_tfv (.clk(clk), .rst_n(rs_r), .d(tef[3*(DEF-1)-1]), .q(tfv_r[gr]));
        ot_coll_rep_reg #(.W(1), .ID(52 + gr), .RST(1)) u_tfo (.clk(clk), .rst_n(rs_r), .d(tef[3*(DEF-1)-2]), .q(tfo_r[gr]));
        assign rf_d[gr*128 +: 128] = tfo_r[gr] ? rr_rd[gr*128 +: 128] : drr_q[gr*128 +: 128];
    end endgenerate
    wire          rf_e = tf_o ? rr_rd[FW+1] : drr_q[FW+1];
    wire o_conf = tf_v && gd_v;
    reg ov_q, ol_q, oe_q; reg [2:0] or_q; reg [FW-1:0] od_q; integer kq;
`ifdef OT_TP8S_ODPRE
    // FAM-QC-COLL row set (b): pre-mux register stage. g_out (gather word) and rf_d (reduce word) are registered next
    // to their sources, the select / last / rank / err / valid follow one cycle later: every out_* is +1 cycle
    // (uniform, so gather and reduce keep their relative schedule; +1 cycle pre-approved). Cuts the
    // rdq -> g_out/rf_d -> od_q cone (1.2 ns, 3 long wire repeaters) in two.
    reg [FW-1:0] gq_q, rq_q; reg [NS-1:0] tfv_q; reg tfv1_q, ol1_q, oe1_q; reg [2:0] or1_q; reg ov1_q;
    always @(posedge clk) begin
        gq_q <= g_out; rq_q <= rf_d; tfv_q <= tfv_r;
        ol1_q <= tf_v ? tf_l : (td_l && td_od && td_r == 2'd3);
        or1_q <= tf_v ? 3'd0 : {td_od, td_r};
        oe1_q <= tf_v ? rf_e : 1'b0;
    end
    always @(posedge clk or negedge rs_r) if (!rs_r) ov1_q <= 1'b0; else ov1_q <= tf_v || gd_v;
`ifdef OT_TP8S_ODSEL
    // one select register per 32 output bits, loaded from the same D as tfv_q[slice] (same cycle)
    wire [NS*4-1:0] ods_q;
    genvar gk;
    generate for (gk = 0; gk < NS*4; gk = gk + 1) begin : g_ods
        ot_coll_rep_reg #(.W(1), .ID(96 + gk), .RST(0)) u_ods (.clk(clk), .rst_n(1'b1), .d(tfv_r[gk/4]), .q(ods_q[gk]));
    end endgenerate
    always @(posedge clk) begin
        for (kq = 0; kq < NS*4; kq = kq + 1) od_q[kq*32 +: 32] <= ods_q[kq] ? rq_q[kq*32 +: 32] : gq_q[kq*32 +: 32];
        ol_q <= ol1_q; or_q <= or1_q; oe_q <= oe1_q;
    end
`else
    always @(posedge clk) begin
        for (kq = 0; kq < NS; kq = kq + 1) od_q[kq*128 +: 128] <= tfv_q[kq] ? rq_q[kq*128 +: 128] : gq_q[kq*128 +: 128];
        ol_q <= ol1_q; or_q <= or1_q; oe_q <= oe1_q;
    end
`endif
    always @(posedge clk or negedge rs_r) if (!rs_r) ov_q <= 1'b0; else ov_q <= ov1_q;
`else
    always @(posedge clk) begin
        for (kq = 0; kq < NS; kq = kq + 1) od_q[kq*128 +: 128] <= tfv_r[kq] ? rf_d[kq*128 +: 128] : g_out[kq*128 +: 128];
        ol_q <= tf_v ? tf_l : (td_l && td_od && td_r == 2'd3);
        or_q <= tf_v ? 3'd0 : {td_od, td_r};
        oe_q <= tf_v ? rf_e : 1'b0;
    end
    always @(posedge clk or negedge rs_r) if (!rs_r) ov_q <= 1'b0; else ov_q <= tf_v || gd_v;
`endif
    assign out_valid = ov_q; assign out_data = od_q; assign out_last = ol_q; assign out_rank = or_q; assign out_err = oe_q;

    // ---------------- sticky faults (checks never reschedule) ----------------
    always @(posedge clk or negedge rs_q)
        if (!rs_q) begin f_ar <= 1'b0; f_md <= 1'b0; f_pr <= 1'b0; f_ln <= 1'b0; f_cf <= 1'b0; end
        else begin
            if (pe_any || (xe_q && e_own) || (tf_v && rf_e)) f_ar <= 1'b1;
            if (b_md || d_md || f_mdx) f_md <= 1'b1;
            if (a_bad) f_pr <= 1'b1;
            if (b_lnk || d_lnk || f_lnk) f_ln <= 1'b1;
            if (cmd_bad || w_conf || o_conf || g_bad) f_cf <= 1'b1;
        end
    assign fault_code = {f_cf, f_ln, f_pr, f_md, f_ar};
    assign fault = |fault_code;
endmodule

// Fixed-offset delay ring: written unconditionally every cycle at the free-running index, read OFF cycles later
// (rd valid OFF cycles after wd).  Depth = 32 * B >= OFF, B banks of the 32 x 546 1R1W macro; the read bank
// select is registered with the macro's registered read.
module ot_coll_static_ring #(parameter integer OFF = 20, parameter integer WREG = 0, parameter integer RREG = 0) (
    input  wire         clk,
    input wire [3:0] mem_ck,
    input  wire         rs_n,
    input  wire [545:0] wd,
    output wire [545:0] rd
);
    localparam integer B  = (OFF <= 32) ? 1 : (OFF <= 64) ? 2 : 4;
    localparam integer AW = 5 + $clog2(B);
    initial if (OFF < 2 || OFF > 128) $error("ot_coll_static_ring: 2 <= OFF <= 128");
    initial if (RREG != 0 && OFF < 4) $error("ot_coll_static_ring: RREG needs OFF >= 4");
    initial if (WREG != 0 && RREG != 0 && OFF < 5) $error("ot_coll_static_ring: WREG with RREG needs OFF >= 5");
    reg [AW-1:0] wa;
    always @(posedge clk or negedge rs_n) if (!rs_n) wa <= 0; else wa <= wa + 1'b1;
    wire [AW-1:0] ra = wa - AW'(OFF - 1);      // read issued OFF - 1 cycles after the write, data one edge later
    // RREG 1: the macro read of the same word is issued one cycle earlier and registered next to the macro, so rdb
    // carries it in the same cycle; the bank select below stays on ra.
    wire [AW-1:0] ra_m = wa - AW'(RREG != 0 ? OFF - 2 : OFF - 1);
    wire [546*B-1:0] rdb;
    genvar b;
    generate for (b = 0; b < B; b = b + 1) begin : g_b
        // FAM-QC-COLL-R2: the macro stays at g_b[b].u_m with or without WREG (plans and macro placement name that path;
        // a g_wr/g_nw level made MPL-0020 "Couldn't find a macro" on every coll_core kit). Only the write-pin drivers differ.
        wire [545:0] wd_m; wire [4:0] wa_m; wire we_m;
        wire we_d = (B == 1) ? 1'b1 : (wa[AW-1:5] == b);
        if (WREG != 0) begin : g_wr
            // FAM-QC-COLL (c): write data / address / enable registered on the macro's own clock (one flop stage per
            // bank next to the pins); the write lands one cycle later, the read is issued OFF - 1 >= 2 cycles after the
            // original write slot, so rd carries the same word in the same cycle (0 cycles).
            reg [545:0] wd_q; reg [4:0] wa_q; reg we_q;
            always @(posedge mem_ck[b]) begin wd_q <= wd; wa_q <= wa[4:0]; we_q <= we_d; end
            assign wd_m = wd_q; assign wa_m = wa_q; assign we_m = we_q;
        end else begin : g_nw
            assign wd_m = wd; assign wa_m = wa[4:0]; assign we_m = we_d;
        end
        wire [545:0] rd_m;
        ot_sram_1r1w_32x546_m1 u_m (.clk(mem_ck[b]), .r_ce_in(1'b1), .r_addr_in(ra_m[4:0]), .rd_out(rd_m),
            .w_ce_in(we_m), .w_addr_in(wa_m), .wd_in(wd_m), .w_mask_in({546{1'b1}}));
        if (RREG != 0) begin : g_rq
            reg [545:0] rd_q;
            always @(posedge mem_ck[b]) rd_q <= rd_m;
            assign rdb[b*546 +: 546] = rd_q;
        end else begin : g_nq
            assign rdb[b*546 +: 546] = rd_m;
        end
    end endgenerate
    generate if (B == 1) begin : g_one
        assign rd = rdb;
    end else begin : g_sel
        // decoded bank select (one-hot AND-OR, constant-index slices: no wide runtime part-select); the registered
        // one-hot is replicated per <= 110-bit group (s4: one rbs drove 1,604 loads)
        localparam integer NG = 5, GW = 110;
        reg [545:0] rsel;
        wire [B*NG-1:0] boh;
        genvar gg;
        for (gg = 0; gg < NG; gg = gg + 1) begin : g_g
            wire [B-1:0] oh_d;
            for (genvar kd = 0; kd < B; kd = kd + 1) begin : g_d
                assign oh_d[kd] = (ra[AW-1:5] == kd);
            end
            ot_coll_rep_reg #(.W(B), .ID(64 + OFF*8 + gg), .RST(0)) u_oh (.clk(clk), .rst_n(1'b1), .d(oh_d), .q(boh[gg*B +: B]));
        end
        integer kb, kbit;
        always @(*) begin
            rsel = 546'd0;
            for (kbit = 0; kbit < 546; kbit = kbit + 1)
                for (kb = 0; kb < B; kb = kb + 1)
                    rsel[kbit] = rsel[kbit] | (rdb[kb*546 + kbit] & boh[(kbit / GW)*B + kb]);
        end
        assign rd = rsel;
    end endgenerate
endmodule

// One existing stage, independently instantiated per physical SerDes face.
// FACE creates separate parameterized modules; keep_hierarchy prevents global
// duplicate-register merging. No additional transport cycle is introduced.
(* keep_hierarchy = 1 *) module ot_coll_static_sx_reg #(
 parameter integer W=546, FACE=0
)(input wire clk,rst_n,dv,input wire[W-1:0]data,
 output reg qv,output reg[W-1:0]qdata);
 (* keep *)wire[W-1:0]face_data=data;
 always @(posedge clk)qdata<=face_data;
 always @(posedge clk or negedge rst_n)if(!rst_n)qv<=0;else qv<=dv;
endmodule

// Registered copy of a broadcast select (s4 fanout structure).  Each instance is a separate hardened-in-place
// soft hierarchy so synthesis cannot merge the copies back into one high-fanout driver; no cycle is added (the copy
// is loaded from the same D as the register it replaces).
(* keep_hierarchy = 1 *) module ot_coll_rep_reg #(parameter integer W = 1, ID = 0, RST = 1) (
    input wire clk, input wire rst_n, input wire [W-1:0] d, output reg [W-1:0] q);
    generate if (RST) begin : g_r
        always @(posedge clk or negedge rst_n) if (!rst_n) q <= {W{1'b0}}; else q <= d;
    end else begin : g_n
        always @(posedge clk) q <= d;
    end endgenerate
endmodule

// Gather counter one clock ahead (OT_TP8S_WDNEAR): the next-state function of g_run / g_k, d = bit 2 of the count.
(* keep_hierarchy = 1 *) module ot_coll_gather_ahead #(parameter integer ID = 0) (
    input wire clk, input wire rst_n, input wire start, output wire d);
    reg run; reg [2:0] k;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin run <= 1'b0; k <= 3'd0; end
        else if (start) begin run <= 1'b1; k <= 3'd0; end
        else if (run) begin run <= (k != 3'd7); k <= k + 3'd1; end
    assign d = k[2];
endmodule

// Registered copy with a load enable (OT_TP8S_FSREP): same D, same enable and same clock as the register it copies, so it holds the same value
// in every cycle; a separate hardened-in-place soft hierarchy so synthesis keeps it (0 cycles added).
(* keep_hierarchy = 1 *) module ot_coll_rep_en_reg #(parameter integer W = 1, ID = 0) (
    input wire clk, input wire en, input wire [W-1:0] d, output reg [W-1:0] q);
    always @(posedge clk) if (en) q <= d;
endmodule
