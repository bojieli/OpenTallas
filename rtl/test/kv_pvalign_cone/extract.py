#!/usr/bin/env python3
"""Extract the emitted pv_S_7 -> hub_C -> pv_S_7 word/command cone for bank 7."""
import argparse
import json
import re
from pathlib import Path


def instance(module, name):
    pat = r"^ +\w+\s+#\([^\n]*?\) " + re.escape(name) + r"\s*\([^;]*?\);"
    matches = re.findall(pat, module, re.M)
    assert len(matches) == 1, name
    return matches[0]


def take_port(module, name, port):
    block = re.search(r"^    [A-Za-z_][^\n]*?\b" + name + r"\s*\((.*?)\n    \);", module, re.S | re.M)[1]
    return re.search(r"\." + port + r"\(([^\n]+)\)", block)[1]


def main():
    ap = argparse.ArgumentParser(__doc__)
    ap.add_argument("bind", type=Path)
    ap.add_argument("out", type=Path)
    ap.add_argument("--controller", action="store_true")
    ap.add_argument("--boot-ages", type=Path)
    args = ap.parse_args()
    rtl = args.bind / "rtl"
    hub = (rtl / "kv3_hub_C_part.sv").read_text()
    pv = (rtl / "kv3_pv_v7_part.sv").read_text()
    top = (rtl / "qwen_kvsys_bound_top.sv").read_text()
    port_h, port_c = "i_vport_ES_N_vo_d2", "i_pvw__u_ctl_cmd"
    csrc, hsrc = "o_pvw_N__u_ctl_cmd_d1", "o_vport_E_N_vo_d2"
    command = take_port(pv, "u_pvg0_p3", "s1__bc")[1:-1].split(", ")[::-1]
    assert command[1] == "pd2_i_pvw_u_ctl_cmd_8_pvg0_p3_46[0]"
    vector = take_port(pv, "u_pvg0_p3", "s1__pv2")[1:-1].split(", ")[:128]
    assert vector == [f"pd2_d35_vport_W_out_v_hi_{b}_pvg0_p3_35[0]" for b in range(511,383,-1)]
    assert take_port(hub,"u_pvS_u_ctl","in_valid")[1:-1].split(", ")[::-1][3] == port_h+"_q[30]"
    for src, sink, width, tx, rx in [(hsrc,port_h,31,"pv_S_7","hub_C"),(csrc,port_c,32,"hub_C","pv_S_7")]:
        x=take_port(top,tx,src)
        assert x == take_port(top,rx,sink)
    # Copy the full source/sink boundary cells, both CA rings with their emitted
    # parameters, and the exact private tails attached to this receiver.
    names = [(pv,"u_ist_"+hsrc+"_0"), (pv,"u_bout_"+hsrc), (hub,"u_cland_"+port_h),
             (hub,"u_bin_"+port_h), (hub,"u_bout_"+csrc), (pv,"u_cland_"+port_c),
             (pv,"u_bin_"+port_c), (pv,"u_pd44_i_pvw_u_ctl_cmd_8_t_46"),
             (pv,"u_"+command[1][:-3]), (pv,"u_d35_vport_W_out_v_hi_t")]
    names += [(pv,"u_"+v[:-3]) for v in vector]
    if args.controller:
        names.extend([(pv,"u_pd44_i_pvw_u_ctl_cmd_0_t_46"),(pv,"u_"+command[0][:-3])])
    instances="\n".join(instance(m,n) for m,n in names)
    # Keep the declarations from the generated modules for all signals in the cone.
    declarations = {}
    identifiers = set(re.findall(r"[a-zA-Z_]\w*", instances))
    for line in (pv+"\n"+hub).splitlines():
        match=re.match(r"    (?:(?:input|output)\s+)?wire(?:\s+(\[\d+:\d+\]))?\s+(\w+)\s*[,;]",line)
        if match and match[2] in identifiers:
            declarations[match[2]] = match[1] or ""
    declarations.pop("clk",None)
    for v in ("w_vport_W_out_valid","w_vport_W_out_t","w_vport_W_out_epoch","w_vport_W_out_v_hi","w_pvS_u_ctl_cmd"):
        assert v in declarations
    decl="\n".join(f"wire {w} {n};" for n,w in declarations.items())
    gen="module cone; reg clk=0; always #0.4165 clk=!clk;\n"+decl+"\n"+instances+"\n"
    for sink,src,part in [(port_c,csrc,"pv_S_7"),(port_h,hsrc,"hub_C")]:
        strap=take_port(top,part,"strap_ca_k_"+sink)
        gen+=f"assign {sink}={src}; assign strap_ca_k_{sink}={strap}; assign fclk_in_{sink}=clk;\n"
    gen+=f"wire [127:0] vword={{{', '.join(vector)}}};\nwire take={command[1]};\n"
    if args.controller:
        if not args.boot_ages:
            ap.error("--controller requires --boot-ages from the matching bind")
        fia = json.loads(args.boot_ages.read_text())["ages"]["pv"]["0"]
        ctl = re.search(r"(ot_qwen_tp8_pv_wide_ctl_tbf #\([^\n]+?\)) u_pvS_u_ctl \(", hub)[1]
        gen += f"`define PV_CONTROLLER {ctl}\nlocalparam integer FIA={fia};\n"
        gen+=f"wire swap={command[0]};\n"
    args.out.write_text("`timescale 1ns/1fs\n"+gen+Path(__file__).with_name("ctl_stimulus.svh" if args.controller else "stimulus.svh").read_text())

if __name__=="__main__":
    main()
