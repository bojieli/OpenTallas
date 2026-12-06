"""Verify the original targets and both added reset branches on one partial parent."""
import json
from pathlib import Path
import re
import sys
from verify_bits import audit, digest

a=Path(sys.argv[1]).resolve()
base=Path(sys.argv[2]).resolve()
original=Path(sys.argv[3]).resolve()
pristine=Path(sys.argv[4]).read_text()
expected=json.loads(original.read_text())
sources={"sl_W4_hc2":"sl_W4_st_b", "sl_W3_hc3":"sl_W3_st_b"}
for dst,src in sources.items():
    match=re.search(r"^    \S+ "+dst+r" \(\n(.*?)^    \);",pristine,re.S|re.M)
    net=re.search(r"\.arst_n\(\s*(\w+)\s*\)",match[1])[1]
    reference=next(r for r in expected["seams"] if r["src"]==src and r["net"]==net+"[0]" and r["dst_bus"]=="arst_n")
    expected["seams"].append(dict(reference,dst=dst))
with (a/"original_125_connectivity.json").open("x") as f:
    json.dump(expected,f,separators=(",",":"))
run=a/"measure"
r=audit(run,a/"original_125_connectivity.json")
assert (r["groups"],r["bits"])==(125,50491)
v=json.loads((a/"verified.json").read_text())
if v["summary"]["timing"]!={"PASS":125}:
    raise ValueError(v["summary"]["timing"])
for k in ("FF","TT"):
    rows=(run/f"sta_ilm_{k}.txt").read_text().splitlines()
    summary=next(x for x in rows if x.startswith("WNS "))
    _,setup,_,hold=summary.split()
    r["corners"][k]["unrestricted_setup_ps"]=float(setup)*1e12
    r["corners"][k]["unrestricted_hold_ps"]=float(hold)*1e12
r["additional_targets"]={g:row for g,row in v["groups"].items() if g.split("->")[1] in {n+"/arst_n" for n in sources}}
r["input_hashes"]={str(p):digest(p) for p in (a/"spec.json",run/"die_top_ctree.v",run/"stitch/stitch.spef",run/"die_sta.json",original)}
r["milestone123_directory"]=str(base)
r["diagnostics"]={"router_drc":None,"fresh_drt":None,"all_layer_short_scan":None,"routed_export":None}
with (a/"proof.json").open("x") as f:
    json.dump(r,f,indent=2);f.write("\n")
print(json.dumps(r["corners"]))
