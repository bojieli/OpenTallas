#!/usr/bin/env python3
"""svc_sx_netlist.py -- RD-SVC-HI: the die netlist's service-slice SCORE lanes at OT_SVC_SX_SL (row-pair slicing).

    svc_sx_netlist.py IN_NETLIST.v OUT_NETLIST.v [--report OUT.json]

The H8 die netlist carries the 25 gather hops (w_sg_<a>_<b>) and the 25 scatter hops (w_ss_<a>_<b>) between the 16
service slices u_rsv_NN as {_src, _dst, _lnd} [1076:0] = {lane 1076, valid}, each landed by dsdv_svc_busland_1077
ld_s[gs]_<a>_<b> and bound to the faces as .g{i,o}_d_<f> / .s{i,o}_d_<f>(w[1076:1]) with the valid on w[0:0].  Sliced
(dsdv_svc_sx_sl) a lane is {phit 538, valid}: 539 b, landed by dsdv_svc_busland_539 (land/dsdv_svc_busland_sx.sv).

Every edit is an exact, counted replacement on the w_sg / w_ss nets only; any other count, or a reference left above
the new lane, refuses.  Independent of svc_dn_netlist.py (takes its output).  Check the result with
tools/die_plan/svc_width_gate.py --netlist under the same defines.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

FULL, SL = 1076, 538
HOPS = {"sg": 25, "ss": 25}


def transform(text, hops=HOPS):
    rep = {}
    for k, want in hops.items():
        n = {}
        text, n["decl2"] = re.subn(rf"wire \[{FULL}:0\] (w_{k}_\d+_\d+)_src, \1_dst;", rf"wire [{SL}:0] \1_src, \1_dst;", text)
        text, n["decl1"] = re.subn(rf"wire \[{FULL}:0\] (w_{k}_\d+_\d+)_lnd;", rf"wire [{SL}:0] \1_lnd;", text)
        text, n["land"] = re.subn(rf"\bdsdv_svc_busland_{FULL + 1} (ld_{k}_\d+_\d+)\b", rf"dsdv_svc_busland_{SL + 1} \1", text)
        d = "g" if k == "sg" else "s"
        text, n["face"] = re.subn(rf"\.({d}[io]_d_[nesw])\((w_{k}_\d+_\d+_(?:src|lnd))\[{FULL}:1\]\)", rf".\1(\2[{SL}:1])", text)
        if n != {"decl2": want, "decl1": want, "land": want, "face": 2 * want}:
            raise SystemExit(f"unexpected w_{k} counts {n} (want {want} hops)")
        left = [x for x in re.findall(rf"\bw_{k}_\d+_\d+_\w+\[(\d+)(?::\d+)?\]", text) if int(x) > SL]
        if left:
            raise SystemExit(f"w_{k} references above the sliced lane remain: {len(left)}")
        rep[k] = n
    return text, dict(rep, from_bits=FULL + 1, to_bits=SL + 1)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    src = Path(a.inp).read_text()
    text, rep = transform(src)
    out = Path(a.out)
    out.unlink(missing_ok=True)          # never write through a link into a shared tree
    out.write_text(text)
    rep.update(in_sha256=hashlib.sha256(src.encode()).hexdigest(), out_sha256=hashlib.sha256(text.encode()).hexdigest())
    if a.report:
        Path(a.report).write_text(json.dumps(rep, indent=1) + "\n")
    print("SVC_SX_NETLIST", json.dumps(rep))
    return 0


if __name__ == "__main__":
    sys.exit(main())
