#!/usr/bin/env python3
"""KV-PC-LDPR 2026-12-25: register copies in the KV PC cores of rtl_rf5 (called by rf_kv5_context.py).  No register stage is added.

Every copy has the clock, the reset and the next value of its original, so it is equal to it on every cycle; every flag register
holds the value its name says of the current state.  rf_kv5_copies_proof.py proves both, and old == new, for each changed module.
  pcc  reset release hgo: one copy per four banks (0..7), refresh keys (8), write queue holds (9), head flags (10), main state (11)
       queue counts: wq_nz == (wq_n != 0), sq_nz == (sq_n != 0); the held write head hb_oh stands for the queue entry it was read from
       (head form: a pointer copy instead, and flags exact for an underflow too)
       context mux of the static queue, tag queue reads, open row read: own pointer copies
       chain tap: the matched valid and PC number once per 64 data bits; embedding return gate: one copy per 65 bits
  pcf  32 read pointer copies (16 before); one write pointer and write enable per storage bank
"""
import re
import sys

NRST = 12


def edit(text, pairs, name):
    for a, b in pairs:
        if text.count(a) != 1:
            sys.exit(f'{name}: anchor found {text.count(a)} times: {a[:90]}')
        text = text.replace(a, b)
    return text


def reset_of(text, start, end, rst, name):
    """use the reset copy rst in the part of the text from start to end"""
    i = text.index(start)
    j = text.index(end, i)
    part, n = re.subn(r'\brst_n\b', rst, text[i:j])
    if not n:
        sys.exit(f'{name}: no reset behind {start[:60]}')
    return text[:i] + part + text[j:]


def timing(s, name):
    s = edit(s, [
        ('  input  wire        clk, rst_n,\n',
         f'  input  wire        clk, rst_n,\n  input  wire [{NRST - 1}:0] rst_b,           // RF5: copies of rst_n, same release edge\n'),
        ('    wire wq_ne = W && wq_n != 0;\n',
         '    (* keep *) reg wq_nz;                             // RF5: == (wq_n != 0)\n'
         "    (* keep *) reg [WQW-1:0] wq_rph;                  // RF5: == wq_rp1, for h_wrdy\n    wire wq_ne = W && wq_nz;\n"),
        ('    reg [SQW:0] sq_n; reg [SQW-1:0] sq_rp;\n',
         '    reg [SQW:0] sq_n; reg [SQW-1:0] sq_rp;\n'
         '    (* keep *) reg sq_nz;                             // RF5: == (sq_n != 0)\n'
         '    (* keep *) reg [SQW-1:0] sq_rpc;                  // RF5: == sq_rp, for the context mux\n'),
        ('wire sq_ne = S && sq_n != 0 && boot_static_col;', 'wire sq_ne = S && sq_nz && boot_static_col;'),
        (': (sq_n == 0);\n', ': !sq_nz;\n'),
        ('h_wrdy <= W && (wr_ok ? ((wq_n != 1) ? |(wq_oh[wq_rp1] & wr_n_v)', 'h_wrdy <= W && (wr_ok ? ((wq_n != 1) ? |(wq_oh[wq_rph] & wr_n_v)'),
        ('((wq_n != 0) ? |(wq_oh[wq_rp] & wr_n_v) : wr_n_v[wr_bank])', '(wq_nz ? |(hb_oh & wr_n_v) : wr_n_v[wr_bank])'),
        ('wq_n <= 0; wq_rp <= 0; wq_rp1 <= WQW\'(1);', "wq_n <= 0; wq_nz <= 1'b0; wq_rp <= 0; wq_rp1 <= WQW'(1); wq_rph <= WQW'(1);"),
        ("          wq_n <= wq_n + (wr_v && wr_r ? 1'b1 : 1'b0) - (wr_ok ? 1'b1 : 1'b0);\n",
         "          wq_n <= wq_n + (wr_v && wr_r ? 1'b1 : 1'b0) - (wr_ok ? 1'b1 : 1'b0);\n"
         '          wq_nz <= (wr_v && wr_r) || (wr_ok ? wq_n[WQW:1] != 0 : wq_nz);\n'),
        ("begin wq_rp <= wq_rp1; wq_rp1 <= WQW'(wq_rp1 + 1'b1); end", "begin wq_rp <= wq_rp1; wq_rp1 <= WQW'(wq_rp1 + 1'b1); wq_rph <= WQW'(wq_rp1 + 1'b1); end"),
        ('sq_n <= 0; sq_rp <= 0;', "sq_n <= 0; sq_nz <= 1'b0; sq_rp <= 0; sq_rpc <= 0;"),
        ("          if (s_go) sq_rp <= SQW'(sq_rp + 1'b1);\n",
         "          sq_nz <= (s_v && s_r) || (s_go ? sq_n[SQW:1] != 0 : sq_nz);\n"
         "          if (s_go) begin sq_rp <= SQW'(sq_rp + 1'b1); sq_rpc <= SQW'(sq_rp + 1'b1); end\n"),
    ], name)
    if 'assign col_context = (sq_n != 0) ? sq_context[sq_rp] : s_empty_context;' in s:
        s = edit(s, [('assign col_context = (sq_n != 0) ? sq_context[sq_rp] : s_empty_context;',
                      'assign col_context = sq_nz ? sq_context[sq_rpc] : s_empty_context;')], name)
    else:
        s = edit(s, [('ctx_lo <= sq_rp[0]', 'ctx_lo <= sq_rpc[0]'), ('ctx_hi <= sq_rp[0]', 'ctx_hi <= sq_rpc[0]'),
                     ('ctx_sel <= sq_rp[1];', 'ctx_sel <= sq_rpc[1];')], name)
        # The head's programme moves a queue whether or not it holds a word (reserved_static_col, reserved_write_col): an empty queue
        # then counts 0 - 1 = 7 and the core reports a fault.  The flags follow that too, for every count.
        s = edit(s, [
            ('wq_nz <= (wr_v && wr_r) || (wr_ok ? wq_n[WQW:1] != 0 : wq_nz);',
             'wq_nz <= wr_ok ? ((wr_v && wr_r) ? wq_n != 0 : wq_n != 1) : ((wr_v && wr_r) ? !(&wq_n) : wq_nz);'),
            ('sq_nz <= (s_v && s_r) || (s_go ? sq_n[SQW:1] != 0 : sq_nz);',
             'sq_nz <= s_go ? ((s_v && s_r) ? sq_n != 0 : sq_n != 1) : ((s_v && s_r) ? !(&sq_n) : sq_nz);'),
            ('(wq_nz ? |(hb_oh & wr_n_v) : wr_n_v[wr_bank])', '(wq_nz ? |(wq_oh[wq_rpc] & wr_n_v) : wr_n_v[wr_bank])'),
            ('    wire wq_ne = W && wq_nz;\n', '    (* keep *) reg [WQW-1:0] wq_rpc;                  // RF5: == wq_rp, for h_wrdy\n    wire wq_ne = W && wq_nz;\n'),
            ("wq_rph <= WQW'(1);", "wq_rph <= WQW'(1); wq_rpc <= 0;"),
            ("wq_rph <= WQW'(wq_rp1 + 1'b1);", "wq_rph <= WQW'(wq_rp1 + 1'b1); wq_rpc <= wq_rp1;"),
        ], name)
    s = reset_of(s, 'for (genvar b = 0; b < 32; b = b + 1) begin : bank', '// ---- per-bank-group state', 'rst_b[b / 4]', name)
    s = reset_of(s, "always @(posedge clk or negedge rst_n) if (!rst_n) hold <= 0;", '\n', 'rst_b[9]', name)
    s = reset_of(s, "always @(posedge clk or negedge rst_n) if (!rst_n) hold_n <= 0;", '\n', 'rst_b[9]', name)
    i = s.index('for (integer q = 0; q < 8; q = q + 1) begin s1k[q] <= 7')
    i = s.rindex('always @(posedge clk or negedge rst_n)', 0, i)
    s = s[:i] + reset_of(s[i:], 'always @(', 'begin', 'rst_b[8]', name)
    i = s.index('h_so <= 0; h_open <= 0;')
    i = s.rindex('always @(posedge clk or negedge rst_n)', 0, i)
    s = s[:i] + reset_of(s[i:], 'always @(', 'begin', 'rst_b[10]', name)
    i = s.index("sq_n <= 0; sq_nz <= 1'b0;")
    i = s.rindex('always @(posedge clk or negedge rst_n)', 0, i)
    return s[:i] + reset_of(s[i:], 'always @(', 'open <=', 'rst_b[11]', name)


def wrapper(s, name):
    s = edit(s, [('.clk(clk),.rst_n(rst_n),', '.clk(clk),.rst_n(rst_n),.rst_b(rst_b),'),
                 ('row_op<=rop;row_bank<=rb;row_row<=rr;col_bank<=cb;', 'row_op<=rop;row_bank<=rb;row_row<=rr;col_bank<=cb;col_bank_t<={cb,cb};')], name)
    i = s.index('module ot_qkd_static_ctrl_pc_emb')
    j = s.index(');', s.index(')(', i))
    return (s[:j].rstrip('\n') + f',\n input wire [{NRST - 1}:0] rst_b,                      // RF5: copies of rst_n, same release edge\n'
            ' (* keep *) output reg [9:0] col_bank_t               // RF5: two copies of col_bank, for the open row read\n' + s[j:])


def ctrl(s, name):
    return edit(s, [
        ('    reg       hgo;\n', f'    reg       hgo;\n    (* keep *) reg [{NRST - 1}:0] hgo_b;     // RF5: copies of hgo (rf_kv5_copies.py)\n'),
        ("if (!h_rn) begin dcnt <= 7'd0; hgo <= 1'b0; end\n        else if (dcnt == dsel) hgo <= 1'b1;\n",
         f"if (!h_rn) begin dcnt <= 7'd0; hgo <= 1'b0; hgo_b <= {NRST}'d0; end\n"
         f"        else if (dcnt == dsel) begin hgo <= 1'b1; hgo_b <= {{{NRST}{{1'b1}}}}; end\n"),
        ('        .clk(hclk), .rst_n(hgo), .cmd_v(cmd_v),', '        .clk(hclk), .rst_n(hgo), .rst_b(hgo_b), .col_bank_t(col_bank_t), .cmd_v(cmd_v),'),
        ('    reg  [33:0] tq [0:TQD-1];\n    reg  [TQA:0] tw, tr;\n',
         '    reg  [33:0] tq [0:TQD-1];\n    reg  [TQA:0] tw, tr;\n'
         '    // RF5: pointer copies: trc == tr, trd == tr1; copy k reads bits [6k +: 6] (k < 3) or [18 + 4(k-3) +: 4] of the tag\n'
         '    (* keep *) reg [7*TQA-1:0] trc; (* keep *) reg [3*TQA-1:0] trd;\n    wire [9:0] col_bank_t;\n    genvar tk;\n'),
        ('    wire [33:0] t_head  = tq[tr[TQA-1:0]];\n',
         '    wire [33:0] t_head;\n    generate for (tk = 0; tk < 7; tk = tk + 1) begin : g_th\n'
         '        wire [33:0] w = tq[trc[TQA*tk +: TQA]];\n'
         '        if (tk < 3) begin : lo assign t_head[6*tk +: 6] = w[6*tk +: 6]; end\n'
         '        else begin : hi assign t_head[18 + 4*(tk-3) +: 4] = w[18 + 4*(tk-3) +: 4]; end\n    end endgenerate\n'),
        ('{epoch_q,brow[col_bank], rj}', '{epoch_q,brow_hi[7:4],brow_lo[3:0], rj}'),
        ('    wire        rd_kv   = col_v && !col_we && !col_sr;\n',
         '    wire        rd_kv   = col_v && !col_we && !col_sr;\n    wire [7:0]  brow_hi = brow[col_bank_t[9:5]], brow_lo = brow[col_bank_t[4:0]];\n'),
        ("if (!h_rn) begin tw <= '0; tr <= '0; f_tag <= 1'b0; end", "if (!h_rn) begin tw <= '0; tr <= '0; trc <= '0; f_tag <= 1'b0; end"),
        ("if (kv_v)  begin tr <= tr + 1'b1; if", "if (kv_v)  begin tr <= tr + 1'b1; for (integer q = 0; q < 7; q = q + 1) trc[TQA*q +: TQA] <= trc[TQA*q +: TQA] + 1'b1; if"),
        ("if (!h_rn) tr1 <= TQA'(1); else if (kv_v) tr1 <= tr1 + 1'b1;",
         "if (!h_rn) begin tr1 <= TQA'(1); trd <= {3{TQA'(1)}}; end\n"
         "        else if (kv_v) begin tr1 <= tr1 + 1'b1; for (integer q = 0; q < 3; q = q + 1) trd[TQA*q +: TQA] <= trd[TQA*q +: TQA] + 1'b1; end"),
        ('    wire [33:0]  h_c0    = tq[tr[TQA-1:0]];\n    wire [33:0]  h_c1    = tq[tr1];\n',
         '    wire [33:0]  h_c0    = t_head;\n    wire [33:0]  h_c1;\n    generate for (tk = 0; tk < 3; tk = tk + 1) begin : g_hc1\n'
         "        wire [33:0] w = tq[trd[TQA*tk +: TQA]];\n        assign h_c1[6*tk +: 6] = w[6*tk +: 6];\n    end endgenerate\n    assign h_c1[33:18] = 16'd0;            // not read\n"),
    ], name)


def chain(s, name):
    const = 'spc <= PC;' in s                       # plan variant: the PC number is a constant
    old = ('        if (h0 | h1) wes[287:1] <= {c[F_SV], c[F_SV], c[F_AD +: 29], h0 ? c[F_D0 +: 256] : c[F_D1 +: 256]};\n'
           '        if (h0 | h1) ctx_a <= c[F_CTX +: 61];\n')
    new = ('        for (integer q = 0; q < 4; q = q + 1)\n'
           '            if (h0g[q] | h1g[q]) wes[1 + 64*q +: 64] <= h0g[q] ? c[F_D0 + 64*q +: 64] : c[F_D1 + 64*q +: 64];\n'
           '        if (h0g[4] | h1g[4]) begin wes[287:257] <= {c[F_SV], c[F_SV], c[F_AD +: 29]}; ctx_a <= c[F_CTX +: 61]; end\n')
    tap = ('    // RF5: h0 / h1 once per 64 data bits (0..3) and for address and context (4), each from its own copy of the hop register\n'
           '    wire [4:0] h0g, h1g;\n    genvar wg;\n    generate for (wg = 0; wg < 5; wg = wg + 1) begin : g_tap\n'
           '        (* keep *) reg v0, v1; (* keep *) reg [4:0] p0, p1;\n'
           + ('        wire [4:0] sp = spc;\n' if const else '        (* keep *) reg [4:0] sp;\n        always @(posedge ck) sp <= pc;\n') +
           '        always @(posedge ck) begin p0 <= di[F_PC0 +: 5]; p1 <= di[F_PC1 +: 5]; end\n'
           "        always @(posedge ck or negedge rs_q) if (!rs_q) begin v0 <= 1'b0; v1 <= 1'b0; end else begin v0 <= di[F_V]; v1 <= di[F_V + 1]; end\n"
           '        assign h0g[wg] = v0 && ((p0 & pm) == (sp & pm));\n        assign h1g[wg] = v1 && ((p1 & pm) == (sp & pm));\n'
           '    end endgenerate\n')
    a = '    wire x0 = ev0 && c[F_EPC0 +: 5] == spc;\n'
    return edit(s, [(old, new), (a, tap + a)], name)


def merge(s, name):
    return edit(s, [
        ('    reg own;\n', '    reg own;\n    (* keep *) reg [3:0] own_c;      // RF5: copies of own for the return gate\n'),
        ("if (!rs_q) own <= 1'b1; else own <= !emb_boot_ready;",
         "if (!rs_q) begin own <= 1'b1; own_c <= 4'hf; end else begin own <= !emb_boot_ready; own_c <= {4{!emb_boot_ready}}; end"),
        ("wire [260:0] er_e = (own && MUT != 4) ? 261'd0 : er;",
         'wire [260:0] er_e = er & ~((MUT != 4) ? {{66{own_c[3]}}, {65{own_c[2]}}, {65{own_c[1]}}, {65{own_c[0]}}} : 261\'d0);'),
    ], name)


FRONT = [
    ('        localparam integer QW=(WD+3)/4;\n',
     '        localparam integer QW=(WD+7)/8;\n'
     '        // RF5: write pointer and write enable of this bank, == wp[AW-1:0] and land_v\n'
     '        (* keep *) reg lvb; (* keep *) reg [AW-1:0] wpb;\n'
     "        always @(posedge pll_hbm or negedge hr) if (!hr) begin lvb <= 1'b0; wpb <= 0; end\n"
     "          else begin lvb <= co_in[0]; if (lvb) wpb <= wpb + 1'b1; end\n"),
    ('for (sl=0; sl<4; sl=sl+1) begin : g_rd', 'for (sl=0; sl<8; sl=sl+1) begin : g_rd'),
    ('ra_c[AW*(bank*4+sl)+:AW]', 'ra_c[AW*(bank*8+sl)+:AW]'),
    ('            if (land_v) bank_mem[wp[AW-1:0]] <= land_d[LO+:WD];\n', '            if (lvb) bank_mem[wpb] <= land_d[LO+:WD];\n'),
    ('localparam integer NG = 16,', 'localparam integer NG = 32,'),
    ('sub-slices of <=19 bits, sub-slice s addressed by\n        // its own read-pointer copy bank*4+s (all 16 copies advance identically on take) -> ~600 mux loads per copy.',
     'sub-slices of <=19 bits (RF5: 8 of <=10), sub-slice s addressed by\n        // its own read-pointer copy bank*8+s (all 32 copies advance identically on take) -> ~300 mux loads per copy.'),
]

PCC = {'ot_qkd_static_kv_timing.sv': timing, 'ot_qkd_static_ctrl_pc_emb.sv': wrapper, 'qkd_ctrl_pc_nc.sv': ctrl,
       'qkd_static_kv_pc_es_merge_b.sv': merge}


def apply(out, pcc):
    if pcc:
        todo = dict(PCC)
        p = 'qkd_kv_pc_chain_station_b_p.sv'
        todo[p if (out / p).is_file() else 'qkd_kv_pc_chain_station_b.sv'] = chain
        for f, fn in todo.items():
            (out / f).write_text(fn((out / f).read_text(), f))
    else:
        f = out / 'qkd_static_kv_pc_path_nc.sv'
        s = f.read_text()
        i = s.index('module qkd_kv_hbm_elastic_front_mc_nc #(')
        j = s.index('endmodule', i)
        f.write_text(s[:i] + edit(s[i:j], FRONT, f.name) + s[j:])
