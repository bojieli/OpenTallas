"""Measure D1 M7 top pin intersections with the unqualified child LEF blockages."""
from collections import Counter
from pathlib import Path
import json
import re
D=Path("/dev/shm/CODEX-C")
K=D/"hier_tiles"
def rects(path,dx):
    s=path.read_text().split("\n  OBS\n",1)[1].split("\n  END",1)[0]
    l=None
    for line in s.splitlines():
        q=line.split()
        if q[0]=="LAYER":l=q[1]
        if q[0]=="RECT" and l=="M7":
            x1,y1,x2,y2=map(float,q[1:5]);yield x1+dx,y1,x2+dx,y2
blocks=[(child,r) for child,mod,x in [("W","kv3_hgland_w",0),("A","kv3_hgcol_ea",112.32),("B","kv3_hgcol_o",432),("C","kv3_hgcol_ec",751.68),("D","kv3_hgcol_o",1071.36)] for r in rects(K/"macros"/(mod+".lef"),x)]
hits=[]
pop=Counter()
for kind,src in [("D1",D/"hier_parent/d1_canonical_from_plan.tcl"),("strap_overlay",D/"controls/strap_sites.tcl")]:
    for n,x,y,w,h in re.findall(r"place_pin -pin_name \{?([^}\s]+)\}? -layer M7 -location \{([\d.]+) ([\d.]+)\} -pin_size \{([\d.]+) ([\d.]+)\}",src.read_text()):
        x,y,w,h=map(float,(x,y,w,h));pop[kind]+=1
        for col,(x1,y1,x2,y2) in blocks:
            if min(x+w/2,x2)>max(x-w/2,x1) and min(y+h/2,y2)>max(y-h/2,y1):
                hits.append([kind,col,n,x,y]);break
v={"M7_pin_population":dict(pop),"intersects_current_bloated_OBS":dict(Counter(i[0] for i in hits)),"examples":hits[:12]}
(K/"overlay_access.json").write_text(json.dumps(v,indent=2)+"\n")
print(v)
