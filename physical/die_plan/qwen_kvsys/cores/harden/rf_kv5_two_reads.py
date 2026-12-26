#!/usr/bin/env python3
"""KV-PC-LDPR 2026-12-25: the embedding endpoint of the KV PC cores holds two reads (rtl_rf5, called by rf_kv5_context.py).

The compiler issues the scale read ES_SCALE_GAP (8) edges behind the code read of the same PC (OT_KV_PCC_RF4); the endpoint of the
source, qkd_embedding_static_pc_strap, holds one read: it raises its fault and gives the first answer the label of the second.
Here it holds two labels and two early answers, first in first out.  No port and no edge changes; one read at a time behaves as
before.  Bench: rtl/test/qwen_static_kv/tb_kv_emb_two_reads.sv (kv_emb_two_reads.sh), and behind refreshes kv_window."""
import sys

NAME = 'qkd_static_kv_pc_es_merge.sv'
BODY = """    // two reads in flight (12-25): the embedding calendar issues the scale read ES_SCALE_GAP edges behind the code read and the
    // controller answers in order.  Oldest read = entry 0 of the tag queue (np reads out) and of the held answers (nh early words).
    reg [1:0] np, nh;
    reg [41:0] tag [0:1];
    reg [259:1] h_d [0:1];
    wire [41:0] tag_i = {epoch, scale, half, word_index, token};
    wire wrong_home=(MUT==2)?1'b0:(stack!=strap_stack||pc!=strap_pc);
    assign outstanding = np != 2'd0;
    wire held = RETIME != 0 && nh != 2'd0;
    wire [260:0] eff = held ? {er[260], h_d[0], 1'b1} : er;
    wire pop  = return_slot && held;                     // the slot takes the held answer
    wire push = RETIME != 0 && er[0] && (!return_slot || held);
    wire [1:0] np_l = np - {1'b0, return_slot && np != 2'd0}, nh_l = nh - {1'b0, pop};
    always @(posedge ck) begin
        es[287:1] <= {1'b0,1'b0,bank,col,row,256'd0};
        if (issue_v && np_l == 2'd0) tag[0] <= tag_i; else if (return_slot) tag[0] <= tag[1];
        if (issue_v && np_l != 2'd0) tag[1] <= tag_i;
        if (push && nh_l == 2'd0) h_d[0] <= er[259:1]; else if (pop) h_d[0] <= h_d[1];
        if (push && nh_l != 2'd0) h_d[1] <= er[259:1];
        beat_data <= eff[256:1];
        {beat_epoch, beat_scale, beat_half, beat_word, beat_token} <= tag[0];
    end
    always @(posedge ck or negedge rst_n)
        if (!rst_n) begin np <= 0; nh <= 0; beat_v <= 0; corrected <= 0; fault <= 0; es[0] <= 0; end
        else begin
            es[0] <= issue_v;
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
    p.write_text(s[:i] + BODY + s[j:])
