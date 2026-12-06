"""Find required source and receive buses per master across the actual failing instances."""
import json
from collections import defaultdict
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parent
P=ROOT.parents[1]/"PARENT-HOLD/qc"
rows=json.loads((P/"collect/receipt.json").read_text())["ports"]
target={r["port"] for r in rows if (r.get("hold_ff_ps",0)<0 or
                                   r.get("setup_tt_ps",0)<-42 or r.get("neg",0)>0)}
top=(P/"top_rst.v").read_text()
blocks={m[2]:(m[1],dict(re.findall(r"\.([^\s(]+)\(([^()]*)\)",m[3])))
        for m in re.finditer(r"^    (\S+) (\S+) \(\n(.*?)\n    \);",top,re.M|re.S)}
inp,out=defaultdict(set),defaultdict(set)
sources={}
for group in sorted(target):
    src,end=group.split("->")
    dst,pin=end.split("/")
    kind,conns=blocks[dst]
    net=conns[pin]
    stype,sconns=blocks[src]
    match=[p for p,n in sconns.items() if n==net]
    if len(match)!=1:
        raise ValueError(f"ambiguous source {group} {match}")
    inp[kind].add(pin)
    out[stype].add(match[0])
    sources[group]=dict(src_type=stype,src_pin=match[0],dst_type=kind,dst_pin=pin)
(ROOT/"inventory.json").write_text(json.dumps(sources,indent=2)+"\n")
print(len(target),"seams",len(inp.keys()|out.keys()),"partition masters")
