"""Seat real input buffers and capture flops on free native row sites at the east face."""
import json
from collections import defaultdict
from pathlib import Path
from statistics import median

base=Path(__file__).resolve().parent
rows=defaultdict(list)
occupied=defaultdict(list)
for line in (base/"rows.tsv").read_text().splitlines():
    orient,x,y,xx,yy,pitch=line.split()
    assert int(pitch)==54 and int(yy)-int(y)==270
    rows[int(y)].append((int(x),int(xx),orient))
for line in (base/"fixed.tsv").read_text().splitlines():
    name,x,y,xx,yy=line.split("\t")
    x,y,xx,yy=map(int,(x,y,xx,yy))
    if xx<1040000 or x>1080000 or yy<165000 or y>300000:continue
    for ry in range((y//270)*270,yy,270):
        occupied[ry].append((x-54,xx+54))
def center(box):
    return (box[0]+box[2])//2,(box[1]+box[3])//2
def manhattan(a,b):
    return abs(a[0]-b[0])+abs(a[1]-b[1])
def seat(cell,desired,cohort):
    name,mst,bbox,status=cell
    assert status=="PLACED",cell
    width,height=bbox[2]-bbox[0],bbox[3]-bbox[1]
    assert height==270 and width%54==0
    bx=round((desired[0]-width//2)/54)*54
    by=round((desired[1]-height//2)/270)*270
    for radius in [2,5,10,20,35]:
        choices=[]
        for d in range(-radius,radius+1):
            ry=by+d*270
            for x0,x1,orient in rows[ry]:
                for s in range(-radius,radius+1):
                    x=bx+s*108
                    if x<x0 or x+width>x1:continue
                    if any(x+width>a and x<b for a,b in occupied[ry]):continue
                    mid=(x+width//2,ry+height//2)
                    # Keep each physical bank on its side of the buffer/FF boundary.
                    if cohort=="buffer" and mid[0]<1068000:continue
                    if cohort=="capture" and mid[0]>1067000:continue
                    choices.append((manhattan(mid,desired),x,ry,orient,mid))
        if choices:
            _,x,y,orient,mid=min(choices)
            occupied[y].append((x-54,x+width+54))
            return (name,x,y,orient,mid)
    raise RuntimeError(("no legal site",cell,desired))
def stats(vals):
    v=sorted(vals)
    return {s:round(v[int((len(v)-1)*p)]/1000,3) for s,p in [("p50",.5),("p90",.9),("max",1)]}
paths=json.loads((base/"east_paths.json").read_bytes())
seats=[]
seen=set()
dist=defaultdict(list)
for row in paths:
    cap,=row["captures"]
    chain=cap["cells"]
    if len(chain)!=2 or not chain[0][1].startswith("BUF") or not chain[1][1].startswith("DFF"):
        raise ValueError((row["bit"],chain))
    pin=center(row["pin"])
    for elem in chain:
        if elem[0] in seen:raise ValueError(elem[0])
        seen.add(elem[0])
    buf=seat(chain[0],(pin[0]-8500,pin[1]),"buffer")
    ff=seat(chain[1],(pin[0]-16200,pin[1]),"capture")
    seats.extend([buf[:4],ff[:4]])
    for label,b,f in [("old",center(chain[0][2]),center(chain[1][2])),("new",buf[-1],ff[-1])]:
        dist[label+"_port_to_ff"].append(manhattan(pin,f))
        dist[label+"_port_via_buffer_to_ff"].append(manhattan(pin,b)+manhattan(b,f))
        for ld in cap["loads"]:
            dist[label+"_ff_to_next_cell_center"].append(manhattan(f,center(ld[2])))
(base/"east_seats.tsv").write_text("".join("\t".join(map(str,a))+"\n" for a in seats))
summary={"paths":len(paths),"assigned_cells":len(seats),"estimated_center_distances_um":{k:stats(v) for k,v in dist.items()}}
(base/"east_geometry.json").write_text(json.dumps(summary,indent=2)+"\n")
print(summary)
