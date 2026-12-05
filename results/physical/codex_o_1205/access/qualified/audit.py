import json,re,pya
from pathlib import Path
o=Path('/out')
ly=pya.Layout();ly.read(str(o/'merged.gds'));t=ly.top_cell();u=ly.dbu
assert u==.00025
layers={f'M{i}':i*10 for i in range(2,8)}
nets=json.loads((o/'segments.json').read_text())
def read_regions(text):
    result={}
    for m in re.finditer(r'(?ms)^\s*LAYER (\w+) ;\n(.*?)(?=^\s*LAYER|^\s*END|\Z)',text):
        l,body=m.groups()
        r=pya.Region()
        for line in re.findall(r'RECT\s+([\d. -]+)\s*;',body):
            r.insert(pya.Box(*(round(float(q)/u) for q in line.split())))
        result[l]=r.merged()
    return result
def parse(file):
    s=(o/file).read_text()
    a,b=s.split('  OBS\n',1)
    pins={n:read_regions(text) for n,text in re.findall(r'^  PIN (\S+)\n(.*?)^  END \1$',a,re.S|re.M)}
    return pins,read_regions(b)
old,oldobs=parse('source.lef')
new,newobs=parse('armC_corridors.lef')
assert set(old)==set(new) and set(oldobs)==set(newobs) and len(new)==849
for l in oldobs.keys()-layers.keys():assert (oldobs[l]^newobs[l]).is_empty(),l
out={}
for l,v in layers.items():
    draw=(pya.Region(t.begin_shapes_rec(ly.layer(v,0)))+pya.Region(t.begin_shapes_rec(ly.layer(v,251)))).merged()
    pp=pya.Region();pp0=pya.Region();delta=pya.Region();overlap0=pya.Region();overlap1=pya.Region()
    for n in old:
        before=old[n].get(l,pya.Region()); after=new[n].get(l,pya.Region())
        assert (before-after).is_empty(),(l,n,'lost pin')
        overlap0+=pp0&before;overlap1+=pp&after
        pp0+=before;pp+=after
        added=after-before
        if added.is_empty():continue
        owned=pya.Region()
        for layer,*r in nets[n]['segments']:
            if layer==l:owned.insert(pya.Box(*(4*x for x in r)))
        assert (added-owned).is_empty(),(l,n,'foreign net')
        delta+=added
    assert (overlap1-overlap0).is_empty(),(l,'new different-pin overlap')
    assert (delta-draw).is_empty(),(l,'outside actual material')
    opening=oldobs[l]-newobs[l]
    foreign=(opening&draw)-pp
    assert foreign.is_empty(),(l,'exposed physical metal',foreign.area())
    out[l]=dict(added_pin_um2=delta.merged().area()*u*u,released_obstruction_um2=opening.area()*u*u,foreign_metal_um2=foreign.area()*u*u,new_pin_overlap_um2=(overlap1-overlap0).area()*u*u)
    print(l,out[l],flush=True)
(o/'independent_audit.json').write_text(json.dumps(out,indent=1))
