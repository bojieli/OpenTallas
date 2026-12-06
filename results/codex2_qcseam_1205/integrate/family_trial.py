"""Apply common parent buffer sizes and STM write-edge selection on the integrated static vehicle."""
import json
import os
from pathlib import Path
import subprocess
import sys
root=Path(__file__).resolve().parents[1]
fast=root/"fast"
x=fast/"integrated"
out=Path.cwd()
counts={}
sources=root.parent/"PARENT-HOLD/qc/collect/receipt.json"
for r in json.loads(sources.read_text())["ports"]:
    if r["hold_ff_ps"]>=0:
        continue
    name=r["bus"]
    end=r["worst_to"]
    if name in ("arst_n","start_i"):
        stages=3
    elif "u_cland_monitor" in end:
        stages=5
    elif name=="b_hw_i":
        stages=7
    else:
        stages=3
    counts[r["port"].split("->")[1]]={"stages": stages}
if len(counts)!=113:
    raise ValueError(f"expected 113 unique receiver ports, observed {len(counts)}")
spec=out/"spec.json"
spec.write_text(json.dumps(counts,indent=2)+"\n")
env=dict(os.environ,ECO_SPEC=str(spec),TARGETS=str(x/"targets.json"),PYTHONDONTWRITEBYTECODE="1")
subprocess.run([sys.executable,str(root/"integrate/rising_parts.py"),str(x/"parts"),str(fast/"inventory.json"),str(out/"parts")],check=True,env=env)
subprocess.run([sys.executable,str(fast/"integrated_sta.py"),"--top",str(x/"top.v"),"--tree",str(root/"clock/invtree"),"--out",str(out/"measure"),"--parts",str(out/"parts"),"--setup-uncertainty","0","--threads","6"],check=True,env=env)
subprocess.run([sys.executable,str(root/"integrate/check_trial.py"),str(out/"measure/die_sta.json"),str(x/"targets.json"),str(out/"verified.json")],check=True,env=env)
