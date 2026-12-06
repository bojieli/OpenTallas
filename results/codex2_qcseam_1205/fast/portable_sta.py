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
inputs=Path(os.environ.get("QCSEAM_INPUTS",F.parent/"inputs")).resolve()
if not (inputs/"tools/die_plan/die_sta.py").is_file():
    raise SystemExit(f"Missing supplied die_sta.py in {inputs}")
sys.path[:0]=[str(inputs),str(inputs/"tools/die_plan")]
import die_sta as sta
import libcache
if os.environ.get("QCSEAM_BITS")=="1":
    import bit_dump
    bit_dump.instrument(sta)
if "--inputs" not in sys.argv:
    sys.argv.extend(["--inputs",str(inputs)])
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
runpy.run_path(str(F/"portable_target.py"),run_name="__main__")
