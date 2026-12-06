import os
import hashlib
import json
import re
import sys
from pathlib import Path
import odb
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools/die_region_drt"))
import tiles as T
import region_drt as R

db=odb.dbDatabase.create()
source = Path(os.environ["HEAD_R21_REGION"])
def checksum(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()

assert checksum(source / "merged.odb") == "1345ab3595740dced9fa27e61331fb97ef8c74a626a75bd3b10357d06d890e57"
assert checksum(source / "merged.def") == "d03d721e37baf0b79bf252d5c4a011aa63910b1d9498679d4ec7186b6b8078ba"
odb.read_db(db, str(source / "merged.odb"))
block=db.getChip().getBlock()
tech=db.getTech()
edits = json.loads(Path(__file__).with_name("edits.json").read_text())
moves = edits["translations_nm"]
patches = edits["patches_nm"]

layers=tuple('M'+str(i) for i in range(1,10))
def components(net):
    ss=[]
    for l,b,k,_ in R.wire_shapes(odb,net,layers):
        g=((b[0]+b[2])//2,(b[1]+b[3])//2) if k=='via' else None
        ss.append((l,b,g))
    pins=[T.pin_boxes(t) for t in net.getITerms()]+[T.bterm_boxes(t) for t in net.getBTerms()]
    return T.components(ss,[p for p in pins if p])
def replace_paths(net,lines,dx,dy):
    pieces=[]
    for line in lines:
        tokens=line.replace('(',' ( ').replace(')',' ) ').split()
        l=tokens.pop(0)
        taper=tokens[:1]==['TAPER']
        if taper: tokens.pop(0)
        ops=[('path',l,'ROUTED',None)]
        if net.getNonDefaultRule() and not taper: ops.append(('rule',))
        via=tokens[-1] if tokens[-1]!=')' else None
        rank=int(l[1:])
        if via:
            v=tech.findVia(via) or block.findVia(via)
            assert v,via
            rank=int(v.getTopLayer().getName()[1:])
        xshift=dx if rank>=7 else 0
        yshift=dy if rank>=8 else 0
        pts=[]
        while tokens and tokens[0]=='(':
            end=tokens.index(')')
            coord=tokens[1:end]
            x,y=[pts[-1][j] if a=='*' else int(a) for j,a in enumerate(coord[:2])]
            pts.append((x,y))
            ops.append(('ptx',x+xshift,y+yshift,int(coord[2]),len(pts)) if len(coord)==3 else ('pt',x+xshift,y+yshift,len(pts)))
            tokens=tokens[end+1:]
        if via:
            assert tokens==[via] and len(pts)==1,(tokens,via)
            ops.append(('via',via,tech.findVia(via) is not None,2))
            if rank==7 and dx or rank==8 and dy:
                x,y=pts[0]
                if rank==8: x+=dx
                ex,ey=(x+dx,y) if rank==7 else (x,y+dy)
                pieces.append([('path','M'+str(rank-1),'ROUTED',None),('pt',x,y,1),('pt',ex,ey,2)])
        elif tokens:
            assert tokens[:2]==['RECT','('] and tokens[-1]==')',tokens
            ops.append(('rect',*map(int,tokens[2:-1])))
        pieces.append(ops)
    T.encode(odb,block,tech,net,pieces)

defs=(source / "merged.def").read_text().split('\nNETS ',1)[1].split('\nEND NETS',1)[0]
seen=set()
stats=[]
for match in re.finditer(r'(?m)^\s*- (\S+) ([^;]*);',defs):
    n,body=match.groups()
    if n not in patches and n not in moves: continue
    net=block.findNet(n)
    before=components(net)
    if n in moves:
        route=body.split('+ ROUTED ',1)[1]
        lines=re.split(r'\s+NEW ',route.strip())
        replace_paths(net,lines,*moves[n])
    if n in patches:
        enc=odb.dbWireEncoder()
        enc.append(net.getWire())
        for l,(a,b,c,d) in patches[n]:
            enc.newPath(tech.findLayer(l),'ROUTED')
            enc.addPoint(a,b)
            enc.addRect(0,0,c-a,d-b)
        enc.end()
    after=components(net)
    stats.append([n,before,after])
    seen.add(n)
assert seen==set(moves)|set(patches)
Path('connectivity.json').write_text(json.dumps(stats))
assert all(b==a for _,b,a in stats),[r for r in stats if r[1]!=r[2]]
odb.write_db(db,'candidate.odb')
odb.write_def(block,'candidate.def')
print('ECO_DONE',len(stats))
