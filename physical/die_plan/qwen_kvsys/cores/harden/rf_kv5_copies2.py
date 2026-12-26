#!/usr/bin/env python3
"""KV-PC-LDPR 2026-12-25: second set of register copies in qkd_kvs_pcc and qkd_kvs_pcc_h_head_p (called by rf_kv5_context.py).

Target: +30 ps setup slack after the clock step.  No register stage is added and no edge moves.  Every copy has the clock, the reset
and the next value of its original; every flag holds what its name says of the current state (rf_kv5_copies_proof.py --second).
  calendar  lz[g] == (left_q[g] != 0), one flag per descriptor in place of a ten bit OR in front of every image word
  merge     own_e == own, used only at the gates of the embedding read word
  timing    blk_a == blk and bgs[g].rrdl_za == rrdl_zr, used only for the choice of the bank to open
            rsel_q == (ref_c is LEAD or LEAD + 1), lead_q == (ref_c == LEAD)
"""
import re
import sys

from rf_kv5_copies import edit


def calendar(s, name):
    return edit(s, [
        ('reg [9:0] left_q[0:N-1];', 'reg [9:0] left_q[0:N-1];(* keep *) reg [N-1:0] lz;'),
        (' assign live[g]=left_q[g]!=0;\n', ' assign live[g]=lz[g];   // == (left_q[g]!=0)\n'),
        ('wait_q[i]<=0;left_q[i]<=0;burst_q[i]<=0;end\n', "wait_q[i]<=0;left_q[i]<=0;lz[i]<=1'b0;burst_q[i]<=0;end\n"),
        ("left_q[i]<=CONTEXT_DESC!=0 && image[i][87:86]!=0 && !image[i][88] ? {1'b0,(image[i][87:86]==1?nk:nv)} : image[i][25:16];\n",
         "left_q[i]<=CONTEXT_DESC!=0 && image[i][87:86]!=0 && !image[i][88] ? {1'b0,(image[i][87:86]==1?nk:nv)} : image[i][25:16];\n"
         ' lz[i]<=CONTEXT_DESC!=0 && image[i][87:86]!=0 && !image[i][88] ? (image[i][87:86]==1 ? nk!=0 : nv!=0) : image[i][25:16]!=0;\n'),
        (" left_q[i]<=left_q[i]-10'd1;\n", " left_q[i]<=left_q[i]-10'd1;lz[i]<=left_q[i]!=10'd1;\n"),
    ], name)


def merge(s, name):
    return edit(s, [
        ("    reg own;\n    always @(posedge ck or negedge rs_q) if (!rs_q) own <= 1'b1; else own <= !emb_boot_ready;\n",
         '    reg own;\n    (* keep *) reg own_e;      // == own, for the read word only\n'
         "    always @(posedge ck or negedge rs_q) if (!rs_q) begin own <= 1'b1; own_e <= 1'b1; end\n"
         '        else begin own <= !emb_boot_ready; own_e <= !emb_boot_ready; end\n'),
        ('er_e = (own && MUT != 4)', 'er_e = (own_e && MUT != 4)'),
    ], name)


def timing(s, name):
    s, n = re.subn(r'\bblk <= ([^;]*);', r'blk <= \1; blk_a <= \1;', s)
    if n != 6:
        sys.exit(f'{name}: {n} loads of blk')
    s, n = re.subn(re.escape("(ref_c == RW'(LEAD) || ref_c == RW'(LEAD + 1))"), 'rsel_q', s)
    if n != 3:
        sys.exit(f'{name}: {n} compares of ref_c')
    s = edit(s, [
        ('    reg running; reg [31:0] blk; ', '    (* keep *) reg [31:0] blk_a;      // == blk, for act_okb\n'
         '    (* keep *) reg rsel_q, lead_q;    // == (ref_c is LEAD or LEAD + 1), == (ref_c == LEAD)\n    reg running; reg [31:0] blk; '),
        ('reg rrdl_zr, faw_zr, ccdl_zr;', 'reg rrdl_zr, faw_zr, ccdl_zr; (* keep *) reg rrdl_za;'),
        ("rrdl_zr <= 1'b1;", "rrdl_zr <= 1'b1; rrdl_za <= 1'b1;"),
        ('          rrdl_zr <= act_g ? (T_RRDL - 1 == 0) : (rrdl <= 3\'d1);\n',
         '          rrdl_zr <= act_g ? (T_RRDL - 1 == 0) : (rrdl <= 3\'d1);\n          rrdl_za <= act_g ? (T_RRDL - 1 == 0) : (rrdl <= 3\'d1);\n'),
        ('      assign rrdl_z[g] = rrdl_zr;', '      assign rrdl_y[g] = rrdl_za;\n      assign rrdl_z[g] = rrdl_zr;'),
        ('    wire [3:0] rrdl_z, ccdl_z, faw_z;\n', '    wire [3:0] rrdl_z, rrdl_y, ccdl_z, faw_z;\n'),
        ('act_okb = ~open & ~done & ~blk & aok_z & {8{rrdl_z}};', 'act_okb = ~open & ~done & ~blk_a & aok_z & {8{rrdl_y}};'),
        ("        ref_c <= RW'(RPH + PERIOD);", "        rsel_q <= (RPH + PERIOD == LEAD) || (RPH + PERIOD == LEAD + 1); lead_q <= RPH + PERIOD == LEAD;\n        ref_c <= RW'(RPH + PERIOD);"),
        ('        ref_c <= ref_n;', "        rsel_q <= ref_n == RW'(LEAD) || ref_n == RW'(LEAD + 1); lead_q <= ref_n == RW'(LEAD);\n        ref_c <= ref_n;"),
    ], name)
    s, n = re.subn(re.escape("ref_c == RW'(LEAD))"), 'lead_q)', s)
    if n != 3:
        sys.exit(f'{name}: {n} single compares of ref_c')
    return s


def apply(out):
    for f, fn in (('qkd_controller_context_calendar.sv', calendar), ('qkd_static_kv_pc_es_merge_b.sv', merge), ('ot_qkd_static_kv_timing.sv', timing)):
        (out / f).write_text(fn((out / f).read_text(), f))
