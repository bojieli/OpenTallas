`timescale 1ns/1ps
// KV-CAL-C 12-03: one user inside its embedding wait while another user's matrix-unit op runs.
//
// Real RTL: qfd_embedding_word_provider (ROPE 1: preload face + the one resident row SRAM + the RoPE store; the compute
// die's embedding path) and ot_hdc_matvec (INT8 weights, the Qwen integer matrix engine in its reduced G 2 / W 2 form:
// a stand-in for the die's matrix unit, ONE instance shared by both users, one op at a time).  The schedule (every edge
// below) is taken by run_mu_embwin.py from the compiled multi-user frame (mu_opcal with the opt-in emb_wait) and from
// the bound pair link calendar:
//   user A: fill_begin, the 73 row words on their compiled arrival edges (kind 8 scale header, 64 code words, 8 RoPE
//           words), then -- after its wait -- the row read (core_start, 64 code + scale + 8 RoPE reads, the native59
//           sequence) from A's first L0 command edge and A's matrix op on its qkv station edge; A's op reads x from the
//           row that was just read back (so A's result depends on every earlier edge of A's embedding path);
//   user B: a matrix op on its compiled station edge INSIDE A's wait, with its own vector region, weights and outputs.
// The testbench drives and logs; it checks nothing (the checker compares the overlapped run with the solo runs and the
// source row).  Plusargs: +PLAN=<file> (readmemh of 32-b words, see the driver), +ROW=<file> (73 x 512 b), +LOG=<file>.
module tb_mu_embwin;
    localparam integer AW = 24, NW = 16, G = 2, W = 2;
    localparam [23:0] ROPE_BASE = 24'd9723904;
    reg ck = 1'b0;
    always #5 ck = ~ck;
    reg rst_n = 1'b0;

    // ---- plan
    reg [31:0] pl [0:31];
    reg [511:0] row [0:72];                   // 0..63 code, 64 scale, 65..72 RoPE
    reg [31:0] arr [0:72];                    // arrival edge of row item (0 = scale header)
    // pl: 0 NCYC, 1 DO_A, 2 DO_B, 3 T_FILL, 4 T_READ, 5 T_GOA, 6 T_GOB, 7 TOK_A, 8 EPOCH, 9 T_FILL2 (0 = none),
    //     10 TOK_2, 11 NOUT_A, 12 NOUT_B, 13 K_A, 14 K_B, 15 T_SEND0 (first row arrival edge)
    string fplan, frow, farr, flog;
    integer lg, cyc;

    // ---- embedding provider
    reg         word_v = 0, word_scale = 0, exp_slot = 0, fill_begin = 0, core_start = 0, code_re = 0, scale_re = 0;
    reg [511:0] word_data = 0;
    reg [17:0]  word_token = 0, fill_token = 0, core_token = 0, scale_addr = 0;
    reg [5:0]   word_index = 0;
    reg [15:0]  word_epoch = 0;
    reg [23:0]  code_addr = 0;
    wire [511:0] code_q;
    wire [15:0]  scale_q;
    wire         prov_fault;
    qfd_embedding_word_provider #(.ROPE(1), .ROPE_FF(1)) u_prov (.ck(ck), .rst_n(rst_n), .word_v(word_v),
        .word_data(word_data), .word_token(word_token), .word_index(word_index), .word_scale(word_scale),
        .word_epoch(word_epoch), .expected_word_slot(exp_slot), .expected_token(word_token), .expected_word(word_index),
        .expected_scale(word_scale), .expected_epoch(word_epoch), .fill_begin(fill_begin), .fill_token(fill_token),
        .fill_epoch(pl[8][15:0]), .core_start(core_start), .core_token(core_token), .core_epoch(pl[8][15:0]),
        .embed_code_re(code_re), .embed_code_addr(code_addr), .embed_code_q(code_q), .embed_scale_re(scale_re),
        .embed_scale_addr(scale_addr), .embed_scale_q(scale_q), .fault(prov_fault));

    // ---- matrix unit (shared), vector memory by user region, weight / scale ROM images
    reg          go = 0;
    reg  [NW-1:0] i_nout = 0, i_k = 0;
    reg  [AW-1:0] i_wbase = 0, i_xbase = 0, i_obase = 0;
    wire         ready, idle, wrom_re, mscale_re, kv_re, ov, mx_we, mfault, am_any;
    wire [G-1:0] mscale_gre, o_we, x_re;
    wire [AW-1:0] wrom_addr, mx_addr;
    wire [G*AW-1:0] mscale_addr, kv_addr, x_addr, o_addr;
    wire [G*W-1:0] o_mask;
    wire [G*W*32-1:0] o_data;
    wire [NW-1:0] am_idx;
    wire [31:0]  am_val;
    wire [W-1:0] mx_mask;
    wire [W*32-1:0] mx_data;
    wire [15:0]  progress;
    reg  [G*W*8-1:0]  wrom_q = 0;
    reg  [G*W*16-1:0] mscale_q = 0;
    reg  [G*32-1:0]   x_q = 0;
    reg  [31:0]  xmem [0:32767];              // user A region [0, 0x4000), user B region [0x4000, 0x8000)
    ot_hdc_matvec #(.G(G), .W(W), .IL(8), .INT8_WEIGHT(1), .INT8_SCALE_WCS_BASE(1)) u_me (
        .clk(ck), .rst_n(rst_n), .go(go), .ready(ready), .idle(idle), .i_nout(i_nout), .i_tiles(16'd1), .i_k(i_k),
        .i_wsrc(1'b0), .i_wbase(i_wbase), .i_ts(24'd0), .i_ks(24'd2), .i_js(24'd0), .i_xbase(i_xbase), .i_xks(24'd2),
        .i_xjs(24'd0), .i_xcs(24'd0), .i_jsh(3'd0), .i_split(4'd0), .i_wcs(i_wbase + 24'h800), .i_round(1'b1),
        .i_obase(i_obase), .i_ots(24'd8), .i_ojs(24'd1), .i_mmode(1'b0), .i_oen(1'b1), .i_amax(1'b1), .i_rmax(1'b0),
        .i_mbase(24'd0), .wrom_re(wrom_re), .wrom_addr(wrom_addr), .wrom_q(wrom_q), .scale_re(mscale_re),
        .scale_gre(mscale_gre), .scale_addr(mscale_addr), .scale_q(mscale_q), .kv_re(kv_re), .kv_addr(kv_addr),
        .kv_q({(G*W*32){1'b0}}), .x_re(x_re), .x_addr(x_addr), .x_q(x_q), .ov(ov), .o_we(o_we), .o_addr(o_addr),
        .o_mask(o_mask), .o_data(o_data), .am_idx(am_idx), .am_val(am_val), .am_any(am_any), .mx_we(mx_we),
        .mx_addr(mx_addr), .mx_mask(mx_mask), .mx_data(mx_data), .progress(progress), .fault(mfault));

    function automatic [31:0] mix(input [31:0] a);
        reg [31:0] x;
        begin x = a * 32'h9E3779B1; x = x ^ (x >> 15); x = x * 32'h85EBCA6B; mix = x ^ (x >> 13); end
    endfunction
    integer g, l;
    always @(posedge ck) begin
        if (wrom_re) for (l = 0; l < G*W; l = l + 1) wrom_q[8*l +: 8] <= mix({wrom_addr, 8'(l)})[7:0];
        if (mscale_re) for (g = 0; g < G; g = g + 1) for (l = 0; l < W; l = l + 1)
            mscale_q[16*(g*W + l) +: 16] <= {9'b001111110, mix({mscale_addr[g*AW +: AW], 8'(l)})[6:0]};   // BF16 1 .. 2
        for (g = 0; g < G; g = g + 1) if (x_re[g]) x_q[32*g +: 32] <= xmem[x_addr[g*AW +: 15]];
    end

    // ---- A's read data lands in A's vector region as it returns (one edge after the read)
    reg        rd1 = 0, sc1 = 0; reg [23:0] ra1 = 0;
    always @(posedge ck) begin
        rd1 <= code_re; ra1 <= code_addr; sc1 <= scale_re;
        if (rd1) begin
            $fdisplay(lg, "%0d R %0d %h", cyc, ra1, code_q);
            if (ra1 < ROPE_BASE) for (l = 0; l < 16; l = l + 1) xmem[{ra1[5:0], 4'(l)}] <= code_q[32*l +: 32];
        end
        if (sc1) $fdisplay(lg, "%0d S %h", cyc, scale_q);
    end

    // ---- observation
    reg pf_l = 0, mf_l = 0, idle_l = 1;
    reg [1:0] cur = 0;
    always @(posedge ck) if (rst_n) begin
        for (g = 0; g < G; g = g + 1) if (o_we[g])
            $fdisplay(lg, "%0d O %h %b %h", cyc, o_addr[g*AW +: AW], o_mask[g*W +: W], o_data[g*W*32 +: W*32]);
        if (go) $fdisplay(lg, "%0d GO %h ready %b", cyc, i_obase, ready);
        if (idle && !idle_l) $fdisplay(lg, "%0d DONE %b %0d %h", cyc, am_any, am_idx, am_val);
        idle_l <= idle;
        if (prov_fault && !pf_l) $fdisplay(lg, "%0d PFAULT", cyc);
        if (mfault && !mf_l) $fdisplay(lg, "%0d MFAULT", cyc);
        if (word_v) $fdisplay(lg, "%0d W", cyc);
        pf_l <= prov_fault; mf_l <= mfault;
    end

    // ---- driver: values set after edge (cyc - 1) are captured on edge cyc
    integer i, k;
    initial begin
        if (!$value$plusargs("PLAN=%s", fplan) || !$value$plusargs("ROW=%s", frow) || !$value$plusargs("ARR=%s", farr) ||
            !$value$plusargs("LOG=%s", flog)) $fatal(1, "+PLAN +ROW +ARR +LOG");
        $readmemh(fplan, pl); $readmemh(frow, row); $readmemh(farr, arr);
        lg = $fopen(flog, "w");
        for (i = 0; i < 32768; i = i + 1) xmem[i] = (i < 16384) ? 32'h7FC00000 : {9'b001111110, mix(i)[22:0]};
        repeat (4) @(negedge ck);
        rst_n = 1;
        repeat (12) @(negedge ck);                 // regional reset release
        for (cyc = 0; cyc < pl[0]; cyc = cyc + 1) begin
            word_v = 0; exp_slot = 0; word_scale = 0; fill_begin = 0; core_start = 0; code_re = 0; scale_re = 0; go = 0;
            if (pl[1] != 0 && cyc == pl[3]) begin fill_begin = 1; fill_token = pl[7][17:0]; end
            if (pl[9] != 0 && cyc == pl[9]) begin fill_begin = 1; fill_token = pl[10][17:0]; end    // a second fetch
            if (pl[1] != 0) for (k = 0; k < 73; k = k + 1) if (cyc == arr[k]) begin
                word_v = 1; exp_slot = 1; word_token = pl[7][17:0]; word_epoch = pl[8][15:0];
                if (k == 0) begin word_scale = 1; word_index = 0; word_data = row[64]; end
                else if (k <= 64) begin word_scale = 0; word_index = 6'(k - 1); word_data = row[k - 1]; end
                else begin word_scale = 1; word_index = 6'(k - 64); word_data = row[k]; end
            end
            if (pl[1] != 0 && pl[4] != 0) begin                  // the row read: native59 sequence
                if (cyc == pl[4]) begin core_start = 1; core_token = pl[7][17:0]; end
                k = cyc - pl[4] - 1;
                if (k >= 0 && k < 64) begin code_re = 1; code_addr = {pl[7][17:0], 6'(k)}; end
                else if (k == 64) begin scale_re = 1; scale_addr = pl[7][17:0]; end
                else if (k >= 77 && k < 85) begin code_re = 1; code_addr = ROPE_BASE + {3'd0, pl[7][17:0], 3'(k - 77)}; end
            end
            if (pl[1] != 0 && cyc == pl[5]) begin
                go = 1; i_nout = pl[11][15:0]; i_k = pl[13][15:0]; i_wbase = 24'h001000; i_xbase = 24'h000000;
                i_obase = 24'h010000;
            end
            if (pl[2] != 0 && cyc == pl[6]) begin
                go = 1; i_nout = pl[12][15:0]; i_k = pl[14][15:0]; i_wbase = 24'h003000; i_xbase = 24'h004000;
                i_obase = 24'h020000;
            end
            @(negedge ck);
        end
        $fdisplay(lg, "%0d END %b %b %b", cyc, prov_fault, mfault, idle);
        $fclose(lg);
        $finish;
    end
endmodule
