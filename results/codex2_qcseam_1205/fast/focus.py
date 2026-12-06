"""Build a loaded ILM cut for the ports of named parent seams, retaining the full port ABI."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
import os
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
P = Path("/srv/opentallas-scratch2/claude/PARENT-HOLD/qc")
sys.path[:0] = [str(P), str(P/"tools/die_plan")]
import die_sta as sta
import parent_hold
import libcache


def reduce_module(arg):
    name, inputs, outputs, parts, dest = arg
    src, dst = parts/name, dest/name
    dst.mkdir(parents=True, exist_ok=False)
    nl = sta.read_verilog(src/"6_final.v")[name]
    abi = nl.ports.copy()
    clock_ports = set(json.loads((src/"source_ilm.json").read_text())["clock_ports"])
    # Retain every direct input load and its wire. Walk only the selected input logic.
    # Follow transitive exported clocks back through the original clock tree.
    outputs |= {n for d,n,_,_ in abi if d=="output" and n.startswith("fclk_out")}
    nl.ports = [p for p in abi if p[0]=="input" or p[1] in outputs]
    no_walk = {n for d,n,_,_ in nl.ports if d=="input" and n not in inputs}
    red, nets, wires, stats = sta.extract_ilm(nl, cells, no_walk | clock_ports)
    red.ports = abi
    nl.ports = abi
    sta.write_ilm_verilog(nl, red, wires - {n for _,n,_,_ in abi}, dst/"6_final.v")
    count,total = sta.filter_spef(src/"6_final.spef",dst/"6_final.spef",nets)
    (dst/"6_final.sdc").symlink_to(src/"6_final.sdc")
    stats.update(module=name, sources=str(src), selected_inputs=sorted(inputs), selected_outputs=sorted(outputs),
                 clock_ports=sorted(clock_ports), spef_nets=total, spef_nets_kept=count)
    (dst/"source_ilm.json").write_text(json.dumps(stats,indent=2)+"\n")
    print(name, stats["cells"], "->", len(red.insts), "SPEF",count,total,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    for x in ("top", "targets","dest"):
        p.add_argument(x,type=Path)
    p.add_argument("--parts",type=Path,default=P/"parts")
    p.add_argument("--threads",type=int,default=4)
    p.add_argument("--inventory",type=Path,help="precomputed port inventory; keep all named buses of each participating master")
    args=p.parse_args()
    targets=set(json.loads(args.targets.read_text()))
    top=next(iter(sta.read_verilog(args.top).values()))
    by_inst={inst:m for m,inst,_ in top.insts}
    parts={m:args.parts/m for m in by_inst.values()}
    selected_in=defaultdict(set)
    selected_out=defaultdict(set)
    found=set()
    for s in sta.die_seams(top,parts):
        group=f"{s['src']}->{s['dst']}/{s['dst_bus']}"
        if group in targets:
            found.add(group)
            selected_in[by_inst[s['dst']]].add(s['dst_bus'])
            selected_out[by_inst[s['src']]].add(re.sub(r"\[\d+\]$", "", s['src_pin']))
    if found!=targets: raise ValueError(f"Missing {targets-found}")
    if args.inventory:
        for row in json.loads(args.inventory.read_text()).values():
            selected_in[row["dst_type"]].add(row["dst_pin"])
            selected_out[row["src_type"]].add(row["src_pin"])
    cells=libcache.cached(sta.read_liberty_cells, sta.corner_libs("TT", P/"libs/std", parent_hold.lib_args(P)))
    work=[(m,selected_in[m],selected_out[m],args.parts,args.dest) for m in sorted(parts)]
    with ProcessPoolExecutor(max_workers=args.threads, mp_context=multiprocessing.get_context("fork")) as pool:
        list(pool.map(reduce_module,work))
