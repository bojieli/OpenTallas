"""Replace oversized n10 leaf stars by a two-level non-inverting distribution network."""
import argparse
from collections import defaultdict
from pathlib import Path
import re
import sys
from types import SimpleNamespace

arg=argparse.ArgumentParser(description=__doc__)
for n in ("tree","out","die_plan_tools"):
    arg.add_argument(n, type=Path)
a=arg.parse_args()
sys.dont_write_bytecode=True
sys.path.insert(0,str(a.die_plan_tools))
import die_clock
cell="CKINVDCx20_ASAP7_75t_R"
pattern=re.compile(r"  (\w+) (td(\d+)_(\d+)) \(\.A\((w_n10_\d+)\)(?:, \.Y\((\w+)\))?\);")
a.out.mkdir()
branches=defaultdict(list)
text=(a.tree/"ctree.v").read_text()
for line in text.splitlines():
    m=pattern.fullmatch(line)
    if m: branches[m[5]].append((int(m[4]),m[2]))
branches={net:sinks for net,sinks in branches.items() if len(sinks)>32}
added=[]
wires=[]
instances=[]
rewrite={}
# The published leaf generator co-locates all original tap drivers, with a modeled 4.32 um stub.
# Distribute the new clock repeaters on a local grid. Each new segment is dimensioned by Manhattan distance.
# Coordinates below are relative to the original leaf center (um); old sink pins stay at the center.
for net,sinks in sorted(branches.items()):
    sinks.sort()
    old=net[2:]
    l=old.split("_")[1]
    groups=[sinks[i:i+24] for i in range(0,len(sinks),24)]
    groups_per_root=7
    nroot=(len(groups)+groups_per_root-1)//groups_per_root
    if nroot>4: raise ValueError(f"{net} requires {nroot} quadrants")
    roots=[]
    root_positions=[(-8,-8),(-8,8),(8,-8),(8,8)]
    for g in range(nroot):
        x,y=root_positions[g]
        root=f"lf_{l}_a{g}"
        rootnet="w_"+root
        roots.append((16,"M8",root,16))
        wires.append(rootnet)
        instances.append(f"  {cell} {root} (.A({net}), .Y({rootnet}));")
        sub=[]
        for j,bucket in enumerate(groups[g*groups_per_root:(g+1)*groups_per_root]):
            child=f"lf_{l}_b{g}_{j}"
            subwire="w_"+child
            dx,dy=[(-4,-4),(-4,0),(-4,4),(0,4),(4,4),(4,0),(4,-4)][j]
            child_length=abs(dx)+abs(dy)
            sub.append((child_length,"M8",child,child_length))
            wires.append(subwire)
            instances.append(f"  {cell} {child} (.A({rootnet}), .Y({subwire}));")
            sink_length=abs(x+dx)+abs(y+dy)+die_clock.STUB_UM
            loads=[]
            for _,sink in bucket:
                rewrite[sink]=subwire
                loads.append((sink_length,"M8",sink,sink_length))
            added.append(dict(name=subwire,drv=child,branches=loads))
        added.append(dict(name=rootnet,drv=root,branches=sub))
    added.append(dict(name=net,drv=old,branches=roots))
with (a.out/"ctree.v").open("x") as dest:
    for line in text.splitlines():
        m=pattern.fullmatch(line)
        if m and m[2] in rewrite: line=line.replace(f".A({m[5]})",f".A({rewrite[m[2]]})")
        if line=="endmodule":
            for wire in wires: dest.write(f"  wire {wire};\n")
            for inst in instances: dest.write(inst+"\n")
        dest.write(line+"\n")
# Preserve the exact original parasitics on every untouched net.
spef=a.out/"leaf.spef"
t=SimpleNamespace(nets=added,cells={})
die_clock.write_spef(t,spef)
with (a.tree/"ctree.spef").open() as src,(a.out/"ctree.spef").open("x") as dst:
    keep=True
    for line in src:
        if line.startswith("*D_NET "): keep=line.split()[1] not in branches
        if keep: dst.write(line)
    with spef.open() as repair:
        started=False
        for line in repair:
            started|=line.startswith("*D_NET ")
            if started: dst.write(line)
print(f"{len(branches)} high fanout leaves, {len(instances)} new inverters, {len(rewrite)} reconnected loads")
