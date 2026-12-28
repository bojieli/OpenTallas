#!/usr/bin/env python3
"""QC-REBUILD 12-26: wider gap field for the face's TOKEN calendar (u_cal_t), opt-in: only a source this script ran over has it.
Run after mk_glue_stages.py (before or after mk_glue_start_out.py) in OUT_DIR.

The token calendar chains the 36 layer starts by gaps; the gap field has 14 bits (16,383 clocks), and a layer spacing above that needs one filler per
layer: 77 entries, the calendar has 64.  Its entries never repeat (bursts are legal only in the layer and embedding calendars), so their 5-bit rep field is
always 0.  GX = 3 makes rep[2:0] the high bits of the gap: 17 bits, 131,071 clocks.  Entry width, ROM format and pins stay; +6 flops.
  ot_qwen_d2d_cal_sysface32_rr2   parameter GX (default 0 = the same netlist, proven)
  qfd_syscal_lctx3_rr2            passes GX on (default 0)
  qfd_sys_face_lctx3_core         sets GX 3 at u_cal_t only; the layer (rr) and embedding (rr2, GX 0) calendars and the link are untouched
The ROM image must be compiled with the same width: tools/qwen_split/sys_face_image.py --t-gap-ext 3 (qc_prog_roms.py --t-gap-ext 3).  A pair that does not
match raises the face's calendar fault.  Proof and simulation: rtl/test/qwen_split/run_glue_gap.sh.
usage: mk_glue_gap.py OUT_DIR"""
import os
import sys

GX = 3
O = sys.argv[1]
P = {n: os.path.join(O, n + ".sv") for n in ("ot_qwen_d2d_cal_sysface32_rr2", "qfd_syscal_lctx3_rr2", "qfd_sys_face_lctx3_core")}
T = {n: open(p).read() for n, p in P.items()}


def one(n, a, b):
    assert T[n].count(a) == 1, (n, a[:70], T[n].count(a))
    T[n] = T[n].replace(a, b)


c = "ot_qwen_d2d_cal_sysface32_rr2"
one(c, "  parameter integer RUNDUP=0\n", "  parameter integer RUNDUP=0,\n"
    "  // GX (default 0 = unchanged netlist): gap = {rep[GX-1:0], entry[31:18]}; only for a calendar without bursts (rep always 0)\n"
    "  parameter integer GX=0\n")
one(c, "  reg [13:0] cnt;\n", "  localparam integer CW=14+GX;\n  localparam [4:0] GM=(5'd1<<GX)-5'd1;\n"
    "  wire [18:0] gap_first={first[4:0]&GM,first[31:18]}, gap_nxt={nxt[4:0]&GM,nxt[31:18]};\n"
    "  wire [4:0] rep_first=first[4:0]&~GM, rep_nxt=nxt[4:0]&~GM;\n  reg [CW-1:0] cnt;\n")
for w in ("first", "nxt"):
    one(c, "if(%s[31:18]==0||{1'b0,%s[9:5]}+{1'b0,%s[4:0]}>31)" % (w, w, w), "if(gap_%s==0||{1'b0,%s[9:5]}+{1'b0,rep_%s}>31)" % (w, w, w))
    one(c, "cnt<=%s[31:18];" % w, "cnt<=gap_%s[CW-1:0];" % w)
    one(c, "rep<=%s[4:0];" % w, "rep<=rep_%s;" % w)
one(c, "ot_qwen_cnt1_cmp u_c(", "ot_qwen_cnt1_cmp #(.W(CW)) u_c(")
one(c, "module ot_qwen_cnt1_cmp(input wire [13:0] cnt, output wire y);\n  assign y=(cnt==14'd1);",
    "module ot_qwen_cnt1_cmp #(parameter integer W=14)(input wire [W-1:0] cnt, output wire y);\n  assign y=(cnt=={{(W-1){1'b0}},1'b1});")
w = "qfd_syscal_lctx3_rr2"
one(w, "NB=(NE+31)/32)(", "NB=(NE+31)/32,GX=0)(")
one(w, " #(.NE(NE)) u_local(", " #(.NE(NE),.GX(GX)) u_local(")
one("qfd_sys_face_lctx3_core", "qfd_syscal_lctx3_rr2 #(.NE(64)) u_cal_t (", "qfd_syscal_lctx3_rr2 #(.NE(64),.GX(%d)) u_cal_t (" % GX)
for n, p in P.items():
    open(p, "w").write(T[n])
