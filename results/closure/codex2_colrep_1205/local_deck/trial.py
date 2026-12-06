import json
from pathlib import Path
import pya

rows=json.loads(Path("candidates.json").read_text())
# Several neighboring markers often generate the same physical extension.
unique={}
for r in rows:
    key=(r["net"],r["layer"],tuple(r["rect_nm"]))
    unique.setdefault(key,r)
mapping=[]
for kind in ("merged","parent_only"):
    base=pya.Layout()
    base.read(kind+".oas")
    top=base.top_cell()
    out=pya.Layout()
    out.dbu=base.dbu
    panel=out.create_cell("panel")
    cache={}
    for j,r in enumerate(unique.values()):
        nm=r["rect_nm"]
        cx=((nm[0]+nm[2])//2)//10*40
        cy=((nm[1]+nm[3])//2)//10*40
        # Tile pitch 2 um. Move complete shapes on the 10 nm grid.
        frame=pya.Box(cx-1400,cy-1400,cx+1400,cy+1400)
        ck=(cx,cy)
        if ck not in cache:
            cache[ck]={}
            for i in base.layer_indices():
                n=base.get_info(i).layer
                reg=pya.Region(top.begin_shapes_rec_touching(i,frame)) & pya.Region(frame)
                if not reg.is_empty():
                    cache[ck][n]=reg
        for variant in (0,1):
            tile=2*j+variant
            tx=8000*(tile%100)+4000
            ty=8000*(tile//100)+4000
            trans=pya.Trans(tx-cx,ty-cy)
            for n,reg in cache[ck].items():
                panel.shapes(out.layer(n,0)).insert(reg.transformed(trans))
            if variant:
                panel.shapes(out.layer(int(r["layer"][1:])*10,0)).insert(pya.Box(*(v*4 for v in nm)).transformed(trans))
        if kind=="merged":
            mapping.append(dict(row=r,cx=cx,cy=cy))
    out.write("trials_"+kind+".oas")
Path("mapping.json").write_text(json.dumps(mapping))
print("distinct physical extensions",len(mapping),flush=True)
