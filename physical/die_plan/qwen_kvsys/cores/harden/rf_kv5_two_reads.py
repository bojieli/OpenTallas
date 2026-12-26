#!/usr/bin/env python3
"""KV-PC-LDPR 2026-12-25: the embedding endpoint of the KV PC cores holds two reads (rtl_rf5, called by rf_kv5_context.py).

The compiler issues the scale read ES_SCALE_GAP (8) edges behind the code read of the same PC (OT_KV_PCC_RF4); the endpoint of the
source, qkd_embedding_static_pc_strap, holds one read: it raises its fault and gives the first answer the label of the second.
Here it holds two labels and two early answers, first in first out.  No port and no edge changes.

Order of the two reads.  The controller answers in order and refreshes one bank every 144 edges, banks 0-7, 16-23, 8-15, 24-31.
When the scale's bank (12-15) comes one or two places behind the bank of the code word, both reads can wait for a refresh, one after
the other: 508 and 652 edges measured; the calendar allows 535 (ES_CFG_CTRL_LAT), and every other distance stays at or below 429.  So
for a code word in banks 8-15 in front of its scale the endpoint reads the scale first and gives the two words back in the order of
the calendar.  Contract: at the home PC of a token with a scale the code read is followed by the scale read, and both answers are here
at the slot of the code word (kvjc3_pc_chain.require_endpoints checks it).
Bench: rtl/test/qwen_static_kv/tb_kv_emb_two_reads.sv (kv_emb_two_reads.sh), and behind refreshes kv_window."""
import sys

NAME = 'qkd_static_kv_pc_es_merge.sv'
MAP = """    // the scale read goes first when its bank follows the code word's bank in the refresh order (rf_kv5_two_reads.py)
    wire near = token[9:8] == 2'b01 && (!token[7] || token[12:11] > token[1:0]);
    wire sw = !scale && near && token < 18'd151936 && token[10:4] == {strap_stack, strap_pc};
    reg  sw_q;                                           // the last read issued was a code read with the scale in its place
    wire m_scale = scale ? !sw_q : sw;
    wire m_half  = (scale && sw_q) ? strap_pc[0] : half && !sw;
    wire [5:0] m_word = scale ? {strap_stack, strap_pc[4:1]} : word_index;
"""
BODY = """    // two reads in flight (12-25): the embedding calendar issues the scale read ES_SCALE_GAP edges behind the code read and the
    // controller answers in order.  Oldest read = entry 0 of the tag queue (np reads out) and of the held answers (nh early words).
    reg [1:0] np, nh;
    reg [42:0] tag [0:1];                                // bit 42: a code read whose word is the second answer
    reg [259:1] h_d [0:1];
    wire [42:0] tag_i = {sw, epoch, scale, half, word_index, token};
    wire wrong_home=(MUT==2)?1'b0:(stack!=strap_stack||pc!=strap_pc);
    assign outstanding = np != 2'd0;
    wire held = RETIME != 0 && nh != 2'd0;
    wire x = tag[0][42];                                 // the slot takes the second answer: held (two), or here now
    wire hx = x ? nh == 2'd2 : held;
    wire [260:0] eff = hx ? {er[260], x ? h_d[1] : h_d[0], 1'b1} : {er[260:1], er[0] && (!x || nh == 2'd1)};
    wire pop  = return_slot && hx;                       // the slot takes a held answer
    wire push = RETIME != 0 && er[0] && (!return_slot || hx);
    wire [1:0] np_l = np - {1'b0, return_slot && np != 2'd0}, nh_l = nh - {1'b0, pop};
    always @(posedge ck) begin
        es[287:1] <= {1'b0,1'b0,bank,col,row,256'd0};
        if (issue_v && np_l == 2'd0) tag[0] <= tag_i; else if (return_slot) tag[0] <= tag[1];
        if (issue_v && np_l != 2'd0) tag[1] <= tag_i;
        if (push && nh_l == 2'd0) h_d[0] <= er[259:1]; else if (pop && !x) h_d[0] <= h_d[1];
        if (push && nh_l != 2'd0) h_d[1] <= er[259:1];
        beat_data <= eff[256:1];
        {beat_epoch, beat_scale, beat_half, beat_word, beat_token} <= tag[0][41:0];
    end
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin np <= 0; nh <= 0; beat_v <= 0; corrected <= 0; fault <= 0; es[0] <= 0; sw_q <= 0; end
        else begin
            es[0] <= issue_v;
            if (issue_v) sw_q <= sw;
            beat_v <= return_slot;
            corrected <= return_slot && eff[257];
            if (np != 2'd2 || return_slot) np <= np_l + {1'b0, issue_v}; else np <= np_l;
            if (nh_l != 2'd2) nh <= nh_l + {1'b0, push}; else nh <= nh_l;
            if (issue_v && (!boot_ready || np == 2'd2 || !valid_address || wrong_home)) fault <= 1;
            if (er[260] || (return_slot && (np == 2'd0 || !eff[0] || eff[258]))) fault <= 1;
            if (er[0] && nh >= np) fault <= 1;           // an answer without a read
            if (RETIME == 0 && er[0] && !return_slot) fault <= 1;
        end
"""


def apply(out):
    p = out / NAME
    s = p.read_text()
    a = s.index('module qkd_embedding_static_pc_strap')
    i, j = s.index('    reg pending;\n', a), s.index('endmodule', a)
    if s.count('    reg pending;\n') != 1 or not a < i < j:
        sys.exit(f'{NAME}: the one-read endpoint was not found')
    h = s[a:i]
    for x, y in (('    qkd_embedding_static_map #(', MAP + '    qkd_embedding_static_map #('),
                 ('.word_index(word_index),.half(half),.scale(scale),', '.word_index(m_word),.half(m_half),.scale(m_scale),')):
        if h.count(x) != 1:
            sys.exit(f'{NAME}: {x} was not found once')
        h = h.replace(x, y)
    p.write_text(s[:a] + h + BODY + s[j:])
