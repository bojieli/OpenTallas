"""Time the actual 123 parent instance groups retaining the complete available parent load."""
import collections
import copy
import json
import os
from pathlib import Path
import runpy
import sys

sys.dont_write_bytecode = True
F=Path(__file__).resolve().parent
sys.path[:0]=[str(F),str(F.parent/"family")]
import focus
import libcache

sta=focus.sta
parse_lib=sta.read_liberty_cells
sta.read_liberty_cells=lambda libs:libcache.cached(parse_lib,libs)
inventory=json.loads((F/"inventory.json").read_text())
selected=json.loads(Path(os.environ["TARGETS"]).read_text())
ports=collections.defaultdict(set)
for group in selected:
    src,target=group.split("->")
    dst,pin=target.split("/")
    ports[src].add(inventory[group]["src_pin"])
    ports[dst].add(pin)

# Limit only report group discovery; keep the actual propagated parent complete.
real_seams=sta.die_seams
def target_edges(top,parts):
    rpt=copy.copy(top)
    rpt.insts=[(m,i,[(p,b) for p,b in conns if p in ports[i]])
               for m,i,conns in top.insts if i in ports]
    by_type={m:parts[m] for m,_,_ in rpt.insts}
    return real_seams(rpt,by_type)
sta.die_seams=target_edges
runpy.run_path(str(F.parent/"family/target_sta.py"),run_name="__main__")
