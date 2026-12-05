"""Audit bit-wise overlap of real LEF rectangles after the physical tile transforms."""
from collections import Counter
import json
from pathlib import Path
import re
D=Path("/dev/shm/CODEX-C")
K=D/"hier_tiles"
mods={"w":("kv3_hgland_w",0),"a":("kv3_hgcol_ea",112.32),"b":("kv3_hgcol_o",432),"c":("kv3_hgcol_ec",751.68),"d":("kv3_hgcol_o",1071.36)}
shapes={}
for col,(mod,dx) in mods.items():
    lef=(K/"macros"/(mod+".lef")).read_text()
    shp={}
    for n,body in re.findall(r"^  PIN (\S+)\n(.*?)^  END \1$",lef,re.M|re.S):
        layer=None;rects=[]
        for line in body.splitlines():
            q=line.strip().split()
            if not q: continue
            if q[0]=="LAYER": layer=q[1]
            if q[0]=="RECT":
                x1,y1,x2,y2=map(float,q[1:5])
                rects.append((layer,round((x1+dx)*1000),round(y1*1000),round((x2+dx)*1000),round(y2*1000)))
        shp[n]=rects
    shapes[col]=shp
counts=Counter();bad=[]
def check(label,ls,rs,n1,n2):
    counts[label]+=1
    ok=any(l==r and min(x2,v2)>=max(x1,v1) and min(y2,w2)>max(y1,w1)
           for l,x1,y1,x2,y2 in ls for r,v1,w1,v2,w2 in rs)
    if not ok: bad.append([label,n1,n2,ls,rs])
def bit(col,bus,n,suffix):
    if col in "ac" and bus=="a_be": return f"a_be{n//16}_{suffix}[{n%16}]"
    return f"{bus}_{suffix}[{n}]"
for l,r in zip("wabc","abcd"):
    buses=[("a_bt",1559),("a_be",32),("b_ft6",1057)]
    if l!="w":
        buses+=list(zip(("b_r0","b_r1","a_ft0","a_ft2","a_ft5"),(35,35,2,49,16)))
    if l in "ac":
        buses.extend((f"{b}_e{e}_{lane}",w) for b,w in (("fk",233),("kp",34)) for e in (1,3,5,7) for lane in (0,1))
    for bus,width in buses:
        inward=bus.startswith(("kp_","a_ft"))
        for n in range(width):
            nl=bit(l,bus,n,"i" if inward else "o")
            nr=bit(r,bus,n,"o" if inward else "i")
            check(l+"-"+r,shapes[l][nl],shapes[r][nr],nl,nr)
for bus,n,layer,x,y,face in json.loads((D/"hier_parent/d1_data.json").read_text()):
    internal={"i_ectl_Q_N_tN":"i_ectl_tN_i","i_ectl_Q_N_eN":"i_ectl_eN_i","ft6_i":"ft6_i_i"}.get(bus)
    if internal is None:continue
    # center ordinate of the D1 edge pin must lie in its same-name real receiver rectangle.
    n2=f"{internal}[{n}]";counts["D1-west"]+=1
    if not any(ly==layer and x1<=0<=x2 and y1<=round(y*1000)<=y2 for ly,x1,y1,x2,y2 in shapes["w"][n2]):
        bad.append(["D1-west",bus,n,n2,layer,y,shapes["w"][n2]])
report={"pairs":dict(counts),"total":sum(counts.values()),"misaligned":len(bad),"misaligned_by_boundary":dict(Counter(i[0] for i in bad)),"examples":bad[:12]}
print(json.dumps(report,indent=2)); (K/"seams.json").write_text(json.dumps(report,indent=2)+"\n")
