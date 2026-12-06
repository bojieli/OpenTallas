import json
from pathlib import Path
import pya
def emit(p,x):
    Path(p).write_text(json.dumps(x))
rows=json.loads(Path("good.json").read_text())
banned=set(json.loads(Path("skip.json").read_text()))
base=pya.Layout()
base.read("merged.oas")
regions={n:pya.Region(base.top_cell().begin_shapes_rec(base.layer(n,0))).merged() for n in (40,50)}
selected=[]
claimed=set()
foreign={}
def area(row):
    x,y,z,t=row["rect_nm"]
    return (z-x)*(t-y)
for row in sorted(rows,key=lambda row:(-len(row["fixed"]),area(row),row["id"])):
    fixes={(c,tuple(b)) for c,b in row["fixed"]}
    if row["id"] in banned or fixes<=claimed:
        continue
    shape=pya.Box(*(v*4 for v in row["rect_nm"]))
    lay=int(row["layer"][1:])*10
    # This is additive metal on an existing routed wire. Joining distinct
    # pre-existing conductors could short nets that the spacing deck cannot identify.
    contacted=regions[lay].interacting(pya.Region(shape))
    if contacted.count()!=1:continue
    if any(n!=row["net"] and q.interacting(pya.Region(shape)).count() for n,q in foreign.get(lay,[])):continue
    selected.append(row)
    claimed.update(fixes)
    foreign.setdefault(lay,[]).append((row["net"],pya.Region(shape)))
emit("selection.json",selected)
for k in ("parent_only","merged"):
    ly=pya.Layout()
    ly.read(k+".oas")
    for row in selected:
        n=int(row["layer"][1:])*10
        ly.top_cell().shapes(ly.layer(n,0)).insert(pya.Box(*(v*4 for v in row["rect_nm"])))
    ly.write(k+"_group.oas")
print("group size",len(selected),"isolated predictions",len(claimed),flush=True)
