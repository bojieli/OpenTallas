"""Report targeted physical instance seams without replicating data between instances."""
import argparse
import collections
import json
from pathlib import Path
import re

rx=re.compile(r"^SEAM (\S+) (max|min) paths (\d+) worst ([-.\d]+) neg (\d+) .* bits (\d+)$")
F=Path(__file__).resolve().parent
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("run",type=Path)
p.add_argument("--targets",type=Path,default=F/"integrated/targets.json")
p.add_argument("--out",type=Path)
a=p.parse_args()
targets=json.loads(a.targets.read_text())
labels=json.loads((F/"families.json").read_text())
rows={g:dict(family=labels.get(g,"unknown")) for g in targets}
for c,mm in (("FF","min"),("TT","max")):
    f=a.run/f"sta_ilm_{c}.txt"
    if not f.exists(): continue
    for line in f.open():
        m=rx.match(line.strip())
        if m and m[1] in rows and m[2]==mm:
            rows[m[1]][c]=dict(paths=int(m[3]),worst=float(m[4]),neg=int(m[5]),bits=int(m[6]))
stats={}
for key in sorted({r["family"] for r in rows.values()}):
    family=[r for r in rows.values() if r["family"]==key]
    result=dict(groups=len(family))
    for c,limit in (("FF",0),("TT",-42)):
        v=[r[c] for r in family if c in r]
        result[c]=dict(measured=len(v),timed_bits=sum(g["paths"] for g in v),
                       full=sum(g["bits"]==g["paths"] for g in v),
                       passing=sum(g["worst"]>=limit and g["paths"]==g["bits"] for g in v),
                       worst=min((g["worst"] for g in v),default=None))
    stats[key]=result
print(json.dumps(stats,indent=1))
if a.out:
    a.out.write_text(json.dumps(dict(run=str(a.run.resolve()),classes=stats,seams=rows),indent=1)+"\n")
