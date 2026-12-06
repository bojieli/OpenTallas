"""Locate native collinear wire splits on 7-GCell boundaries inside real, connected instance pins."""
import collections
import itertools
import json
from pathlib import Path
import odb

db = odb.dbDatabase.create()
odb.read_db(db, "/seed.odb")
block = db.getChip().getBlock()
grid = block.getGCellGrid()
gx, gy = list(grid.getGridX()), list(grid.getGridY())
bx, by = set(gx[7:-1:7]), set(gy[7:-1:7])
bx14, by14 = set(gx[14:-1:14]), set(gy[14:-1:14])
D = odb.dbWireDecoder
point_ops = (D.POINT, D.POINT_EXT)
path_ops = (D.PATH, D.JUNCTION, D.SHORT, D.VWIRE)
stats = collections.Counter()
shape_cache = {}
pin_rows = []
by_layer = {}
for layer in db.getTech().getLayers():
    by_layer[layer.getId()] = layer.getName()

def oriented(x, y, ori):
    return {"R0": (x,y), "MY": (-x,y), "MX": (x,-y), "R180": (-x,-y),
            "R90": (-y,x), "R270": (y,-x), "MYR90": (-y,-x), "MXR90": (y,x)}[ori]

def shapes(term, ins):
    ori = str(ins.getOrient())
    key = (ins.getMaster().getName(), term.getName(), ori)
    if key not in shape_cache:
        boxes = []
        for p in term.getMPins():
            for box in p.getGeometry():
                layer = box.getTechLayer()
                if not layer or str(layer.getType()) != "ROUTING":
                    continue
                a,b = oriented(box.xMin(),box.yMin(),ori)
                c,d = oriented(box.xMax(),box.yMax(),ori)
                boxes.append((by_layer[layer.getId()], min(a,c),min(b,d),max(a,c),max(b,d)))
        shape_cache[key] = boxes
    return shape_cache[key]

all_nets = block.getNets()
for index, net in enumerate(all_nets):
    if index % 25000 == 0: print("CENSUS_NET", index, dict(stats), flush=True)
    wire = net.getWire()
    if not wire or net.getSigType() in ("POWER", "GROUND", "CLOCK"): continue
    stats["decoded_nets"] += 1
    dec = D(); dec.begin(wire)
    last = None
    nearby = collections.defaultdict(list)
    while True:
        op = dec.next()
        if op == D.END_DECODE: break
        if op in path_ops:
            last = None
        elif op in point_ops:
            if op == D.POINT:
                x,y = dec.getPoint(); ext = None
            else:
                x,y,ext = dec.getPoint_ext()
            if last and (x,y) != last[:2]:
                u,v,prev_ext = last
                if u == x or v == y:
                    for a,b,ex,c,e,oe in ((u,v,prev_ext,x,y,ext),(x,y,ext,u,v,prev_ext)):
                        if ((a in bx and b==e) or (b in by and a==c)):
                            layer = by_layer[dec.getLayer().getId()]
                            nearby[(layer,a,b)].append((c,e,ex,oe))
            last=(x,y,ext)
        elif op in (D.VIA,D.TECH_VIA):
            # The next dbWire point is on the other layer.
            last=None
    split = {}
    for key, legs in nearby.items():
        lay,x,y=key
        for left,right in itertools.combinations(legs,2):
            if 0 not in (left[2],right[2]): continue
            if ((left[0]-x)*(right[0]-x)<0 and left[1]==right[1]==y
                or (left[1]-y)*(right[1]-y)<0 and left[0]==right[0]==x):
                split[key] = legs
                break
    if not split: continue
    stats["native_split_points"] += len(split)
    for it in net.getITerms():
        i=it.getInst(); box=i.getBBox(); ox,oy=i.getOrigin()
        candidates=[k for k in split if box.xMin()<=k[1]<=box.xMax() and box.yMin()<=k[2]<=box.yMax()]
        if not candidates:continue
        for k in candidates:
            lay,x,y=k
            if not any(lay==l and a<=x-ox<=c and b<=y-oy<=d for l,a,b,c,d in shapes(it.getMTerm(),i)): continue
            px,py=i.getLocation()
            aps=[]
            for a in it.getPrefAccessPoints():
                apx,apy=a.getPoint()
                aps.append((px+apx,py+apy,a.getLayer().getName()))
            row=dict(net=net.getName(),inst=i.getName(),mterm=it.getMTerm().getName(),
                     layer=lay,x=x,y=y,seam14=(x in bx14 or y in by14),
                     legs=split[k],preferred_aps=aps)
            pin_rows.append(row)
            print("PIN_SPLIT",json.dumps(row),flush=True)
            stats["physical_pin_splits"]+=1
result=dict(stats=stats, grid_step_nm=[gx[1]-gx[0],gy[1]-gy[0]], rows=pin_rows)
Path("/work/census.json").write_text(json.dumps(result,indent=2)+"\n")
print("CENSUS_COMPLETE",dict(stats),flush=True)
