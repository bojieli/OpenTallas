`timescale 1ns/1ps
// KV-HG 2026-12-25 (COORD order: every number that depends on a lane length comes from the boot image, not from a constant).
// Boot-loaded lane values of hub_C, carried by the bits the counted control core does not use.
//
// The routed host loader (qkd_host_program_loader_target) fixes the targets 0..13 and the word count of each, so neither a new
// target nor a longer image 10 can be sent.  Image 10 (die configuration, NW = 32 + NRST + 1 + 19 = 95 words + seal) uses at most
// data[32:0] of a word.  This block sits in hub_C in front of qkd_kvs_ctl, takes data[63:40] of every image-10 word before the
// seal as two 12-bit fields and passes the word on with these bits 0, so the core sees exactly the image without the fields.
// The seal word is passed unchanged.  The host digest covers all 64 bits and is made and checked in the host only.
//   word w: field 2w = data[51:40], field 2w + 1 = data[63:52]
//   field: [9:0] value (two's complement where FSGN), [10] present = 1, [11] odd parity over [10:0]; an unused field is 0
// Every signal of the boot face takes one register here (all together: their relative timing is unchanged).
// Presence, order and result bits are POR held (as qkd_kv_die_cfg: they survive the functional re-reset after image 10); the
// values have no reset and hold until the next word, which cannot come without a fault.  Every net drives <= 32 clears / enables.
// bad (sticky until POR), sent to the core as boot_image_fault, so setup_ready never rises: a word out of order or after the
// seal, wrong parity, a field above NF, a missing field at the seal (an image without the fields), a value outside FMIN..FMAX
// (the compiled depth of its ring), or the ISA image (target 0) before all values are checked.
// MUT (bench controls): 1 = bits not masked, 2 = parity off, 3 = presence off, 4 = range off, 5 = fields swapped, 6 = seal masked,
//     7 = word after the seal accepted, 8 = value without its present bit accepted.
module qkd_kv_hub_boot_ext #(parameter integer NRST = 43, parameter integer NAGE = 19, parameter integer NF = 65, parameter integer MUT = 0,
    parameter [10*NF-1:0] FMIN = {10*NF{1'b0}}, parameter [10*NF-1:0] FMAX = {10*NF{1'b1}}, parameter [NF-1:0] FSGN = {NF{1'b0}}) (
    input  wire         ck, por_n,
    input  wire [142:0] i_pr, input wire [3:0] i_target, input wire i_ready, i_fault, input wire [15:0] i_epoch, input wire [63:0] i_digest,
    output reg  [142:0] o_pr, output reg [3:0] o_target, output reg o_ready, o_fault, output reg [15:0] o_epoch, output reg [63:0] o_digest,
    output reg  [10*NF-1:0] f,          // static after ok
    output reg          ok, bad
);
    localparam integer NW = 32 + NRST + 1 + NAGE;            // words before the seal
    generate if (NF > 2*NW || NW > 255) begin : g_chk
        initial $fatal(1, "qkd_kv_hub_boot_ext: NF %0d over the %0d fields of image 10", NF, 2*NW);
    end endgenerate
    // ---- boot face: one register, upper bits of image 10 cleared ----
    wire t10 = i_target == 4'd10;
    wire hide = t10 && (i_pr[73:64] < 10'(NW) || MUT == 6) && MUT != 1;
    always @(posedge ck) begin
        o_pr <= {i_pr[142:64], hide ? 24'd0 : i_pr[63:40], i_pr[39:0]};
        o_target <= i_target; o_ready <= i_ready; o_epoch <= i_epoch; o_digest <= i_digest;
    end
    // ---- POR, two-flop release ----
    (* keep *) reg [1:0] ps;
    always @(posedge ck or negedge por_n) if (!por_n) ps <= 2'b00; else ps <= {ps[0], 1'b1};
    localparam integer NRL = 2 + (NF + 15) / 16;             // reset leaves of <= 32 clears: 0 control, 1 output fault, 2.. seen (16 each)
    wire [NRL-1:0] rl;
    ot_rst_relay_bounded32 #(.REGIONS(NRL)) u_rl (.clk(ck), .rst_n_in(ps[1]), .rst_n(rl));
    wire pr_n = rl[0];
    // ---- word register ----
    reg w_v, w_isa; reg [9:0] w_a; reg [23:0] w_d;
    always @(posedge ck or negedge pr_n)
        if (!pr_n) begin w_v <= 1'b0; w_isa <= 1'b0; end
        else begin w_v <= i_pr[74] && t10; w_isa <= (i_pr[74] || i_pr[142] || i_ready) && i_target == 4'd0; end
    always @(posedge ck) begin w_a <= i_pr[73:64]; w_d <= (MUT == 5) ? {i_pr[51:40], i_pr[63:52]} : i_pr[63:40]; end
    // ---- word check ----
    reg [9:0] next; reg sealed; reg [5:0] wait_q;
    wire seal = w_a == 10'(NW);
    wire [9:0] fx = {w_a[8:0], 1'b0};                        // index of the low field
    wire par_bad = (w_d[11:0] != 0 && !(^w_d[11:0])) || (w_d[23:12] != 0 && !(^w_d[23:12]));
    wire pre_bad = (w_d[11:0] != 0 && !w_d[10]) || (w_d[23:12] != 0 && !w_d[22]);
    wire ext_bad = (w_d[10] && fx >= 10'(NF)) || (w_d[22] && (fx | 10'd1) >= 10'(NF));
    wire word_bad = w_a != next || (sealed && MUT != 7) || (!seal && ((par_bad && MUT != 2) || (pre_bad && MUT != 8) || ext_bad));
    wire take = w_v && !sealed && !bad && !word_bad && !seal;
    localparam integer NFW = (NF + 1) / 2;                   // words with fields
    (* keep *) reg [NFW-1:0] en; (* keep *) reg [23:0] d0, d1;   // one enable per word (<= 22 loads); data copies: even / odd words
    integer e;
    always @(posedge ck) begin d0 <= w_d; d1 <= w_d; for (e = 0; e < NFW; e = e + 1) en[e] <= take && w_a == 10'(e); end
    // ---- fields ----
    reg [NF-1:0] seen, inr;
    genvar g;
    generate for (g = 0; g < NF; g = g + 1) begin : g_f
        wire [23:0] dd = ((g / 2) % 2) ? d1 : d0;
        wire [11:0] fd = (g % 2) ? dd[23:12] : dd[11:0];
        always @(posedge ck) if (en[g / 2] && fd[10]) f[10*g +: 10] <= fd[9:0];      // value: no reset, used only with ok
        always @(posedge ck or negedge rl[2 + g / 16])
            if (!rl[2 + g / 16]) seen[g] <= 1'b0; else if (en[g / 2] && fd[10]) seen[g] <= 1'b1;
        always @(posedge ck)
            if (FSGN[g]) inr[g] <= $signed(f[10*g +: 10]) >= $signed(FMIN[10*g +: 10]) && $signed(f[10*g +: 10]) <= $signed(FMAX[10*g +: 10]);
            else         inr[g] <= f[10*g +: 10] >= FMIN[10*g +: 10] && f[10*g +: 10] <= FMAX[10*g +: 10];
    end endgenerate
    reg all_seen, all_inr;
    always @(posedge ck) begin all_seen <= (&seen) || MUT == 3; all_inr <= (&inr) || MUT == 4; end
    always @(posedge ck or negedge pr_n)
        if (!pr_n) begin next <= 10'd0; sealed <= 1'b0; wait_q <= 6'd0; ok <= 1'b0; bad <= 1'b0; end
        else begin
            if (w_v) begin
                next <= next + 10'd1;
                if (word_bad) bad <= 1'b1; else if (seal) sealed <= 1'b1;
            end
            wait_q <= {wait_q[4:0], sealed};                 // range and presence settle 4 edges after the last field
            if (wait_q[4] && !wait_q[5]) begin if (all_seen && all_inr && !bad) ok <= 1'b1; else bad <= 1'b1; end
            if (bad) ok <= 1'b0;
            if (w_isa && !ok) bad <= 1'b1;
        end
    always @(posedge ck or negedge rl[1]) if (!rl[1]) o_fault <= 1'b0; else o_fault <= i_fault | bad;
endmodule
