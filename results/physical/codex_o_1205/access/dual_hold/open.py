import json,re,pya
from pathlib import Path
d=Path('/out')
ly=pya.Layout();ly.read(str(d/'merged.gds'))
t=ly.top_cell();u=ly.dbu
assert u==.00025 and t.name=='ot_s81_bfwing__t1'
txt=(d/'input.lef').read_text();p,b=txt.split('  OBS\n',1)
def get_region(s):
 r=pya.Region()
 for row in re.findall(r'RECT\s+([\d. -]+)\s*;',s):
  r.insert(pya.Box(*(round(float(a)/u) for a in row.split())))
 return r.merged()
m=re.search(r'(?ms)^    LAYER M5 ;\n(.*?)(?=^    LAYER|\Z)',b)
orig=get_region(m[1])
material=(pya.Region(t.begin_shapes_rec(ly.layer(50,0)))+pya.Region(t.begin_shapes_rec(ly.layer(50,251)))).merged()
keep=orig & material.sized(round(.12/u))
out=pya.Region();lines=[]
for ob in keep.merged().decompose_trapezoids_to_region().each():
 assert ob.is_box()
 z=ob.bbox();r=(z.left//4,z.bottom//4,-(-z.right//4),-(-z.top//4))
 out.insert(pya.Box(*(x*4 for x in r)))
 lines.append('      RECT '+' '.join(f'{x/1000:.3f}' for x in r)+' ;\n')
out=out.merged();opened=orig-out
assert (opened&material.sized(round(.119/u))).is_empty()
assert (out-orig).is_empty()
rec=dict(layer='M5',retained_rectangles=len(lines),release_um2=opened.area()*u*u,foreign_metal_released_um2=(opened&material).area()*u*u,guard_um=.12,pins_unchanged=True)
(d/'armC_corridors.lef').write_text(p+'  OBS\n'+b[:m.start(1)]+''.join(lines)+b[m.end(1):])
(d/'audit.json').write_text(json.dumps(rec,indent=2)+'\n')
print(rec)
