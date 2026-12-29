`timescale 1ns/1ps
// Embedding converter on native59's dr_o return bus, in front of slice W5.
// native59 sends a row as 64 words of 64 INT8 codes, the BF16 row scale directly after them and, 13 edges after the
// scale, 8 RoPE words. The slices write 256 words of 16 FP32 values. Scale and RoPE words carry the same mark as the
// codes, so a word is recognised by its distance to code word 0.
//   offset   0..63  code word k, taken off the bus and stored
//   offset  64      scale in [15:0], taken off the bus
//   offset  77..84  RoPE words, passed unchanged
//   offset  85+GAP .. 340+GAP   256 FP32 words without a gap; word w = codes 16w..16w+15, lowest code in [31:0]
// Every other word (attention result) passes. The delay from d to q is LAT edges for all of them.
// fault_o is sticky: a row word missing, extra or with a wrong beat, a second row before the end of the first, a word on
// the bus while FP32 words are sent, or a scale the decoder refuses.
// MUT (bench only): 1 scale of another row bit, 2 neighbour words swapped, 3 RoPE words not told from codes,
// 4 collision not reported.
// Limit: two code words with swapped data and right beats give wrong values and no fault; the bus does not show it.
module qfd_emb_int8_fp32 #(
    parameter integer LAT = 2,
    parameter integer GAP = 12,
    parameter integer ROPE = 1,
    parameter integer MUT = 0
) (
    input  wire         clk,
    input  wire         rst_n,
    input  wire [520:0] d,      // {landing bit, valid, embedding, beat[5:0], data[511:0]}; the landing bit is only delayed
    output wire [520:0] q,
    output reg          fault_o
);
    localparam integer SCALE_AT = 64, ROPE_AT = 77, ROPE_END = 84;
    localparam integer OUT_AT = 85 + GAP, OUT_END = OUT_AT + 255;
    // edges from the read counter to the output register's input: address 2 (common, own per lane), store 2, word select 1,
    // decode 5, result register 1
    localparam integer RD_LEAD = 11;
    localparam integer RD_AT = OUT_AT - RD_LEAD;
    initial begin
        if (LAT < 2) $fatal(1, "qfd_emb_int8_fp32: LAT %0d below 2", LAT);
        if (GAP < 0 || GAP > 64) $fatal(1, "qfd_emb_int8_fp32: GAP %0d outside 0..64", GAP);
        if (RD_AT <= SCALE_AT + 3) $fatal(1, "qfd_emb_int8_fp32: read starts before the row is stored");
    end

    // ---------------------------------------------------------------- bus pipe: LAT - 2 plain stages, then i_q, o_q
    wire [520:0] p;
    generate if (LAT == 2) begin : g_p0
        assign p = d;
    end else begin : g_p
        reg [519:0] pd [0:LAT-3];
        reg [LAT-3:0] pe;
        integer i;
        always @(posedge clk) begin
            pd[0] <= d[519:0];
            for (i = 1; i < LAT - 2; i = i + 1) pd[i] <= pd[i-1];
        end
        always @(posedge clk or negedge rst_n)
            if (!rst_n) pe <= '0;
            else pe <= (LAT-2)'({pe, d[520]});
        assign p = {pe[LAT-3], pd[LAT-3]};
    end endgenerate
    reg [519:0] i_q;
    reg         i_e;
    always @(posedge clk) i_q[518:0] <= p[518:0];
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin i_e <= 1'b0; i_q[519] <= 1'b0; end else begin i_e <= p[520]; i_q[519] <= p[519]; end
    wire       v   = i_q[519];
    wire       em  = v && i_q[518];
    wire [5:0] bt  = i_q[517:512];

    // ---------------------------------------------------------------- position in the row
    reg        busy;
    reg  [8:0] cnt;
    wire       first = em && !busy;
    wire [8:0] pos   = busy ? cnt : 9'd0;
    wire       act   = busy || first;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin busy <= 1'b0; cnt <= 9'd0; end
        else if (act) begin busy <= pos != 9'(OUT_END); cnt <= pos + 9'd1; end
    wire in_code  = act && pos < 9'(SCALE_AT);
    wire in_scale = act && pos == 9'(SCALE_AT);
    wire in_rope  = (ROPE != 0) && act && pos >= 9'(ROPE_AT) && pos <= 9'(ROPE_END);
    wire in_out   = act && pos >= 9'(OUT_AT);
    wire want     = in_code || in_scale || in_rope;
    wire [5:0] want_bt = in_code ? pos[5:0] : in_scale ? 6'd0 : 6'(pos - 9'(ROPE_AT));
    wire take     = em && !((MUT == 3) ? 1'b0 : in_rope);   // code and scale words end here

    // ---------------------------------------------------------------- write and read commands, common stage
    reg         w_ce, s_ce, r_ce;
    reg [5:0]   w_a, r_a;
    reg [511:0] w_d;
    reg [15:0]  scale;
    reg [1:0]   sel;
    wire        rd = act && pos >= 9'(RD_AT) && pos <= 9'(RD_AT + 255);
    wire [7:0]  rn = 8'(pos - 9'(RD_AT)) ^ ((MUT == 2) ? 8'd1 : 8'd0);
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin w_ce <= 1'b0; s_ce <= 1'b0; r_ce <= 1'b0; end
        else begin w_ce <= em && in_code; s_ce <= em && in_scale; r_ce <= rd && pos[1:0] == 2'(RD_AT); end
    always @(posedge clk) begin
        w_a <= pos[5:0];
        w_d <= i_q[511:0];
        if (s_ce) scale <= w_d[15:0] ^ ((MUT == 1) ? 16'h0001 : 16'h0000);
        r_a <= rn[7:2];
        sel <= rn[1:0];
    end

    // ---------------------------------------------------------------- 16 equal lanes
    // lane g holds the codes g, 16+g, 32+g, 48+g of each stored word, so nothing crosses lanes after the store
    wire [511:0] fp;
    wire [15:0]  bad;
    genvar g;
    generate for (g = 0; g < 16; g = g + 1) begin : g_l
        qfd_emb_lane u_lane (.clk(clk), .rst_n(rst_n), .w_ce_i(w_ce), .w_a_i(w_a),
            .w_d_i({w_d[8*(48+g) +: 8], w_d[8*(32+g) +: 8], w_d[8*(16+g) +: 8], w_d[8*g +: 8]}),
            .scale_i(scale), .r_ce_i(r_ce), .r_a_i(r_a), .sel_i(sel), .value(fp[32*g +: 32]), .fault(bad[g]));
    end endgenerate
    reg [511:0] fp_q;           // stands near the output pins, the lanes are up to 260 um away
    reg  [15:0] bad_q;
    reg         bad_o;          // one edge behind fp_q
    always @(posedge clk) begin fp_q <= fp; bad_q <= bad; bad_o <= |bad_q; end

    // ---------------------------------------------------------------- output register
    // in_out as registered copies, one per 32 bits: the next position is known one edge ahead
    (* keep = "true" *) reg [15:0] out_c;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) out_c <= 16'd0;
        else out_c <= {16{act && pos + 9'd1 >= 9'(OUT_AT) && pos != 9'(OUT_END)}};
    reg          o_e;
    reg  [519:0] o_q;
    assign q = {o_e, o_q};
    integer k;
    always @(posedge clk) begin
        for (k = 0; k < 16; k = k + 1) o_q[32*k +: 32] <= out_c[k] ? fp_q[32*k +: 32] : i_q[32*k +: 32];
        o_q[518]     <= in_out || em;
        o_q[517:512] <= in_out ? 6'(pos - 9'(OUT_AT)) : bt;
    end
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin o_e <= 1'b0; o_q[519] <= 1'b0; end
        else begin o_e <= i_e; o_q[519] <= in_out || (v && !take); end

    // ---------------------------------------------------------------- sticky fault
    reg in_out_q;
    always @(posedge clk or negedge rst_n) if (!rst_n) in_out_q <= 1'b0; else in_out_q <= in_out;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) fault_o <= 1'b0;
        else if ((want && !em) || (em && !want) || (em && bt != want_bt) ||
                 (in_out && v && MUT != 4) || (in_out_q && bad_o)) fault_o <= 1'b1;
endmodule

// one lane: own copy of every command and of the scale, store of 64 x 4 codes, word select, converter.
// The hierarchy is kept: otherwise synthesis merges the equal registers of the 16 lanes into one.
(* keep_hierarchy *) module qfd_emb_lane (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        w_ce_i,
    input  wire [5:0]  w_a_i,
    input  wire [31:0] w_d_i,
    input  wire [15:0] scale_i,
    input  wire        r_ce_i,
    input  wire [5:0]  r_a_i,
    input  wire [1:0]  sel_i,
    output wire [31:0] value,
    output wire        fault
);
    reg         w_ce, r_ce, rcap;
    reg  [5:0]  w_a, r_a;
    reg  [31:0] w_d;
    reg  [1:0]  sel1, sel2, sel3;
    reg  [15:0] sc;
    wire [31:0] ro;
    reg  [31:0] row;            // held for four words: the store shows a read word for one edge only
    reg  [7:0]  c;
    always @(posedge clk or negedge rst_n)
        if (!rst_n) begin w_ce <= 1'b0; r_ce <= 1'b0; rcap <= 1'b0; end
        else begin w_ce <= w_ce_i; r_ce <= r_ce_i; rcap <= r_ce; end
    always @(posedge clk) begin
        w_a <= w_a_i; w_d <= w_d_i; r_a <= r_a_i; sc <= scale_i;
        sel1 <= sel_i; sel2 <= sel1; sel3 <= sel2;
        if (rcap) row <= ro;
        c <= row[8*sel3 +: 8];
    end
    ot_sram_1r1w_64x32_m1_r0c0_g32 u_row (
        .clk(clk), .r_ce_in(r_ce), .r_addr_in(r_a), .rd_out(ro),
        .w_ce_in(w_ce), .w_addr_in(w_a), .wd_in(w_d), .w_mask_in(1'b1));
    qfd_emb_dec_p u_dec (.clk(clk), .code(c), .scale(sc), .value(value), .fault(fault));
endmodule

// ot_hdc_qwen_int8_embed_decode in five stages: same value and fault for every code and scale, five edges later.
// The code is normalised first, so the product of two 1.x numbers needs a one-bit correction only.
// The 8 x 8 product is built from four 8 x 2 products in three stages with one adder each.
module qfd_emb_dec_p (
    input  wire        clk,
    input  wire [7:0]  code,
    input  wire [15:0] scale,
    output wire [31:0] value,
    output wire        fault
);
    wire [7:0] mag = code[7] ? (~code + 8'd1) : code;
    reg  [2:0] m;
    integer i;
    always @* begin m = 3'd0; for (i = 0; i < 8; i = i + 1) if (mag[i]) m = i[2:0]; end
    reg [7:0]  n1;  reg [2:0] m1; reg s1, z1; reg [14:0] sc1;
    reg [9:0]  q0, q1, q2, q3; reg [9:0] e0; reg sy, zy, by;     // code x two scale bits each
    reg [11:0] pl, ph; reg [9:0] e1; reg sx, zx, bx;     // the two halves of the product, added in the next stage
    reg [15:0] p2;  reg [9:0] e2; reg s2, z2, b2;
    reg [31:0] v3;  reg f3;
    wire [9:0] e = p2[15] ? e2 + 10'd1 : e2;
    wire       ov = b2 || (!z2 && e > 10'd254);
    always @(posedge clk) begin
        n1 <= mag << (3'd7 - m); m1 <= m; s1 <= code[7] ^ scale[15]; z1 <= mag == 8'd0; sc1 <= scale[14:0];
        q0 <= n1 * sc1[1:0]; q1 <= n1 * sc1[3:2]; q2 <= n1 * sc1[5:4]; q3 <= n1 * {1'b1, sc1[6]};
        e0 <= {2'd0, sc1[14:7]} + {7'd0, m1};
        sy <= s1; zy <= z1; by <= sc1[14:7] == 8'd0 || sc1[14:7] == 8'hff;
        pl <= {2'd0, q0} + {q1, 2'd0}; ph <= {2'd0, q2} + {q3, 2'd0};
        e1 <= e0; sx <= sy; zx <= zy; bx <= by;
        p2 <= {ph, 4'd0} + {4'd0, pl};
        e2 <= e1; s2 <= sx; z2 <= zx; b2 <= bx;
        f3 <= ov;
        v3 <= (z2 || ov) ? 32'd0 : {s2, e[7:0], p2[15] ? p2[14:0] : {p2[13:0], 1'b0}, 8'd0};
    end
    assign value = v3;
    assign fault = f3;
endmodule
