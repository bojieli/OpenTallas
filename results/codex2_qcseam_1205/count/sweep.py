import json
from pathlib import Path
import subprocess
points=[]
for delay in (850,1000,1200,1400,1600,1800,1950,2100,2300,2450,2600,2750,2850,3050,3250,3450,3650,3850):
    for delta in (0,1):
        p=subprocess.run(["vvp","compare.vvp",f"+offset={delay}",f"+extra={delta}"],stdout=subprocess.PIPE,text=True)
        points.append(dict(offset_ps=delay,delta_K=delta,status="pass" if p.returncode==0 else "fail",detail=p.stdout.splitlines()[0]))
Path("rtl_sweep.json").write_text(json.dumps(points,indent=2)+"\n")
print("passing:", [(r["offset_ps"],r["delta_K"]) for r in points if r["status"]=="pass"])
