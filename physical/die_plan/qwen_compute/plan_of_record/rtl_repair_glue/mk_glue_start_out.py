#!/usr/bin/env python3
"""QC-REBUILD 12-25: glue START source, last step (after mk_glue_repair.py --all, mk_glue_cal23.py and mk_glue_armd.py in OUT_DIR).
The face gets one more output, boot_ok_o = boot_done & ~boot_fault, through the wrapper's usual output register; no other line changes.
pair_cdc.start_out connects it to rtl/qwen_split/ot_qc_start_out.sv.  Bench: rtl/test/qwen_split/run_qc_start_out.sh.
usage: mk_glue_start_out.py OUT_DIR"""
import os
import re
import shutil
import sys

O = sys.argv[1]
os.makedirs(O, exist_ok=True)
CORE, WRAP = (os.path.join(O, f"qfd_sys_face_lctx3_{n}.sv") for n in ("core", "wrapped"))
for f in (CORE, WRAP):          # the wrapper is unchanged by the other mk_glue_* steps; without them the core is the counted one
    if not os.path.exists(f):
        shutil.copyfile(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../rtl_counted", os.path.basename(f)), f)


def one(s, a, b):
    assert s.count(a) == 1, (a[:60], s.count(a))
    return s.replace(a, b)


c=open(CORE).read()
m=re.search(r"(    output wire (?:\[82:0\] +)? *(?:fault|f16_auth))\n\);",c); assert m and len(re.findall(r"(?:fault|f16_auth)\n\);",c))==1
c=c[:m.end(1)]+",\n    output wire          boot_ok_o           // boot replay ended at its END row without a faulty row (QC START source)\n);"+c[m.end():]
a="    // ================================================================ config ROM\n"
c=one(c,a,"    assign boot_ok_o = boot_done & ~boot_fault;\n\n"+a)
open(CORE,"w").write(c)
w=open(WRAP).read()
h=re.search(r"\) \(ck, rst_n, [^;]*?\);",w); assert h
w=w[:h.end()-2]+", boot_ok_o);\n  output boot_ok_o;\n  wire boot_ok__ot_pr;\n  (* keep *) reg boot_ok__ot_q;\n  always @(posedge ck) boot_ok__ot_q <= boot_ok__ot_pr;\n  assign boot_ok_o = boot_ok__ot_q;"+w[h.end():]
k=re.search(r"\) u_ot_pr_core \(.*?\);",w,re.S); w=w[:k.end()-2]+", .boot_ok_o(boot_ok__ot_pr));"+w[k.end():]
open(WRAP,"w").write(w)
