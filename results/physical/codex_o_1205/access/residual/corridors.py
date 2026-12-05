import json,math,re
from pathlib import Path
import pya

out=Path('/out')
base=out/'ot_s81_bfwing__t1.lef'
s=base.read_text()
prefix,body=s.split('  OBS\n',1)
ly=pya.Layout()
ly.read(str(out/'merged.gds'))
t=ly.top_cell()
u=ly.dbu
assert t.name=='ot_s81_bfwing__t1' and abs(u-.00025)<1e-10
unit=round(.001/u)
def box(nums):
    return pya.Box(*(round(float(n)/u) for n in nums))
def rects(txt):
    return [box(m.split()) for m in re.findall(r'RECT\s+([\d. -]+)\s*;',txt)]
marker=re.search(r'(?ms)^    LAYER M7 ;\n(.*?)(?=^    LAYER|\Z)',body)
blanket=pya.Region()
for b in rects(marker[1]):blanket.insert(b)
assert blanket.count()==1
all_metal=(pya.Region(t.begin_shapes_rec(ly.layer(70,0)))+pya.Region(t.begin_shapes_rec(ly.layer(70,251)))).merged()
pins=pya.Region()
active={}
for name,p in re.findall(r'^  PIN (\S+)\n(.*?)^  END \1$',prefix,re.M|re.S):
    if 'USE SIGNAL' not in p or 'LAYER M7 ;' not in p:continue
    for b in rects(p):
        pins.insert(b)
        if min(b.left,b.bottom,t.bbox().right-b.right,t.bbox().top-b.top)*u>.08:active[name]=b
assert set(active)=={'arst_n','clk','clk_t1','clk_c0','clk_c1','clk_c2'}
mask=pya.Region()
for b in active.values():
    half=round(6/u)
    bottom,top=(0,b.top+half) if b.center().y<t.bbox().top//2 else (b.bottom-half,t.bbox().top)
    mask.insert(pya.Box(b.left-half,bottom,b.right+half,top))
records=(out/'residual.rpt').read_text().split("violation type: ")[1:]
assert len(records)==1083
for record in records:
    group=re.search(r"bbox = \(([\d.]+), ([\d.]+)\) - \(([\d.]+), ([\d.]+)\)",record)
    x,y,X,Y=map(float,group.groups())
    mid=(x+X)/2
    assert 949.4<(y+Y)/2<1167.4
    if 7.64<mid<511.84:
        x,X=x-8.64,X-8.64
    elif 655.64<mid<1159.84:
        x,X=1158.84-X,1158.84-x
    else:
        raise ValueError(mid)
    mask.insert(box((x-2,y-950.4-2,X+2,Y-950.4+2)))
mask=mask.merged() & blanket
guard=(all_metal-pins).sized(round(.20/u))
near=pya.Region()
for b in active.values():near.insert(b.enlarged(round(.50/u)))
near=near.merged()
bare=all_metal-pins
for guard_nm in (200,120,96,64,48,32,0):
    test=bare.sized(round(.001*guard_nm/u))
    print("PIN_GUARD",guard_nm,{n:round((pya.Region(b)-test).area()*u*u,6) for n,b in active.items()},flush=True)
guard=(guard-near)+(bare.sized(round(.064/u))&near)
changed=((blanket-mask)+(guard&mask)).merged()
rects_out=[]
rounded=pya.Region()
for shp in changed.decompose_trapezoids_to_region().each():
    assert shp.is_box()
    b=shp.bbox()
    r=(b.left//unit,b.bottom//unit,-(-b.right//unit),-(-b.top//unit))
    rects_out.append(r)
    rounded.insert(pya.Box(*(a*unit for a in r)))
rounded=rounded.merged()
assert (all_metal-(rounded+pins)).is_empty(), 'physical M7 exposed'
assert (blanket-rounded-mask).is_empty(), 'opened outside corridors'
free={n:(pya.Region(b)-rounded).area()*u*u for n,b in active.items()}
assert min(free.values())>0,free
replacement='    LAYER M7 ;\n'+''.join('      RECT '+' '.join(f'{n*.001:.3f}' for n in r)+' ;\n' for r in rects_out)
newbody=body[:marker.start()]+replacement+body[marker.end():]
(out/'armC_corridors.lef').write_text(prefix+'  OBS\n'+newbody)
(out/'corridors.tsv').write_text(''.join('\t'.join(map(str,r))+'\n' for r in rects_out))
d=dict(physical_m7_um2=all_metal.area()*u*u,opened_um2=(blanket-rounded).area()*u*u,opened_outside_mask=0,exposed_real_metal_um2=0,rectangles=len(rects_out),pin_open_um2=free)
(out/'corridors.json').write_text(json.dumps(d,indent=2))
print(d)
