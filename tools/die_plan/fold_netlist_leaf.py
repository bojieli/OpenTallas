#!/usr/bin/env python3
"""Reset-leaf evidence of a counted unit WITHOUT a kit copy: read the archived routed netlist (6_final.v), extract the cells of the reset leaf
instance (default prefix \\u_rs/) BY SCRIPT, turn them into a behavioural module (only INV/BUF/AND2/DFFHQN cell types are accepted, any other type of the
leaf is a refusal), prove it strictly equal (yosys, core_module_receipt.prove_landing) to the die module, and count the loads of the leaf output
(sinks reached through BUF cells only, grouped by cell type/pin) so they can be set against the die module's loads (rtl_loads()).
Outputs JSON: netlist sha256, cells, nets, formal verdicts (die leaf strict, control = the old asynchronous leaf must NOT be strict), loads.
usage: fold_netlist_leaf.py --netlist 6_final.v --out DIR [--prefix '\\u_rs/'] [--die-file rtl/rom/ot_coll_rst_leaf.sv --die-mod ot_qc_coll_rst_leaf --old-mod ot_coll_rst_leaf]
       [--rtl-loads] (adds the flop count the die RTL hangs on the leaf, yosys read_slang, needs the repo's die files)"""
import argparse
import collections
import hashlib
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import core_module_receipt as CMR  # noqa: E402

INST = re.compile(r"^\s*(\w+)\s+(\\\S+|\w+)\s*\((.*?)\);", re.S | re.M)
PIN = re.compile(r"\.(\w+)\(\s*(\\\S+\s|[^\s()]+)\s*\)")


def parse(text):
    """-> [(celltype, instname, {pin: net})] for every cell instance of the netlist (module header and wire/assign lines are skipped)."""
    out = []
    for m in INST.finditer(text):
        t, n, body = m.groups()
        if t in ("module", "wire", "input", "output", "assign", "inout"):
            continue
        pins = {p: net.strip() for p, net in PIN.findall(body)}
        if pins:
            out.append((t, n, pins))
    return out


def leaf_cells(cells, prefix):
    return [c for c in cells if c[1].startswith(prefix)]


def behav(lc, prefix):
    """behavioural module text of the leaf cells; -> (text, clk net, in net, out net)"""
    OUTP = {"Y": "out", "QN": "out"}
    drv, cellnets = {}, set()
    for t, n, p in lc:
        for pin, net in p.items():
            cellnets.add(net)
            if pin in OUTP:
                drv[net] = (t, n)
    lines, regs, wires = [], [], []
    clk = set()
    names = {}
    def nm(net):
        return names.setdefault(net, f"w{len(names)}")
    for t, n, p in sorted(lc, key=lambda c: c[1]):
        if re.match(r"INV", t):
            lines.append(f"assign {nm(p['Y'])} = !{nm(p['A'])};")
        elif re.match(r"BUF", t):
            lines.append(f"assign {nm(p['Y'])} = {nm(p['A'])};")
        elif re.match(r"AND2", t):
            lines.append(f"assign {nm(p['Y'])} = {nm(p['A'])} & {nm(p['B'])};")
        elif re.match(r"DFFHQN", t):
            clk.add(p["CLK"])
            regs.append(nm(p["QN"]))
            lines.append(f"always @(posedge clk) {nm(p['QN'])} <= !{nm(p['D'])};")
        else:
            raise SystemExit(f"REFUSE: leaf cell {n} has type {t}: only INV/BUF/AND2/DFFHQN are modelled")
    if len(clk) != 1:
        raise SystemExit(f"REFUSE: leaf flops have {len(clk)} clock nets {sorted(clk)}")
    flops_d = {p["D"] for t, n, p in lc if t.startswith("DFFHQN")}
    ins = [net for net in cellnets if net not in drv]
    outs = [net for net in drv if not any(net == p.get(pin) for t, n, p in lc for pin in p if pin not in OUTP)]
    ins = [i for i in ins if i not in clk]
    if len(ins) != 1 or len(outs) != 1:
        raise SystemExit(f"REFUSE: leaf has inputs {ins} (clock {sorted(clk)}) and unconsumed outputs {outs}: expected one data input and one output")
    a, q = ins[0], outs[0]
    decl = [f"reg {r};" for r in regs] + [f"wire {w};" for net, w in names.items() if w not in regs and net not in (a, q)]
    text = ("module nl_leaf (input wire clk, input wire arst_n, output wire q);\n  " + "\n  ".join(decl)
            + f"\n  wire {nm(a)}; wire {nm(q)};\n  assign {nm(a)} = arst_n;\n  assign q = {nm(q)};\n  " + "\n  ".join(lines) + "\nendmodule\n")
    return text, sorted(clk)[0], a, q


def loads(cells, net, own):
    """sinks of net reached through BUF cells only: Counter of (celltype, pin); the leaf's own cells are not loads."""
    seen, cnt, todo = set(), collections.Counter(), [net]
    drv_in = collections.defaultdict(list)
    for t, n, p in cells:
        for pin, nn in p.items():
            if pin not in ("Y", "QN", "Q"):
                drv_in[nn].append((t, n, pin, p))
    bufs = 0
    while todo:
        x = todo.pop()
        if x in seen:
            continue
        seen.add(x)
        for t, n, pin, p in drv_in.get(x, []):
            if n in own:
                continue
            if t.startswith("BUF") and pin == "A":
                bufs += 1
                todo.append(p["Y"])
            else:
                cnt[f"{re.sub(r'x[0-9a-z]+_ASAP7_75t_R', '', t)}.{pin}"] += 1
    return dict(sinks=dict(cnt), total=sum(cnt.values()), buffers_in_tree=bufs)


def rtl_loads(repo, files, top, leaf_inst, params, yosys=CMR.YOSYS):
    """what the die module hangs on ONE reset net, by generic yosys synthesis (read_slang, flatten, synth): the reset pins ($_DFF_PN*_ R, set pins) of
    the net with the most sinks, plus every other sink pin of that net; and the unsynthesised flop bits with an async reset (proc)."""
    out = {}
    with tempfile.TemporaryDirectory() as t:
        for mode, tail in (("synth", f"synth -top {top}; opt_clean -purge"), ("proc", "proc; opt_clean -purge")):
            js = Path(t) / f"{mode}.json"
            ps = " ".join(f"-G {p}" for p in params)
            scr = f"read_slang --top {top} {ps} {' '.join(str(Path(repo) / f) for f in files)}; flatten; {tail}; write_json {js}"
            r = subprocess.run([yosys, "-q", "-p", scr], capture_output=True, text=True)
            if r.returncode:
                raise SystemExit("yosys rtl read failed: " + (r.stdout + r.stderr)[-300:])
            cells = json.loads(js.read_text())["modules"][top]["cells"]
            sinks = collections.defaultdict(collections.Counter)
            for n, c in cells.items():
                for pin, bits in c["connections"].items():
                    if "dff" in c["type"].lower() and c["port_directions"].get(pin) == "input" and pin in ("R", "S", "ARST", "ALOAD", "SET", "CLR"):
                        w = c.get("parameters", {}).get("WIDTH")
                        for b in bits[:1] if pin == "ALOAD" or pin == "ARST" else bits:
                            sinks[b][f"{c['type']}.{pin}"] += int(w, 2) if (pin in ("ALOAD", "ARST") and isinstance(w, str)) else 1
            if sinks:
                b, cnt = max(sinks.items(), key=lambda kv: sum(kv[1].values()))
                out[mode] = dict(sinks=dict(cnt), total=sum(cnt.values()), other_async_nets=len(sinks) - 1)
    return out


ALIAS = {"a2_in": "u_ca.q", "b2_in": "u_cb.q", "c2_in": "u_cc.q", "d2_in": "u_cd.q"}   # RTL register of u_add -> the name its flops carry in the netlist (the hardened u_add input registers)


def _reg_name(aliases):
    keep = sorted(x for x in aliases if not x.startswith("$") and re.search(r"u_add\.|edl|vq|e_out|s[12]_v|valid|err|g_si|u_rs", x))
    x = keep[0] if keep else sorted(aliases)[0]
    for k, v in ALIAS.items():
        x = re.sub(r"\." + k + r"(?=\[|$)", "." + v, x)
    return x


def rtl_flop_names(repo, files, top, params, mode, yosys=CMR.YOSYS):
    """names (register[bit], netlist spelling) of the async-reset flop bits of the die module; mode proc = all RTL registers, synth = after generic yosys synth"""
    tail = "proc; opt_clean -purge" if mode == "proc" else f"synth -top {top}; opt_clean -purge"
    with tempfile.TemporaryDirectory() as t:
        js = Path(t) / "n.json"
        ps = " ".join(f"-G {p}" for p in params)
        r = subprocess.run([yosys, "-q", "-p", f"read_slang --top {top} {ps} {' '.join(str(Path(repo) / f) for f in files)}; flatten; {tail}; write_json {js}"],
                           capture_output=True, text=True)
        if r.returncode:
            raise SystemExit("yosys rtl read failed: " + (r.stdout + r.stderr)[-300:])
        m = json.loads(js.read_text())["modules"][top]
    al = collections.defaultdict(set)
    for n, nn in m["netnames"].items():
        for i, b in enumerate(nn["bits"]):
            if isinstance(b, int):
                al[b].add(n if len(nn["bits"]) == 1 else f"{n}[{i + nn.get('offset', 0)}]")
    out = []
    for n, c in m["cells"].items():
        if "dff" in c["type"].lower() and any(p in c["connections"] for p in ("ARST", "R", "ALOAD")):
            out += [_reg_name(al.get(b, {f"?{n}"})) for b in c["connections"]["Q"]]
    return out


def flop_name_check(cells, repo, files, top, params):
    """every async-reset flop of the netlist must be a register bit of the RTL (names, after the alias map): netlist_only must be empty; the RTL bits the
    netlist lacks are listed per register (removed by synthesis: constants, merged copies)."""
    nl = {re.sub(r"\$_\w+$", "", n.lstrip("\\").strip()) for t, n, p in cells if t.startswith("DFFASRHQN")}
    res = {}
    for mode in ("proc", "synth"):
        r = rtl_flop_names(repo, files, top, params, mode)
        rs = set(r)
        only_nl, only_rtl = sorted(nl - rs), sorted(rs - nl)
        reg = collections.Counter(re.sub(r"\[\d+\]", "", x) for x in only_rtl)
        res[mode] = dict(rtl_bits=len(r), duplicate_names=len(r) - len(rs), netlist_bits=len(nl), netlist_only=only_nl, rtl_only_count=len(only_rtl),
                         rtl_only_by_register=dict(reg), rtl_only=only_rtl)
    return res


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--netlist", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--prefix", default="\\u_rs/")
    ap.add_argument("--die-file", default=str(HERE.parents[1] / "rtl/rom/ot_coll_rst_leaf.sv"))
    ap.add_argument("--die-mod", default="ot_qc_coll_rst_leaf")
    ap.add_argument("--old-mod", default="ot_coll_rst_leaf")
    ap.add_argument("--yosys", default=CMR.YOSYS)
    ap.add_argument("--rtl-files", nargs="*", help="die RTL files (repo relative): adds the flop-bit loads of the leaf output in the die module; they must equal the netlist's")
    ap.add_argument("--repo", default=str(HERE.parents[1]))
    ap.add_argument("--top", default="ot_coll_fold_slice")
    ap.add_argument("--leaf-inst", default="u_rs")
    ap.add_argument("--rtl-param", action="append", default=["SYNC_RST=1"])
    a = ap.parse_args(argv)
    if not a.rtl_files:
        # the flop-name check against the die RTL is part of the verdict: without the RTL there is no verdict
        print("NOT RUN: --rtl-files (the die RTL) is required: the netlist-flop-versus-RTL check cannot be skipped")
        return 3
    raw = Path(a.netlist).read_bytes()
    cells = parse(raw.decode(errors="replace"))
    lc = leaf_cells(cells, a.prefix)
    if not lc:
        raise SystemExit(f"REFUSE: no cell with instance prefix {a.prefix!r} in {a.netlist}")
    text, clk, din, qnet = behav(lc, a.prefix)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "nl_leaf.v").write_text(text)
    rec = dict(netlist=str(a.netlist), netlist_sha256=hashlib.sha256(raw).hexdigest(), prefix=a.prefix, cells=[[t, n] for t, n, _ in lc],
               clock_net=clk, input_net=din, output_net=qnet, formal=[])
    with tempfile.TemporaryDirectory() as t:
        for mod, want in ((a.die_mod, True), (a.old_mod, False)):
            f = CMR.prove_landing(str(out / "nl_leaf.v"), "nl_leaf", a.die_file, mod, a.yosys, t, strict=True, ports=("clk", "arst_n", "q"))
            f["expected"] = want
            f["ok"] = (f["equal"] == want)
            rec["formal"].append(f)
    own = {n for _, n, _ in lc}
    if not any(t.startswith("DFFASRHQN") for t, _, _ in cells):
        raise SystemExit("REFUSE: the netlist has no async-reset flop (DFFASRHQN): nothing hangs on the leaf, the netlist is not the unit's")
    rec["netlist_loads"] = loads(cells, qnet, own)
    if True:
        rec["rtl_loads"] = rtl_loads(a.repo, a.rtl_files, a.top, a.leaf_inst, a.rtl_param)
        rec["loads_equal"] = rec["rtl_loads"].get("synth", {}).get("total") == rec["netlist_loads"]["total"]
        rec["flop_names"] = flop_name_check(cells, a.repo, a.rtl_files, a.top, a.rtl_param)
        rec["every_netlist_flop_is_an_rtl_register_bit"] = not rec["flop_names"]["proc"]["netlist_only"]
        rec["loads_note"] = "informational: generic yosys synthesis is not the flow that built the database; the count is reported, not a verdict condition"
    ok = all(f["ok"] for f in rec["formal"]) and rec.get("every_netlist_flop_is_an_rtl_register_bit", True)
    rec["verdict"] = "PASS" if ok else "REFUSE"
    (out / "fold_netlist_leaf.json").write_text(json.dumps(rec, indent=1, sort_keys=True))
    print(rec["verdict"], "cells", len(lc), "netlist loads", rec["netlist_loads"]["total"], rec["netlist_loads"]["sinks"])
    return 0 if rec["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
