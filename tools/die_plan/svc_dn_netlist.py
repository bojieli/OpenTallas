#!/usr/bin/env python3
"""svc_dn_netlist.py -- RD-SVC-LO-RS: the die netlist's service-slice DN stream lanes at OT_SVC_DN_SL = N.

    svc_dn_netlist.py --n 4 IN_NETLIST.v OUT_NETLIST.v [--report OUT.json]

The die netlist carries the 14 dn tree hops between the 16 service slices as w_dn_<a>_<b>_{src,dst,lnd} [804:0] =
{hw 291, hw valid, q 512, q valid}, landed by dsdv_svc_busland_805 ld_dn_<a>_<b> and bound to the faces as
.dn_{i,o}_<f>(w[804:0]).  Sliced by N a lane is {hw valid, hw phit ceil(291/N), q valid, q phit ceil(512/N)}
(dsdv_svc_sl.svh SVC_DNW): 203 b at N = 4, landed by dsdv_svc_busland_203 (land/dsdv_svc_busland_dn4.sv).

Every edit is an exact, counted replacement on the w_dn nets only; any other count, or a w_dn reference left above the
new lane, refuses.  tools/die_plan/svc_width_gate.py --netlist checks the result against the slice masters.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

FULL = 805


def dnw(n):
    return (512 + n - 1) // n + 1 + (291 + n - 1) // n + 1


def transform(text, n, expect_hops=14):
    old, new = FULL - 1, dnw(n) - 1
    rep = {}
    text, rep["decl2"] = re.subn(rf"wire \[{old}:0\] (w_dn_\d+_\d+)_src, \1_dst;", rf"wire [{new}:0] \1_src, \1_dst;", text)
    text, rep["decl1"] = re.subn(rf"wire \[{old}:0\] (w_dn_\d+_\d+)_lnd;", rf"wire [{new}:0] \1_lnd;", text)
    text, rep["land"] = re.subn(rf"\bdsdv_svc_busland_{FULL} (ld_dn_\d+_\d+)\b", rf"dsdv_svc_busland_{new + 1} \1", text)
    text, rep["face"] = re.subn(rf"\.(dn_[io]_[nesw])\((w_dn_\d+_\d+_(?:src|lnd))\[{old}:0\]\)", rf".\1(\2[{new}:0])", text)
    hops = rep["decl2"]
    if hops != expect_hops or rep["decl1"] != hops or rep["land"] != hops or rep["face"] != 2 * hops:
        raise SystemExit(f"unexpected counts {rep} (want {expect_hops} hops)")
    left = [x for x in re.findall(r"\bw_dn_\d+_\d+_\w+\[(\d+)(?::\d+)?\]", text) if int(x) > new]
    if left:
        raise SystemExit(f"w_dn references above the N={n} lane remain: {len(left)}")
    return text, dict(rep, hops=hops, from_bits=FULL, to_bits=new + 1, n=n)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--n", type=int, required=True, choices=(2, 4, 8))
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--hops", type=int, default=14)
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    src = Path(a.inp).read_text()
    text, rep = transform(src, a.n, a.hops)
    out = Path(a.out)
    out.unlink(missing_ok=True)          # never write through a link into a shared tree
    out.write_text(text)
    rep.update(in_sha256=hashlib.sha256(src.encode()).hexdigest(), out_sha256=hashlib.sha256(text.encode()).hexdigest())
    if a.report:
        Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print(json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
