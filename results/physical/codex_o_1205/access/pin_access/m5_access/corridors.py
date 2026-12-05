from pathlib import Path
import json,re,pya
out=Path('/out')
ly=pya.Layout()
ly.read(str(out/'merged.gds'))
top=ly.top_cell()
u=ly.dbu
assert top.name=='ot_s81_bfwing__t1' and u==.00025
def box(x,y,X,Y):
    return pya.Box(*(round(n/u) for n in (x,y,X,Y)))
cells=(out/'residual.rpt').read_text().split('violation type: ')[1:]
assert len(cells)==654
mask=pya.Region()
for cell in cells:
    x,y,X,Y=map(float,re.search(r'bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)',cell).groups())
    if 7.64<(x+X)/2<511.84: x,X=x-8.64,X-8.64
    elif 655.64<(x+X)/2<1159.84: x,X=1158.84-X,1158.84-x
    else: raise ValueError(x)
    mask.insert(box(x-2.0,y-950.4-2.5,X+2.0,Y-950.4+2.5))
s=(out/'ot_s81_bfwing__t1.lef').read_text()
prefix,body=s.split('  OBS\n',1)
m=re.search(r'(?ms)^    LAYER M5 ;\n(.*?)(?=^    LAYER|\Z)',body)
assert m and re.findall(r'RECT\s+([\d. -]+)\s*;',m[1])==['0 0 502.2 211.98 ']
blanket=pya.Region(box(0,0,502.2,211.98))
material=(pya.Region(top.begin_shapes_rec(ly.layer(50,0)))+pya.Region(top.begin_shapes_rec(ly.layer(50,251)))).merged()
assert not material.is_empty()
mask=mask.merged() & blanket
guard=material.sized(round(.30/u))
kept=((blanket-mask)+(guard&mask)).merged()
unit=round(.001/u)
rectangles=[]
actual=pya.Region()
for obj in kept.decompose_trapezoids_to_region().each():
    assert obj.is_box()
    b=obj.bbox()
    r=b.left//unit,b.bottom//unit,-(-b.right//unit),-(-b.top//unit)
    rectangles.append(r)
    actual.insert(pya.Box(*(n*unit for n in r)))
actual=actual.merged()
opening=blanket-actual
assert (opening-mask).is_empty() and (opening&guard).is_empty()
assert (material&blanket-actual).is_empty()
assert ((material-blanket)&opening).is_empty()
replacement='    LAYER M5 ;\n'+''.join('      RECT '+' '.join(f'{n*.001:.3f}' for n in r)+' ;\n' for r in rectangles)
(out/'armC_corridors.lef').write_text(prefix+'  OBS\n'+body[:m.start()]+replacement+body[m.end():])
d=dict(material_um2=material.area()*u*u,mask_um2=mask.area()*u*u,opening_um2=opening.area()*u*u,guard_um=.30,exposed_um2=(opening&material).area()*u*u,rectangles=len(rectangles))
(out/'corridors.json').write_text(json.dumps(d,indent=2))
print(d,flush=True)
