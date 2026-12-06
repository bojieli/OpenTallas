import json
import sys
from pathlib import Path
sys.path.insert(0,"/seed")
from shape_query import block_of,owners,to_local,ORIENT
rows=json.loads(Path("recipes.json").read_text())
parent=block_of("/seed/parent.odb")
q=[(r["layer"],[v*4 for v in r["rect_nm"]]) for r in rows]
oa=owners(parent,q,False,{"M4","M5"})
contacts=[dict(net=r["net"],parents=sorted(n),bound_child=[],foreign=[]) for r,n in zip(rows,oa)]
for r in contacts:
    if r["parents"] != [r["net"]]: r["foreign"].append(["parent",r["parents"]])
for dbpath in sorted(Path("/seed/cores").glob("*.odb")):
    m=dbpath.stem
    relevant=[]
    for i in parent.getInsts():
        ma=i.getMaster()
        if ma.getName()!=m:continue
        x,y=i.getLocation()
        pose=(x*4,y*4,ORIENT[str(i.getOrient())],ma.getWidth()*4,ma.getHeight()*4)
        for j,(layer,rect) in enumerate(q):
            a,b,c,d=rect
            if x*4-1<=c and a<=x*4+pose[3]+1 and y*4-1<=d and b<=y*4+pose[4]+1:
                relevant.append((j,i,layer,to_local(rect,pose)))
    if not relevant:continue
    child=block_of(str(dbpath))
    oq=owners(child,[(l,box) for _,_,l,box in relevant],True,{"M4","M5"})
    pin={}
    for bt in child.getBTerms():
        net=bt.getNet()
        if net:pin.setdefault(net.getName(),[]).append(bt.getName())
    for (j,i,l,b),data in zip(relevant,oq):
        row=contacts[j]
        for n in data:
            pp=[p for p in pin.get(n,[]) if i.findITerm(p) and i.findITerm(p).getNet() and i.findITerm(p).getNet().getName()==row["net"]]
            if pp:row["bound_child"].append([i.getName(),n,pp])
            else:row["foreign"].append([i.getName(),n])
Path("conductors.json").write_text(json.dumps(contacts,indent=1))
print("SHAPE CONTACT",len(rows),"all own parent",sum(r["parents"]==[r["net"]] for r in contacts),"new foreign",sum(bool(r["foreign"]) for r in contacts),"child pins",sum(len(r["bound_child"]) for r in contacts))
